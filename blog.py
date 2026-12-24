import json, os, urllib.request, urllib.error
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
        return e.code, (b if raw else {'err': b[:400].decode('utf8', 'replace')})

s, d = g('https://api.vercel.com/v6/deployments?projectId=%s&limit=3&teamId=%s' % (PROJ, TEAM))
for x in d.get('deployments', []):
    print('DEP', x['uid'], x.get('readyState'), x.get('target'), x.get('url'), x.get('createdAt'))
uid = d['deployments'][0]['uid']
s, dd = g('https://api.vercel.com/v13/deployments/%s?teamId=%s' % (uid, TEAM))
print('DETAIL', s, 'state=', dd.get('readyState'), 'errorCode=', dd.get('errorCode'), 'errorMessage=', str(dd.get('errorMessage'))[:300])
print('projectSettings root=', (dd.get('projectSettings') or {}).get('rootDirectory'), 'fw=', (dd.get('projectSettings') or {}).get('framework'))
s, ev = g('https://api.vercel.com/v3/deployments/%s/events?builds=1&limit=200&teamId=%s' % (uid, TEAM))
print('EVENTS', s, type(ev).__name__)
items = ev if isinstance(ev, list) else (ev.get('events') or [])
for e in items[-45:]:
    txt = e.get('text') or e.get('payload', {}).get('text') or ''
    if txt:
        print('  ', e.get('type'), str(txt)[:300])
