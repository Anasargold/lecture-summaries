(function(){
  function ar(n){return String(n).replace(/[0-9]/g,function(d){return '٠١٢٣٤٥٦٧٨٩'[+d];});}
  function esc(s){return String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&#39;');}
  function key(id,n){return 'note_'+id+'_'+n;}
  function get(id,n){try{return localStorage.getItem(key(id,n));}catch(e){return null;}}
  function render(){
    var out=document.getElementById('ntout'), cnt=document.getElementById('ntcount');
    if(!out)return;
    var D=window.NDATA||[], html='', total=0, subs=0;
    for(var i=0;i<D.length;i++){
      var s=D[i], rows='';
      for(var j=0;j<s.lec.length;j++){
        var L=s.lec[j], v=get(s.id,L.n);
        if(!v)continue;
        total++;
        rows+='<div class="ncard"><div class="nh"><b>'+esc(L.k)+' — '+esc(L.t)+'</b><span>'+esc(s.title)+'</span></div>'
          +'<textarea data-s="'+esc(s.id)+'" data-n="'+L.n+'" rows="3">'+esc(v)+'</textarea>'
          +'<div class="nr"><a href="'+esc(s.id)+'.html#l'+L.n+'">افتح المحاضرة ›</a>'
          +'<button data-del="1" data-s="'+esc(s.id)+'" data-n="'+L.n+'">شيل الملاحظة</button></div></div>';
      }
      if(rows){subs++;html+='<h2 class="mkh">'+esc(s.title)+'</h2>'+rows;}
    }
    if(!total){
      if(cnt)cnt.textContent='';
      out.innerHTML='<div class="mkempty">لسه مفيش ملاحظات. افتح أي محاضرة في تاب «التلخيصات» وهتلاقي صندوق «ملاحظاتي على المحاضرة»، وأي حاجة تكتبها هتظهر هنا.</div>';
      return;
    }
    if(cnt)cnt.textContent=ar(total)+' ملاحظة في '+ar(subs)+' مادة';
    out.innerHTML=html;
  }
  function save(t){
    var id=t.getAttribute('data-s'), n=t.getAttribute('data-n'), v=t.value;
    try{
      if(v.trim())localStorage.setItem(key(id,n),v);
      else localStorage.removeItem(key(id,n));
    }catch(e){}
  }
  document.addEventListener('input',function(e){
    if(e.target&&e.target.tagName==='TEXTAREA'&&e.target.getAttribute('data-s'))save(e.target);
  });
  document.addEventListener('click',function(e){
    var t=e.target, b=null;
    while(t&&t!==document.body){
      if(t.tagName==='BUTTON'&&t.getAttribute&&t.getAttribute('data-del')){b=t;break;}
      t=t.parentNode;
    }
    if(!b)return;
    try{localStorage.removeItem(key(b.getAttribute('data-s'),b.getAttribute('data-n')));}catch(e){}
    render();
  });
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',render);
  else render();
})();
