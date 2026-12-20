const {chromium}=require('playwright');const fs=require('fs');
(async()=>{
const args=process.argv.slice(2);const scale=+(args[0]||1);const only=args[1]?args[1].split(',').map(Number):null;
const b=await chromium.launch({args:['--no-sandbox']});
const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:scale});
await p.goto('file://'+__dirname+'/index.html');await p.evaluate(()=>document.fonts.ready);
const FPS=60,DUR=20;fs.mkdirSync(__dirname+'/frames',{recursive:true});
if(only){for(const t of only){await p.evaluate(t=>setT(t),t);await p.screenshot({path:`${__dirname}/frames/p_${t}.png`})};await b.close();return}
const N=FPS*DUR;
for(let i=0;i<N;i++){await p.evaluate(t=>setT(t),i/FPS);await p.screenshot({path:`${__dirname}/frames/f${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:92});if(i%120==0)console.log(i)}
await b.close()})();
