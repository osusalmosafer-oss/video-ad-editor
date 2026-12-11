const {chromium}=require('playwright');const fs=require('fs');
const B='/home/user/video-ad-editor/asas-agency-manager/brand-kit',S=__dirname;
const b64=f=>fs.readFileSync(f).toString('base64');
const W='stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"';
const A='stroke="#2884FF" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"';
const icons={
book:`<g ${W}><rect x="40" y="55" width="200" height="185" rx="18"/><path d="M40 110h200M95 35v38M185 35v38"/></g><g ${A}><path d="M100 172l30 30 55-62"/></g>`,
offers:`<g ${W}><rect x="30" y="65" width="220" height="150" rx="20"/><path d="M30 110h220"/></g><g ${A}><path d="M70 170h60M70 195h35"/><circle cx="198" cy="172" r="20"/></g>`,
hotels:`<g ${W}><rect x="70" y="35" width="140" height="205" rx="8"/><path d="M35 240h210"/></g><g ${A}><path d="M105 80h14M161 80h14M105 122h14M161 122h14M105 164h14M161 164h14"/><path d="M125 240v-42h30v42"/></g>`,
distance:`<g ${W}><path d="M140 30a52 52 0 0 1 52 52c0 42-52 98-52 98S88 124 88 82a52 52 0 0 1 52-52z"/></g><g ${A}><circle cx="140" cy="82" r="18"/><path d="M30 245c50-26 92 6 140-14s62-12 80-4" stroke-dasharray="1 20"/></g>`,
haram:`<g ${W}><path d="M60 100h160v135H60z"/><path d="M60 100l16-26h128l16 26"/></g><g ${A}><path d="M60 142h160"/><path d="M118 235v-50a22 22 0 0 1 44 0v50"/></g>`,
places:`<g ${W}><path d="M62 125h118v50a46 46 0 0 1-46 46h-26a46 46 0 0 1-46-46z"/><path d="M180 140h18a22 22 0 0 1 0 44h-18"/><path d="M92 85v22M121 70v37M150 85v22"/></g><g ${A}><path d="M228 28a32 32 0 0 1 32 32c0 26-32 58-32 58s-32-32-32-58a32 32 0 0 1 32-32z" transform="translate(-30 -2) scale(.82)"/><circle cx="198.6" cy="46" r="8"/></g>`,
questions:`<g ${W}><path d="M50 50h180a16 16 0 0 1 16 16v118a16 16 0 0 1-16 16H128l-48 42v-42H50a16 16 0 0 1-16-16V66a16 16 0 0 1 16-16z"/></g><g ${A}><path d="M112 108a28 28 0 1 1 38 26c-9 4-10 11-10 20"/><path d="M140 182h.5"/></g>`};
const items=[['book','احجز معنا','50% 50%'],['offers','العروض','50% 30%'],['hotels','الفنادق','50% 55%'],['distance','المسافة','50% 60%'],['haram','الحرم','50% 35%'],['places','الأماكن','50% 40%'],['questions','أسئلتكم','50% 55%']];
const font=`@font-face{font-family:C;font-weight:900;src:url(data:font/ttf;base64,${b64(B+'/fonts/Cairo-900.ttf')})}`;
const page=(k,t,pos)=>`<html><head><meta charset=utf-8><style>${font}*{margin:0;padding:0}html,body{width:1080px;height:1920px;overflow:hidden;background:#1F2449}
.p{position:absolute;inset:0;background:url(data:image/jpeg;base64,${b64(S+'/ph/'+k+'.jpg')}) ${pos}/cover}
.o{position:absolute;inset:0;background:rgba(31,36,73,.74)}
.v{position:absolute;inset:0;background:radial-gradient(circle at 50% 50%,rgba(31,36,73,.55) 0,rgba(31,36,73,.35) 330px,rgba(31,36,73,0) 560px)}
.c{position:absolute;left:0;width:1080px;top:960px;transform:translateY(-50%);display:flex;flex-direction:column;align-items:center;direction:rtl;font-family:C}
.n{color:#fff;font-weight:900;font-size:136px;line-height:1.25;margin-top:6px}
.u{width:190px;height:13px;border-radius:7px;background:#2884FF;margin-top:6px}</style></head><body><div class=p></div><div class=o></div><div class=v></div>
<div class=c><svg width="360" height="360" viewBox="0 0 280 280">${icons[k]}</svg><div class=n>${t}</div><div class=u></div></div></body></html>`;
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920}});
const names={book:'highlight-book',offers:'highlight-offers',hotels:'highlight-hotels',distance:'highlight-distance',haram:'highlight-haram',places:'highlight-places',questions:'highlight-questions'};
for(const [k,t,pos] of items){await p.setContent(page(k,t,pos));await p.waitForTimeout(250);await p.screenshot({path:S+'/out/'+names[k]+'.jpg',type:'jpeg',quality:90});}
// previews
const imgs=items.map(([k])=>'data:image/jpeg;base64,'+b64(S+'/out/'+names[k]+'.jpg'));
const html1=`<body style="margin:0;background:#0f1330;display:flex;gap:24px;padding:40px;width:max-content">${imgs.map(s=>`<img src="${s}" style="width:360px;height:640px;border-radius:18px">`).join('')}</body>`;
await p.setViewportSize({width:7*360+6*24+80,height:720});await p.setContent(html1);await p.waitForTimeout(400);await p.screenshot({path:S+'/out/highlights-preview-all.jpg',type:'jpeg',quality:90});
const html2=`<body style="margin:0;background:#fff;font-family:sans-serif"><div style="display:flex;gap:28px;padding:40px;justify-content:center">${imgs.map(s=>`<div style="width:150px;height:150px;border-radius:50%;overflow:hidden;border:3px solid #ddd;background:url(${s}) center/auto 267px no-repeat;background-position:50% 50%"></div>`).join('')}</div><div style="display:flex;gap:28px;padding:10px 40px 40px;justify-content:center">${imgs.map(s=>`<div style="width:86px;height:86px;border-radius:50%;overflow:hidden;border:2px solid #ddd;background:url(${s}) 50% 50%/auto 153px no-repeat"></div>`).join('')}</div></body>`;
await p.setViewportSize({width:1500,height:400});await p.setContent(html2);await p.waitForTimeout(400);await p.screenshot({path:S+'/out/highlights-preview-circles.jpg',type:'jpeg',quality:92});
await br.close();})();
