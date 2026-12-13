import json,html,glob,os
import themes
H=html.escape
def Hn(x):
    return str(x).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
BI_CSS="""
/* bilingual blocks for the English course: English first, Arabic under it */
.lec p.s.en{margin:12px 0 4px}
.lec p.s.ar{color:var(--mut);font-size:14px;margin:0 0 10px;line-height:1.95}
.en{display:block;direction:ltr;text-align:left;unicode-bidi:isolate}
.lec ul.bi li .ar{display:block;color:var(--mut);font-size:13.5px;margin-top:3px}
article.full .bi{margin:0 0 15px}
article.full p.en{direction:ltr;text-align:left;unicode-bidi:isolate;color:#d9defa;font-size:15.5px;margin:0 0 4px;line-height:1.95}
article.full p.ar{color:var(--mut);font-size:14.5px;margin:0;line-height:2}
article.finb h2.gh{margin-top:18px}
ul.finl{padding-inline-start:22px;margin:6px 0 0}
ul.finl li{margin:0 0 13px;font-size:14.5px;color:#cfd6f7;line-height:1.9}
ul.finl .fq{display:block;color:#d9defa}
ul.finl .fopts{display:block;margin-top:3px;font-size:13.5px;color:var(--mut)}
ul.finl .fopts .fo{display:block}
ul.finl .fopts .fo b{color:var(--acc)}
ul.finl .fans{display:block;margin-top:4px;font-size:13.5px;color:#4ade80}
ul.finl .fans b{color:#4ade80}
p.finp{font-size:14.5px;color:#d9defa;margin:8px 0;line-height:1.95}
article.full ol.bi{direction:ltr;padding-inline-start:26px;margin:8px 0 0}
article.full ol.bi li{margin:0 0 13px;font-size:14.5px}
article.full ol.bi li .en{color:#d9defa;font-size:15px;line-height:1.85}
article.full ol.bi li .ar{display:block;direction:rtl;text-align:right;color:var(--mut);font-size:14px;margin-top:3px}
.ov p.en{direction:ltr;text-align:left;unicode-bidi:isolate;margin:6px 0 4px}
.ov p.ar{color:var(--mut);font-size:14px;margin:0 0 4px}
article.finb h2.gh{margin-top:18px}
ul.finl{padding-inline-start:22px;margin:6px 0 0}
ul.finl li{margin:0 0 14px;font-size:14.5px;color:#cfd6f7;line-height:1.9}
ul.finl .fq{display:block;color:#d9defa}
ul.finl .fopts{display:block;margin-top:3px;font-size:13.5px;color:var(--mut)}
ul.finl .fopts .fo{display:block}
ul.finl .fopts .fo b{color:var(--acc)}
ul.finl .fans{display:block;margin-top:4px;font-size:13.5px;color:#4ade80}
ul.finl .fans b{color:#4ade80}
p.finp{font-size:14.5px;color:#d9defa;margin:8px 0;line-height:1.95}
"""
subjects=[
 ("business","مبادئ إدارة الأعمال","📊",9),
 ("law","مبادئ القانون","⚖️",9),
 ("accounting","مبادئ المحاسبة المالية","🧾",17),
 ("economics","مبادئ الاقتصاد","📈",11),
 ("english","لغة أجنبية (1)","🔤",9),
]
done={s for s in ["business","economics","english","law","accounting"]}
CSS="""
:root{--bg:#0b1020;--card:#151c33;--card2:#1b2442;--ink:#eef1ff;--mut:#9aa6cf;--acc:#5eead4;--acc2:#818cf8;--line:#26305a}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
.tsw .frow{display:flex;gap:8px;margin:4px 0 0}.tsw .fbtn{flex:1;border:2px solid #e5e7eb;border-radius:12px;padding:9px 4px;background:#fafbfe;cursor:pointer;font-size:17px;line-height:1.5;color:#0b1220}.tsw .fbtn.on{border-color:#0ea5e9;background:#eaf6ff}.tsw .fnote{margin:8px 0 0;font-size:12px;color:#64748b;text-align:center}.tsw .fnote a{color:#0ea5e9;font-weight:700}html[data-font="f1"] body{font-family:'Tajawal',sans-serif!important}html[data-font="f1"] h1{font-family:'Tajawal',sans-serif!important}html[data-font="f1"] h2{font-family:'Tajawal',sans-serif!important}html[data-font="f1"] h3{font-family:'Tajawal',sans-serif!important}html[data-font="f1"] h4{font-family:'Tajawal',sans-serif!important}html[data-font="f1"] p{font-family:'Tajawal',sans-serif!important}html[data-font="f1"] li{font-family:'Tajawal',sans-serif!important}html[data-font="f1"] span{font-family:'Tajawal',sans-serif!important}html[data-font="f1"] b{font-family:'Tajawal',sans-serif!important}html[data-font="f1"] summary{font-family:'Tajawal',sans-serif!important}html[data-font="f1"] .mode{font-family:'Tajawal',sans-serif!important}html[data-font="f1"] button{font-family:'Tajawal',sans-serif!important}html[data-font="f1"] select{font-family:'Tajawal',sans-serif!important}html[data-font="f1"] textarea{font-family:'Tajawal',sans-serif!important}html[data-font="f1"] .lec h3{font-family:'Tajawal',sans-serif!important}html[data-font="f1"] .ov h2{font-family:'Tajawal',sans-serif!important}html[data-font="f1"] .sub b{font-family:'Tajawal',sans-serif!important}html[data-font="f1"] .brand b{font-family:'Tajawal',sans-serif!important}html[data-font="f1"] .badge{font-family:'Tajawal',sans-serif!important}html[data-font="f1"] .num{font-family:'Tajawal',sans-serif!important}html[data-font="f1"] footer{font-family:'Tajawal',sans-serif!important}html[data-font="f2"] body{font-family:'Almarai',sans-serif!important}html[data-font="f2"] h1{font-family:'Almarai',sans-serif!important}html[data-font="f2"] h2{font-family:'Almarai',sans-serif!important}html[data-font="f2"] h3{font-family:'Almarai',sans-serif!important}html[data-font="f2"] h4{font-family:'Almarai',sans-serif!important}html[data-font="f2"] p{font-family:'Almarai',sans-serif!important}html[data-font="f2"] li{font-family:'Almarai',sans-serif!important}html[data-font="f2"] span{font-family:'Almarai',sans-serif!important}html[data-font="f2"] b{font-family:'Almarai',sans-serif!important}html[data-font="f2"] summary{font-family:'Almarai',sans-serif!important}html[data-font="f2"] .mode{font-family:'Almarai',sans-serif!important}html[data-font="f2"] button{font-family:'Almarai',sans-serif!important}html[data-font="f2"] select{font-family:'Almarai',sans-serif!important}html[data-font="f2"] textarea{font-family:'Almarai',sans-serif!important}html[data-font="f2"] .lec h3{font-family:'Almarai',sans-serif!important}html[data-font="f2"] .ov h2{font-family:'Almarai',sans-serif!important}html[data-font="f2"] .sub b{font-family:'Almarai',sans-serif!important}html[data-font="f2"] .brand b{font-family:'Almarai',sans-serif!important}html[data-font="f2"] .badge{font-family:'Almarai',sans-serif!important}html[data-font="f2"] .num{font-family:'Almarai',sans-serif!important}html[data-font="f2"] footer{font-family:'Almarai',sans-serif!important}html[data-font="f3"] body{font-family:'Amiri',sans-serif!important}html[data-font="f3"] h1{font-family:'Amiri',sans-serif!important}html[data-font="f3"] h2{font-family:'Amiri',sans-serif!important}html[data-font="f3"] h3{font-family:'Amiri',sans-serif!important}html[data-font="f3"] h4{font-family:'Amiri',sans-serif!important}html[data-font="f3"] p{font-family:'Amiri',sans-serif!important}html[data-font="f3"] li{font-family:'Amiri',sans-serif!important}html[data-font="f3"] span{font-family:'Amiri',sans-serif!important}html[data-font="f3"] b{font-family:'Amiri',sans-serif!important}html[data-font="f3"] summary{font-family:'Amiri',sans-serif!important}html[data-font="f3"] .mode{font-family:'Amiri',sans-serif!important}html[data-font="f3"] button{font-family:'Amiri',sans-serif!important}html[data-font="f3"] select{font-family:'Amiri',sans-serif!important}html[data-font="f3"] textarea{font-family:'Amiri',sans-serif!important}html[data-font="f3"] .lec h3{font-family:'Amiri',sans-serif!important}html[data-font="f3"] .ov h2{font-family:'Amiri',sans-serif!important}html[data-font="f3"] .sub b{font-family:'Amiri',sans-serif!important}html[data-font="f3"] .brand b{font-family:'Amiri',sans-serif!important}html[data-font="f3"] .badge{font-family:'Amiri',sans-serif!important}html[data-font="f3"] .num{font-family:'Amiri',sans-serif!important}html[data-font="f3"] footer{font-family:'Amiri',sans-serif!important}body{font-family:'Cairo','Segoe UI',Tahoma,sans-serif;background:radial-gradient(900px 500px at 80% -10%,#1d2a66 0,transparent 60%),var(--bg);color:var(--ink);line-height:1.8;min-height:100vh;display:flex;flex-direction:column}
a{color:inherit;text-decoration:none}
.brand{display:flex;align-items:baseline;gap:8px;padding:16px 0 0}.brand b{font-size:19px;letter-spacing:-.2px;color:var(--acc)}.brand span{font-size:12px;color:var(--mut)}
.wrap{width:100%;max-width:760px;margin:0 auto;padding:0 18px}
header.top{padding:34px 0 18px}
.badge{display:inline-block;font-size:12px;color:var(--acc);border:1px solid var(--line);padding:2px 12px;border-radius:99px;background:#0f1730}
h1{font-size:30px;line-height:1.35;margin:12px 0 6px;font-weight:800}
.lead{color:var(--mut);font-size:15px}
.grid{display:grid;gap:12px;margin:22px 0 30px}
.sub{display:flex;align-items:center;gap:14px;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:16px;transition:.2s}
.sub:active{transform:scale(.98)}
.sub .ic{font-size:22px;font-weight:800;color:var(--acc);width:54px;height:54px;border-radius:14px;background:var(--card2);display:grid;place-items:center;flex:none}
.sub b{font-size:17px;display:block}
.sub small{color:var(--mut);font-size:13px}
.sub .go{margin-inline-start:auto;color:var(--acc);font-size:20px}
.sub.soon{opacity:.55}
.sub.soon .go{font-size:12px;color:var(--mut)}
.back{display:inline-flex;gap:6px;color:var(--acc);font-size:14px;margin:18px 0 0}
.ov{background:linear-gradient(135deg,#1a2650,#142040);border:1px solid var(--line);border-radius:18px;padding:18px;margin:16px 0 8px}
.ov h2{font-size:16px;color:var(--acc);margin-bottom:6px}
.ov p{font-size:15px;color:#d9defa}
.chips{display:flex;gap:8px;overflow-x:auto;padding:10px 0 12px;position:sticky;top:0;background:linear-gradient(var(--bg) 80%,transparent);z-index:5;scrollbar-width:none}
.chips::-webkit-scrollbar{display:none}
.chips a{flex:none;font-size:13px;border:1px solid var(--line);background:var(--card);padding:4px 14px;border-radius:99px;color:var(--mut)}
.lec{background:var(--card);border:1px solid var(--line);border-radius:18px;margin:12px 0;overflow:hidden;scroll-margin-top:64px}
.lec summary{list-style:none;cursor:pointer;padding:16px;display:flex;gap:12px;align-items:flex-start}
.lec summary::-webkit-details-marker{display:none}
.num{flex:none;width:38px;height:38px;border-radius:12px;background:linear-gradient(135deg,var(--acc2),var(--acc));color:#08101f;font-weight:800;display:grid;place-items:center;font-size:15px}
.lec h3{font-size:17px;line-height:1.5}
.lec .k{font-size:12px;color:var(--acc);display:block}
.lec .src{font-size:12px;color:var(--mut)}
.lec .body{padding:0 16px 16px;border-top:1px dashed var(--line)}
.lec p.s{margin:12px 0 8px;color:#d9defa;font-size:15px}
.lec ul{padding-inline-start:20px;font-size:14.5px;color:#cfd6f7}
.lec li{margin:5px 0}
.lec li::marker{color:var(--acc)}
.modes{display:flex;gap:8px;margin:18px 0 4px;flex-wrap:wrap}
.mode{flex:1;background:var(--card);border:1px solid var(--line);color:var(--mut);font-family:inherit;font-size:14.5px;padding:11px 8px;border-radius:14px;cursor:pointer}
.mode.on{background:linear-gradient(135deg,var(--acc2),var(--acc));color:#08101f;font-weight:800;border-color:transparent}
@media(max-width:640px){.mode{flex:1 1 46%;font-size:13.5px;padding:10px 6px}}
.shn{color:var(--mut);font-size:14px;line-height:1.7;margin:2px 0 10px}
.shl{margin:0;padding-inline-start:20px}.shl li{margin:7px 0;line-height:1.8}
.shl li .ans{display:block;margin-top:5px;padding:7px 10px;border-radius:10px;background:rgba(74,222,128,.10);border:1px solid rgba(74,222,128,.28);color:var(--ink);font-size:13.5px;line-height:1.75}
.shl li .ans b{color:#4ade80;font-weight:800}
article.finb h2.gh{margin-top:18px}
ul.finl{padding-inline-start:22px;margin:6px 0 0}
ul.finl li{margin:0 0 14px;font-size:14.5px;color:#cfd6f7;line-height:1.9}
ul.finl .fq{display:block;color:#d9defa}
ul.finl .fopts{display:block;margin-top:3px;font-size:13.5px;color:var(--mut)}
ul.finl .fopts .fo{display:block}
ul.finl .fopts .fo b{color:var(--acc)}
ul.finl .fans{display:block;margin-top:4px;font-size:13.5px;color:#4ade80}
ul.finl .fans b{color:#4ade80}
p.finp{font-size:14.5px;color:#d9defa;margin:8px 0;line-height:1.95}
article.full .fh{display:flex;gap:12px;align-items:center;margin-bottom:8px}
article.full .fh h3{font-size:17px;margin:0}
.askbox{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:14px;display:grid;gap:10px}
.askbox select,.askbox textarea{width:100%;background:#0f1730;color:var(--ink);border:1px solid var(--line);border-radius:12px;padding:10px 12px;font-family:inherit;font-size:15px}
.askbox textarea{resize:vertical;min-height:70px}
.askbox button{background:linear-gradient(135deg,var(--acc2),var(--acc));color:#08101f;border:0;border-radius:12px;padding:12px;font-family:inherit;font-weight:800;font-size:16px;cursor:pointer}
.ans{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:16px;margin:14px 0}
.ans .k{font-size:12.5px;color:var(--acc);margin-bottom:6px}
.ans p{font-size:15px;color:#d9defa;line-height:1.9}
.arr{margin-inline-start:auto;color:var(--mut);transition:.2s;flex:none}
.lec[open] .arr{transform:rotate(180deg)}
h2.gh{font-size:15px;color:var(--acc);margin:22px 0 4px;padding-inline-start:6px;border-inline-start:3px solid var(--acc2)}
article.full{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px;margin:14px 0}
article.full h2{font-size:13px;color:var(--acc);font-weight:600}
article.full h3{font-size:18px;margin:2px 0 10px}
article.full p{color:#d9defa;font-size:15.5px;margin:10px 0;line-height:2}
a.fl{display:inline-block;margin-top:12px;font-size:13.5px;color:var(--acc);border:1px solid var(--line);padding:5px 14px;border-radius:99px;background:#0f1730}
a.fl:active{transform:scale(.98)}
.noful{color:var(--mut);font-size:13px;margin-top:10px}

.done{display:inline-flex;align-items:center;gap:6px;font-size:12.5px;color:var(--mut);border:1px solid var(--line);padding:3px 10px;border-radius:99px;background:var(--card2);margin-inline-start:auto;flex:none;cursor:pointer;white-space:nowrap}
.done input{accent-color:#0ea5e9;width:16px;height:16px;flex:none}
.done.on{color:var(--acc);border-color:var(--acc)}
.prog{display:flex;align-items:center;gap:10px;margin:12px 0 2px}
.progbar{flex:1;height:9px;border-radius:99px;background:var(--card2);border:1px solid var(--line);overflow:hidden}
.progbar i{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--acc2),var(--acc));transition:.35s}
.progtxt{font-size:12.5px;color:var(--mut);flex:none}
.dl{font-family:inherit;font-size:12.5px;color:var(--acc);border:1px solid var(--line);background:var(--card2);padding:5px 12px;border-radius:99px;cursor:pointer;margin-top:12px;margin-inline-start:6px}
.dl:active{transform:scale(.97)}
.qbox{margin:14px 0}
.qbtn{background:linear-gradient(135deg,var(--acc2),var(--acc));color:#08101f;border:0;border-radius:12px;padding:11px 18px;font-family:inherit;font-weight:800;font-size:15px;cursor:pointer;margin:6px 0}
.q{margin:12px 0;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px}
.q .qt{display:block;font-size:15px;margin-bottom:8px;color:var(--ink)}
.q .qlec{display:block;font-size:12px;color:var(--mut);margin:-4px 0 8px}
.qsel{margin:10px 0 4px}
.qsel select,.qsel input{width:100%;box-sizing:border-box;font-family:inherit;font-size:15px;padding:11px 12px;border-radius:12px;border:1px solid var(--line);background:var(--card);color:var(--ink)}
.qsel.qnumrow{display:flex;align-items:center;gap:10px}
.qsel.qnumrow .qlab{font-size:14px;opacity:.8;white-space:nowrap}
.qsel.qnumrow input{flex:1;text-align:center}
.q label{display:flex;gap:8px;align-items:flex-start;padding:9px 11px;border:1px solid var(--line);border-radius:12px;margin:6px 0;font-size:14.5px;cursor:pointer;background:var(--card2);color:var(--ink)}
.q label.ok{border-color:#22c55e;background:rgba(34,197,94,.16)}
.q label.no{border-color:#ef4444;background:rgba(239,68,68,.16)}
.q label input{accent-color:#0ea5e9;margin-top:5px;flex:none}
.score{background:var(--card);border:1px solid var(--acc);border-radius:16px;padding:14px;margin:14px 0;font-size:16px}
.score b{color:var(--acc);font-size:22px}
footer{margin-top:auto;text-align:center;padding:26px 0 30px;color:var(--mut);font-size:14px}
footer b{color:var(--acc)}
.ntbox{margin-top:12px;background:var(--card2);border:1px dashed var(--line);border-radius:14px;padding:10px 12px}
.ntbox .ntl{display:flex;justify-content:space-between;align-items:center;gap:8px;font-size:12.5px;color:var(--mut);margin-bottom:6px}
.ntbox .nts{color:var(--acc);font-weight:700}
.ntbox textarea{width:100%;box-sizing:border-box;background:var(--card);color:var(--ink);border:1px solid var(--line);border-radius:10px;padding:9px 11px;font-family:inherit;font-size:14px;line-height:1.8;resize:vertical;min-height:64px}
.ntbox textarea::placeholder{color:var(--mut);opacity:.85}
.mklist{display:flex;flex-direction:column;gap:10px}
.mki{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px 14px}
.mki .mq{font-size:15px;margin:0 0 6px;color:var(--ink)}
.mki .mp,.mki .ma{display:block;font-size:13.5px;margin:2px 0}
.mki .mp{color:#e11d48}
.mki .ma{color:#15803d}
.mki .mrow{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:8px;flex-wrap:wrap}
.mki .ms{font-size:12px;color:var(--mut)}
.mki .x{font-family:inherit;font-size:12.5px;color:var(--acc);border:1px solid var(--line);background:var(--card2);padding:5px 12px;border-radius:99px;cursor:pointer}
.mkh{font-size:15px;color:var(--acc);margin:22px 0 8px}
.mkempty{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px;color:var(--mut);font-size:14px}
.mktop{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin:10px 0 4px}
.mktop .mc{font-size:13px;color:var(--mut)}
.mnav{position:fixed;inset-inline-start:10px;top:10px;z-index:1002}
.mbtn{width:46px;height:46px;border-radius:14px;border:1px solid var(--line);background:var(--card);color:var(--ink);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;cursor:pointer;box-shadow:0 6px 20px rgba(0,0,0,.28);padding:0}
.mbtn span{display:block;width:20px;height:2.5px;border-radius:2px;background:currentColor;transition:transform .2s,opacity .2s}
.mbtn.on span:nth-child(1){transform:translateY(6.5px) rotate(45deg)}
.mbtn.on span:nth-child(2){opacity:0}
.mbtn.on span:nth-child(3){transform:translateY(-6.5px) rotate(-45deg)}
.msheet{position:fixed;inset:0;background:rgba(3,7,18,.6);z-index:1000;opacity:0;pointer-events:none;transition:opacity .18s}
.msheet.open{opacity:1;pointer-events:auto}
.msheetin{position:absolute;top:0;inset-inline-start:0;height:100%;width:min(82vw,320px);background:var(--card);border-inline-start:1px solid var(--line);padding:16px 14px;box-sizing:border-box;overflow:auto;transform:translateX(105%);transition:transform .2s}
.msheet.open .msheetin{transform:none}
.msheetin .mttl{display:block;font-size:12.5px;color:var(--mut);margin:4px 4px 10px}
.msheetin a{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:13px 14px;border-radius:14px;text-decoration:none;color:var(--ink);font-size:16px;font-weight:700;background:var(--card2);border:1px solid var(--line);margin:8px 0}
.msheetin a i{font-style:normal;color:var(--acc);font-size:14px;font-weight:700}
.msheetin .mcls{width:100%;margin-top:14px;font-family:inherit;font-size:15px;font-weight:800;color:var(--ink);background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px;cursor:pointer}
.ncard{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px 14px;margin:10px 0}
.ncard .nh{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:8px}
.ncard .nh b{font-size:14.5px;color:var(--acc)}
.ncard .nh span{font-size:12.5px;color:var(--mut)}
.ncard textarea{width:100%;box-sizing:border-box;background:var(--card2);color:var(--ink);border:1px solid var(--line);border-radius:10px;padding:9px 11px;font-family:inherit;font-size:14px;line-height:1.8;resize:vertical;min-height:60px}
.ncard .nr{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-top:8px;flex-wrap:wrap}
.ncard .nr a{color:var(--acc);font-size:13px;font-weight:700;text-decoration:none}
.ncard .nr button{font-family:inherit;font-size:12.5px;color:var(--acc);border:1px solid var(--line);background:var(--card2);padding:5px 12px;border-radius:99px;cursor:pointer}
@media(max-width:800px){.wrap>.brand{padding-inline-start:56px}.back{margin-inline-start:56px}}
"""
MENU=('<div class="mnav"><button class="mbtn" id="mbtn" type="button" aria-label="القائمة" onclick="mtog()"><span></span><span></span><span></span></button></div>'
 '<div class="msheet" id="msheet" onclick="mtog(1)"><div class="msheetin" onclick="event.stopPropagation()">'
 '<b class="mttl">القائمة</b>'
 '<a href="index.html">المواد <i>‹</i></a>'
 '<a href="index.html#full">المحاضرات الكاملة <i>‹</i></a>'
 '<a href="notes.html">ملاحظاتي <i>‹</i></a>'
 '<a href="mistakes.html">أخطائي <i>‹</i></a>'
 '<a href="quizzes.html">الكويزات <i>‹</i></a>'
 '<a href="ask.html">اسأل في مادة <i>‹</i></a>'
 '<button class="mcls" type="button" onclick="mtog(1);document.getElementById(\'tsw\').classList.add(\'open\')">الستايل</button>'
 '<button class="mcls" type="button" onclick="mtog(1)">اقفل القائمة</button>'
 '</div></div>')
MENU_JS='''<script>
function mtog(close){var s=document.getElementById('msheet'),b=document.getElementById('mbtn');if(!s)return;
var open=(close===1)?false:!s.classList.contains('open');
s.classList.toggle('open',open);if(b)b.classList.toggle('on',open);
document.documentElement.style.overflow=open?'hidden':'';}
document.addEventListener('keydown',function(e){if(e.key==='Escape')mtog(1);});
</script>'''
def page(title,body,extra_css=""):
    return f"""<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ذاكرها — {H(title)}</title><link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;800&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&display=swap" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;700;800&family=Almarai:wght@400;700;800&display=swap" rel="stylesheet"><script>try{{document.documentElement.setAttribute("data-theme",localStorage.getItem("theme")||"night");var _pf=localStorage.getItem("font");if(_pf&&_pf!=="f0")document.documentElement.setAttribute("data-font",_pf)}}catch(e){{}}</script>
<style>{CSS}</style><style>{themes.THEMES_CSS}{extra_css}</style><link rel="icon" href="{themes.FAVICON}"></head><body>{MENU}{themes.SWITCHER_HTML}<div class="wrap"><div class="brand">{themes.LOGO_SVG}<b>ذاكرها</b><span>ملخصات الفرقة الأولى</span></div></div>{body}<footer><div class="wrap">من تصميم <b>Anas</b></div></footer>{MENU_JS}{themes.SWITCHER_JS}</body></html>"""
cards=""
for idx,(sid,name,ic,cnt) in enumerate(subjects):
    num_=str(idx+1)
    if sid in done:
        cards+=f'<a class="sub" href="{sid}.html"><div class="ic">{name.split()[-1][0] if False else num_}</div><div><b>{H(name)}</b><small>{cnt} محاضرات · ملخص لكل محاضرة</small></div><span class="go">‹</span></a>'
    else:
        cards+=f'<div class="sub soon"><div class="ic">{name.split()[-1][0] if False else num_}</div><div><b>{H(name)}</b><small>{cnt} محاضرات</small></div><span class="go">قريباً</span></div>'
fullcards="".join(f'<a class="sub" href="{sid}.html#full"><div class="ic">نص</div><div><b>{H(name)}</b><small>النص الكامل للمحاضرات</small></div><span class="go">‹</span></a>' for sid,name,ic,cnt in subjects if os.path.exists("full_"+sid+".json"))
home=f'<div class="wrap"><header class="top"><span class="badge">الفرقة الأولى</span><h1>ملخصات المواد</h1><p class="lead">ملخص مختصر لكل محاضرة في كل مادة، من أول محاضرة لآخر واحدة.</p></header><main class="grid">{cards}</main><div class="ov"><h2>اسأل في أي مادة</h2><p>اختار المادة واكتب سؤالك، والجواب هيجيلك من التلخيص مع اسم المحاضرة اللي الكلام جاي منها.</p><a class="fl" href="ask.html">افتح صفحة الأسئلة</a></div><div class="ov"><h2>أخطائي</h2><p>كل سؤال غلطت فيه في الكويز بيتجمع في صفحة واحدة تراجعه، وتشيل منه اللي خلصت منه.</p><a class="fl" href="mistakes.html">افتح صفحة أخطائي</a></div><div class="ov"><h2>ملاحظاتي و الكويزات</h2><p>ملاحظاتك على المحاضرات و كل سؤال غلطت فيه في مكان واحد، وكويز لكل مادة من بنك أسئلة الميدتيرم.</p><a class="fl" href="notes.html">ملاحظاتي</a> <a class="fl" href="quizzes.html">الكويزات</a></div><h2 style="font-size:17px;margin:26px 0 4px">المحاضرات الكاملة</h2><p class="lead" style="font-size:13.5px">النص الكامل لكل محاضرة، من غير تلخيص.</p><main class="grid">{fullcards}</main></div>'
open("index.html","w").write(page("ملخصات المواد",home))
FULL={}
for _f in glob.glob("full_*.json"):
    _c=json.load(open(_f)); FULL[_c["id"]]=[bool(x["paras"] or x.get("qa")) for x in _c["lectures"]]
for f in glob.glob("content*.json"):
    c=json.load(open(f))
    chips="".join(f'<a href="#l{i+1}">{H(l["n"])}</a>' for i,l in enumerate(c["lectures"]))
    fullavail=FULL.get(c["id"],[])
    groups=c.get("groups")
    lec=""
    cnt={}
    for i,l in enumerate(c["lectures"]):
        if l.get("s_en"):
            pts="".join(f'<li><span class="en" dir="ltr" lang="en">{Hn(en)}</span><span class="ar">{Hn(ar)}</span></li>' for en,ar in zip(l["pts_en"],l["pts"]))
            pts=f'<ul class="bi">{pts}</ul>'
            sintro=f'<p class="s en" dir="ltr" lang="en">{Hn(l["s_en"])}</p><p class="s ar">{Hn(l["s"])}</p>'
        else:
            pts="".join(f"<li>{H(p)}</li>" for p in l["pts"])
            pts=f"<ul>{pts}</ul>"
            sintro=f'<p class="s">{H(l["s"])}</p>'
        g=l.get("g")
        if groups and g:
            cnt[g]=cnt.get(g,0)+1
            num=str(cnt[g])
        else:
            num=str(i+1)
        if groups and g and i>0 and c["lectures"][i-1].get("g")!=g:
            gt=[x for x in groups if x["k"]==g]
            if gt: lec+=f'<h2 class="gh" id="g-{H(g)}">{H(gt[0]["title"])}</h2>'
        if groups and g and i==0:
            gt=[x for x in groups if x["k"]==g]
            if gt: lec+=f'<h2 class="gh" id="g-{H(g)}">{H(gt[0]["title"])}</h2>'
        op=" open" if i==0 else ""
        fl=f'<a class="fl" href="{c["id"]}.html#full{i+1}">النص الكامل للمحاضرة</a>' if i<len(fullavail) and fullavail[i] else '<span class="noful">النص الكامل لسه مش متاح للمحاضرة دي.</span>'
        lec+=f'<details class="lec" id="l{i+1}"{op}><summary><div class="num">{num}</div><div><span class="k">{H(l["n"])}</span><h3>{H(l["t"])}</h3><span class="src">{H(l["src"])}</span></div><label class="done" onclick="event.stopPropagation()"><input type="checkbox" class="dk" data-i="{i+1}" onclick="event.stopPropagation()" onchange="markDone()">خلصت</label><span class="arr">⌄</span></summary><div class="body">{sintro}{pts}{fl}<div class="ntbox"><div class="ntl"><span>ملاحظاتي على المحاضرة</span><span class="nts" id="nts{i+1}"></span></div><textarea class="nt" data-i="{i+1}" id="nt{i+1}" rows="3" placeholder="اكتب ملاحظاتك هنا. بتتحفظ على جهازك انت بس ومحدش تاني بيشوفها." oninput="saveNote({i+1})"></textarea></div><button class="dl" onclick="dl(\'lec\',{i+1})">تحميل المحاضرة PDF</button></div></details>'
    FULLD={}
    _ff=f"full_{c['id']}.json"
    if os.path.exists(_ff):
        _fd=json.load(open(_ff)); FULLD={i:x for i,x in enumerate(_fd["lectures"])}
    fblock=""; cnt2={}
    for i,l in enumerate(c["lectures"]):
        g=l.get("g")
        if groups and g:
            cnt2[g]=cnt2.get(g,0)+1; num=str(cnt2[g])
        else:
            num=str(i+1)
        if groups and g and (i==0 or c["lectures"][i-1].get("g")!=g):
            gt=[x for x in groups if x["k"]==g]
            if gt: fblock+=f'<h2 class="gh">{H(gt[0]["title"])}</h2>'
        fd=FULLD.get(i)
        if fd and (fd.get("paras") or fd.get("qa")):
            if fd.get("qa"):
                _q=fd["qa"]
                _items="".join(f'<li><span class="en" dir="ltr" lang="en">{Hn(en)}</span><span class="ar">{Hn(ar)}</span></li>' for en,ar in _q["items"])
                ps=f'<p class="en" dir="ltr" lang="en">{Hn(_q["intro"][0])}</p><p class="ar">{Hn(_q["intro"][1])}</p><ol class="bi">{_items}</ol>'
            elif fd.get("paras_en"):
                ps="".join(f'<div class="bi"><p class="en" dir="ltr" lang="en">{Hn(en)}</p><p class="ar">{Hn(ar)}</p></div>' for en,ar in zip(fd["paras_en"],fd["paras"]))
            else:
                ps="".join(f'<p>{H(p)}</p>' for p in fd["paras"])
            fblock+=f'<article class="full" id="f{i+1}"><div class="fh"><div class="num">{num}</div><div><span class="k">{H(l["n"])}</span><h3>{H(l["t"])}</h3></div></div>{ps}</article>'
        else:
            fblock+=f'<article class="full" id="f{i+1}"><div class="fh"><div class="num">{num}</div><div><span class="k">{H(l["n"])}</span><h3>{H(l["t"])}</h3></div></div><p class="noful">النص الكامل للمحاضرة دي لسه مش متاح.</p></article>'
    # ---- sheets mode ----
    ANS={}
    _af=f"ans_{c['id']}.json"
    if os.path.exists(_af):
        ANS=json.load(open(_af))
        ANS={k:{kk:{int(n):t for n,t in (vv or {}).items()} for kk,vv in v.items()} for k,v in ANS.items()}
    SH={}
    _sf=f"sheets_{c['id']}.json"
    if os.path.exists(_sf):
        SH={int(k):v for k,v in json.load(open(_sf)).get("lectures",{}).items()}
    MT=None
    if os.path.exists(_sf):
        MT=json.load(open(_sf)).get("midterm")
    sblock=""; pblock=""; cnt3={}
    for i,l in enumerate(c["lectures"]):
        g=l.get("g")
        if groups and g:
            cnt3[g]=cnt3.get(g,0)+1; num=str(cnt3[g])
        else:
            num=str(i+1)
        if groups and g and (i==0 or c["lectures"][i-1].get("g")!=g):
            gt=[x for x in groups if x["k"]==g]
            if gt: sblock+=f'<h2 class="gh">{H(gt[0]["title"])}</h2>'
        sh=SH.get(i+1) or {}
        head=f'<div class="fh"><div class="num">{num}</div><div><span class="k">{H(l["n"])}</span><h3>{H(l["t"])}</h3></div><button class="dl" style="margin-top:0" onclick="dl(\'sheet\',{i+1})">تحميل الشيت PDF</button></div>'
        def _pt(x):
            return " ".join(y for y in x if y) if isinstance(x,list) else x
        AN=ANS.get(str(i+1)) or {}
        def _li(x,n,key):
            a=(AN.get(key) or {}).get(n)
            inner=H(_pt(x))
            if a: inner+=f'<span class="ans"><b>الإجابة:</b> {H(a)}</span>'
            return f"<li>{inner}</li>"
        parts=[]
        if sh.get("note"): parts.append(f'<p class="shn">{H(sh["note"])}</p>')
        if sh.get("paper"):
            parts.append('<p class="shn"><b>الشيت</b></p><ul class="shl">'+"".join(_li(x,n,"paper") for n,x in enumerate(sh["paper"]))+"</ul>")
            if sh.get("pts"):
                parts.append('<p class="shn"><b>اللي اتجمع من الفيديو</b></p>')
        for b in (sh.get("blocks") or []):
            parts.append(f'<p class="shn"><b>{H(b["title"])}</b></p><ul class="shl">'+"".join(f"<li>{H(_pt(x))}</li>" for x in b["items"])+"</ul>")
        if sh.get("pts"):
            parts.append('<ul class="shl">'+"".join(_li(x,n,"pts") for n,x in enumerate(sh["pts"]))+"</ul>")
        if sh.get("worked"):
            parts.append('<p class="shn"><b>تمارين محلولة</b> — اتحلّت جوه المحاضرة نفسها، مش شيت مسلَّم.</p><ul class="shl">'+"".join(_li(x,n,"worked") for n,x in enumerate(sh["worked"]))+"</ul>")
        if MT and MT.get("idx")==i+1:
            parts.append('<p class="noful">دي محاضرة مراجعة ميدتيرم — أسئلة المراجعة في خانة «مراجعة ميدتيرم» فوق.</p>')
        if not parts:
            st=sh.get("status")
            if st=="empty_verified": msg="اتأكدنا مفيش شيت: راجعنا الفيديو كله ومفيش فيه أي سلايد أسئلة."
            elif st=="unreadable": msg="مقدرناش نقرا المحاضرة دي كويس، فمش بنقول مفيش شيت."
            else: msg="لسه ما اتأكدش: المحاضرة دي ما اتراجعتش كلها."
            parts.append(f'<p class="noful">{msg}</p>')
        sblock+=f'<article class="full" id="s{i+1}">{head}'+"".join(parts)+'</article>'
        # print-only block: the sheet's own questions with their answers
        pkey = "paper" if sh.get("paper") else ("worked" if sh.get("worked") else "pts")
        pitems = [] if sh.get("status") == "empty_verified" else (sh.get(pkey) or [])
        phead = f'<div class="fh"><span class="k">{H(l["n"])}</span><h3>{H(l["t"])}</h3></div>'
        if pitems:
            plist = "".join(_li(x, n, pkey) for n, x in enumerate(pitems))
            pblock += (f'<div class="psheet" id="p{i+1}">{phead}'
                       '<div class="pfld">الاسم/ ..............................................................................</div>'
                       '<div class="pfld">الكود/ ..............................................................................</div>'
                       '<div class="pfld">رقم المجموعة/ ..................................................................</div>'
                       f'<ul class="shl">{plist}</ul></div>')
        else:
            pblock += (f'<div class="psheet" id="p{i+1}">{phead}'
                       '<p class="noful">المحاضرة دي مفيش فيها شيت أسئلة على المنصة.</p></div>')

    _p2=lambda x: " ".join(y for y in x if y) if isinstance(x,list) else x
    mblock=""
    if MT:
        if MT.get("note"): mblock+=f'<p class="shn">{H(MT["note"])}</p>'
        if MT.get("blocks"):
            for b in MT["blocks"]:
                mblock+=f'<p class="shn"><b>{H(b["title"])}</b></p><ul class="shl">'+"".join(f"<li>{H(_p2(x))}</li>" for x in b["items"])+"</ul>"
        if MT.get("pts"):
            mblock+='<ul class="shl">'+"".join(f"<li>{H(_p2(x))}</li>" for x in MT["pts"])+"</ul>"
        if MT.get("worked"):
            mblock+='<p class="shn"><b>تمارين محلولة</b></p><ul class="shl">'+"".join(f"<li>{H(_p2(x))}</li>" for x in MT["worked"])+"</ul>"
    else:
        mblock='<article class="full"><p class="noful">المادة دي مفيهاش فيديو مراجعة ميدتيرم على المنصة.</p></article>'
    FIN=None
    _finf=f"final_{c['id']}.json"
    if os.path.exists(_finf):
        FIN=json.load(open(_finf,encoding='utf-8'))
    def _fopts(it):
        o=it.get("opts") or {}
        if not o: return ""
        parts=[]
        for k in ["أ","ب","ج","د"]:
            if o.get(k):
                parts.append(f'<span class="fo"><b>{k})</b> {H(o[k])}</span>')
        return '<span class="fopts">'+"".join(parts)+'</span>'
    def _fans(it):
        a=it.get("a")
        if not a: return ""
        o=it.get("opts") or {}
        if len(str(a))==1 and a in o:
            return f'<span class="fans"><b>الإجابة:</b> {H(a)}) {H(o[a])}</span>'
        return f'<span class="fans"><b>الإجابة:</b> {H(a)}</span>'
    fblock2=""
    if FIN:
        for bank in FIN.get("banks") or []:
            fblock2+=f'<article class="full finb"><div class="fh"><div><span class="k">مراجعة الفاينل</span><h3>{H(bank["title"])}</h3></div></div>'
            if bank.get("sub"): fblock2+=f'<p class="shn">{H(bank["sub"])}</p>'
            if bank.get("note"): fblock2+=f'<p class="noful">{H(bank["note"])}</p>'
            for g in bank.get("groups") or []:
                fblock2+=f'<h2 class="gh">{H(g["title"])}</h2>'
                if g.get("text"):
                    fblock2+="".join(f'<p class="finp">{H(x)}</p>' for x in g["text"])
                    continue
                fblock2+='<ul class="finl">'
                for it in g.get("items") or []:
                    if not it.get("q"): continue
                    _nt=f'<span class="fnote" style="display:block;font-size:12px;color:#64748b;margin:3px 0 0">{H(it["note"])}</span>' if it.get("note") else ''
                    fblock2+=f'<li><span class="fq">{H(it["q"])}</span>{_fopts(it)}{_fans(it)}{_nt}</li>'
                fblock2+='</ul>'
            fblock2+='</article>'
        ffin=f'<div id="mfin" style="display:none">{fblock2}</div>'
    else:
        ffin='<div id="mfin" style="display:none"><article class="full"><p class="noful">مفيش أسئلة فاينل للمادة دي لسه.</p></article></div>'
    qopts="".join(f'<option value="{i+1}">{H(l["n"])} — {H(l["t"])}</option>' for i,l in enumerate(c["lectures"]))
    ovbox=(f'<div class="ov"><h2>ملخص المادة</h2><p class="en" dir="ltr" lang="en">{Hn(c["overview_en"])}</p><p class="ar">{Hn(c["overview"])}</p></div>'
      if c.get("overview_en") else
      f'<div class="ov"><h2>ملخص المادة</h2><p>{H(c["overview"])}</p></div>')
    body=(f'<div class="wrap"><a class="back" href="index.html">› كل المواد</a>'
      f'<header class="top" style="padding-top:10px"><span class="badge">{c["count"]} محاضرات</span><h1>{H(c["title"])}</h1></header>'
      f'{ovbox}'
      '<div class="modes"><button class="mode on" data-m="sum" onclick="setMode(\'sum\')">التلخيصات</button>'
      '<button class="mode" data-m="full" onclick="setMode(\'full\')">المحاضرة الكاملة</button>'
      '<button class="mode" data-m="sh" onclick="setMode(\'sh\')">الشيتات</button>'
      '<button class="mode" data-m="mid" onclick="setMode(\'mid\')">مراجعة ميدتيرم</button>'
      '<button class="mode" data-m="fin" onclick="setMode(\'fin\')">مراجعة الفاينل</button>'
      '<button class="mode" data-m="quiz" onclick="setMode(\'quiz\')">كويز</button></div>'
      '<div class="prog"><div class="progbar"><i id="pgb"></i></div><span class="progtxt" id="pgt">٠ من ٠ خلصت</span></div>'
      f'<div id="msum"><nav class="chips">{chips}</nav>{lec}</div>'
      f'<div id="mfull" style="display:none">{fblock}</div>'
      f'<div id="msh" style="display:none">{sblock}</div>'
      f'<div id="psheets" style="display:none">{pblock}</div>'
      f'<div id="mmid" style="display:none">{mblock}</div>'
      f'{ffin}'
      '<div id="mquiz" style="display:none"><div class="qbox"><p class="shn">كويز من المحاضرات وبنك أسئلة الميدتيرم. اختار المحاضرة، ومستوى الصعوبة، وعدد الأسئلة.</p>'
      '<div class="qsel"><select id="qlec" onchange="quizStart()"><option value="all">كل المحاضرات</option>'+qopts+'</select></div>'
      '<div class="qsel"><select id="qdiff" onchange="quizStart()"><option value="all">كل المستويات</option><option value="easy">سهل</option><option value="med">متوسط</option><option value="hard">صعب</option></select>'
      '</div><div class="qsel qnumrow"><span class="qlab">عدد الأسئلة</span><input id="qnum" type="number" min="5" max="30" step="1" value="10" inputmode="numeric" onchange="quizStart()"></div>'
      '<p class="shn" id="qcnt" style="margin:6px 0 0"></p>'
      '<button class="qbtn" onclick="quizStart()">ابدأ الكويز</button><div id="qarea"></div></div></div></div>'
      '<script src="modes.js"></script><script>window.SUBJ='+json.dumps(c["id"])+';window.SUBJ_TITLE='+json.dumps(c["title"])+';</script><script src="quiz-data.js"></script><script src="quizgen-data.js"></script><script src="quiztag-data.js"></script><script src="feat.js"></script>')
    open(c["id"]+".html","w").write(page(c["title"],body,BI_CSS if c.get("overview_en") else ""))
print(os.listdir("."))

# ---- search data for the ask page ----
data=[]
for f in sorted(glob.glob("content*.json")):
    c=json.load(open(f))
    for i,l in enumerate(c["lectures"]):
        if "قيد الإعداد" in l["s"]: continue
        data.append({"s":c["id"],"st":c["title"],"i":i,"n":l["n"],"t":l["t"],"x":l["s"]+" "+" ".join(l["pts"])})
open("search-data.js","w").write("window.SDATA="+json.dumps(data,ensure_ascii=False)+";")

ASKJS='<script src="search-data.js"></script><script src="ask.js"></script>'

opts="".join(f'<option value="{sid}">{H(name)}</option>' for sid,name,ic,cnt in subjects)
askbody=('<div class="wrap"><a class="back" href="index.html">› كل المواد</a>'
 '<header class="top" style="padding-top:10px"><span class="badge">اسأل في المادة</span><h1>اسأل في أي مادة</h1>'
 '<p class="lead">اختار المادة واكتب سؤالك، والجواب هيجيلك من تلخيص المحاضرات مع اسم المحاضرة اللي الكلام جاي منها.</p></header>'
 f'<div class="askbox"><select id="sub"><option value="all">كل المواد</option>{opts}</select>'
 '<textarea id="q" rows="3" placeholder="اكتب سؤالك هنا... مثال: يعني إيه مرونة الطلب؟"></textarea>'
 '<button onclick="ask()">اسأل</button></div><div id="out"></div>'
 '<p class="lead" style="margin-top:18px;font-size:13px">الجواب بيتجاب من التلخيص نفسه على جهازك، من غير أي خدمة برة الموقع.</p></div>'+ASKJS)
open("ask.html","w").write(page("اسأل في المادة",askbody))
print("ask ok")

# ---- mistakes page ----
mkbody=('<div class="wrap"><a class="back" href="index.html">› كل المواد</a>'
 '<header class="top" style="padding-top:10px"><span class="badge">أخطائي</span><h1>صفحة أخطائي</h1>'
 '<p class="lead">كل سؤال غلطت فيه في الكويز بيتسجل هنا لوحده، وانت تشيل اللي خلصت منه. متسجل على جهازك انت بس، مش على السيرفر ومحدش بيشوفه غيرك.</p></header>'
 '<div class="mktop"><span class="mc" id="mkcount"></span><button class="x" onclick="clearWrong()">امسح الكل</button></div>'
 '<div id="mkout"></div></div><script src="mistakes.js"></script>')
open("mistakes.html","w").write(page("أخطائي",mkbody))
print("mistakes ok")

# ---- notes index data + page ----
ndata=[]
for f in sorted(glob.glob("content*.json")):
    c=json.load(open(f))
    ndata.append({"id":c["id"],"title":c["title"],"lec":[{"n":i+1,"t":l["t"],"k":l["n"]} for i,l in enumerate(c["lectures"])]})
open("notes-data.js","w").write("window.NDATA="+json.dumps(ndata,ensure_ascii=False)+";")
notesbody=('<div class="wrap"><a class="back" href="index.html">› كل المواد</a>'
 '<header class="top" style="padding-top:10px"><span class="badge">ملاحظاتي</span><h1>ملاحظاتي</h1>'
 '<p class="lead">كل اللي كتبته في صناديق الملاحظات في مكان واحد، وتقدر تعدّل أو تشيل من هنا. متسجل على جهازك انت بس ومش مرفوع على السيرفر.</p></header>'
 '<div class="mktop"><span class="mc" id="ntcount"></span></div><div id="ntout"></div></div>'
 '<script src="notes-data.js"></script><script src="notes.js"></script>')
open("notes.html","w").write(page("ملاحظاتي",notesbody))
print("notes ok")

# ---- generated quiz bank (from lecture content) ----
_QG={}
for _sid in ["business","law","economics","english","accounting"]:
    _p="qgen_%s.json"%_sid
    if os.path.exists(_p):
        _QG[_sid]=json.load(open(_p))
open("quizgen-data.js","w").write("window.QGEN="+json.dumps(_QG,ensure_ascii=False)+";")
print("quizgen:", {k:len(v) for k,v in _QG.items()})

# ---- tag bank questions to the lecture they belong to ----
import re as _re
_STOP=set("""من في على إلى عن مع هذا هذه اللي اللي إن أن ما هو هي ده دي كان كانت يكون تكون أو ولا مش بي با با في كل بعد قبل بين عند قد لقد ثم لكن زي كده هنا هناك فيه فيها منه منها عليه عليها اللي اللي""".split())
def _toks(t):
    out=set()
    for w in _re.split(r"[^\w\u0600-\u06FF]+", str(t).lower()):
        lat=w.isascii()
        if lat:
            if len(w)<2: continue
            if w.endswith("s") and len(w)>3: w=w[:-1]
        else:
            if len(w)<4: continue
            if w.startswith("ال") and len(w)>5: w=w[2:]
        if w in _STOP: continue
        out.add(w)
    return out
_Q={}
try:
    _Q=json.loads(open("quiz-data.js").read().split("=",1)[1].rstrip().rstrip(";"))
except Exception:
    _Q={}
_CT={}
for _f in sorted(glob.glob("content*.json")):
    _c=json.load(open(_f))
    _CT[_c["id"]]=_c
_QT={}
for _sid,_items in _Q.items():
    _c=_CT.get(_sid)
    if not _c or not _items: continue
    _rev=set(i+1 for i,l in enumerate(_c["lectures"]) if ("مراجعة" in l["t"] or "Revision" in l["t"]))
    _lec=[_toks(" ".join([l["t"],l["s"]," ".join(l["pts"])])) for l in _c["lectures"]]
    _tags={}
    for _i,_it in enumerate(_items):
        _qt=_toks(str(_it.get("q",""))+" "+str(_it.get("a","")))
        scores=[]
        for _j,_lt in enumerate(_lec):
            sh=_qt & _lt
            scores.append((len(sh), _j+1, any(x.isascii() and len(x)>=4 for x in sh)))
        scores.sort(reverse=True)
        best,bi,blat=scores[0]
        second=scores[1][0] if len(scores)>1 else 0
        if bi in _rev: bi=0
        if bi and (best>=4 and best>=1.5*second or (blat and best>=2 and best>=1.5*second)): _tags[str(_i)]=bi
    _QT[_sid]=_tags
open("quiztag-data.js","w").write("window.QTAG="+json.dumps(_QT,ensure_ascii=False)+";")
print("qtags:", {k:len(v) for k,v in _QT.items()}, "of", {k:len(v) for k,v in _Q.items()})
_qc=""
for sid,name,ic,cnt in subjects:
    _n=len(_Q.get(sid) or [])+len(_QG.get(sid) or [])
    if _n:
        _qc+=f'<a class="sub" href="{sid}.html#quiz"><div class="ic">كويز</div><div><b>{H(name)}</b><small>{_n} سؤال متاح · اختار من ٥ لـ ٣٠ سؤال</small></div><span class="go">‹</span></a>'
    else:
        _qc+=f'<div class="sub soon"><div class="ic">كويز</div><div><b>{H(name)}</b><small>مفيش أسئلة كفاية للمادة دي</small></div><span class="go">مش متاح</span></div>'
quizzesbody=('<div class="wrap"><a class="back" href="index.html">› كل المواد</a>'
 '<header class="top" style="padding-top:10px"><span class="badge">الكويزات</span><h1>الكويزات</h1>'
 '<p class="lead">اختار المادة، وحدد عدد الأسئلة من ٥ لـ ٣٠ ومستوى الصعوبة، والأسئلة بتتسحب عشوائية من بنك أسئلة الميدتيرم. لو المستوى اللي اخترته مش فيه أسئلة كفاية، الكويز هيقولك المتاح بدل ما يكرر. والنتيجة تطلعلك في الآخر، وأي سؤال تغلط فيه بيتسجل في «أخطائي».</p></header>'
 '<main class="grid">'+_qc+'</main>'
 '<div class="ov"><h2>أخطائي</h2><p>كل سؤال غلطت فيه بيتجمع في صفحة واحدة تراجعه وتشيل منه اللي خلصت منه.</p><a class="fl" href="mistakes.html">افتح صفحة أخطائي</a></div></div>')
open("quizzes.html","w").write(page("الكويزات",quizzesbody))
print("quizzes ok")
