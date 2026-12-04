// أدوات مشتركة بين المشاهد — ألوان الهوية فقط: أزرق + كحلي + أبيض (وتدرجات شفافة منها)
export const C = { navy: '#1F2449', navy2: '#2A3160', blue: '#2884FF', blueDeep: '#1C6FE0', blueSoft: '#7FB4FF', white: '#FFFFFF' };

export function rr(X, x, y, w, h, r) {
  r = Math.min(r, w / 2, h / 2);
  X.beginPath(); X.moveTo(x + r, y); X.arcTo(x + w, y, x + w, y + h, r); X.arcTo(x + w, y + h, x, y + h, r); X.arcTo(x, y + h, x, y, r); X.arcTo(x, y, x + w, y, r); X.closePath();
}

// ثلاث شرائح مائلة (من شعار أسس المسافر) كزخرفة خلفية
export function bars(ctx, t, { color = C.blue, alpha = .1, x = 540, y = 960, scale = 1, drift = 40, k = 1 } = {}) {
  const X = ctx.X; X.save(); X.globalAlpha *= alpha * k; X.fillStyle = color;
  const s = [[0, 0, 760], [-110, 150, 640], [-220, 300, 520]];
  s.forEach(([dx, dy, w], i) => {
    X.save(); X.translate(x + dx * scale + Math.sin(t * .5 + i) * drift * .3, y + dy * scale); X.rotate(-0.36); X.scale(scale, scale);
    rr(X, -w / 2, -34, w, 68, 34); X.fill(); X.restore();
  });
  X.restore();
}

export function bgNavy(ctx, t, lt) {
  const { X, W, H } = ctx;
  X.fillStyle = C.navy; X.fillRect(0, 0, W, H);
  const g = X.createRadialGradient(W * .8, H * .22, 40, W * .8, H * .22, 900); g.addColorStop(0, 'rgba(40,132,255,.30)'); g.addColorStop(1, 'rgba(40,132,255,0)');
  X.fillStyle = g; X.fillRect(0, 0, W, H);
  X.save(); X.strokeStyle = 'rgba(255,255,255,.045)'; X.lineWidth = 2;
  const off = (t * 22) % 120;
  for (let x = -120 + off; x < W + 120; x += 120) { X.beginPath(); X.moveTo(x, 0); X.lineTo(x, H); X.stroke(); }
  for (let y = -120 + off; y < H + 120; y += 120) { X.beginPath(); X.moveTo(0, y); X.lineTo(W, y); X.stroke(); }
  X.restore();
}

export function bgWhite(ctx, t, lt) {
  const { X, W, H } = ctx;
  X.fillStyle = C.white; X.fillRect(0, 0, W, H);
  X.save(); X.fillStyle = 'rgba(31,36,73,.09)';
  const off = (t * 14) % 80;
  for (let x = -80 + off; x < W + 80; x += 80) for (let y = -80 + off; y < H + 80; y += 80) { X.beginPath(); X.arc(x, y, 3, 0, 6.2832); X.fill(); }
  X.restore();
}

export function bgBlue(ctx, t, lt) {
  const { X, W, H } = ctx;
  X.fillStyle = C.blue; X.fillRect(0, 0, W, H);
  const g = X.createRadialGradient(W * .5, H * .5, 80, W * .5, H * .5, 1200); g.addColorStop(0, 'rgba(255,255,255,.14)'); g.addColorStop(1, 'rgba(31,36,73,.28)');
  X.fillStyle = g; X.fillRect(0, 0, W, H);
}

// الكابشن: نص الكلام مكتوب ومتزامن مع الصوت، كلمة كلمة
export function caption(ctx, t, lid, mode = 'dark') {
  const { X } = ctx; const sp = ctx.lineSpan(lid); if (!sp) return;
  const a = ctx.at(t, sp.s - .12, sp.s + .1, 'cubicOut') * (1 - ctx.at(t, sp.e + .55, sp.e + .8, 'cubicIn'));
  if (a <= 0) return;
  const base = mode === 'dark' ? C.white : C.navy, hot = mode === 'dark' ? C.blueSoft : C.blue;
  const L = ctx.text.layout(X, sp.text, { family: 'Cairo', weight: 800, size: 60, maxWidth: 880, lineHeight: 1.3 });
  ctx.text.drawLayout(X, L, 540, 1385, {
    perWord: (i) => {
      const w = ctx.wordTime(lid, i); const past = t >= w.s - .02; const act = t >= w.s - .02 && t < w.e + .08;
      return { alpha: a * (past ? 1 : .3), color: act ? hot : base, scale: act ? 1.06 : 1 };
    }
  });
}

export function badge(ctx, t, tStart) {
  const { X } = ctx; const o = ctx.project.offer;
  const k = ctx.at(t, tStart, tStart + .55, 'expoOut'); if (k <= 0) return;
  const w = 236, h = 276, x = ctx.W - 60 - w, y = 190 - (1 - k) * 70;
  X.save(); X.globalAlpha *= k;
  X.shadowColor = 'rgba(0,0,0,.35)'; X.shadowBlur = 34; X.shadowOffsetY = 12;
  rr(X, x, y, w, h, 34); X.fillStyle = C.navy; X.fill(); X.shadowColor = 'transparent';
  X.lineWidth = 3; X.strokeStyle = 'rgba(255,255,255,.28)'; X.stroke();
  const im = ctx.img('logoDark'); if (im) { const lh = 128, lw = lh * (im.width / im.height); X.drawImage(im, x + w / 2 - lw / 2, y + 16, lw, lh); }
  ctx.text(X, 'العرض حتى', x + w / 2, y + 190, { family: 'Cairo', weight: 700, size: 32, color: 'rgba(255,255,255,.88)' });
  rr(X, x + 28, y + 206, w - 56, 54, 27); X.fillStyle = C.blue; X.fill();
  ctx.text(X, o.endDate, x + w / 2, y + 247, { family: 'Cairo', weight: 900, size: 40, color: C.white, dir: 'ltr' });
  X.restore();
}

export function person(X, cx, cy, s, color) {
  X.save(); X.fillStyle = color;
  X.beginPath(); X.arc(cx, cy - s * .34, s * .21, 0, 6.2832); X.fill();
  X.beginPath(); X.moveTo(cx - s * .38, cy + s * .5); X.quadraticCurveTo(cx - s * .38, cy - s * .02, cx, cy - s * .02); X.quadraticCurveTo(cx + s * .38, cy - s * .02, cx + s * .38, cy + s * .5); X.closePath(); X.fill();
  X.restore();
}
