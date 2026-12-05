import json,os,re
mp=json.load(open('/tmp/map.json'))
cf={'english':'content_english.json','business':'content17.json','economics':'content_economics.json','law':'content_law.json','accounting':'content25.json'}
ids={'15':'english','17':'business','19':'economics','23':'law','25':'accounting'}
def clean(p):
    s=open(p,encoding='utf-8',errors='ignore').read()
    if 'Transcript:' in s: s=s.split('Transcript:',1)[1]
    s=re.sub(r'^\s*Audio:.*$','',s,flags=re.M)
    s=re.sub(r'[ \t]+',' ',s)
    # collapse runaway repetition of the same phrase
    for _ in range(6):
        s=re.sub(r'(\b(?:\S+\s+){2,4}\S+\b)(?:\s+\1){3,}',r'\1',s)
    return s.strip()
def paras(t,n=700):
    w=t.split(); out=[];cur=[]
    for x in w:
        cur.append(x)
        if len(' '.join(cur))>n: out.append(' '.join(cur)); cur=[]
    if cur: out.append(' '.join(cur))
    return out
for cid,sid in ids.items():
    content=json.load(open(cf[sid])); lects=content['lectures']; entries=mp[cid]
    out=[]; yi=0
    for i,e in enumerate(entries):
        if i>=len(lects): break
        k=e['key']
        if e['kind']=='yt' and cid=='17':
            yi+=1; fn=f'/downloads/tr/17_y{yi}.txt'
        elif k is None: fn=None
        else:
            if re.match(r'^a25_\d+$',k): k='a25_L'+k.split('_')[1]
            fn=f'/downloads/tr/{"yt_"+cid+"_"+k if e["kind"]=="yt" else k}.txt'
        txt=clean(fn) if fn and os.path.exists(fn) else ''
        out.append({'n':lects[i]['n'],'t':lects[i]['t'],'paras':paras(txt) if txt else []})
    json.dump({'id':sid,'title':content['title'],'lectures':out},open(f'full_{sid}.json','w'),ensure_ascii=False,indent=0)
    print(sid,sum(1 for x in out if x['paras']),'/',len(out))
