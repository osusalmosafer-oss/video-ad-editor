const {chromium}=require('playwright');const fs=require('fs');const b=f=>fs.readFileSync(f).toString('base64');const A='../mja/harp/assets/';
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920}});await p.setContent(`<style>@font-face{font-family:Cairo;src:url(data:font/ttf;base64,${b('../mj/motion/fonts/Cairo-VF.ttf')});font-weight:200 1000}
body{margin:0;width:1080px;height:1920px;background:#070b20;font-family:Cairo;font-weight:900;color:#fff;direction:rtl;text-align:center;position:relative;overflow:hidden}body>*{position:absolute}
.bg{inset:0;background:url(data:image/png;base64,${b('cvbg.png')}) 50% 0/1240px auto;filter:brightness(1.05) contrast(1.08) saturate(.95)}
.b2{inset:0;background:url(data:image/png;base64,${b('cvbg.png')}) 50% 0/1240px auto;filter:blur(22px);-webkit-mask:linear-gradient(transparent 58%,#000 68%)}
.g{inset:0;background:radial-gradient(700px 760px at 50% 41%,rgba(120,185,255,.38),transparent 72%),linear-gradient(rgba(10,15,45,.35),rgba(10,15,45,.12) 25%,transparent 48%,rgba(12,17,48,.86) 66%,rgba(9,13,38,.98) 85%)}
.ph{left:0;top:0;width:1080px;transform-origin:540px 780px;transform:translateY(-78px) scale(.84);filter:brightness(1.07)}
.o{width:252px;height:300px;overflow:hidden;border:11px solid #F4F1EA;border-radius:16px;box-shadow:0 34px 70px rgba(2,5,20,.75);}.o img{position:absolute;width:352px;left:-50px;top:-68px}
.t{width:100%;top:1196px;white-space:nowrap;line-height:1.2;font-size:178px;text-shadow:0 8px 40px rgba(3,6,24,.8);letter-spacing:-2px}
.s{width:100%;top:1424px;font-size:82px;font-weight:800;color:#6FD0FF;line-height:1.3}.l{top:1715px;width:100%}</style>
<div class="bg"></div><div class="b2"></div><div class="g"></div>
<div class="o" style="left:26px;top:770px;transform:rotate(-7deg)"><img src="data:image/jpeg;base64,${b(A+'old1.jpg')}"></div><div class="o" style="right:26px;top:650px;transform:rotate(6deg)"><img src="data:image/jpeg;base64,${b(A+'old2.jpg')}"></div>
<img class="ph" src="data:image/png;base64,${b('cvphone.png')}">
<div class="t">منصة حرمين</div><div class="s">نزلت رسمياً ومجاناً</div><div class="l"><img style="height:96px" src="data:image/png;base64,${b('../mj/cover3/assets/logo.png')}"></div>`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:'cover-8-v2.png'});await br.close()})()
