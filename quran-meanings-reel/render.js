// usage: node render.js <outDir> <fps> [t1,t2,...|all] [startFrame endFrame]
const {chromium}=require('playwright');const http=require('http');const fs=require('fs');const path=require('path');
const out=process.argv[2],fps=+process.argv[3]||30,mode=process.argv[4]||'all';
const DUR=32;
fs.mkdirSync(out,{recursive:true});
const root=path.join(__dirname,'web');
const srv=http.createServer((q,r)=>{let p=path.join(root,decodeURIComponent(q.url.split('?')[0]));if(p.endsWith('/'))p+='index.html';
  fs.readFile(p,(e,d)=>{if(e){r.writeHead(404);r.end();return}const ext=path.extname(p);
  r.writeHead(200,{'content-type':{'.html':'text/html','.js':'text/javascript','.ttf':'font/ttf','.woff2':'font/woff2'}[ext]||'application/octet-stream'});r.end(d)})}).listen(0,async()=>{
  const port=srv.address().port;
  const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox']});
  const pg=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
  pg.on('pageerror',e=>console.log('PAGEERR',e.message));pg.on('console',m=>{if(m.type()==='error')console.log('CONSOLE',m.text())});
  await pg.goto(`http://localhost:${port}/index.html`);await pg.waitForFunction('window.READY===true',null,{timeout:60000});
  await pg.evaluate('document.fonts.ready');
  let frames=[];
  if(mode==='all'){const a=+process.argv[5]||0,z=+process.argv[6]||Math.round(DUR*fps);for(let i=a;i<z;i++)frames.push(i)}
  else frames=mode.split(',').map(x=>({t:+x}));
  for(const f of frames){const t=typeof f==='number'?f/fps:f.t;
    await pg.evaluate(t=>window.setT(t),t);
    const name=typeof f==='number'?`f_${String(f).padStart(5,'0')}.jpg`:`p_${t.toFixed(2)}.jpg`;
    await pg.screenshot({path:path.join(out,name),type:'jpeg',quality:93});}
  await b.close();srv.close();});
