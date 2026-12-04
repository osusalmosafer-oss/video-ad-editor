import { C, rr, bgWhite, bars, person, caption } from './_shared.js';
// السعة: أيقونات أشخاص تظهر واحد واحد
MOTION.scene({
  id: 's4',
  setup(ctx) {
    const o = ctx.project.offer;
    this.L1 = ctx.text.layout(document.createElement('canvas').getContext('2d'), 'تكفي ل', { family: 'Cairo', weight: 800, size: 110 });
    this.L2 = ctx.text.layout(document.createElement('canvas').getContext('2d'), o.capacity, { family: 'Cairo', weight: 900, size: 160, maxWidth: 900, lineHeight: 1.15 });
  },
  draw(t, lt, ctx) {
    const { X, at } = ctx, o = ctx.project.offer;
    bgWhite(ctx, t, lt);
    bars(ctx, t, { color: C.blue, alpha: .09, x: 800, y: 1250, scale: 1.1, k: at(lt, 0, .7, 'expoOut') });
    const w0 = ctx.wordTime('l4', 0), w1 = ctx.wordTime('l4', 1);
    const k1 = at(t, w0.s - .05, w0.s + .32, 'expoOut');
    ctx.text(X, 'تكفي', 540, 560 + (1 - k1) * 60, { family: 'Cairo', weight: 800, size: 110, color: C.navy, alpha: k1 });
    ctx.text.drawLayout(X, this.L2, 540, 770, {
      color: C.blue,
      perWord: (i) => { const w = ctx.wordTime('l4', 1 + i); const k = at(t, w.s - .06, w.s + .34, 'expoOut'); return { clipUp: 1, dy: (1 - k) * 130, alpha: k > 0 ? 1 : 0 }; }
    });
    const n = o.capacityCount, sz = Math.min(190, 860 / n), gap = sz * 1.08, y = 1090;
    for (let i = 0; i < n; i++) {
      const s0 = w1.s + .12 + i * .14, k = at(t, s0, s0 + .34, 'expoOut'); if (k <= 0) continue;
      const cx = 540 + (n - 1) * gap / 2 - i * gap;
      X.save(); X.globalAlpha *= k; X.translate(cx, y + (1 - k) * 70);
      X.beginPath(); X.arc(0, 0, sz * .62, 0, 6.2832); X.fillStyle = 'rgba(40,132,255,.12)'; X.fill();
      person(X, 0, 0, sz * .9, i % 2 ? C.navy : C.blue); X.restore();
    }
    caption(ctx, t, 'l4', 'light');
  }
});
