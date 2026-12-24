import json, os, urllib.request, urllib.error
TOKEN = os.environ['VERCEL_TOKEN'].strip()
PROJ = 'prj_d78pevBbyHAuRItUSXDPRPGCCZ68'
TEAM = os.environ.get('VERCEL_TEAM_ID', 'team_pHS5Np0ZmlAuAAHjzQncZWR3')

def g(u):
    r = urllib.request.Request(u, headers={'Authorization': 'Bearer ' + TOKEN})
    try:
        with urllib.request.urlopen(r) as x:
            return x.status, json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e:
        return e.code, {'err': e.read()[:300].decode('utf8', 'replace')}

s, d = g('https://api.vercel.com/v9/projects/%s?teamId=%s' % (PROJ, TEAM))
print('DETAIL', s)
for k in ['id','name','framework','rootDirectory','createdAt','updatedAt','link','targets','alias','gitForkProtection','buildCommand','outputDirectory','installCommand','devCommand','publicSource','autoExposeSystemEnvs','nodeVersion','latestDeployments']:
    v = d.get(k)
    if k == 'latestDeployments' and isinstance(v, list):
        print('  latestDeployments', [(x.get('uid'), x.get('url'), x.get('readyState'), x.get('createdAt'), (x.get('meta') or {}).get('githubCommitRef')) for x in v[:3]])
        continue
    print('  %s = %s' % (k, json.dumps(v, ensure_ascii=False)[:400]))
s2, d2 = g('https://api.vercel.com/v6/deployments?projectId=%s&limit=5&teamId=%s' % (PROJ, TEAM))
print('DEPLOYMENTS', s2)
for x in d2.get('deployments', []):
    m = x.get('meta') or {}
    print('  ', x.get('uid'), x.get('url'), 'state=', x.get('readyState'), 'target=', x.get('target'),
          'created=', x.get('createdAt'), 'source=', x.get('source'),
          'gitRepo=', m.get('githubCommitRepo') or m.get('gitlabCommitProjectPath') or m.get('bitbucketCommitRepo'),
          'ref=', m.get('githubCommitRef'), 'sha=', (m.get('githubCommitSha') or '')[:10],
          'creator=', (x.get('creator') or {}).get('email') or (x.get('creator') or {}).get('username'))
