const {chromium}=require('playwright');const fs=require('fs');
const B='/home/user/video-ad-editor/asas-agency-manager/brand-kit';
const b64=f=>fs.readFileSync(f).toString('base64');
const font=w=>`@font-face{font-family:C;font-weight:${w};src:url(data:font/ttf;base64,${b64(B+'/fonts/Cairo-'+w+'.ttf')})}`;
const lv='data:image/png;base64,'+b64(B+'/logos/logo-vertical-on-dark.png');
const phone='<path fill="#2884FF" d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/>';
const globe='<g fill="none" stroke="#2884FF" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5.5" width="18" height="13" rx="2.2"/><path d="M3.5 7l8.5 6.2L20.5 7"/></g>';
const pin='<g fill="none" stroke="#2884FF" stroke-width="1.8" stroke-linejoin="round"><path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.6"/></g>';
const card=`<div class="card" id=card><div class=sh></div><div class=lg><img src="${lv}"></div><div class=dv></div><div class=tx><div class=nm>عبدالرحمن الحربي</div><div class=ne>Abdulrahman Alharbi</div><div class=tg>أسس المسافر للسفر والسياحة</div>
<div class=row><svg viewBox="0 0 24 24">${phone}</svg><span class=ltr>+966 56 000 8831</span></div><div class=row><svg viewBox="0 0 24 24">${globe}</svg><span class=ltr>Info@osusalmosafer.com.sa</span></div><div class=row><svg viewBox="0 0 24 24">${pin}</svg><span>مكة المكرمة</span></div></div></div>`;
const css=`${font(700)}${font(900)}*{margin:0;padding:0;box-sizing:border-box}
.card{width:1063px;height:591px;position:relative;overflow:hidden;direction:rtl;font-family:C;color:#fff;background:radial-gradient(ellipse 80% 120% at 25% 50%,#2B3478 0%,#1F2449 55%,#161A38 100%)}
.card:before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(135deg,rgba(255,255,255,.028) 0 1px,transparent 1px 7px)}
.card:after{content:"";position:absolute;inset:24px;border:2px solid rgba(255,255,255,.16);border-radius:6px}
.sh{position:absolute;left:-150px;top:-100px;width:230px;height:900px;background:rgba(40,132,255,.12);transform:rotate(18deg)}
.lg{position:absolute;left:0;top:0;bottom:0;width:410px;display:flex;align-items:center;justify-content:center}.lg img{width:280px;filter:drop-shadow(0 0 40px rgba(40,132,255,.45))}
.dv{position:absolute;left:410px;top:100px;bottom:100px;width:3px;background:linear-gradient(180deg,transparent,#2884FF 20%,#2884FF 80%,transparent)}
.tx{position:absolute;left:460px;right:72px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}
.nm{font-weight:900;font-size:68px;line-height:1.2;white-space:nowrap}.ne{direction:ltr;text-align:right;font-weight:700;font-size:30px;letter-spacing:2px;color:#8DBBFF}
.tg{font-weight:700;font-size:25px;margin:16px 0 14px;color:rgba(255,255,255,.72);padding-bottom:16px;border-bottom:2px solid rgba(255,255,255,.18)}
.row{display:flex;align-items:center;gap:18px;margin-top:14px;font-weight:700;font-size:33px}.row svg{width:46px;height:46px;flex:none;padding:9px;border-radius:50%;border:2px solid rgba(40,132,255,.55);background:rgba(40,132,255,.12)}.ltr{direction:ltr;unicode-bidi:isolate;letter-spacing:1.5px}`;
(async()=>{const br=await chromium.launch();let p=await br.newPage({viewport:{width:1063,height:591},deviceScaleFactor:2});
await p.setContent(`<html><head><meta charset=utf-8><style>${css}</style></head><body>${card}</body></html>`);await p.waitForTimeout(500);
await p.locator('#card').screenshot({path:'card-flat.png'});
await p.pdf({path:'business-card-90x50mm.pdf',width:'90mm',height:'50mm',scale:0.3199,printBackground:true,margin:{top:0,right:0,bottom:0,left:0}});
// photographic mockup
const img='data:image/png;base64,'+b64('card-flat.png');
p=await br.newPage({viewport:{width:1800,height:1200}});
await p.setContent(`<html><head><meta charset=utf-8><style>*{margin:0;padding:0}html,body{width:1800px;height:1200px;overflow:hidden}
.bg{position:absolute;inset:0;background:radial-gradient(ellipse 65% 55% at 42% 40%,#4a4f5e 0%,#232734 55%,#0d0f16 100%)}
.wood{position:absolute;inset:0;background:repeating-linear-gradient(112deg,rgba(255,255,255,.035) 0 1px,transparent 1px 180px);filter:blur(2px)}
.grain{position:absolute;inset:0;opacity:.28;mix-blend-mode:overlay}
.vig{position:absolute;inset:0;background:radial-gradient(ellipse 75% 70% at 50% 45%,transparent 45%,rgba(0,0,0,.7) 100%)}
.stage{position:absolute;left:0;top:0;width:1800px;height:1200px;perspective:1900px}
.cardwrap{position:absolute;left:340px;top:250px;width:1100px;height:612px;transform:rotateX(34deg) rotateZ(-9deg) rotateY(-4deg);transform-style:preserve-3d}
.sh1{position:absolute;inset:6px;border-radius:10px;background:rgba(0,0,0,.85);filter:blur(34px);transform:translate(40px,60px)}
.sh2{position:absolute;inset:2px;border-radius:10px;background:rgba(0,0,0,.9);filter:blur(7px);transform:translate(8px,12px)}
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
