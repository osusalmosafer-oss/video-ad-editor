// Fetch and stitch real OpenStreetMap tiles around a point. Usage: node maptiles.js lat lon zoom cols rows out.png
// Politeness: identifying User-Agent, small grids only, short delay, local cache. OSM attribution required in published videos.
const fs=require('fs'),cp=require('child_process');
const [lat,lon,z,cols,rows,out]=[+process.argv[2],+process.argv[3],+process.argv[4],+process.argv[5],+process.argv[6],process.argv[7]];
const n=2**z,fx=(lon+180)/360*n,fy=(1-Math.asinh(Math.tan(lat*Math.PI/180))/Math.PI)/2*n;
const x0=Math.floor(fx)-Math.floor(cols/2),y0=Math.floor(fy)-Math.floor(rows/2);
fs.mkdirSync('tiles',{recursive:true});
(async()=>{for(let r=0;r<rows;r++)for(let c=0;c<cols;c++){const x=x0+c,y=y0+r,f=`tiles/${z}_${x}_${y}.png`;if(!fs.existsSync(f)){const res=await fetch(`https://tile.openstreetmap.org/${z}/${x}/${y}.png`,{headers:{'User-Agent':'OsusAlmosafer-VideoStudio/1.0 (info@osusalmosafer.com.sa)'}});fs.writeFileSync(f,Buffer.from(await res.arrayBuffer()));await new Promise(r=>setTimeout(r,250))}}
 const files=[];for(let r=0;r<rows;r++)for(let c=0;c<cols;c++)files.push(`tiles/${z}_${x0+c}_${y0+r}.png`);
 cp.execFileSync('montage',[...files,'-tile',`${cols}x${rows}`,'-geometry','256x256+0+0',out]);
 console.log(JSON.stringify({x0,y0,z,cols,rows,px:(fx-x0)*256,py:(fy-y0)*256,size:[cols*256,rows*256]}));})();
