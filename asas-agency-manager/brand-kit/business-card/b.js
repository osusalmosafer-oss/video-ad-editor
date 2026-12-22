const {chromium}=require('playwright');const fs=require('fs');
const B='/home/user/video-ad-editor/asas-agency-manager/brand-kit';
const b64=f=>fs.readFileSync(f).toString('base64');
const font=w=>`@font-face{font-family:C;font-weight:${w};src:url(data:font/ttf;base64,${b64(B+'/fonts/Cairo-'+w+'.ttf')})}`;
const lv='data:image/png;base64,'+b64(B+'/logos/logo-vertical-on-dark.png');
const phone='<path fill="#2884FF" d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/>';
const globe='<g fill="none" stroke="#2884FF" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></g>';
const pin='<g fill="none" stroke="#2884FF" stroke-width="1.8" stroke-linejoin="round"><path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.6"/></g>';
const ph2='data:image/jpeg;base64,'+b64(__dirname+'/photo2.jpg');
const W='stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"',A='stroke="#2884FF" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"';
const ihotel=`<g ${W}><rect x="70" y="35" width="140" height="205" rx="8"/><path d="M35 240h210"/></g><g ${A}><path d="M105 80h14M161 80h14M105 122h14M161 122h14M105 164h14M161 164h14"/><path d="M125 240v-42h30v42"/></g>`;
const iplane=`<g ${W}><path d="M30 150L250 70l-30 60L140 170l20 70-30-8-30-55-60 12z"/></g><g ${A}><path d="M40 255h200" stroke-dasharray="2 16"/></g>`;
const istar=`<g ${W}><path d="M140 30l33 68 75 11-54 53 13 75-67-36-67 36 13-75-54-53 75-11z"/></g>`;
const card=`<div class="card" id=card><div class=lp><div class=lgw><img src="${lv}"></div><div class=ph></div></div><div class=dv></div><div class=tx>
<div class=nm>عبدالرحمن الحربي</div><div class=ne>Abdulrahman Alharbi</div><div class=ttl><span>مدير عام</span></div><div class=ag>أسس المسافر للسفر والسياحة</div>
<div class=sv><div><svg viewBox="0 0 280 280">${ihotel}</svg><b>حجوزات فنادق<br>مكة المكرمة</b></div><div><svg viewBox="0 0 280 280">${iplane}</svg><b>استقبال وتوديع<br>من المطار</b></div><div><svg viewBox="0 0 280 280">${istar}</svg><b>خدمة احترافية<br>وتجربة مميزة</b></div></div>
<div class=row><svg class=ci viewBox="0 0 24 24">${phone}</svg><span class=ltr>+966 56 000 8831</span></div><div class=row><svg class=ci viewBox="0 0 24 24">${globe}</svg><span class=ltr>osusalmosafer.com.sa</span></div><div class=row><svg class=ci viewBox="0 0 24 24">${pin}</svg><span>مكة المكرمة</span></div></div></div>`;
const css=`${font(700)}${font(900)}*{margin:0;padding:0;box-sizing:border-box}
.card{width:1063px;height:591px;position:relative;overflow:hidden;direction:rtl;font-family:C;color:#fff;background:linear-gradient(135deg,#1F2449 0%,#232C66 60%,#1B2050 100%)}
.card:after{content:"";position:absolute;inset:14px;border:2px solid rgba(255,255,255,.16);border-radius:12px;pointer-events:none}
.lp{position:absolute;left:0;top:0;bottom:0;width:430px;background:linear-gradient(180deg,#2884FF 0%,#1F4FC4 45%,#1F2449 100%);overflow:hidden}
.lgw{position:absolute;left:0;right:0;top:36px;display:flex;justify-content:center}.lgw img{width:215px;filter:drop-shadow(0 6px 18px rgba(10,14,60,.45))}
.ph{position:absolute;left:0;right:0;bottom:0;height:290px;background:url(${ph2}) 50% 18%/cover;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 38%);mask-image:linear-gradient(180deg,transparent 0,#000 38%)}
.dv{position:absolute;left:430px;top:0;bottom:0;width:6px;background:#2884FF}
.tx{position:absolute;left:470px;right:44px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}
.nm{font-weight:900;font-size:56px;line-height:1.15;white-space:nowrap;text-align:center}
.ne{direction:ltr;text-align:center;font-weight:700;font-size:27px;letter-spacing:1.5px;color:#7FB4FF}
.ttl{text-align:center;margin-top:8px}.ttl span{display:inline-block;background:#2884FF;border-radius:30px;padding:0 34px;font-weight:900;font-size:25px;line-height:1.55}
.ag{text-align:center;font-weight:700;font-size:28px;margin:8px 0 10px}
.sv{display:flex;border:2px solid rgba(255,255,255,.35);border-radius:18px;padding:10px 0;margin-bottom:10px;background:rgba(255,255,255,.06)}
.sv>div{flex:1;display:flex;flex-direction:column;align-items:center;gap:4px;text-align:center;border-left:2px solid rgba(255,255,255,.2)}.sv>div:last-child{border-left:0}
.sv svg{width:46px;height:46px}.sv b{font-weight:700;font-size:17px;line-height:1.25}
.row{display:flex;align-items:center;justify-content:flex-start;gap:14px;margin-top:6px;font-weight:700;font-size:28px}.row .ci{width:36px;height:36px;padding:6px;border-radius:50%;border:2px solid rgba(255,255,255,.55);background:#1F2449;flex:none}.ltr{direction:ltr;unicode-bidi:isolate;letter-spacing:1px}`;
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
