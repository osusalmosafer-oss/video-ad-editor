// node render-frames.js <page.html> <seconds> [workers=4]  -> f/0000.jpg ... (frames are independent, so workers run in parallel)
const {chromium}=require('playwright');const path=require('path'),fs=require('fs');
const page=path.resolve(process.argv[2]),N=Math.round(+process.argv[3]*30),W=+process.argv[4]||4,out=path.join(path.dirname(page),'f');
fs.mkdirSync(out,{recursive:true});
(async()=>{const br=await chromium.launch({args:['--allow-file-access-from-files']});
await Promise.all([...Array(W).keys()].map(async w=>{const p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(e.message);process.exitCode=1});
await p.goto('file://'+page);await p.evaluate(()=>window.ready);
for(let i=w;i<N;i+=W){await p.evaluate(t=>draw(t),i/30);await p.screenshot({path:path.join(out,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:92});}}));
await br.close();})();
