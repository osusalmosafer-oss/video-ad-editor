import { C, rr, bgWhite, bars, caption } from './_shared.js';
// الهوك: كتابة فقط — بلا شعار ولا اسم فندق
MOTION.scene({
  id: 's1',
  setup(ctx) {
    const o = ctx.project.offer, X = document.createElement('canvas').getContext('2d');
    const emph = (o.hookEmphasis || '').trim();
    this.main = emph && o.hook.trim().endsWith(emph) ? o.hook.trim().slice(0, -emph.length).trim() : o.hook;
    this.emph = emph && this.main !== o.hook ? emph : '';
    this.nMain = this.main.split(/\s+/).filter(Boolean).length;
    this.LM = ctx.text.layout(X, this.main, { family: 'Cairo', weight: 900, size: 126, maxWidth: 960, lineHeight: 1.2 });
    this.LE = this.emph ? ctx.text.layout(X, this.emph, { family: 'Cairo', weight: 900, size: 126, maxWidth: 960, lineHeight: 1.2 }) : null;
  },
  draw(t, lt, ctx) {
    const { X, at } = ctx;
    bgWhite(ctx, t, lt);
    bars(ctx, t, { color: C.blue, alpha: .09, x: 300, y: 1500, scale: 1.1, k: at(lt, 0, .8, 'expoOut') });
    // خط يرسم نفسه من الفريم الأول
    const k0 = at(lt, 0, .55, 'expoOut');
    X.fillStyle = C.blue; rr(X, 540 - 90 * k0, 470, 180 * k0, 12, 6); X.fill();
    const y0 = 600;
    ctx.text.drawLayout(X, this.LM, 540, y0, {
      color: C.navy,
      perWord: (i) => { const w = ctx.wordTime('l1', i); const k = at(t, w.s - .07, w.s + .3, 'expoOut'); return { clipUp: 1, dy: (1 - k) * 120, alpha: k > 0 ? 1 : 0 }; }
    });
    if (this.LE) {
      const yE = y0 + this.LM.height + 150, bw = this.LE.width + 110, bh = 220;
      const w = ctx.wordTime('l1', this.nMain), k = at(t, w.s - .1, w.s + .38, 'expoOut');
      if (k > 0) {
        X.save(); X.beginPath(); X.rect(540 + bw / 2 - bw * k, yE - 170, bw * k, bh + 20); X.clip();
        rr(X, 540 - bw / 2, yE - 160, bw, bh, 36); X.fillStyle = C.blue; X.fill(); X.restore();
      }
      ctx.text.drawLayout(X, this.LE, 540, yE, {
        color: C.white,
        perWord: (i) => { const ww = ctx.wordTime('l1', this.nMain + i); const kk = at(t, ww.s - .05, ww.s + .3, 'expoOut'); return { reveal: kk, alpha: kk > 0 ? 1 : 0 }; }
      });
    }
    caption(ctx, t, 'l1', 'light');
  }
});
