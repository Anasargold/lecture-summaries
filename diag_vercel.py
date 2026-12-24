import json, os, sys, urllib.request, urllib.error
TOKEN = os.environ.get('VERCEL_TOKEN','').strip()
if not TOKEN:
    sys.exit('no VERCEL_TOKEN')
def get(url):
    r = urllib.request.Request(url, headers={'Authorization':'Bearer '+TOKEN,'User-Agent':'zakerha-diag'})
    try:
        with urllib.request.urlopen(r) as resp:
            return resp.status, json.loads(resp.read() or b'{}')
    except urllib.error.HTTPError as e:
        return e.code, {'error': e.read().decode('utf-8','replace')[:300]}
st,u = get('https://api.vercel.com/v2/user')
print('user', st, json.dumps(u.get('user',{}), ensure_ascii=False)[:300])
st,t = get('https://api.vercel.com/v2/teams')
teams = t.get('teams',[]) if isinstance(t,dict) else []
print('teams', st, [(x.get('id'), x.get('slug'), x.get('name')) for x in teams])
def projects(team=None):
    url='https://api.vercel.com/v9/projects?limit=100' + (('&teamId='+team) if team else '')
    s,d = get(url)
    if s!=200:
        print('projects-fail', team, s, str(d)[:200]); return []
    ps=d.get('projects',[])
    print('projects', team, s, [(p.get('id'), p.get('name')) for p in ps][:50])
    return ps
allp = projects(None)
for x in teams:
    allp += projects(x.get('id'))
for pid in ['prj_d78pevBbyHAuRItUSXDPRPGCCZ68','prj_otiyjUc8Z0eHdFtDo4f6jWdWjt2t']:
    s2,dd=get('https://api.vercel.com/v9/projects/'+pid+'?teamId=team_pHS5Np0ZmlAuAAHjzQncZWR3')
    print('proj-detail', pid, s2, dd.get('name'), [a.get('alias') or a.get('domain') for a in (dd.get('alias') or [])][:10], [d0.get('name') for d0 in (dd.get('domains') or [])][:10])
hit=[p for p in allp if 'zakerha' in (p.get('name') or '').lower() or p.get('id')=='prj_CJSQVBJ1PqeI79kSWFOkRQ8e4Qrv']
print('HIT', [(p.get('id'), p.get('name'), p.get('accountId')) for p in hit])
