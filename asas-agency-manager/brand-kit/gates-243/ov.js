const {chromium}=require('playwright');const fs=require('fs');const b=f=>fs.readFileSync(f).toString('base64');
const A=process.argv.slice(2);(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
const LG='/home/user/video-ad-editor/asas-agency-manager/brand-kit/logos/logo-vertical-on-dark.png';
await p.setContent(fs.readFileSync('ov.html','utf8').replace('FONT','data:font/ttf;base64,'+b('../mj/motion/fonts/Cairo-VF.ttf')).replaceAll('PHOTO','data:image/jpeg;base64,'+b('photo.jpg')).replace('LOGO','data:image/png;base64,'+b('../mj/cover3/assets/logo.png')).replace('CONF',fs.readFileSync('conf.json','utf8')));
await p.evaluate(()=>{seek(1);return document.fonts.ready});await p.waitForTimeout(300);
let F=[];if(A[0]=='still')F=A.slice(1).map(Number);else for(let f=+A[0];f<+A[1];f++)F.push(f);const J={};
for(const f of F){J[f]=await p.evaluate(t=>seek(t),f/60);await p.screenshot({path:`ov/${String(f).padStart(5,'0')}.png`,omitBackground:true})}
fs.writeFileSync('ov/p_'+A.join('_').slice(0,40)+'.json',JSON.stringify(J));await br.close()})()
