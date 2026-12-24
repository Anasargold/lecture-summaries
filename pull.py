import json, os, urllib.request, urllib.error, zipfile
TOKEN = os.environ['VERCEL_TOKEN'].strip()
PROJ = 'prj_d78pevBbyHAuRItUSXDPRPGCCZ68'
TEAM = os.environ.get('VERCEL_TEAM_ID', 'team_pHS5Np0ZmlAuAAHjzQncZWR3')

def g(u, raw=False):
    r = urllib.request.Request(u, headers={'Authorization': 'Bearer ' + TOKEN})
    try:
        with urllib.request.urlopen(r) as x:
            b = x.read()
            return x.status, (b if raw else json.loads(b or b'{}'))
    except urllib.error.HTTPError as e:
        b = e.read()
        return e.code, (b if raw else {'err': b[:300].decode('utf8', 'replace')})

s, d = g('https://api.vercel.com/v6/deployments?projectId=%s&limit=20&teamId=%s' % (PROJ, TEAM))
print('deps', s)
deps = d.get('deployments', [])
for x in deps:
    m = x.get('meta') or {}
    print(' DEP', x['uid'], x.get('readyState'), x.get('target'), x.get('createdAt'), x.get('source'),
          'name=', x.get('name'), 'url=', x.get('url'))
prod = [x for x in deps if x.get('readyState') == 'READY' and x.get('target') == 'production']
if not prod:
    prod = [x for x in deps if x.get('readyState') == 'READY']
uid = prod[0]['uid']
print('PICK', uid)
s, fs = g('https://api.vercel.com/v6/deployments/%s/files?teamId=%s' % (uid, TEAM))
print('files', s, len(fs) if isinstance(fs, list) else fs)
out = {}
def walk(nodes, prefix=''):
    for f in nodes:
        nm = (prefix + '/' if prefix else '') + f.get('name', '')
        if f.get('type') == 'directory':
            print(' DIR', nm, len(f.get('children') or []))
            walk(f.get('children') or [], nm)
            continue
        st, body = g('https://api.vercel.com/v7/deployments/%s/files/%s?teamId=%s' % (uid, f['uid'], TEAM), raw=True)
        if st == 200:
            out[nm] = body
        else:
            print('FAIL', nm, st, body[:150])
walk(fs if isinstance(fs, list) else [])
print('downloaded', len(out), sum(len(v) for v in out.values()))
for n, b in out.items():
    p = os.path.join('orig', n)
    dd = os.path.dirname(p)
    if dd:
        os.makedirs(dd, exist_ok=True)
    open(p, 'wb').write(b)
with zipfile.ZipFile('orig_deployment.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for n, b in out.items():
        z.writestr(n, b)
print('zip', os.path.getsize('orig_deployment.zip'))
for n in sorted(out):
    print(' F', n, len(out[n]))
