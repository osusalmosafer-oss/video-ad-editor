const {chromium}=require('playwright');
(async()=>{const br=await chromium.launch({args:['--allow-file-access-from-files']});const p=await br.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/index.html');await p.evaluate(()=>window.ready);
const a=+process.argv[2]||0,b=+process.argv[3]||1080;for(let i=a;i<b;i++){await p.evaluate(t=>draw(t),i/30);await p.screenshot({path:'f/'+String(i).padStart(4,'0')+'.jpg',type:'jpeg',quality:92});}
await br.close();console.log('done');})();
