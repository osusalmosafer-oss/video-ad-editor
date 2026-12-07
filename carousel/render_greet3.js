const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/greet3.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
await (await p.$('#s0')).screenshot({path:'jumua-greet3-status.png'});await b.close()})();
