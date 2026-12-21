const {chromium}=require('playwright');const fs=require('fs');
const B='/home/user/video-ad-editor/asas-agency-manager/brand-kit';
const b64=f=>fs.readFileSync(f).toString('base64');
const font=w=>`@font-face{font-family:C;font-weight:${w};src:url(data:font/ttf;base64,${b64(B+'/fonts/Cairo-'+w+'.ttf')})}`;
const lv='data:image/png;base64,'+b64(B+'/logos/logo-vertical-on-dark.png');
const lh='data:image/png;base64,'+b64(B+'/logos/logo-horizontal-color.png');
const css=`${font(700)}${font(900)}*{margin:0;padding:0;box-sizing:border-box}html,body{background:#fff}
.card{width:1063px;height:591px;position:relative;overflow:hidden;direction:rtl;font-family:C;page-break-after:always}
.front{background:linear-gradient(135deg,#1F2449 0%,#262E66 60%,#1F2449 100%);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center}
.front .sh{position:absolute;left:-120px;top:-100px;width:260px;height:900px;background:rgba(40,132,255,.16);transform:rotate(18deg)}
.front img{width:300px;position:relative}
.front .tg{font-weight:700;font-size:34px;margin-top:22px;position:relative}
.front .ln{width:110px;height:7px;border-radius:4px;background:#2884FF;margin-top:16px;position:relative}
.back{background:#fff;color:#1F2449}
.back .bar{position:absolute;left:0;top:0;bottom:0;width:150px;background:#1F2449}
.back .bar2{position:absolute;left:150px;top:0;bottom:0;width:12px;background:#2884FF}
.back .main{position:absolute;right:70px;left:230px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}
.back img.lg{width:380px;align-self:flex-start;margin-bottom:26px}
.back .tt{font-weight:900;font-size:44px;line-height:1.3}
.back .tg{font-weight:700;font-size:28px;color:#2884FF;margin-top:6px}
.row{display:flex;align-items:center;gap:20px;margin-top:20px;font-weight:700;font-size:40px}
.row svg{width:52px;height:52px;flex:none}
.ltr{direction:ltr;unicode-bidi:isolate;letter-spacing:1px}`;
const phone='<path fill="#2884FF" d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/>';
const globe='<g fill="none" stroke="#2884FF" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></g>';
const pin='<g fill="none" stroke="#2884FF" stroke-width="1.8" stroke-linejoin="round"><path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.6"/></g>';
const html=`<html><head><meta charset=utf-8><style>${css}</style></head><body>
<div class="card front" id=f><div class=sh></div><img src="${lv}"><div class=tg>للسفر والسياحة</div><div class=ln></div></div>
<div class="card back" id=b><div class=bar></div><div class=bar2></div><div class=main><img class=lg src="${lh}"><div class=tt>أسس المسافر للسفر والسياحة</div><div class=tg>حجوزات فنادق مكة بأفضل الأسعار</div>
<div class=row><svg viewBox="0 0 24 24">${phone}</svg><span class=ltr>+966 56 000 8831</span></div>
<div class=row><svg viewBox="0 0 24 24">${globe}</svg><span class=ltr>osusalmosafer.com.sa</span></div>
<div class=row><svg viewBox="0 0 24 24">${pin}</svg><span>مكة المكرمة</span></div></div></div></body></html>`;
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:1063,height:591},deviceScaleFactor:2});await p.setContent(html);await p.waitForTimeout(500);
await p.locator('#f').screenshot({path:'card-front.png'});await p.locator('#b').screenshot({path:'card-back.png'});
await p.pdf({path:'business-card-90x50mm.pdf',width:'90mm',height:'50mm',scale:0.3199,printBackground:true,margin:{top:0,right:0,bottom:0,left:0}});await br.close();})();
