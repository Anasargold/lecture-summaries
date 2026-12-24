import json, os, time, urllib.request, urllib.error
TOKEN = os.environ['VERCEL_TOKEN'].strip()
PROJ = 'prj_d78pevBbyHAuRItUSXDPRPGCCZ68'
TEAM = os.environ.get('VERCEL_TEAM_ID', 'team_pHS5Np0ZmlAuAAHjzQncZWR3')
DEP = 'dpl_3tY4ZUQqRAvwXHWbgSPRx4GbdZXW'   # zakerha-ip3r7oo3b (verified preview)
ROLLBACK = 'dpl_FTNdtk4Zscsn1ZnrNRW5nfo6nWhf'

def call(u, data=None, method=None):
    h = {'Authorization': 'Bearer ' + TOKEN}
    if data is not None:
        h['Content-Type'] = 'application/json'
        data = json.dumps(data).encode()
    r = urllib.request.Request(u, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(r) as x:
            b = x.read()
            return x.status, b[:400].decode('utf8', 'replace')
    except urllib.error.HTTPError as e:
        return e.code, e.read()[:400].decode('utf8', 'replace')

print('PROMOTE v10', call('https://api.vercel.com/v10/projects/%s/promote/%s?teamId=%s' % (PROJ, DEP, TEAM), data={}, method='POST'))
print('PROMOTE v9', call('https://api.vercel.com/v9/projects/%s/promote/%s?teamId=%s' % (PROJ, DEP, TEAM), data={}, method='POST'))
print('ALIAS', call('https://api.vercel.com/v2/deployments/%s/aliases?teamId=%s' % (DEP, TEAM),
                    data={'alias': 'zakerha.vercel.app'}, method='POST'))
time.sleep(5)
s, d = call('https://api.vercel.com/v6/deployments?projectId=%s&limit=3&teamId=%s' % (PROJ, TEAM))
print('LATEST', s, d[:600])
s, d = call('https://api.vercel.com/v9/projects/%s/domains?teamId=%s' % (PROJ, TEAM))
print('DOMAINS', s, d[:400])
