import { C, rr, bgNavy, bars, caption } from './_shared.js';
// التشويق: «جرّب تخمّن» + خانات أرقام تدور
MOTION.scene({
  id: 's2',
  setup(ctx) {
    this.L = ctx.text.layout(document.createElement('canvas').getContext('2d'), ctx.project.offer.teaser, { family: 'Cairo', weight: 900, size: 165, maxWidth: 980, lineHeight: 1.2 });
  },
  draw(t, lt, ctx) {
    const { X, at } = ctx;
    bgNavy(ctx, t, lt);
    bars(ctx, t, { color: C.blue, alpha: .16, x: 780, y: 520, scale: .9, k: at(lt, 0, .6, 'expoOut') });
    ctx.text.drawLayout(X, this.L, 540, 540, {
      color: C.white,
      perWord: (i) => { const w = ctx.wordTime('l2', i); const k = at(t, w.s - .06, w.s + .3, 'expoOut'); return { clipUp: 1, dy: (1 - k) * 130, alpha: k > 0 ? 1 : 0 }; }
    });
    ctx.drawPath(X, [[250, 612], [540, 630], [830, 608]], at(lt, .55, 1.05, 'cubicOut'), { width: 14, color: C.blue, cap: 'round' });
    // خانات تخمين: ثلاث خانات أرقام تدور
    const n = String(ctx.project.offer.price).length, cw = 230, gap = 34, tot = n * cw + (n - 1) * gap;
    const kb = at(lt, .35, .85, 'expoOut');
    for (let i = 0; i < n; i++) {
      const cx = 540 + tot / 2 - cw / 2 - i * (cw + gap), cy = 1010;
      X.save(); X.globalAlpha *= kb; X.translate(0, (1 - kb) * 60);
      rr(X, cx - cw / 2, cy - 170, cw, 340, 40); X.fillStyle = 'rgba(255,255,255,.08)'; X.fill();
      X.lineWidth = 4; X.strokeStyle = C.blue; X.stroke();
      X.save(); rr(X, cx - cw / 2, cy - 170, cw, 340, 40); X.clip();
      const step = 16, f = (t * step + i * .37) % 1, idx = Math.floor(t * step + i * .37);
      for (let r = -1; r <= 1; r++) {
        const d = Math.floor(ctx.hash01(idx - r, i, 11) * 10), yy = cy + 100 + (f + r) * 190 - 190;
        X.globalAlpha = .9 * kb * (r === 0 ? 1 : .4);
        ctx.text(X, String(d), cx, yy, { family: 'Cairo', weight: 900, size: 230, color: C.white, dir: 'ltr' });
      }
      X.restore(); X.restore();
    }
    ctx.text(X, '؟', 540, 1330, { family: 'Cairo', weight: 900, size: 120, color: C.blueSoft, alpha: at(lt, .8, 1.2) * (.7 + .3 * Math.sin(t * 6)) });
    caption(ctx, t, 'l2', 'dark');
  }
});
