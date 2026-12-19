const {chromium}=require('playwright');const fs=require('fs');
const B='/home/user/video-ad-editor/asas-agency-manager/brand-kit';
const b64=f=>fs.readFileSync(f).toString('base64');
const font=w=>`@font-face{font-family:C;font-weight:${w};src:url(data:font/ttf;base64,${b64(B+'/fonts/Cairo-'+w+'.ttf')})}`;
const logo='data:image/png;base64,'+b64(B+'/logos/logo-horizontal-on-dark.png');
const bg='data:image/jpeg;base64,'+b64(__dirname+'/bg.jpg');
const W='stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"',A='stroke="#2884FF" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"';
const ic={book:`<g ${W}><rect x="40" y="55" width="200" height="185" rx="18"/><path d="M40 110h200M95 35v38M185 35v38"/></g><g ${A}><path d="M100 172l30 30 55-62"/></g>`,
hotel:`<g ${W}><rect x="70" y="35" width="140" height="205" rx="8"/><path d="M35 240h210"/></g><g ${A}><path d="M105 80h14M161 80h14M105 122h14M161 122h14M105 164h14M161 164h14"/><path d="M125 240v-42h30v42"/></g>`,
bus:`<g ${W}><rect x="40" y="50" width="200" height="150" rx="26"/><path d="M40 115h200"/></g><g ${A}><circle cx="95" cy="225" r="16"/><circle cx="185" cy="225" r="16"/><path d="M90 85v14M140 85v14M190 85v14"/></g>`};
const items=[['book','احجز'],['hotel','فنادق مكة'],['bus','تنقّل']];
const page=()=>`<html><head><meta charset=utf-8><style>${font(700)}${font(900)}*{margin:0;padding:0;box-sizing:border-box}html,body{width:2400px;height:900px;overflow:hidden;background:#1F2449}
.st{position:absolute;inset:0;direction:rtl;font-family:C;color:#fff;background:#1F2449 url(${bg}) 50% 30%/cover no-repeat}
.ov{position:absolute;inset:0;background:linear-gradient(180deg,rgba(31,36,73,.82),rgba(31,36,73,.9))}
.c{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}
.c img{width:820px}.t{font-weight:900;font-size:84px;margin-top:20px}.u{width:220px;height:12px;border-radius:6px;background:#2884FF;margin:18px 0 38px}
.r{display:flex;gap:90px}.i{display:flex;align-items:center;gap:20px}.i svg{width:92px;height:92px;padding:14px;border-radius:50%;background:rgba(255,255,255,.1);border:3px solid rgba(255,255,255,.25)}.i span{font-weight:700;font-size:48px}
</style></head><body><div class=st><div class=ov></div><div class=c><img src="${logo}"><div class=t>حجوزات فنادق مكة بأفضل الأسعار</div><div class=u></div><div class=r>${items.map(([k,t])=>`<div class=i><svg viewBox="0 0 280 280">${ic[k]}</svg><span>${t}</span></div>`).join('')}</div></div></div></body></html>`;
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:2400,height:900}});await p.setContent(page());await p.waitForTimeout(500);await p.screenshot({path:'tiktok-cover-2400x900.jpg',type:'jpeg',quality:93});await br.close();})();
