/* بوسترات حالة واتساب (1080x1920) بهوية أسس المسافر وبصور حقيقية من carousel/bg.
   الاستعمال: node poster.js [posters.json] [--out مجلد] [--chrome مسار]
   الأنواع: salawat (صلاة على النبي)، offer (عرض)، reminder (تذكير)، tip (نصيحة).
   المنطقة الآمنة: لا نص في أول 200 بكسل ولا في آخر 270. */
let chromium; try { ({ chromium } = require('playwright-core')); } catch (e) { ({ chromium } = require('playwright')); }
const fs = require('fs'), path = require('path');
const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const file = args.find((a, i) => !a.startsWith('--') && args[i - 1] !== '--out' && args[i - 1] !== '--chrome') || path.join(__dirname, 'posters.json');
const outDir = path.resolve(opt('--out', path.join(__dirname, 'out')));
const cfg = JSON.parse(fs.readFileSync(file, 'utf8'));
const kit = path.join(__dirname, '..');
const theme = JSON.parse(fs.readFileSync(path.join(kit, 'theme.json'), 'utf8'));
const chrome = [opt('--chrome', ''), process.env.CHROME_PATH || '', 'C:/Program Files/Google/Chrome/Application/chrome.exe',
  'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', '/opt/pw-browsers/chromium'].filter(Boolean).find(p => fs.existsSync(p));
if (!chrome) { console.error('ما لقيت كروم. مرّر --chrome'); process.exit(1); }
const b64 = f => fs.readFileSync(path.join(kit, f)).toString('base64');
const font = (w, f) => `@font-face{font-family:C;font-weight:${w};src:url(data:font/ttf;base64,${b64('fonts/' + f)})}`;
const logo = 'data:image/png;base64,' + b64('logos/logo-horizontal-white.png');
const css = `${font(500,'Cairo-500.ttf')}${font(700,'Cairo-700.ttf')}${font(900,'Cairo-900.ttf')}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1920px;overflow:hidden;font-family:C,sans-serif;direction:rtl;color:#fff;position:relative;background:${theme.bg}}
.photo{position:absolute;inset:0;background-size:cover}
.tint{position:absolute;inset:0;background:linear-gradient(180deg,rgba(31,36,73,.80) 0%,rgba(31,36,73,.58) 40%,rgba(31,36,73,.78) 75%,rgba(22,26,56,.94) 100%)}
.logo{position:absolute;left:0;right:0;top:215px;text-align:center}.logo img{width:380px}
.tag{position:absolute;left:0;right:0;top:470px;display:flex;justify-content:center}
.tag span{background:${theme.acc};font-weight:900;font-size:52px;padding:6px 54px;border-radius:50px;line-height:1.5}
.main{position:absolute;left:70px;right:70px;top:620px;text-align:center}
h1{font-weight:900;font-size:112px;line-height:1.45}
mark{background:${theme.acc};color:#fff;border-radius:28px;padding:0 26px;white-space:nowrap}
.sub{margin-top:34px;font-weight:700;font-size:58px;line-height:1.55;color:#DDE2F7}
.card{background:#fff;color:${theme.bg};border-radius:56px;padding:56px 40px;box-shadow:0 24px 60px rgba(0,0,0,.35)}
.card h1{color:${theme.acc};font-size:118px}
.chips{margin-top:44px;display:flex;flex-direction:column;gap:22px;align-items:center}
.chip{background:rgba(255,255,255,.14);border:2px solid rgba(255,255,255,.35);border-radius:50px;padding:10px 44px;font-weight:700;font-size:46px}
.hotel{margin-top:40px;font-weight:700;font-size:50px;color:#B5D4FF}
.until{margin-top:30px;display:inline-block;background:#fff;color:${theme.bg};border-radius:44px;padding:8px 48px;font-weight:900;font-size:54px}
.foot{position:absolute;left:0;right:0;bottom:300px;display:flex;justify-content:center}
.foot div{background:rgba(255,255,255,.1);border:2px solid rgba(255,255,255,.3);border-radius:60px;padding:14px 48px;font-weight:700;font-size:44px}
.foot .wa{display:inline-block;direction:ltr;unicode-bidi:isolate;font-size:50px}`;
const body = p => {
  const sub = p.sub ? `<div class=sub>${p.sub}</div>` : '';
  let main;
  if (p.kind === 'salawat') main = `<div class=card><h1>${p.h}</h1></div>${sub}`;
  else if (p.kind === 'offer') main = `<h1>${p.h}</h1>${sub}<div class=chips>${(p.chips||[]).map(c => `<div class=chip>${c}</div>`).join('')}</div><div class=hotel>${p.hotel||''}</div>${p.until ? `<div class=until>${p.until}</div>` : ''}`;
  else main = `<h1${p.fs ? ` style="font-size:${p.fs}px"` : ""}>${p.h}</h1>${sub}`;
  const foot = p.foot === 'wa' ? `<div class="foot"><div>راسلنا على الواتساب<br><span class=wa>${cfg.whatsapp}</span></div></div>` : `<div class=foot><div style="direction:ltr">${cfg.handle}</div></div>`;
  return `<div class=photo style="background-image:url(data:image/jpeg;base64,${fs.readFileSync(path.join(__dirname,'..','carousel','bg',p.photo)).toString('base64')});background-position:${p.pos||'center'}"></div><div class=tint></div>
<div class=logo><img src="${logo}"></div><div class=tag><span>${p.tag}</span></div><div class=main>${main}</div>${foot}`;
};
(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const br = await chromium.launch({ executablePath: chrome, args: ['--no-sandbox'] });
  const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const p of cfg.posters) {
    await pg.setContent(`<html><head><meta charset=utf-8><style>${css}</style></head><body>${body(p)}</body></html>`);
    await pg.evaluate(() => document.fonts.ready);
    const f = path.join(outDir, `status-${p.id}.png`); await pg.screenshot({ path: f }); console.log(f);
  }
  await br.close();
})();
