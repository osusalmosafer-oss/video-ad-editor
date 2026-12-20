const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/motion_greet.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const fps=30,dur=8,n=fps*dur;fs.mkdirSync('/tmp/mf',{recursive:true});
const only=process.argv[2];
for(let i=0;i<n;i++){if(only&&+only!==i)continue;await p.evaluate(t=>setT(t),i/fps);await p.screenshot({path:`/tmp/mf/f${String(i).padStart(4,'0')}.png`});}
await b.close()})();
