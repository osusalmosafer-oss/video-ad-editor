const {chromium}=require('playwright');const fs=require('fs');
const B='/home/user/video-ad-editor/asas-agency-manager/brand-kit';
const b64=f=>fs.readFileSync(f).toString('base64');
const font=w=>`@font-face{font-family:C;font-weight:${w};src:url(data:font/ttf;base64,${b64(B+'/fonts/Cairo-'+w+'.ttf')})}`;
const lv='data:image/png;base64,'+b64(B+'/logos/logo-vertical-on-dark.png');
const phone='<path fill="#2884FF" d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/>';
const globe='<g fill="none" stroke="#2884FF" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></g>';
const pin='<g fill="none" stroke="#2884FF" stroke-width="1.8" stroke-linejoin="round"><path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.6"/></g>';
const card=`<div class="card" id=card><div class=sh></div><div class=lg><img src="${lv}"></div><div class=dv></div><div class=tx><div class=tt>أسس المسافر للسفر والسياحة</div><div class=tg>حجوزات فنادق مكة بأفضل الأسعار</div>
<div class=row><svg viewBox="0 0 24 24">${phone}</svg><span class=ltr>+966 56 000 8831</span></div><div class=row><svg viewBox="0 0 24 24">${globe}</svg><span class=ltr>osusalmosafer.com.sa</span></div><div class=row><svg viewBox="0 0 24 24">${pin}</svg><span>مكة المكرمة</span></div></div></div>`;
const css=`${font(700)}${font(900)}*{margin:0;padding:0;box-sizing:border-box}
.card{width:1063px;height:591px;position:relative;overflow:hidden;direction:rtl;font-family:C;color:#fff;background:linear-gradient(135deg,#1F2449 0%,#262E66 60%,#1F2449 100%)}
.sh{position:absolute;left:-140px;top:-100px;width:240px;height:900px;background:rgba(40,132,255,.14);transform:rotate(18deg)}
.lg{position:absolute;left:0;top:0;bottom:0;width:400px;display:flex;align-items:center;justify-content:center}.lg img{width:270px}
.dv{position:absolute;left:400px;top:90px;bottom:90px;width:5px;border-radius:3px;background:#2884FF}
.tx{position:absolute;left:450px;right:60px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}
.tt{font-weight:900;font-size:39px;line-height:1.3;white-space:nowrap}.tg{font-weight:700;font-size:26px;color:#8DBBFF;margin:4px 0 14px}
.row{display:flex;align-items:center;gap:20px;margin-top:16px;font-weight:700;font-size:38px}.row svg{width:48px;height:48px;flex:none}.ltr{direction:ltr;unicode-bidi:isolate;letter-spacing:1px}`;
(async()=>{const br=await chromium.launch();let p=await br.newPage({viewport:{width:1063,height:591},deviceScaleFactor:2});
await p.setContent(`<html><head><meta charset=utf-8><style>${css}</style></head><body>${card}</body></html>`);await p.waitForTimeout(500);
await p.locator('#card').screenshot({path:'card-flat.png'});
await p.pdf({path:'business-card-90x50mm.pdf',width:'90mm',height:'50mm',scale:0.3199,printBackground:true,margin:{top:0,right:0,bottom:0,left:0}});
// photographic mockup
const img='data:image/png;base64,'+b64('card-flat.png');
p=await br.newPage({viewport:{width:1800,height:1200}});
await p.setContent(`<html><head><meta charset=utf-8><style>*{margin:0;padding:0}html,body{width:1800px;height:1200px;overflow:hidden}
.bg{position:absolute;inset:0;background:radial-gradient(ellipse 70% 60% at 42% 38%,#d9d4cc 0%,#bdb6ab 45%,#8f887d 100%)}
.wood{position:absolute;inset:0;background:repeating-linear-gradient(94deg,rgba(255,255,255,.05) 0 2px,rgba(0,0,0,.03) 2px 7px,rgba(255,255,255,.02) 7px 13px);mix-blend-mode:multiply;filter:blur(1.2px)}
.grain{position:absolute;inset:0;opacity:.28;mix-blend-mode:overlay}
.vig{position:absolute;inset:0;background:radial-gradient(ellipse 75% 70% at 50% 45%,transparent 45%,rgba(20,16,10,.55) 100%)}
.stage{position:absolute;left:0;top:0;width:1800px;height:1200px;perspective:1900px}
.cardwrap{position:absolute;left:340px;top:250px;width:1100px;height:612px;transform:rotateX(34deg) rotateZ(-9deg) rotateY(-4deg);transform-style:preserve-3d}
.sh1{position:absolute;inset:6px;border-radius:10px;background:rgba(0,0,0,.55);filter:blur(34px);transform:translate(40px,60px)}
.sh2{position:absolute;inset:2px;border-radius:10px;background:rgba(0,0,0,.6);filter:blur(7px);transform:translate(8px,12px)}
.cd{position:absolute;inset:0;border-radius:10px;overflow:hidden;box-shadow:0 0 0 1px rgba(255,255,255,.12)}
.cd img{width:100%;height:100%;display:block}
.gl{position:absolute;inset:0;background:linear-gradient(115deg,rgba(255,255,255,0) 30%,rgba(255,255,255,.22) 44%,rgba(255,255,255,0) 58%)}
.edge{position:absolute;inset:0;border-radius:10px;box-shadow:inset 0 0 0 2px rgba(255,255,255,.08),inset 0 -3px 6px rgba(0,0,0,.25)}
.blur{position:absolute;inset:0;backdrop-filter:blur(0px)}
</style></head><body><div class=bg></div><div class=wood></div>
<div class=stage><div class=cardwrap><div class=sh1></div><div class=sh2></div><div class=cd><img src="${img}"><div class=gl></div></div><div class=edge></div></div></div>
<svg class=grain width=1800 height=1200><filter id=n><feTurbulence type=fractalNoise baseFrequency=.9 numOctaves=2 stitchTiles=stitch/><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 .9 0"/></filter><rect width=100% height=100% filter=url(#n) /></svg>
<div class=vig></div></body></html>`);await p.waitForTimeout(700);
await p.screenshot({path:'card-photo.jpg',type:'jpeg',quality:93});await br.close();})();
