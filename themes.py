# -*- coding: utf-8 -*-
THEMES=[("night","ليلي"),("paper","ورق"),("glass","زجاج"),("brutal","صحافة"),("academic","أكاديمي")]
THEMES_CSS="""
html[data-theme="paper"]{--bg:#f6f1e6;--card:#fffdf7;--card2:#f1e9d8;--ink:#211b13;--mut:#7a6a52;--acc:#b4552d;--acc2:#8a6a3f;--line:#e0d5bd}
html[data-theme="paper"] body{background:#f6f1e6;font-family:'Amiri',serif;line-height:1.95;color:#211b13}
html[data-theme="paper"] h1{font-size:34px;color:#211b13}
html[data-theme="paper"] .lead{color:#6b5c46}
html[data-theme="paper"] .badge{background:#fff;border:1px solid #d8c9ab;color:#8a6a3f;border-radius:2px}
html[data-theme="paper"] .sub,html[data-theme="paper"] .lec,html[data-theme="paper"] .ov,html[data-theme="paper"] .full{border-radius:2px;background:#fffdf7;border:1px solid #e0d5bd;box-shadow:0 1px 0 #e8ddc6}
html[data-theme="paper"] .sub .ic{background:#fff;border:1px solid #d8c9ab;border-radius:50%;color:#b4552d;font-family:'Cairo',sans-serif}
html[data-theme="paper"] .sub b{font-family:'Cairo',sans-serif;font-size:16px}
html[data-theme="paper"] .num{background:#fff;border:1px solid #b4552d;color:#b4552d;border-radius:50%}
html[data-theme="paper"] .ov{background:#fbf6ea;border:1px solid #e0d5bd;border-right:4px solid #b4552d}
html[data-theme="paper"] .ov h2{color:#b4552d;font-family:'Cairo',sans-serif}
html[data-theme="paper"] .ov p{color:#4a3d2b}
html[data-theme="paper"] .chips{background:linear-gradient(#f6f1e6 80%,transparent)}
html[data-theme="paper"] .chips a{background:#fff;border:1px solid #ddd0b6;border-radius:2px;color:#6b5c46}
html[data-theme="paper"] .mode{border-radius:2px!important;font-family:'Cairo',sans-serif}
html[data-theme="paper"] h3,html[data-theme="paper"] .lec h3{font-family:'Cairo',sans-serif;font-size:16.5px}
html[data-theme="paper"] .k{color:#8a6a3f!important}
html[data-theme="paper"] footer{color:#8a6a3f}
html[data-theme="paper"] .full p,html[data-theme="paper"] .lec .body p,html[data-theme="paper"] .lec .body,html[data-theme="paper"] .shn,html[data-theme="paper"] .shl li,html[data-theme="paper"] .full li,html[data-theme="paper"] .lec li{color:#1a1a1a}
html[data-theme="paper"] .lec .src{color:#5a5a5a}
html[data-theme="glass"]{--bg:#080a1a;--card:rgba(255,255,255,.07);--card2:rgba(255,255,255,.12);--ink:#f2f4ff;--mut:#b9c0e6;--acc:#22d3ee;--acc2:#a78bfa;--line:rgba(255,255,255,.16)}
html[data-theme="glass"] body{background:radial-gradient(700px 500px at 85% -5%,#7c3aed55,transparent 60%),radial-gradient(600px 480px at 0% 30%,#0891b255,transparent 60%),radial-gradient(700px 600px at 60% 105%,#db277755,transparent 60%),#080a1a;background-attachment:fixed}
html[data-theme="glass"] .sub,html[data-theme="glass"] .lec,html[data-theme="glass"] .ov,html[data-theme="glass"] .full{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16);border-radius:26px;backdrop-filter:blur(14px);box-shadow:0 10px 40px rgba(0,0,0,.35),inset 0 1px 0 rgba(255,255,255,.18)}
html[data-theme="glass"] .sub .ic{background:linear-gradient(135deg,#a78bfa,#22d3ee);color:#08101f;border-radius:18px;box-shadow:0 6px 18px #22d3ee44}
html[data-theme="glass"] .num{background:linear-gradient(135deg,#a78bfa,#22d3ee);border-radius:50%;color:#08101f}
html[data-theme="glass"] h1{background:linear-gradient(90deg,#a78bfa,#22d3ee,#f472b6);-webkit-background-clip:text;background-clip:text;color:transparent}
html[data-theme="glass"] .ov{background:linear-gradient(135deg,rgba(167,139,250,.18),rgba(34,211,238,.14))}
html[data-theme="glass"] .badge{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.2);color:#22d3ee}
html[data-theme="glass"] .chips{background:linear-gradient(#080a1a 75%,transparent)}
html[data-theme="glass"] .chips a{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.18);border-radius:99px}
html[data-theme="glass"] .mode{border-radius:99px!important;background:rgba(255,255,255,.08)!important;border:1px solid rgba(255,255,255,.18)!important}
html[data-theme="brutal"]{--bg:#fdfdf7;--card:#fff;--card2:#ffe94a;--ink:#0b0b0b;--mut:#4a4a4a;--acc:#0b0b0b;--acc2:#ffd400;--line:#0b0b0b}
html[data-theme="brutal"] body{background:#fdfdf7;color:#0b0b0b}
html[data-theme="brutal"] h1{font-weight:800;letter-spacing:-.5px;color:#0b0b0b}
html[data-theme="brutal"] .badge{background:#ffd400;border:2px solid #0b0b0b;border-radius:0;color:#0b0b0b;font-weight:700;padding:3px 12px;box-shadow:3px 3px 0 #0b0b0b}
html[data-theme="brutal"] .lead{color:#3a3a3a;font-weight:600}
html[data-theme="brutal"] .sub,html[data-theme="brutal"] .lec,html[data-theme="brutal"] .ov,html[data-theme="brutal"] .full{background:#fff;border:2.5px solid #0b0b0b;border-radius:0;box-shadow:6px 6px 0 #0b0b0b}
html[data-theme="brutal"] .sub .ic{background:#ffd400;border:2.5px solid #0b0b0b;border-radius:0;color:#0b0b0b}
html[data-theme="brutal"] .sub b{font-weight:800}
html[data-theme="brutal"] .sub small{color:#3a3a3a;font-weight:600}
html[data-theme="brutal"] .num{background:#0b0b0b;color:#ffd400;border-radius:0;font-weight:800}
html[data-theme="brutal"] .ov{background:#ffe94a;border:2.5px solid #0b0b0b;box-shadow:6px 6px 0 #0b0b0b}
html[data-theme="brutal"] .ov h2{color:#0b0b0b;font-weight:800}
html[data-theme="brutal"] .ov p{color:#1a1a1a;font-weight:600}
html[data-theme="brutal"] .chips{background:linear-gradient(#fdfdf7 78%,transparent)}
html[data-theme="brutal"] .chips a{background:#fff;border:2px solid #0b0b0b;border-radius:0;color:#0b0b0b;font-weight:700}
html[data-theme="brutal"] .mode{border-radius:0!important;border:2.5px solid #0b0b0b!important;font-weight:700}
html[data-theme="brutal"] a.fl{border:2.5px solid #0b0b0b;border-radius:0;background:#ffd400;color:#0b0b0b;font-weight:700;box-shadow:4px 4px 0 #0b0b0b}
html[data-theme="brutal"] footer{color:#0b0b0b;font-weight:700}
html[data-theme="brutal"] .full p,html[data-theme="brutal"] .lec .body p,html[data-theme="brutal"] .lec .body,html[data-theme="brutal"] .shn,html[data-theme="brutal"] .shl li,html[data-theme="brutal"] .full li,html[data-theme="brutal"] .lec li{color:#1a1a1a}
html[data-theme="brutal"] .lec .src{color:#5a5a5a}
html[data-theme="academic"]{--bg:#f4f7f5;--card:#fff;--card2:#e8f2ec;--ink:#12261c;--mut:#5a6f63;--acc:#0f5132;--acc2:#198754;--line:#d6e3da}
html[data-theme="academic"] body{background:#f4f7f5;color:#12261c}
html[data-theme="academic"] header.top .badge{display:none}
html[data-theme="academic"] header.top:before{content:"";display:block;height:8px;background:#0f5132;margin:0 -18px 22px}
html[data-theme="academic"] h1{color:#0f5132;font-size:29px;border-bottom:2px solid #0f5132;padding-bottom:10px}
html[data-theme="academic"] .lead{color:#5a6f63}
html[data-theme="academic"] .sub,html[data-theme="academic"] .lec,html[data-theme="academic"] .ov,html[data-theme="academic"] .full{background:#fff;border:1px solid #d6e3da;border-radius:8px;border-right:5px solid #198754;box-shadow:none}
html[data-theme="academic"] .sub .ic{background:#e8f2ec;color:#0f5132;border-radius:8px}
html[data-theme="academic"] .num{background:#0f5132;color:#fff;border-radius:6px}
html[data-theme="academic"] .ov{background:#e8f2ec;border:1px solid #cfe0d6;border-right:5px solid #0f5132}
html[data-theme="academic"] .ov h2{color:#0f5132}
html[data-theme="academic"] .ov p{color:#2b4235}
html[data-theme="academic"] .ov a.fl{background:#0f5132;color:#fff;border:1px solid #0f5132}
html[data-theme="academic"] .chips{background:linear-gradient(#f4f7f5 80%,transparent)}
html[data-theme="academic"] .chips a{background:#fff;border:1px solid #cfe0d6;border-radius:6px;color:#0f5132;font-weight:600}
html[data-theme="academic"] .mode{border-radius:6px!important}
html[data-theme="academic"] .k{color:#198754!important;font-weight:700}
html[data-theme="academic"] footer{color:#5a6f63}
html[data-theme="academic"] .full p,html[data-theme="academic"] .lec .body p,html[data-theme="academic"] .lec .body,html[data-theme="academic"] .shn,html[data-theme="academic"] .shl li,html[data-theme="academic"] .full li,html[data-theme="academic"] .lec li{color:#1a1a1a}
html[data-theme="academic"] .lec .src{color:#5a5a5a}

html[data-theme="paper"] .mode.on{background:#b4552d;color:#fff;border-color:#b4552d}
html[data-theme="glass"] .mode{color:#dfe4ff}
html[data-theme="glass"] .mode.on{color:#08101f}
html[data-theme="brutal"] .mode.on{background:#0b0b0b;color:#ffd400;border-color:#0b0b0b}
html[data-theme="academic"] .mode.on{background:#0f5132;color:#fff;border-color:#0f5132}

/* ---- theme switcher v2 ---- */
.tsw{position:fixed;inset-inline-start:12px;bottom:12px;z-index:999;font-family:'Cairo',sans-serif}
.tsw .tswb{display:flex;align-items:center;gap:8px;height:50px;padding:0 18px;border-radius:99px;border:2px solid rgba(255,255,255,.55);background:#111a2e;color:#fff;font-family:'Cairo',sans-serif;font-size:16px;font-weight:700;box-shadow:0 8px 26px rgba(0,0,0,.45),0 0 0 4px rgba(34,211,238,.25);cursor:pointer}
.tsw .tswb i{display:grid;place-items:center;line-height:1}
.tsw .tswp{display:none;position:fixed;left:10px;right:10px;bottom:74px;width:auto;box-sizing:border-box;background:#fff;border-radius:18px;padding:14px;box-shadow:0 18px 50px rgba(0,0,0,.5);border:1px solid #e3e6ef;max-height:72vh;overflow:auto}
.tsw.open .tswp{display:block}
.tsw .tswc{position:absolute;top:8px;inset-inline-end:10px;width:34px;height:34px;border-radius:50%;border:1px solid #e3e6ef;background:#f2f5fb;color:#0b1220;font-size:15px;font-weight:800;line-height:1;cursor:pointer;font-family:'Cairo',sans-serif}
@media(max-width:1060px){.tsw .tswb{display:none}}
.tsw .tswp h4{margin:0 0 10px;font-family:'Cairo',sans-serif;font-size:15px;color:#0b1220;display:flex;justify-content:space-between;align-items:center}
.tsw .tswp h4 span{font-size:12px;color:#6b7280;font-weight:500}
.tsw .pv{display:grid;grid-template-columns:1fr 1fr;gap:9px}
.tsw .pvc:last-child{grid-column:1/-1;display:flex;align-items:center;gap:10px;text-align:start}
.tsw .pvc:last-child .m{flex:1}
.tsw .pvc:last-child b{margin-top:0;min-width:64px}
.tsw .pvc{position:relative;border:2px solid #e5e7eb;border-radius:13px;padding:7px;background:#fafbfe;cursor:pointer;font-family:'Cairo',sans-serif;text-align:center}
.tsw .pvc.on{border-color:#22d3ee;box-shadow:0 0 0 3px rgba(34,211,238,.3)}
.tsw .pvc b{display:block;font-size:13px;color:#0b1220;margin-top:6px;font-weight:700}
.tsw .pvc .tick{position:absolute;top:-8px;inset-inline-end:-6px;width:22px;height:22px;border-radius:50%;background:#22d3ee;color:#06222b;font-size:13px;font-weight:800;display:none;place-items:center;box-shadow:0 2px 8px rgba(0,0,0,.3)}
.tsw .pvc.on .tick{display:grid}
.tsw .m{height:66px;border-radius:8px;padding:7px;display:flex;flex-direction:column;gap:4px;overflow:hidden}
.tsw .m .bar{display:flex;align-items:center;gap:4px}
.tsw .m .dot{width:7px;height:7px;border-radius:2px;flex:none}
.tsw .m .ttl{height:5px;border-radius:3px;flex:1}
.tsw .m .ln{height:4px;border-radius:3px}
.tsw .m .bt{height:9px;width:34px;border-radius:4px;margin-top:auto;align-self:flex-start}
.tsw .pv-night .m{background:#0d1224}
.tsw .pv-night .dot{background:#22d3ee}.tsw .pv-night .ttl{background:#2a3352}.tsw .pv-night .ln{background:#232c48}.tsw .pv-night .bt{background:#22d3ee}
.tsw .pv-paper .m{background:#f6f1e6;border-radius:2px;font-family:'Amiri',serif}
.tsw .pv-paper .dot{background:#b4552d;border-radius:50%}.tsw .pv-paper .ttl{background:#d8c9ab}.tsw .pv-paper .ln{background:#e0d5bd}.tsw .pv-paper .bt{background:#b4552d;border-radius:2px}
.tsw .pv-glass .m{background:linear-gradient(135deg,#7c3aed,#0891b2,#db2777);border-radius:12px}
.tsw .pv-glass .dot{background:#a78bfa;border-radius:50%}.tsw .pv-glass .ttl{background:rgba(255,255,255,.75)}.tsw .pv-glass .ln{background:rgba(255,255,255,.4)}.tsw .pv-glass .bt{background:#22d3ee;border-radius:99px}
.tsw .pv-brutal .m{background:#fdfdf7;border-radius:0;border:2px solid #0b0b0b;box-shadow:3px 3px 0 #0b0b0b}
.tsw .pv-brutal .dot{background:#0b0b0b;border-radius:0}.tsw .pv-brutal .ttl{background:#0b0b0b;border-radius:0}.tsw .pv-brutal .ln{background:#c9c9c9;border-radius:0}.tsw .pv-brutal .bt{background:#ffd400;border-radius:0;border:1.5px solid #0b0b0b}
.tsw .pv-academic .m{background:#f4f7f5;border-radius:5px;border-inline-end:4px solid #198754}
.tsw .pv-academic .dot{background:#0f5132;border-radius:3px}.tsw .pv-academic .ttl{background:#cfe0d6}.tsw .pv-academic .ln{background:#dbe8e0}.tsw .pv-academic .bt{background:#0f5132;border-radius:3px}
.brand{display:flex;align-items:center;gap:9px;padding:16px 0 0}
.brand .lg{width:34px;height:34px;flex:none;display:block}
.brand b{font-size:20px;letter-spacing:-.2px;color:var(--acc)}
.brand span{font-size:12px;color:var(--mut)}
html[data-theme="brutal"] .brand .lg{border:2px solid #0b0b0b;border-radius:4px}

/* ---- old switcher (unused) ---- */
.tsw.open .tswp{display:block}
"""

LOGO_SVG="""<svg class="lg" viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="lgg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" style="stop-color:var(--acc)"/><stop offset="1" style="stop-color:var(--acc2)"/></linearGradient></defs><rect x="2" y="2" width="60" height="60" rx="16" fill="url(#lgg)"/><rect x="14" y="12" width="36" height="40" rx="6" fill="var(--card)"/><rect x="20" y="20" width="24" height="4" rx="2" fill="var(--line)"/><rect x="20" y="29" width="18" height="4" rx="2" fill="var(--line)"/><rect x="20" y="38" width="12" height="4" rx="2" fill="var(--line)"/><circle cx="44" cy="45" r="9" fill="var(--acc)"/><path d="M39.5 45.2l3 3 5.2-5.6" fill="none" stroke="var(--bg)" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>"""
FAVICON="data:image/svg+xml;charset=utf-8,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Cdefs%3E%3ClinearGradient id='g' x1='0' y1='0' x2='1' y2='1'%3E%3Cstop offset='0' stop-color='%2322d3ee'/%3E%3Cstop offset='1' stop-color='%23a78bfa'/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect x='2' y='2' width='60' height='60' rx='16' fill='url(%23g)'/%3E%3Crect x='14' y='12' width='36' height='40' rx='6' fill='%230f1628'/%3E%3Crect x='20' y='20' width='24' height='4' rx='2' fill='%2322d3ee'/%3E%3Crect x='20' y='29' width='18' height='4' rx='2' fill='%235b6b9a'/%3E%3Crect x='20' y='38' width='12' height='4' rx='2' fill='%235b6b9a'/%3E%3Ccircle cx='44' cy='45' r='9' fill='%2322d3ee'/%3E%3Cpath d='M39.5 45.2l3 3 5.2-5.6' fill='none' stroke='%230f1628' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E"""

_PV=[("night","ليلي"),("paper","ورق"),("glass","زجاج"),("brutal","صحافة"),("academic","أكاديمي")]
SWITCHER_HTML="""<div class="tsw" id="tsw"><button class="tswb" type="button" aria-label="تغيير ستايل الموقع" onclick="document.getElementById('tsw').classList.toggle('open')"><i><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><circle cx="12" cy="12" r="9.2" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="8.6" cy="9.4" r="1.7" fill="#22d3ee"/><circle cx="15.4" cy="9.4" r="1.7" fill="#a78bfa"/><circle cx="8.6" cy="15" r="1.7" fill="#f472b6"/><circle cx="15.4" cy="15" r="1.7" fill="#facc15"/></svg></i>الستايل</button><div class="tswp"><button class="tswc" type="button" aria-label="اقفل" onclick="document.getElementById('tsw').classList.remove('open')">✕</button><h4>اختار ستايل الموقع <span>الشكل هيتغير فوراً و هيتحفظ</span></h4><div class="pv">"""+ "".join(
 f'<div class="pvc pv-{k}" data-t="{k}" onclick="setTheme(\'{k}\')"><span class="tick">&#10003;</span><div class="m"><div class="bar"><span class="dot"></span><span class="ttl"></span></div><span class="ln" style="width:86%"></span><span class="ln" style="width:70%"></span><span class="ln" style="width:78%"></span><span class="bt"></span></div><b>{n}</b></div>'
 for k,n in _PV)+"""</div><h4 style="margin-top:14px">اختار شكل الخط</h4><div class="frow"><button type="button" class="fbtn" data-f="f1" style="font-family:\'Tajawal\',sans-serif" onclick="setFont(\'f1\')">تجوال</button><button type="button" class="fbtn" data-f="f2" style="font-family:\'Almarai\',sans-serif" onclick="setFont(\'f2\')">المراعي</button><button type="button" class="fbtn" data-f="f3" style="font-family:\'Amiri\',serif" onclick="setFont(\'f3\')">أميري</button></div><p class="fnote">اضغط على «الأصلي» ترجع لخط الموقع الأساسي <a href="#" onclick="setFont(\'f0\');return false">الأصلي</a></p></div></div>"""
SWITCHER_JS="""<script>(function(){var t='night';try{t=localStorage.getItem('theme')||'night'}catch(e){}document.documentElement.setAttribute('data-theme',t);
function mark(x){var c=document.querySelectorAll('.tsw .pvc');for(var i=0;i<c.length;i++){if(c[i].getAttribute('data-t')===x)c[i].classList.add('on');else c[i].classList.remove('on')}}
window.setTheme=function(x){document.documentElement.setAttribute('data-theme',x);try{localStorage.setItem('theme',x)}catch(e){}mark(x);document.getElementById('tsw').classList.remove('open')};
function markF(x){var c=document.querySelectorAll('.tsw .fbtn');for(var i=0;i<c.length;i++){if(c[i].getAttribute('data-f')===x)c[i].classList.add('on');else c[i].classList.remove('on')}}
window.setFont=function(x){if(x==='f0')document.documentElement.removeAttribute('data-font');else document.documentElement.setAttribute('data-font',x);try{localStorage.setItem('font',x)}catch(e){}markF(x)};
var _f='f0';try{_f=localStorage.getItem('font')||'f0'}catch(e){}if(_f!=='f0')document.documentElement.setAttribute('data-font',_f);
document.addEventListener('DOMContentLoaded',function(){mark(t);markF(_f)});})();</script>"""
