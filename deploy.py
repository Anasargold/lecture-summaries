import hashlib, json, os, sys, time, urllib.request

_vp = '/home/sandbox/.vault/vercel-api-token-b83a29/password'
if os.environ.get('VERCEL_TOKEN'):
    TOKEN = os.environ['VERCEL_TOKEN'].strip()
elif os.path.exists(_vp):
    TOKEN = open(_vp).read().strip()
else:
    sys.exit('no VERCEL_TOKEN env and no vault token path')
PROJ = os.environ.get('VERCEL_PROJECT_ID','prj_d78pevBbyHAuRItUSXDPRPGCCZ68')
TEAM = os.environ.get('VERCEL_TEAM_ID','team_pHS5Np0ZmlAuAAHjzQncZWR3')
SRC = os.environ.get('SRC') or os.path.dirname(os.path.abspath(__file__))
FILES = ['index.html', 'ask.html', 'business.html', 'economics.html', 'english.html',
         'law.html', 'accounting.html', 'quizzes.html', 'notes.html', 'mistakes.html',
         'ask.js', 'feat.js', 'mistakes.js', 'modes.js', 'notes.js', 'notes-data.js',
         'quiz-data.js', 'quizgen-data.js', 'quiztag-data.js', 'search-data.js']


def req(url, data=None, method=None, headers=None):
    h = {'Authorization': 'Bearer ' + TOKEN}
    if headers:
        h.update(headers)
    r = urllib.request.Request(url, data=data, headers=h, method=method)
    with urllib.request.urlopen(r) as resp:
        body = resp.read()
        return resp.status, body



try:
    st, out = req('https://api.vercel.com/v9/projects/%s' % PROJ)
    print('project-probe', st, out[:300])
except urllib.error.HTTPError as e:
    print('project-probe-fail', e.code, e.read()[:300])
try:
    st, out = req('https://api.vercel.com/v2/user')
    print('user-probe', st, out[:200])
except urllib.error.HTTPError as e:
    print('user-probe-fail', e.code, e.read()[:200])

shas = {}
for f in FILES:
    p = os.path.join(SRC, f)
    b = open(p, 'rb').read()
    d = hashlib.sha1(b).hexdigest()
    shas[f] = (d, len(b))
    try:
        st, out = req('https://api.vercel.com/v2/files', data=b, method='POST',
                      headers={'x-vercel-digest': d, 'Content-Type': 'application/octet-stream'})
        print('upload', f, st, len(b))
    except urllib.error.HTTPError as e:
        print('upload-fail', f, e.code, e.read()[:200])

files = []
for f in FILES:
    d, size = shas[f]
    files.append({'file': f, 'sha': d, 'size': size})
    files.append({'file': 'src/' + f, 'sha': d, 'size': size})

payload = json.dumps({'name': os.environ.get('DEPLOY_NAME','zakerha-site'), 'project': PROJ, 'target': 'production', 'files': files}).encode()
try:
    st, out = req('https://api.vercel.com/v13/deployments?forceNew=1&teamId=' + TEAM, data=payload, method='POST',
                  headers={'Content-Type': 'application/json'})
except urllib.error.HTTPError as e:
    body = e.read().decode('utf-8', 'replace')
    print('deploy-fail', e.code, body[:1500])
    raise SystemExit(1)
d = json.loads(out)
print('deploy', st, d.get('id'), d.get('url'), d.get('readyState') or d.get('status'))
open('/tmp/dpl.json','wb').write(out)
