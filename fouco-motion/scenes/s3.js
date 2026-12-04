import { C, rr, bgBlue, bars, caption } from './_shared.js';
// الكشف: الرقم الكبير يعدّ تصاعدياً
MOTION.scene({
  id: 's3',
  setup(ctx) {
    const o = ctx.project.offer;
    this.nP = o.priceSpoken.trim().split(/\s+/).length;
    const nDig = String(o.price).length; this.size = Math.min(470, 900 / (nDig * .62)); this.adv = this.size * .62;
  },
  draw(t, lt, ctx) {
    const { X, at } = ctx, o = ctx.project.offer;
    bgBlue(ctx, t, lt);
    bars(ctx, t, { color: C.white, alpha: .1, x: 560, y: 380, scale: 1.2, k: at(lt, 0, .7, 'expoOut') });
    const w0 = ctx.wordTime('l3', 0), wU = ctx.wordTime('l3', this.nP), wP = ctx.wordTime('l3', this.nP + 1);
    const a = w0.s - .1, b = Math.max(wU.s, a + .7);
    const prog = at(t, a, b, 'cubicOut'), v = Math.round(o.price * prog);
    const s = String(o.price), shown = String(v).padStart(s.length, ' ');
    const cy = 980, kIn = at(lt, 0, .3, 'expoOut');
    // حلقات صدمة عند الوصول للرقم
    const hit = b - .05, kk = (t - hit) / .9;
    if (kk > 0 && kk < 1) {
      X.save(); X.lineWidth = 6; for (let r = 0; r < 3; r++) { const q = Math.max(0, Math.min(1, kk - r * .12)); X.strokeStyle = `rgba(255,255,255,${.5 * (1 - q)})`; X.beginPath(); X.arc(540, cy - 150, 200 + q * 520, 0, 6.2832); X.stroke(); } X.restore();
    }
    const pulse = 1 + (kk > 0 && kk < .35 ? .05 * Math.sin(kk / .35 * 3.1416) : 0);
    X.save(); X.translate(540, cy); X.scale(pulse, pulse); X.translate(-540, -cy); X.globalAlpha *= kIn;
    for (let i = 0; i < s.length; i++) {
      const ch = shown[i]; if (ch === ' ') continue;
      const cx = 540 + (s.length / 2 - i - .5) * this.adv * -1 * -1;   // ترتيب الأرقام يسار ← يمين (غربي)
      ctx.text(X, ch, 540 - (s.length - 1) * this.adv / 2 + i * this.adv, cy, { family: 'Cairo', weight: 900, size: this.size, color: C.white, dir: 'ltr' });
    }
    X.restore();
    // الوحدة
    const ku = at(t, wU.s - .05, wU.s + .35, 'expoOut');
    ctx.text(X, o.unit, 540, cy + 190, { family: 'Cairo', weight: 900, size: 170, color: C.white, alpha: ku });
    const kp = at(t, wP.s - .05, wP.s + .35, 'expoOut');
    if (kp > 0) {
      const pw = 360, ph = 116; X.save(); X.translate(0, (1 - kp) * 40); X.globalAlpha *= kp;
      rr(X, 540 - pw / 2, cy + 250, pw, ph, 58); X.fillStyle = C.navy; X.fill();
      ctx.text(X, o.per, 540, cy + 250 + 82, { family: 'Cairo', weight: 900, size: 84, color: C.white }); X.restore();
    }
    caption(ctx, t, 'l3', 'dark');
  }
});
