import { C, rr, bgWhite, bars, caption, badge } from './_shared.js';
// اسم الفندق (بعد الهوك) ثم تظهر الشارة وتثبت أعلى اليمين
MOTION.scene({
  id: 's6',
  setup(ctx) {
    this.L = ctx.text.layout(document.createElement('canvas').getContext('2d'), ctx.project.offer.hotel, { family: 'Cairo', weight: 900, size: 200, maxWidth: 900, lineHeight: 1.12 });
  },
  draw(t, lt, ctx) {
    const { X, at } = ctx, sp = ctx.lineSpan('l6');
    bgWhite(ctx, t, lt);
    // حلقات تتمدد خلف الاسم
    for (let r = 0; r < 3; r++) { const q = at(lt, .05 + r * .12, 1.1 + r * .12, 'expoOut'); X.save(); X.strokeStyle = `rgba(40,132,255,${.22 * (1 - q * .4)})`; X.lineWidth = 5; X.beginPath(); X.arc(540, 830, 160 + q * (260 + r * 150), 0, 6.2832); X.stroke(); X.restore(); }
    bars(ctx, t, { color: C.blue, alpha: .1, x: 700, y: 1250, scale: 1.1, k: at(lt, 0, .7, 'expoOut') });
    const y0 = 790;
    ctx.text.drawLayout(X, this.L, 540, y0, {
      color: C.navy,
      perWord: (i) => { const w = ctx.wordTime('l6', i); const k = at(t, w.s - .07, w.s + .32, 'expoOut'); return { clipUp: 1, dy: (1 - k) * 140, alpha: k > 0 ? 1 : 0, color: i === this.L.words.length - 1 ? C.blue : C.navy }; }
    });
    ctx.drawPath(X, [[250, y0 + this.L.height + 60], [540, y0 + this.L.height + 78], [830, y0 + this.L.height + 56]], at(t, sp.s + .35, sp.s + .85, 'cubicOut'), { width: 16, color: C.blue, cap: 'round' });
    badge(ctx, t, sp.e + .15);
    caption(ctx, t, 'l6', 'light');
  }
});
