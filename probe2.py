import json, os, urllib.request, urllib.error
TOKEN = os.environ['VERCEL_TOKEN'].strip()
TEAM = os.environ.get('VERCEL_TEAM_ID', 'team_pHS5Np0ZmlAuAAHjzQncZWR3')

def g(u):
    r = urllib.request.Request(u, headers={'Authorization': 'Bearer ' + TOKEN})
    try:
        with urllib.request.urlopen(r) as x:
            return x.status, json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e:
        return e.code, {'err': e.read()[:200].decode('utf8', 'replace')}

s, d = g('https://api.vercel.com/v9/projects?limit=100&teamId=' + TEAM)
print('projects', s)
for p in d.get('projects', []):
    pid, name = p['id'], p['name']
    s2, dd = g('https://api.vercel.com/v9/projects/%s?teamId=%s' % (pid, TEAM))
    link = dd.get('link') or {}
    s3, d3 = g('https://api.vercel.com/v9/projects/%s/domains?teamId=%s' % (pid, TEAM))
    doms = [x.get('name') for x in (d3.get('domains') or [])] if isinstance(d3, dict) else []
    print('PROJ', name, pid, 'fw=', dd.get('framework'), 'root=', dd.get('rootDirectory'),
          'git=', link.get('type'), link.get('org'), link.get('repo'),
          'alias=', dd.get('alias'), 'domains=', doms)
s4, d4 = g('https://api.vercel.com/v4/aliases?limit=100&teamId=' + TEAM)
print('aliases', s4, [(a.get('alias') or a.get('name'), a.get('projectId')) for a in (d4.get('aliases') or [])])
