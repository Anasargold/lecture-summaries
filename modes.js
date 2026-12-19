(function(){
 var panes={sum:document.getElementById('msum'),full:document.getElementById('mfull'),sh:document.getElementById('msh'),mid:document.getElementById('mmid'),fin:document.getElementById('mfin'),quiz:document.getElementById('mquiz'),cur:document.getElementById('mcur'),sumv:document.getElementById('msumv'),pred:document.getElementById('mpred')};
 if(!panes.sum)return;
 function paint(m){
   for(var k in panes){if(panes[k])panes[k].style.display=(k===m)?'':'none';}
   var bs=document.querySelectorAll('.mode');
   for(var i=0;i<bs.length;i++){var on=bs[i].getAttribute('data-m')===m;bs[i].className='mode'+(on?' on':'');}
 }
 function jump(id){
   var el=document.getElementById(id); if(!el)return;
   var de=document.documentElement, old=de.style.scrollBehavior;
   de.style.scrollBehavior='auto';
   var y=el.getBoundingClientRect().top+(window.pageYOffset||de.scrollTop)-8;
   window.scrollTo(0,y); de.style.scrollBehavior=old;
 }
 function pick(m,hash){
   if(!panes[m])m='sum';
   paint(m);
   try{history.replaceState(null,'','#'+hash);}catch(e){}
   window.scrollTo(0,0);
 }
 window.setMode=function(m){pick(m,(m==='full'||m==='sh'||m==='mid'||m==='fin'||m==='quiz'||m==='cur'||m==='sumv'||m==='pred')?m:'sum');};
 function fromHash(){
   var h=location.hash||'';var mm;
   if((mm=h.match(/^#full(\d*)$/))){paint('full');if(mm[1]){var id='f'+mm[1];requestAnimationFrame(function(){requestAnimationFrame(function(){jump(id);});});}return;}
   if((mm=h.match(/^#sh(\d*)$/))){paint('sh');if(mm[1]){var id2='s'+mm[1];requestAnimationFrame(function(){requestAnimationFrame(function(){jump(id2);});});}return;}
   if((mm=h.match(/^#f(\d+)$/))){paint('full');var a='f'+mm[1];requestAnimationFrame(function(){requestAnimationFrame(function(){jump(a);});});return;}
   if((mm=h.match(/^#s(\d+)$/))){paint('sh');var b='s'+mm[1];requestAnimationFrame(function(){requestAnimationFrame(function(){jump(b);});});return;}
   if(h.indexOf('#mid')===0){paint('mid');return;}
   if(h.indexOf('#final-review')===0){paint('sum');requestAnimationFrame(function(){requestAnimationFrame(function(){var fr=document.getElementById('final-review');if(fr)fr.setAttribute('open','');jump('final-review');});});return;}
   if(h.indexOf('#fin')===0){paint('fin');return;}
   if((mm=h.match(/^#l(\d+)$/))){paint('sum');var lid='l'+mm[1];requestAnimationFrame(function(){requestAnimationFrame(function(){var le=document.getElementById(lid);if(le)le.setAttribute('open','');jump(lid);});});return;}
   if(h.indexOf('#quiz')===0){paint('quiz');return;}
   if(h.indexOf('#pred')===0){paint('pred');return;}
   if(h.indexOf('#cur')===0){paint('cur');return;}
   if(h.indexOf('#sumv')===0){paint('sumv');return;}
  if(h.indexOf('#sum')===0){paint('sum');return;}
   paint('sum');
 }
 fromHash();
 window.addEventListener('hashchange',fromHash);
})();
