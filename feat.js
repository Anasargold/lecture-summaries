(function(){
  function ar(n){return String(n).replace(/[0-9]/g,function(d){return '٠١٢٣٤٥٦٧٨٩'[+d];});}
  function key(){return 'done_'+(window.SUBJ||'');}
  function rkey(){return 'recent_'+(window.SUBJ||'');}
  function readRecent(){try{return JSON.parse(localStorage.getItem(rkey())||'[]');}catch(e){return [];}}
  function writeRecent(a){try{localStorage.setItem(rkey(),JSON.stringify(a.slice(-160)));}catch(e){}}
  function readDone(){try{var v=JSON.parse(localStorage.getItem(key())||'[]');return v.map(Number);}catch(e){return [];}}
  function paint(){
    var cbs=document.querySelectorAll('.dk'), done=0;
    for(var i=0;i<cbs.length;i++){
      if(cbs[i].checked)done++;
      var lb=cbs[i].parentNode;
      if(lb&&lb.classList)lb.classList.toggle('on',cbs[i].checked);
    }
    var tot=cbs.length, pct=tot?Math.round(done*100/tot):0;
    var b=document.getElementById('pgb'); if(b)b.style.width=pct+'%';
    var t=document.getElementById('pgt'); if(t)t.textContent=ar(done)+' من '+ar(tot)+' خلصت';
  }
  window.markDone=function(){
    var arr=[], cbs=document.querySelectorAll('.dk');
    for(var i=0;i<cbs.length;i++){if(cbs[i].checked)arr.push(+cbs[i].getAttribute('data-i'));}
    try{localStorage.setItem(key(),JSON.stringify(arr));}catch(e){}
    paint();
  };
  function initDone(){
    var saved=readDone(), cbs=document.querySelectorAll('.dk');
    for(var i=0;i<cbs.length;i++){
      var n=+cbs[i].getAttribute('data-i');
      if(saved.indexOf(n)>=0)cbs[i].checked=true;
    }
    paint();
  }

  // ---------- PDF (print) ----------
  window.dl=function(kind,i){
    var src=document.getElementById((kind==='sheet'?'p':'l')+i)||document.getElementById((kind==='sheet'?'s':'l')+i);
    if(!src)return;
    var c=src.cloneNode(true);
    if(c.tagName==='DETAILS')c.setAttribute('open','');
    var junk=c.querySelectorAll('.dl,.done,.arr,a.fl,button,.ntbox');
    for(var k=0;k<junk.length;k++){if(junk[k].parentNode)junk[k].parentNode.removeChild(junk[k]);}
    var lbl=c.querySelector('.k'), ttl=c.querySelector('h3');
    var head=(lbl?lbl.textContent+' — ':'')+(ttl?ttl.textContent:'');
    var name=(window.SUBJ_TITLE||'')+(head?' — '+head:'');
    var css='body{font-family:"Cairo","Segoe UI",Tahoma,sans-serif;direction:rtl;color:#111;background:#fff;margin:24px;line-height:1.9}'
      +'h1{font-size:20px;margin:0 0 4px}h2{font-size:15px;color:#444;margin:0 0 18px;font-weight:600}'
      +'h3{font-size:17px;margin:6px 0 10px}.k{font-size:12px;color:#666;display:block}'
      +'ul{padding-inline-start:22px;margin:8px 0}li{margin:7px 0;font-size:14px}'
      +'p{font-size:14px;margin:8px 0}.num{display:none}.fh{margin-bottom:6px}'
      +'.shn{color:#555;font-size:13.5px}.noful{color:#666;font-size:13px}'
      +'.shl li .ans{display:block;margin-top:4px;padding:5px 8px;border-radius:8px;background:#f2fbf5;border:1px solid #cdebd8;font-size:13px;color:#111}.shl li .ans b{color:#15803d}'
      +'.pfld{font-size:14px;font-weight:700;margin:14px 0 0}.psheet .fh{display:none}'
      +'footer{margin-top:26px;border-top:1px solid #ddd;padding-top:10px;font-size:12px;color:#777;text-align:center}'
      +'@media print{body{margin:12mm}}'
      +(kind==='sheet'?'.fh{display:none}':'');
    var doc='<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>'+name+'</title><style>'+css+'</style></head><body>'
      +'<h1>'+(window.SUBJ_TITLE||'ذاكرها')+'</h1><h2>'+head+'</h2>'+c.innerHTML
      +((kind==='sheet')?'':'<footer>ذاكرها — من تصميم Anas</footer>')+'</body></html>';
    var w=window.open('','_blank');
    if(!w){alert('المتصفح منع فتح نافذة الطباعة. اسمح بالنوافذ المنبثقة للموقع وحاول تاني.');return;}
    w.document.open();w.document.write(doc);w.document.close();w.focus();
    setTimeout(function(){try{w.print();}catch(e){}},450);
  };

  // ---------- Quiz ----------
  var CUR=[];
  function shuf(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t;}return a;}
  function cut(s,n){s=String(s);return s.length>n?s.slice(0,n).replace(/\s+\S*$/,'')+'…':s;}
  function allPool(){
    var tags=(window.QTAG||{})[window.SUBJ]||{};
    var bank=((window.QUIZ||{})[window.SUBJ]||[]).map(function(x,i){return {q:x.q,a:x.a,l:tags[String(i)]||0};});
    return bank.concat((window.QGEN||{})[window.SUBJ]||[]);
  }
  function norm(s){return String(s==null?'':s).replace(/\s+/g,' ').trim();}
  function authPool(){
    var src=(window.QLV||{})[window.SUBJ]||[];
    var out=[];
    for(var i=0;i<src.length;i++){
      var x=src[i];
      if(!x||!x.opts||x.opts.length!==4)continue;
      var a=x.opts[x.a];
      if(!a)continue;
      out.push({q:x.q,a:a,opts:x.opts.slice(),l:x.l||0,lv:x.lv,why:x.why||'',auth:true});
    }
    return out;
  }
  function level(q){
    var s=norm(q.q), a=norm(q.a), n=a.length;
    var ask=/ليه|إزاي|ازاي|قارن|الفرق|امتى|إمتى|اشرح|عدّد|اذكر|وضّح|حلّل|رتّب/.test(s);
    var multi=(a.match(/[،;؛]/g)||[]).length>=3;
    if(ask||multi||n>100||/[0-9٠-٩]/.test(a))return 'hard';
    if(n<=55)return 'easy';
    return 'med';
  }
  var LNAME={easy:'سهل',med:'متوسط',hard:'صعب'};
  function tw(t){
    var o={}, ws=norm(t).toLowerCase().split(/[^\w\u0600-\u06FF]+/), n=0;
    for(var i=0;i<ws.length;i++){
      var w=ws[i]; if(!w)continue;
      if(!/^[a-z0-9]+$/.test(w)&&w.length<4)continue;
      if(w.indexOf('ال')===0&&w.length>5)w=w.slice(2);
      if(!o[w]){o[w]=1;n++;}
    }
    return {o:o,n:n};
  }
  function sim(a,b){
    var A=tw(a), B=tw(b);
    if(!A.n||!B.n)return 0;
    var inter=0;
    for(var k in A.o){if(B.o[k])inter++;}
    return inter/Math.min(A.n,B.n);
  }
  window.quizStart=function(){
    var area=document.getElementById('qarea');
    if(!area)return;
    var sel=document.getElementById('qlec'), want=sel?sel.value:'all';
    var dsel=document.getElementById('qdiff'), diff=dsel?dsel.value:'all';
    var nsel=document.getElementById('qnum'), wantN=nsel?(parseInt(nsel.value,10)||10):10;
    if(wantN<5)wantN=5; if(wantN>30)wantN=30;
    if(nsel&&String(wantN)!==String(nsel.value))nsel.value=wantN;
    var note=document.getElementById('qcnt');
    var all=allPool();
    var auth=authPool().filter(function(x){return want==='all'||String(x.l)===String(want);});
    var raw=(want==='all')?all:all.filter(function(x){return String(x.l)===String(want);});
    var junk=/مدة الفيديو|فيديو المحاضرة|الفيديو|المنصة|الشيت|شيت|الكويز|كويز|الامتحان|امتحان|المحاضرة القادمة|سلايد|باوربوينت/;
    var seen={}, seenQ={}, pool=[];
    for(var z=0;z<raw.length;z++){
      var qq=norm(raw[z].q), kk=norm(raw[z].a);
      if(!kk||seen[kk]||seenQ[qq])continue;
      if(junk.test(qq))continue;
      seen[kk]=1; seenQ[qq]=1;
      var it={q:raw[z].q,a:raw[z].a,l:raw[z].l||0}; it.lv=level(it); pool.push(it);
    }
    if(!pool.length){
      area.innerHTML='<p class="shn">مفيش أسئلة متسجلة على المحاضرة دي. اختار محاضرة تانية أو سيبها «كل المحاضرات».</p>';
      if(note)note.textContent='';
      return;
    }
    var cand=pool.slice();
    if(auth.length){
      var seenQ2={};
      for(var cq=0;cq<cand.length;cq++)seenQ2[norm(cand[cq].q)]=1;
      for(var aq=auth.length-1;aq>=0;aq--){
        var it2=auth[aq];
        if(seenQ2[norm(it2.q)])continue;
        seenQ2[norm(it2.q)]=1;
        cand.unshift(it2);
      }
    }
    var pickPool;
    if(diff==='all'){
      pickPool=cand;
    }else{
      var ap=auth.filter(function(x){return x.lv===diff;});
      pickPool=ap.length?ap:pool.filter(function(x){return x.lv===diff;});
    }
    var cap=Math.min(wantN,pickPool.length);
    if(note){
      var t=ar(cand.length)+' سؤال متاح على الاختيار ده';
      if(diff!=='all')t+=' — '+ar(pickPool.length)+' منهم مستوى '+LNAME[diff];
      if(cap<wantN&&cap>0)t+='. طلبت '+ar(wantN)+' فالكويز '+ar(cap)+' سؤال، وده كل المتاح على المستوى ده من غير تكرار';
      note.textContent=(cap>0)?t+'.':'';
    }
    if(!cap){
      area.innerHTML='<p class="shn">مفيش أسئلة على المستوى ده في الاختيار الحالي. جرّب مستوى تاني، أو سيبها «كل المستويات».</p>';
      return;
    }
    var recent=readRecent(), recAt={};
    for(var rr=0;rr<recent.length;rr++)recAt[recent[rr]]=rr;
    var freshIdx=[], oldIdx=[];
    for(var pi=0;pi<pickPool.length;pi++){
      if(recAt[norm(pickPool[pi].q)]===undefined)freshIdx.push(pi); else oldIdx.push(pi);
    }
    oldIdx.sort(function(a,b){return recAt[norm(pickPool[a].q)]-recAt[norm(pickPool[b].q)];});
    var idx=shuf(freshIdx).concat(oldIdx).slice(0,cap);
    window.__freshCount=Math.min(freshIdx.length,cap);
    var meta=/أسئلة|اسئلة|كويز|الشيت|شيت|امتحان|المحاضرة القادمة|سلايد/;
    var allAns=[], aSeen={};
    for(var q=0;q<all.length;q++){
      var na=norm(all[q].a); if(!na||aSeen[na])continue;
      if(meta.test(na))continue;
      aSeen[na]=1; allAns.push(all[q].a);
    }
    CUR=idx.map(function(k){
      var item=pickPool[k], opts=[item.a];
      if(item.auth){return {q:item.q,a:item.a,opts:item.opts.slice(),l:item.l||0,lv:item.lv,why:item.why||''};}
      var same=[], other=[];
      for(var c=0;c<allAns.length;c++){
        var ca=allAns[c]; if(norm(ca)===norm(item.a))continue;
        if(item.l&&all.some(function(x){return norm(x.a)===norm(ca)&&String(x.l)===String(item.l);}))same.push(ca);
        else other.push(ca);
      }
      var bag=shuf(same).concat(shuf(other));
      bag=bag.filter(function(c){return sim(c,item.a)<0.5;});
      for(var b=0;b<bag.length&&opts.length<4;b++){
        var dup=false;
        for(var o=0;o<opts.length;o++){
          if(cut(opts[o],160)===cut(bag[b],160)||sim(opts[o],bag[b])>=0.5){dup=true;break;}
        }
        if(!dup)opts.push(bag[b]);
      }
      opts=shuf(opts);
      return {q:item.q,a:item.a,opts:opts,l:item.l||0,lv:item.lv};
    });
    try{var rk=CUR.map(function(x){return norm(x.q);});writeRecent(readRecent().concat(rk));}catch(e){}
    var html='';
    for(var i=0;i<CUR.length;i++){
      html+='<div class="q" id="qq'+i+'"><span class="qt">'+(i+1)+'. '+esc(CUR[i].q)+'</span>';
      if(CUR[i].l)html+='<span class="qlec">من المحاضرة '+ar(CUR[i].l)+'</span>';
      for(var j=0;j<CUR[i].opts.length;j++){
        html+='<label><input type="radio" name="q'+i+'" value="'+j+'"><span>'+esc(cut(CUR[i].opts[j],160))+'</span></label>';
      }
      html+='</div>';
    }
    html+='<button class="qbtn" id="qsub" onclick="quizGrade()">صحّح</button>';
    area.innerHTML=html;
    window.scrollTo(0,0);
  };
  function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
  window.quizGrade=function(){
    var score=0, wrong=[];
    for(var i=0;i<CUR.length;i++){
      var box=document.getElementById('qq'+i), ls=box.querySelectorAll('label'), picked=-1;
      for(var j=0;j<ls.length;j++){
        var inp=ls[j].querySelector('input');
        inp.disabled=true;
        if(inp.checked)picked=j;
        var txt=ls[j].querySelector('span').textContent;
        var isCorrect=(CUR[i].opts[j]===CUR[i].a);
        if(isCorrect)ls[j].classList.add('ok');
        if(inp.checked&&!isCorrect)ls[j].classList.add('no');
      }
      if(picked>=0&&CUR[i].opts[picked]===CUR[i].a)score++;
      else wrong.push({n:i+1,q:CUR[i].q,a:cut(CUR[i].a,160),p:picked>=0?cut(CUR[i].opts[picked],120):'مفيش إجابة',l:CUR[i].l||0});
    }
    var box=document.createElement('div');
    box.className='score';
    var msg='<b>'+ar(score)+' من '+ar(CUR.length)+'</b>';
    if(score===CUR.length)msg+=' — كلهم صح، برافو.';
    else if(score>=CUR.length*0.7)msg+=' — كويس، راجع اللي غلط تحت.';
    else msg+=' — راجع المحاضرات تاني.';
    var w='';
    if(wrong.length){
      addWrong(wrong);
      w='<div style="margin-top:10px;font-size:14px">';
      for(var k=0;k<wrong.length;k++){
        w+='<p style="margin:8px 0"><b>'+wrong[k].n+'.</b> '+esc(wrong[k].q)+'<br><span style="color:#9aa6cf">إجابتك: '+esc(wrong[k].p)+'</span><br><span style="color:#5eead4">الصح: '+esc(wrong[k].a)+'</span></p>';
      }
      w+='</div>';
      w+='<p style="margin-top:10px;margin-bottom:0"><a href="mistakes.html" style="color:var(--acc);font-weight:700">شوف كل أخطائي ›</a></p>';
    }
    box.innerHTML=msg+w;
    var area=document.getElementById('qarea');
    var sub=document.getElementById('qsub');
    if(sub)sub.style.display='none';
    area.appendChild(box);
    var again=document.createElement('button');
    again.className='qbtn'; again.textContent='كويز تاني'; again.onclick=window.quizStart;
    area.appendChild(again);
  };

  // ---------- Notes (private to this browser only) ----------
  function nkey(i){return 'note_'+(window.SUBJ||'')+'_'+i;}
  window.saveNote=function(i){
    var t=document.getElementById('nt'+i); if(!t)return;
    var s=document.getElementById('nts'+i), v=t.value.trim();
    try{
      if(v)localStorage.setItem(nkey(i),t.value);
      else localStorage.removeItem(nkey(i));
    }catch(e){if(s)s.textContent='المتصفح مش بيسمح بالحفظ';return;}
    if(s)s.textContent=v?'محفوظة ✓':'';
  };
  function initNotes(){
    var ts=document.querySelectorAll('textarea.nt');
    for(var i=0;i<ts.length;i++){
      var n=ts[i].getAttribute('data-i'), v=null;
      try{v=localStorage.getItem(nkey(n));}catch(e){}
      if(v){ts[i].value=v;var s=document.getElementById('nts'+n);if(s)s.textContent='محفوظة ✓';}
    }
  }

  // ---------- Wrong answers (أخطائي) ----------
  var WKEY='zk_wrong';
  function readWrong(){try{var v=JSON.parse(localStorage.getItem(WKEY)||'[]');return Array.isArray(v)?v:[];}catch(e){return [];}}
  function saveWrong(a){try{localStorage.setItem(WKEY,JSON.stringify(a));}catch(e){}}
  function addWrong(items){
    var cur=readWrong(), add=[];
    for(var i=0;i<items.length;i++){
      var it=items[i], keep=[];
      for(var j=0;j<cur.length;j++){
        if(!(cur[j].s===window.SUBJ&&cur[j].q===it.q))keep.push(cur[j]);
      }
      cur=keep;
      add.push({s:window.SUBJ,st:window.SUBJ_TITLE||'',q:it.q,a:it.a,p:it.p,l:it.l||0});
    }
    saveWrong(cur.concat(add));
  }

  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){initDone();initNotes();});
  else {initDone();initNotes();}
})();
