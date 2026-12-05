(function(){
  var KEY='zk_wrong';
  function ar(n){return String(n).replace(/[0-9]/g,function(d){return '٠١٢٣٤٥٦٧٨٩'[+d];});}
  function esc(s){return String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&#39;');}
  function read(){try{var v=JSON.parse(localStorage.getItem(KEY)||'[]');return Array.isArray(v)?v:[];}catch(e){return [];}}
  function write(a){try{localStorage.setItem(KEY,JSON.stringify(a));}catch(e){}}
  function subName(id){
    var m={business:'مبادئ الإدارة والتجارة',economics:'مبادئ الاقتصاد',english:'اللغة الإنجليزية',accounting:'المحاسبة',law:'القانون'};
    return m[id]||id;
  }
  function render(){
    var out=document.getElementById('mkout'), cnt=document.getElementById('mkcount');
    if(!out)return;
    var items=read();
    if(!items.length){
      if(cnt)cnt.textContent='';
      out.innerHTML='<div class="mkempty">لسه مفيش أسئلة غلط متسجلة. اعمل كويز في أي مادة، وأي سؤال تغلط فيه هيظهر هنا لوحده عشان تراجعه.</div>';
      return;
    }
    var order=[], g={};
    for(var i=0;i<items.length;i++){
      var it=items[i], k=it.s||'';
      if(!g[k]){g[k]={t:it.st||subName(k),items:[]};order.push(k);}
      g[k].items.push(it);
    }
    if(cnt)cnt.textContent=ar(items.length)+' سؤال غلط في '+ar(order.length)+' مادة';
    var html='';
    for(var s=0;s<order.length;s++){
      var grp=g[order[s]];
      html+='<h2 class="mkh">'+esc(grp.t)+' <span class="ms">('+ar(grp.items.length)+')</span></h2><div class="mklist">';
      for(var j=0;j<grp.items.length;j++){
        var x=grp.items[j];
        html+='<div class="mki"><p class="mq">'+ar(j+1)+'. '+esc(x.q)+'</p>'
          +'<span class="mp">إجابتك: '+esc(x.p||'مفيش إجابة')+'</span>'
          +'<span class="ma">الصح: '+esc(x.a)+'</span>'
          +'<div class="mrow"><span class="ms">'+esc(grp.t)+(x.l?' · محاضرة '+ar(x.l):'')+'</span>'
          +'<button class="x" data-s="'+esc(x.s||'')+'" data-q="'+esc(x.q)+'">خلصت منه، شيله</button></div></div>';
      }
      html+='</div>';
    }
    out.innerHTML=html;
  }
  function delWrong(sub,q){
    var items=read(), keep=[];
    for(var i=0;i<items.length;i++){
      if(!((items[i].s||'')===sub&&items[i].q===q))keep.push(items[i]);
    }
    write(keep); render();
  }
  window.clearWrong=function(){
    if(!read().length)return;
    if(window.confirm('تمسح كل الأسئلة اللي في أخطائي؟')){write([]);render();}
  };
  document.addEventListener('click',function(e){
    var t=e.target, b=null;
    while(t&&t!==document.body){
      if(t.tagName==='BUTTON'&&t.getAttribute&&t.getAttribute('data-q')!==null){b=t;break;}
      t=t.parentNode;
    }
    if(b)delWrong(b.getAttribute('data-s'),b.getAttribute('data-q'));
  });
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',render);
  else render();
})();
