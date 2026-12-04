import { C, rr, bgNavy, bars, caption } from './_shared.js';
// المميزات: بطاقة لكل ميزة + ساعة تدور (24 ساعة)
MOTION.scene({
  id: 's5',
  setup(ctx) {
    this.nW = ctx.project.offer.featuresSpoken.trim().split(/\s+/).length;
  },
  draw(t, lt, ctx) {
    const { X, at } = ctx, o = ctx.project.offer, F = o.features, n = F.length;
    bgNavy(ctx, t, lt);
    bars(ctx, t, { color: C.blue, alpha: .15, x: 300, y: 420, scale: .9, k: at(lt, 0, .6, 'expoOut') });
    const ch = 180, gap = 40, y0 = 470;
    F.forEach((f, i) => {
      const wi = Math.min(this.nW - 1, Math.round(1 + i * (this.nW - 2) / n)), w = ctx.wordTime('l5', wi);
      const k = at(t, w.s - .1, w.s + .38, 'expoOut'); if (k <= 0) return;
      const y = y0 + i * (ch + gap);
      X.save(); X.globalAlpha *= k; X.translate((1 - k) * 220, 0);
      rr(X, 100, y, 880, ch, 48); X.fillStyle = C.navy2; X.fill(); X.lineWidth = 3; X.strokeStyle = 'rgba(40,132,255,.7)'; X.stroke();
      X.beginPath(); X.arc(880, y + ch / 2, 52, 0, 6.2832); X.fillStyle = C.blue; X.fill();
      ctx.drawPath(X, [[856, y + ch / 2 + 2], [874, y + ch / 2 + 20], [906, y + ch / 2 - 18]], at(t, w.s + .1, w.s + .5, 'cubicOut'), { width: 11, color: C.white, cap: 'round' });
      ctx.text(X, f, 800, y + ch / 2 + 26, { family: 'Cairo', weight: 800, size: 68, color: C.white, align: 'right', maxWidth: 640 });
      X.restore();
    });
    // ساعة دائرية تدور: رمز «على مدار الساعة»
    const kc = at(lt, .5, 1.1, 'expoOut'), cx = 540, cy = y0 + n * (ch + gap) + 230, R = 150;
    if (kc > 0) {
      X.save(); X.globalAlpha *= kc;
      X.lineWidth = 12; X.strokeStyle = 'rgba(255,255,255,.18)'; X.beginPath(); X.arc(cx, cy, R, 0, 6.2832); X.stroke();
      const a = -1.5708 + (t * 1.2) % 6.2832; X.strokeStyle = C.blue; X.lineCap = 'round'; X.beginPath(); X.arc(cx, cy, R, a - 1.9, a); X.stroke();
      for (let i = 0; i < 24; i++) { const q = i / 24 * 6.2832 - 1.5708; X.lineWidth = i % 6 === 0 ? 8 : 4; X.strokeStyle = i % 6 === 0 ? C.white : 'rgba(255,255,255,.45)'; X.beginPath(); X.moveTo(cx + Math.cos(q) * (R - 40), cy + Math.sin(q) * (R - 40)); X.lineTo(cx + Math.cos(q) * (R - 22), cy + Math.sin(q) * (R - 22)); X.stroke(); }
      X.lineWidth = 9; X.strokeStyle = C.white; X.beginPath(); X.moveTo(cx, cy); X.lineTo(cx + Math.cos(a) * (R - 55), cy + Math.sin(a) * (R - 55)); X.stroke();
      X.beginPath(); X.arc(cx, cy, 13, 0, 6.2832); X.fillStyle = C.blue; X.fill();
      X.restore();
    }
    caption(ctx, t, 'l5', 'dark');
  }
});
