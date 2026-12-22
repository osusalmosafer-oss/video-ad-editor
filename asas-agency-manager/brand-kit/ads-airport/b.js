const {chromium}=require('playwright');const fs=require('fs');
const B='/home/user/video-ad-editor/asas-agency-manager/brand-kit';
const b64=f=>fs.readFileSync(f).toString('base64');
const font=w=>`@font-face{font-family:C;font-weight:${w};src:url(data:font/ttf;base64,${b64(B+'/fonts/Cairo-'+w+'.ttf')})}`;
const logo='data:image/png;base64,'+b64(B+'/logos/logo-vertical-on-dark.png');
const bg='data:image/jpeg;base64,'+b64(__dirname+'/bg.jpg');
const W='stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"',A='stroke="#2884FF" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"';
const hotel=`<g ${W}><rect x="70" y="35" width="140" height="205" rx="8"/><path d="M35 240h210"/></g><g ${A}><path d="M105 80h14M161 80h14M105 122h14M161 122h14M105 164h14M161 164h14"/><path d="M125 240v-42h30v42"/></g>`;
const plane=`<g ${W}><path d="M30 150L250 70l-30 60L140 170l20 70-30-8-30-55-60 12z"/></g><g ${A}><path d="M40 255h200" stroke-dasharray="2 16"/></g>`;
const wa='<path fill="#2884FF" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.2 13.9c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.2-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.4.6-.3.4c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.8-.1 1.4z"/>';
const page=(H)=>{const tall=H>1500;return `<html><head><meta charset=utf-8><style>${font(700)}${font(900)}*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:${H}px;overflow:hidden;background:#1F2449}
.st{position:absolute;inset:0;direction:rtl;font-family:C;color:#fff;background:#1F2449 url(${bg}) 50% 0%/cover no-repeat;display:flex;flex-direction:column;align-items:center;padding:${tall?110:40}px 70px ${tall?120:34}px}
.ov{position:absolute;inset:0;background:linear-gradient(180deg,rgba(31,36,73,.30) 0%,rgba(31,36,73,.42) 38%,rgba(31,36,73,.88) 66%,rgba(31,36,73,.97) 100%)}
.in{position:relative;display:flex;flex-direction:column;align-items:center;width:100%;height:100%;justify-content:space-between}
.logo{width:${tall?260:170}px;filter:drop-shadow(0 4px 18px rgba(10,14,40,.6))}
.h1,.h2,.logo{text-shadow:0 4px 24px rgba(10,14,40,.75)}.h1{font-weight:900;font-size:${tall?132:104}px;line-height:1.15;text-align:center}
.h2{font-weight:900;font-size:${tall?84:64}px;line-height:1.2;color:#fff;text-align:center}
.pill{display:inline-block;background:#2884FF;border-radius:70px;padding:6px 70px;font-weight:900;font-size:${tall?96:70}px;line-height:1.4;margin-top:${tall?34:22}px}
.hook{display:inline-block;font-weight:700;font-size:${tall?42:36}px;color:#fff;border-bottom:4px solid #2884FF;padding-bottom:6px;margin-bottom:${tall?26:16}px}
.jr{position:relative;display:flex;justify-content:space-between;width:100%;padding:0 10px}
.jr .ln{position:absolute;top:${tall?92:68}px;left:12%;right:12%;border-top:6px dotted rgba(255,255,255,.55)}
.st1{position:relative;display:flex;flex-direction:column;align-items:center;gap:16px;width:31%;text-align:center}
.ci{position:relative;width:${tall?190:136}px;height:${tall?190:136}px;border-radius:50%;background:#1F2449;border:6px solid #2884FF;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 30px rgba(10,14,40,.5)}
.ci svg{width:${tall?118:84}px;height:${tall?118:84}px}
.ci i{position:absolute;top:-10px;right:-6px;width:54px;height:54px;border-radius:50%;background:#fff;color:#1F2449;font-style:normal;font-weight:900;font-size:36px;display:flex;align-items:center;justify-content:center}
.st1 b{font-weight:900;font-size:${tall?44:34}px;line-height:1.3;text-shadow:0 3px 14px rgba(10,14,40,.8)}
.cards{display:flex;gap:28px;width:100%}
.cd{flex:1;background:rgba(255,255,255,.1);border:2px solid rgba(255,255,255,.22);border-radius:36px;padding:${tall?34:26}px 18px;display:flex;flex-direction:column;align-items:center;gap:14px;text-align:center}
.cd svg{width:${tall?150:120}px;height:${tall?150:120}px}.cd b{font-weight:900;font-size:${tall?46:40}px;line-height:1.25}
.cta{display:flex;flex-direction:column;align-items:center;gap:16px;width:100%}
.cta .t{font-weight:900;font-size:${tall?46:36}px}
.num{display:flex;align-items:center;gap:22px;background:#fff;color:#1F2449;border-radius:80px;padding:14px 64px;font-weight:900;font-size:${tall?80:62}px;direction:ltr;box-shadow:0 10px 36px rgba(10,14,40,.5);border:6px solid #2884FF}
.num svg{width:${tall?82:72}px;height:${tall?82:72}px}
.br{font-weight:700;font-size:28px;opacity:.85}
</style></head><body><div class=st><div class=ov></div><div class=in>
<img class=logo src="${logo}">
<div style="text-align:center"><div class=hook>من لحظة وصولك إلى لحظة مغادرتك</div><div class=h1>فنادق ومواصلات</div><div class=h2>من وإلى المطار</div><div class=pill>استقبال وتوديع</div></div>
<div class=jr><div class=ln></div>
<div class=st1><div class=ci><svg viewBox="0 0 280 280">${plane}</svg><i>1</i></div><b>استقبال<br>من المطار</b></div>
<div class=st1><div class=ci><svg viewBox="0 0 280 280">${hotel}</svg><i>2</i></div><b>إقامة في<br>مكة المكرمة</b></div>
<div class=st1><div class=ci><svg viewBox="0 0 280 280" style="transform:scaleX(-1)">${plane}</svg><i>3</i></div><b>توديع<br>إلى المطار</b></div></div>
<div class=cta><div class=t>احجز الآن وراسلنا على الواتساب</div><div class=num><svg viewBox="0 0 24 24">${wa}</svg><span>+966 56 000 8831</span></div><div class=br>أسس المسافر للسفر والسياحة</div></div>
</div></div></body></html>`};
(async()=>{const br=await chromium.launch();const p=await br.newPage({deviceScaleFactor:2});
for(const [H,n] of [[1350,'ad-airport-1080x1350'],[1920,'ad-airport-1080x1920']]){await p.setViewportSize({width:1080,height:H});await p.setContent(page(H));await p.waitForTimeout(500);await p.screenshot({path:n+'.jpg',type:'jpeg',quality:92});}
await br.close();})();
