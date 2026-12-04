import { C, rr, bgNavy, bars, caption, badge } from './_shared.js';
// الختام: كرت زجاجي بنفس إعلان فوكو — الشعار، للحجز والاستفسار، الواتساب، الرابط في البايو
MOTION.scene({
  id: 's7',
  setup(ctx) { },
  draw(t, lt, ctx) {
    const { X, at } = ctx, o = ctx.project.offer, sp = ctx.lineSpan('l8');
    bgNavy(ctx, t, lt);
    bars(ctx, t, { color: C.blue, alpha: .2, x: 560, y: 520, scale: 1.3, k: at(lt, 0, .8, 'expoOut') });
    const kc = at(lt, 0, .6, 'expoOut'), cw = 840, ch = 880, cx = 540, cy = 800;
    // لوح زجاجي
    X.save(); X.globalAlpha *= kc; X.translate(cx, cy); X.scale(.94 + .06 * kc, .94 + .06 * kc); X.translate(-cx, -cy + (1 - kc) * 50);
    X.shadowColor = 'rgba(0,0,0,.35)'; X.shadowBlur = 60; X.shadowOffsetY = 24;
    rr(X, cx - cw / 2, cy - ch / 2, cw, ch, 64); X.fillStyle = 'rgba(255,255,255,.12)'; X.fill(); X.shadowColor = 'transparent';
    const g = X.createLinearGradient(0, cy - ch / 2, 0, cy + ch / 2); g.addColorStop(0, 'rgba(255,255,255,.16)'); g.addColorStop(.5, 'rgba(255,255,255,0)');
    rr(X, cx - cw / 2, cy - ch / 2, cw, ch, 64); X.fillStyle = g; X.fill();
    X.lineWidth = 3; X.strokeStyle = 'rgba(255,255,255,.32)'; X.stroke();
    // مربع الشعار
    const kl = at(lt, .15, .65, 'expoOut'), ts = 240, ty = cy - ch / 2 + 56;
    X.save(); X.globalAlpha *= kl; rr(X, cx - ts / 2, ty - (1 - kl) * 30, ts, ts, 56); X.fillStyle = C.white; X.fill();
    const im = ctx.img('logoColor'); if (im) { const lh = ts * .82, lw = lh * (im.width / im.height); X.drawImage(im, cx - lw / 2, ty - (1 - kl) * 30 + (ts - lh) / 2, lw, lh); }
    X.restore();
    // للحجز والاستفسار
    const w0 = ctx.wordTime('l8', 0), k1 = at(t, w0.s - .05, w0.s + .4, 'expoOut');
    ctx.text(X, o.cta, cx, ty + ts + 130 + (1 - k1) * 40, { family: 'Cairo', weight: 900, size: 84, color: C.white, alpha: k1, maxWidth: 740 });
    X.fillStyle = 'rgba(255,255,255,.3)'; rr(X, cx - 300 * k1, ty + ts + 170, 600 * k1, 4, 2); X.fill();
    // الواتساب
    const k2 = at(lt, .9, 1.4, 'expoOut'), yw = ty + ts + 290;
    X.save(); X.globalAlpha *= k2; X.translate((1 - k2) * -60, 0);
    const wx = cx + 310, wy = yw - 20;
    X.beginPath(); X.arc(wx, wy, 40, 0, 6.2832); X.fillStyle = C.white; X.fill();
    X.beginPath(); X.moveTo(wx - 34, wy + 30); X.lineTo(wx - 44, wy + 52); X.lineTo(wx - 14, wy + 40); X.closePath(); X.fill();
    X.lineWidth = 9; X.lineCap = 'round'; X.strokeStyle = C.navy; X.beginPath(); X.arc(wx + 2, wy - 2, 15, 2.2, 5.0); X.stroke();
    ctx.text(X, o.whatsapp, cx - 40, yw + 2, { family: 'Cairo', weight: 800, size: 64, color: C.white, dir: 'ltr' });
    X.restore();
    // شارة التاريخ داخل الكرت
    const k3 = at(lt, 1.15, 1.65, 'expoOut'), yc = yw + 90;
    X.save(); X.globalAlpha *= k3; X.translate(0, (1 - k3) * 30);
    rr(X, cx - 220, yc, 440, 80, 40); X.fillStyle = C.blue; X.fill();
    ctx.text(X, 'العرض حتى ' + o.endDate, cx, yc + 56, { family: 'Cairo', weight: 800, size: 44, color: C.white });
    ctx.text(X, o.bio, cx, yc + 160, { family: 'Cairo', weight: 800, size: 50, color: C.blueSoft });
    X.restore(); X.restore();
    caption(ctx, t, 'l8', 'dark');
  }
});
