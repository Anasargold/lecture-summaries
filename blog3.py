import json, os, urllib.request, urllib.error
TOKEN = os.environ['VERCEL_TOKEN'].strip()
PROJ = 'prj_d78pevBbyHAuRItUSXDPRPGCCZ68'
TEAM = os.environ.get('VERCEL_TEAM_ID', 'team_pHS5Np0ZmlAuAAHjzQncZWR3')
def g(u, raw=False):
    r = urllib.request.Request(u, headers={'Authorization': 'Bearer ' + TOKEN})
    try:
        with urllib.request.urlopen(r) as x:
            b = x.read(); return x.status, (b if raw else json.loads(b or b'{}'))
    except urllib.error.HTTPError as e:
        b = e.read(); return e.code, (b if raw else {'err': b[:400].decode('utf8','replace')})
s, p = g('https://api.vercel.com/v9/projects/%s?teamId=%s' % (PROJ, TEAM))
print('PROJECT root=%r fw=%r build=%r install=%r output=%r node=%r' % (
    p.get('rootDirectory'), p.get('framework'), p.get('buildCommand'), p.get('installCommand'),
    p.get('outputDirectory'), p.get('nodeVersion')))
s, ev = g('https://api.vercel.com/v3/deployments/dpl_FTNdtk4Zscsn1ZnrNRW5nfo6nWhf/events?builds=1&limit=200&teamId=' + TEAM)
items = ev if isinstance(ev, list) else (ev.get('events') or [])
print('SOURCE_DEP_EVENTS', len(items))
for e in items:
    t = e.get('text') or (e.get('payload') or {}).get('text') or ''
    if t and ('Download' in t or 'Root' in t or 'root' in t or 'Next' in t or 'Error' in t or 'build' in t.lower() or 'Build' in t):
        print('  ', str(t)[:220])
s, tr = g('https://api.vercel.com/v6/deployments/dpl_J2kAgGz9MayPuDDx3erZGfw2p2UJ/files?teamId=' + TEAM)
def names(nodes, pre=''):
    out = []
    for f in nodes:
        nm = (pre + '/' if pre else '') + f.get('name','')
        out.append((f.get('type'), nm))
        if f.get('type') == 'directory':
            out += names(f.get('children') or [], nm)
    return out
lst = names(tr if isinstance(tr, list) else [])
print('MY_DEPLOY_FILES', len([x for x in lst if x[0] != 'directory']))
for t, n in lst:
    print('  ', t, n)
