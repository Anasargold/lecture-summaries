var NORM=function(s){return s.replace(/[\u064B-\u0652\u0640\u0670]/g,'').replace(/[\u0623\u0625\u0622\u0627]/g,'\u0627').replace(/\u0649/g,'\u064A').replace(/\u0629/g,'\u0647').replace(/[^\u0600-\u06FF0-9a-zA-Z ]/g,' ').replace(/\s+/g,' ').toLowerCase();};
var STOP={};
('في من علي على عن الي إلى ال و او أو هل ما ماذا يعني ايه إيه هو هي هما كان كانت يكون تكون ده دي دا ان أن إن مع كمان بعد قبل كل بعض اللي التي الذي لماذا كيف متي متى اين أين ولا لو ثم لكن حتي حتى يا اي أي شيء حاجة').split(' ').forEach(function(w){STOP[w]=1;});
function toks(q){var t=NORM(q).split(' ').filter(function(w){return w.length>1&&!STOP[w];});return t.filter(function(v,i){return t.indexOf(v)===i;});}
function variants(t){var v=[t];var a=t.replace(/^\u0627\u0644/,'');if(a!==t&&a.length>1)v.push(a);var b=t.replace(/^\u0648/,'');if(b!==t&&b.length>2)v.push(b);return v;}
function found(hay,t){var vs=variants(t);for(var i=0;i<vs.length;i++){if(hay.indexOf(vs[i])>=0)return vs[i];}return null;}
var DOCS=null;
function build(){DOCS=window.SDATA.map(function(d){return {d:d,n:NORM(d.x+' '+d.t+' '+d.n),raw:d.x};});}
function ask(){
  if(!DOCS)build();
  var q=document.getElementById('q').value, sid=document.getElementById('sub').value;
  var out=document.getElementById('out'); var ts=toks(q);
  var rawt=q.split(/\s+/).map(function(w){return w.replace(/[\u064B-\u0652\u0640]/g,'');}).filter(function(w){return w.length>1;});
  if(!ts.length){out.innerHTML='<p class="noful">اكتب سؤال فيه كلمة أو أكتر من المادة.</p>';return;}
  var pool=DOCS.filter(function(o){return sid==='all'||o.d.s===sid;});
  var df={};ts.forEach(function(t){df[t]=pool.filter(function(o){return found(o.n,t);}).length;});
  var res=pool.map(function(o){var sc=0,hit=0;
    ts.forEach(function(t){if(found(o.n,t)){sc+=Math.log(1+(pool.length+1)/(df[t]+0.5));hit++;}});
    if(hit===ts.length)sc*=1.7;
    return {o:o,sc:sc,hit:hit};}).filter(function(r){return r.hit>0;});
  res.sort(function(a,b){return b.sc-a.sc;});
  if(!res.length){out.innerHTML='<p class="noful">مفيش حاجة قريبة من السؤال ده في التلخيص. جرب كلمات تانية، أو بص على النص الكامل للمحاضرات.</p>';return;}
  var best=res[0].sc, html='', shown=0;
  res.forEach(function(r){ if(shown>=3||r.sc<best*0.3)return; shown++;
    var d=r.o.d, txt=d.x, at=-1;
    rawt.some(function(t){var vs=variants(t); for(var i=0;i<vs.length;i++){var p=txt.indexOf(vs[i]); if(p>=0){at=p;return true;}} return false;});
    var snip = at>=0 ? txt.slice(Math.max(0,at-140),at+300) : txt.slice(0,340);
    html+='<div class="ans"><div class="k">'+d.st+' · '+d.n+' · '+d.t+'</div><p>'+(snip.charAt(0)===' '?'':'…')+snip.replace(/</g,'&lt;')+'…</p><a class="fl" href="'+d.s+'.html#l'+(d.i+1)+'">افتح الملخص</a> <a class="fl" href="'+d.s+'.html#full'+(d.i+1)+'">النص الكامل</a></div>';
  });
  out.innerHTML=html||'<p class="noful">مفيش حاجة قريبة من السؤال ده في التلخيص.</p>';
}
(function(){
  function go(){var h=location.hash||'';if(h.indexOf('#q=')===0){var parts=h.slice(3).split('&');var q=decodeURIComponent(parts[0]||'');var sid='all';
    parts.slice(1).forEach(function(p){if(p.indexOf('s=')===0)sid=p.slice(2);});
    document.getElementById('q').value=q;
    var sel=document.getElementById('sub'); if(sel.querySelector('option[value="'+sid+'"]'))sel.value=sid;
    ask();}}
  var qq=document.getElementById('q');
  if(qq){qq.addEventListener('keydown',function(e){if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();ask();}});}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go); else go();
})();
