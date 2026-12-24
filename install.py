import base64, hashlib, json, os, re, time, urllib.request, urllib.error

TOKEN = os.environ['VERCEL_TOKEN'].strip()
PROJ = 'prj_d78pevBbyHAuRItUSXDPRPGCCZ68'
TEAM = os.environ.get('VERCEL_TEAM_ID', 'team_pHS5Np0ZmlAuAAHjzQncZWR3')
BASE = 'https://anasargold.github.io/lecture-summaries/videos/biz-final-p%02d.mp4'
DUR = [348.13, 363.50, 360.75, 363.52, 373.73, 454.02, 406.91, 439.10, 441.87, 437.76, 466.54, 448.06, 370.88]

def g(u, raw=False, data=None, method=None, headers=None):
    h = {'Authorization': 'Bearer ' + TOKEN}
    if headers:
        h.update(headers)
    r = urllib.request.Request(u, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(r) as x:
            b = x.read()
            return x.status, (b if raw else json.loads(b or b'{}'))
    except urllib.error.HTTPError as e:
        b = e.read()
        return e.code, (b if raw else {'err': b[:400].decode('utf8', 'replace')})

s, d = g('https://api.vercel.com/v6/deployments?projectId=%s&limit=20&teamId=%s' % (PROJ, TEAM))
deps = d.get('deployments', [])
prod = [x for x in deps if x.get('readyState') == 'READY' and x.get('target') == 'production']
uid = prod[0]['uid']
print('SOURCE_DEPLOYMENT', uid, prod[0].get('url'))

s, tree = g('https://api.vercel.com/v6/deployments/%s/files?teamId=%s' % (uid, TEAM))
files = {}
def walk(nodes, prefix=''):
    for f in nodes:
        nm = (prefix + '/' if prefix else '') + f.get('name', '')
        if f.get('type') == 'directory':
            walk(f.get('children') or [], nm)
            continue
        if not nm.startswith('src/'):
            continue
        st, body = g('https://api.vercel.com/v7/deployments/%s/files/%s?teamId=%s' % (uid, f['uid'], TEAM), raw=True)
        if st != 200:
            print('SKIP', nm, st)
            continue
        if body.startswith(b'{"data":"'):
            body = base64.b64decode(json.loads(body)['data'])
        files[nm] = body
walk(tree if isinstance(tree, list) else [])
print('SOURCE_FILES', len(files), sum(len(v) for v in files.values()))

BH = 'src/content/business.html'
html = files[BH].decode('utf8')
assert 'id="mfin"' in html, 'no mfin'
assert 'window.ZKP={' in html, 'no ZKP'

parts = [{"url": BASE % (i + 1), "duration": DUR[i]} for i in range(13)]
final = '{"title":"مراجعة الفاينل","parts":[' + ','.join(
    '{"url":"%s","duration":%s}' % (p['url'], p['duration']) for p in parts) + ']}'
if '"final"' not in html.split('</script>')[0][:0]:
    html2 = html.replace('window.ZKP={', 'window.ZKP={"final":' + final + ',', 1)

BLOCK = ('<div id="zfin" style="display:none"><div class="vidbox" style="margin:6px 0 18px">'
         '<div style="margin-bottom:8px;font-size:14px;color:#9fb6d4">شرح المراجعة كاملة بالفيديو — 13 جزء</div>'
         '<div class="zkp" data-lec="final"></div></div></div>')
mi = html2.index('<div class="modes">')
mc = html2.index('</div>', mi) + len('</div>')
html2 = html2[:mc] + BLOCK + html2[mc:]
print('INSERTED after div.modes at', mc, 'len now', len(html2))

scroll = ('<script>(function(){var OFF=64;'
          'function show(on){var z=document.getElementById("zfin");if(!z)return;z.style.display=on?"block":"none";}'
          'function go(){var z=document.getElementById("zfin");if(!z)return;'
          'var y=z.getBoundingClientRect().top+(window.pageYOffset||document.documentElement.scrollTop)-OFF;'
          'try{window.scrollTo({top:y,behavior:"smooth"});}catch(x){window.scrollTo(0,y);}}'
          'document.addEventListener("click",function(ev){var b=ev.target.closest&&ev.target.closest(".mode");if(!b)return;'
          'var m=b.getAttribute("data-m");show(m==="fin");if(m==="fin")setTimeout(go,80);},true);'
          'function h(){var s=location.hash||"";var on=s.indexOf("#fin")===0;show(on);if(on)setTimeout(go,80);}'
          'window.addEventListener("hashchange",h);h();})();</script>')
html2 = html2.replace('</body>', scroll + '</body>', 1)
print('PATCH_OK len %d -> %d  zfin=%d  zkp_final_block=%d  final_key=%d' % (
    len(html), len(html2), html2.count('id="zfin"'), html2.count('data-lec="final"'), html2.count('"final":')))
files[BH] = html2.encode('utf8')

shas = {}
for n, b in files.items():
    dg = hashlib.sha1(b).hexdigest()
    shas[n] = (dg, len(b))
    st, out = g('https://api.vercel.com/v2/files', data=b, method='POST',
                headers={'x-vercel-digest': dg, 'Content-Type': 'application/octet-stream'})
    if st not in (200, 201):
        print('UPLOAD_FAIL', n, st, out)
print('UPLOADED', len(shas))

REL = [n[len('src/'):] for n in sorted(shas)]
print('REL_SAMPLE', REL[:5])
payload = json.dumps({'name': 'zakerha', 'project': PROJ, 'files': [
    {'file': n[len('src/'):], 'sha': shas[n][0], 'size': shas[n][1]} for n in sorted(shas)]}).encode()
st, out = g('https://api.vercel.com/v13/deployments?forceNew=1&teamId=' + TEAM, data=payload, method='POST',
            headers={'Content-Type': 'application/json'})
print('DEPLOY', st, json.dumps(out)[:600] if st != 200 else (out.get('uid'), out.get('url'), out.get('target')))
if st != 200:
    raise SystemExit('deploy create failed')
duid = out.get('uid') or out.get('id')
print('DUID', duid)
for i in range(30):
    s2, dd = g('https://api.vercel.com/v13/deployments/%s?teamId=%s' % (duid, TEAM))
    st2 = dd.get('readyState') or dd.get('status')
    print('POLL', i, st2)
    if st2 in ('READY', 'ERROR', 'CANCELED'):
        print('FINAL', st2, dd.get('url'), dd.get('target'))
        if st2 == 'ERROR':
            print('ERROR_BODY', json.dumps(dd)[:1500])
        break
    time.sleep(10)
