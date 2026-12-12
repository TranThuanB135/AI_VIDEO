/* Biên đạo riêng của video "Ảnh đã lên mây, sao vẫn mất?".
   reel.js gọi SCENE.draw() mỗi khung; tiêu đề và phụ đề vẫn do reel.js lo (HTML).
   Hai nguyên tắc chuyển cảnh:
     1. cảnh mới ĐẨY cảnh cũ sang trái (không chớp trắng);
     2. tấm ảnh hoàng hôn ("ảnh của bạn") BAY từ chỗ của nó ở cảnh trước sang chỗ ở cảnh sau.
   Mọi thứ tính từ t. Tọa độ trên ảnh thật đo bằng lưới, tính theo tỉ lệ 0..1 của ảnh. */
(function () {
  const WATER = 820;                       // đường mặt hồ trên màn hình
  const PHONE = [[0.353, 0.172], [0.771, 0.173], [0.793, 0.838], [0.344, 0.841]];
  const PRINT = [[0.476, 0.158], [0.566, 0.171], [0.469, 0.373]];   // trên trái, trên phải, dưới trái
  const mix = (a, b, k) => a + (b - a) * k;
  const cue = (x, w) => rlCue(x, w, 0, 1);
  const seg = (t, from, dur) => ease(clamp((t - from) / dur));

  /* ── nét vẽ chung ── */
  function cover(g, key, x, y, w, h, r) {
    const im = photos[key];
    const s = Math.max(w / im.width, h / im.height), sw = w / s, sh = h / s;
    g.save();
    rrect(g, x, y, w, h, r || 0); g.clip();
    g.drawImage(im, (im.width - sw) / 2, (im.height - sh) / 2, sw, sh, x, y, w, h);
    g.restore();
  }

  function text(g, s, x, y, size, color, weight, align) {
    g.font = (weight || 800) + ' ' + size + 'px InterX, sans-serif';
    g.textAlign = align || 'center'; g.textBaseline = 'middle';
    g.fillStyle = color; g.fillText(s, x, y);
  }

  function pill(g, s, x, y, bg, fg, size, k) {
    if (k <= 0) return;
    g.save();
    g.globalAlpha *= clamp(k);
    g.translate(x, y); g.scale(0.85 + 0.15 * k, 0.85 + 0.15 * k);
    g.font = '800 ' + size + 'px InterX, sans-serif';
    const w = g.measureText(s).width + size * 1.4, h = size * 1.9;
    g.shadowColor = 'rgba(0,0,0,.45)'; g.shadowBlur = 24; g.shadowOffsetY = 10;
    g.fillStyle = bg; rrect(g, -w / 2, -h / 2, w, h, h / 2); g.fill();
    g.shadowColor = 'transparent';
    text(g, s, 0, 2, size, fg);
    g.restore();
  }

  function badge(g, x, y, r, mark, color, k) {        // ✕ hoặc ✓ bật ra
    if (k <= 0) return;
    g.save();
    g.translate(x, y);
    const s = k < 1 ? 0.5 + 0.7 * k - 0.2 * k * k : 1;
    g.scale(s, s); g.globalAlpha *= clamp(k * 2);
    g.fillStyle = color; g.beginPath(); g.arc(0, 0, r, 0, 7); g.fill();
    g.lineWidth = 8; g.strokeStyle = '#fff'; g.stroke();
    text(g, mark, 0, 4, r * 1.15, '#fff');
    g.restore();
  }

  /* tấm ảnh bay: c = {x, y, w, h, a, border, d (tan thành hạt), mirror} */
  function photoCard(g, c, t) {
    if (c.a <= 0.01) return;
    const one = flip => {
      g.save();
      g.globalAlpha = c.a * (flip ? 0.55 : 1);
      g.translate(c.x, flip ? 2 * WATER - c.y : c.y);
      if (flip) g.scale(1, -1);
      const b = c.border || 0;
      if (c.d > 0.02) dissolve(g, c, t);
      else {
        g.shadowColor = 'rgba(0,0,0,.55)'; g.shadowBlur = 40; g.shadowOffsetY = 18;
        if (b > 0.5) { g.fillStyle = '#fff'; rrect(g, -c.w / 2 - b, -c.h / 2 - b, c.w + 2 * b, c.h + 2 * b, 20); g.fill(); }
        g.shadowColor = 'transparent';
        cover(g, 'sunset', -c.w / 2, -c.h / 2, c.w, c.h, 12);
      }
      g.restore();
    };
    one(false);
    if (c.mirror > 0.5) one(true);
  }

  function dissolve(g, c, t) {
    const nx = 26, ny = 18, k = c.d;
    const sm = dissolve.s || (dissolve.s = document.createElement('canvas'));
    sm.width = nx; sm.height = ny;
    const s = sm.getContext('2d', { willReadFrequently: true });
    cover(s, 'sunset', 0, 0, nx, ny);
    const px = s.getImageData(0, 0, nx, ny).data;
    const A = g.globalAlpha;
    for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
      const o = (j * nx + i) * 4, a = stRand(i, j), b = stRand(j + 5, i + 9);
      const x = -c.w / 2 + (i + 0.5) * c.w / nx + (a - 0.5) * 340 * k + bob(t, 4, 6 * k, a * 6);
      const y = -c.h / 2 + (j + 0.5) * c.h / ny + (b - 0.5) * 160 * k - 220 * k * k * (0.4 + a);
      g.globalAlpha = A * clamp(1.25 - k * (0.9 + 0.5 * b));
      g.fillStyle = 'rgb(' + px[o] + ',' + px[o + 1] + ',' + px[o + 2] + ')';
      g.beginPath(); g.arc(x, y, c.w / nx * 0.68 * (1 - 0.45 * k), 0, 7); g.fill();
    }
    g.globalAlpha = A;
  }

  /* ── ảnh nền ── */
  function lakeBg(g, p, dim) {
    const im = photos.lake, h = VH * (1.42 + 0.04 * p), w = h * im.width / im.height;
    g.fillStyle = '#11161c'; g.fillRect(0, 0, VW, VH);
    g.drawImage(im, VW / 2 - w * 0.47 - 30 * p, WATER - 0.598 * h, w, h);
    rlScrim(g, dim);
  }

  function driveBg(g, p) {
    const im = photos.drive, w = 1560 + 70 * p, h = w * im.height / im.width;
    const x = VW / 2 - 0.53 * w, y = 930 - 0.5 * h;
    g.drawImage(im, 0, 0, im.width, 4, x, 0, w, y + 4);                    // kéo dài mép ảnh cho kín khung
    g.drawImage(im, 0, im.height - 4, im.width, 4, x, y + h - 4, w, VH - y - h + 4);
    g.drawImage(im, x, y, w, h);
    rlScrim(g, 0.06);
  }

  function printMap(p) {                    // ảnh in cầm trên tay: đưa tấm ảnh vào giữa vùng nhìn
    const im = photos.print, h = VH * (0.86 + 0.05 * p), w = h * im.width / im.height;
    const x = VW / 2 - 0.516 * w, y = 910 - 0.285 * h;
    return { x, y, w, h, at: (u, v) => [x + u * w, y + v * h] };
  }

  /* ── từng cảnh (không kể tấm ảnh bay) ── */
  const SCENES = {
    del(g, x, tau, t, p) {
      const map = rlPhoto(g, 'phone', [0.567, 0.5, 1.0 + 0.07 * p], 0);
      rlScrim(g, 0.05);
      const q = PHONE.map(c => map(c[0], c[1]));
      g.save();
      g.beginPath(); q.forEach((c, i) => i ? g.lineTo(c[0], c[1]) : g.moveTo(c[0], c[1])); g.closePath(); g.clip();
      g.fillStyle = '#12151b'; g.fillRect(0, 0, VW, VH);
      text(g, 'Thư viện ảnh', 540, 560, 30, '#aab4c5', 600);
      const tap = cue(x, 'cho') + 0.15, hit = clamp((t - tap) / 0.35);
      g.fillStyle = '#232936'; rrect(g, 330, 990, 420, 100, 50); g.fill();
      text(g, '🗑  Xóa', 540, 1042, 40, t > tap ? '#ff6b57' : '#fff');
      if (hit > 0 && hit < 1) {
        g.strokeStyle = 'rgba(255,107,87,' + (1 - hit) + ')'; g.lineWidth = 12;
        g.beginPath(); g.arc(540, 1040, 30 + 130 * hit, 0, 7); g.stroke();
      }
      g.restore();
      const m = seg(t, cue(x, 'mây') - 0.1, 0.3);
      pill(g, '☁  Trên mây vẫn còn ✓', 540, 780, '#fff', '#0b1220', 40, m);
    },

    cloud(g, x, tau, t, p) {
      rlPhoto(g, 'clouds', [0.5, 0.45, 1.0 + 0.1 * p], 0);
      rlScrim(g, 0.14);
      const gone = cue(x, 'biến'), k = seg(t, gone, 0.9);
      photoCard(g, { x: 540, y: 975, w: 290, h: 205, border: 9, a: seg(tau, 0.25, 0.3), d: k }, t);
      g.strokeStyle = 'rgba(255,255,255,.85)'; g.lineWidth = 6; g.setLineDash([4, 18]);
      g.lineDashOffset = -t * 60; g.beginPath(); g.moveTo(540, 880); g.lineTo(540, 855); g.stroke(); g.setLineDash([]);
      pill(g, '☁ TRÊN MÂY', 230, 600, '#fff', '#0b1220', 30, seg(tau, 0.3, 0.3));
      pill(g, '📱 TRONG MÁY', 230, 950, '#fff', '#0b1220', 30, seg(tau, 0.4, 0.3));
      badge(g, 800, 715, 58, '✕', '#e8452f', seg(t, gone + 0.35, 0.3));
      badge(g, 755, 975, 48, '✕', '#e8452f', seg(t, gone + 0.35, 0.3));
    },

    devices(g, x, tau, t, p) {
      rlPhoto(g, 'desk', [0.45, 0.45, 1.05 + 0.1 * p], 0);
      rlScrim(g, 0.52);
      const dev = (cx, cy, w, h, name, off, delay, laptop) => {
        const inn = seg(tau, delay, 0.35);
        if (inn <= 0) return;
        g.save();
        g.globalAlpha = inn; g.translate(0, (1 - inn) * 70);
        g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 30; g.shadowOffsetY = 14;
        g.fillStyle = '#0d0f14'; rrect(g, cx - w / 2, cy - h / 2, w, h, 26); g.fill();
        g.shadowColor = 'transparent';
        cover(g, 'sunset', cx - w / 2 + 12, cy - h / 2 + 12, w - 24, h - 24, 16);
        g.strokeStyle = '#c9d1dd'; g.lineWidth = 4; rrect(g, cx - w / 2, cy - h / 2, w, h, 26); g.stroke();
        if (laptop) { g.fillStyle = '#c9d1dd'; rrect(g, cx - w / 2 - 45, cy + h / 2 + 4, w + 90, 22, 11); g.fill(); }
        if (off > 0) {
          g.globalAlpha = inn * off; g.fillStyle = '#1b1f27';
          rrect(g, cx - w / 2 + 12, cy - h / 2 + 12, w - 24, h - 24, 16); g.fill();
          g.globalAlpha = inn;
          text(g, 'đã xóa', cx, cy + Math.min(70, h / 3), 30, 'rgba(255,255,255,' + 0.75 * off + ')', 600);
          badge(g, cx, cy - 16, Math.min(52, w / 4), '✕', '#e8452f', off);
        }
        pill(g, name, cx, cy - h / 2 - 4, '#ffd21f', '#0b1220', 26, inn);
        g.restore();
      };
      dev(540, 701, 520, 235, 'MÁY TÍNH', seg(t, cue(x, 'cùng'), 0.3), 0.15, true);
      dev(350, 975, 300, 215, 'MÁY TÍNH BẢNG', seg(t, cue(x, 'bảng'), 0.3), 0.28);
      dev(790, 975, 160, 262, 'ĐIỆN THOẠI', seg(t, cue(x, 'mất'), 0.3), 0.41);
    },

    mirror(g, x, tau, t, p) {
      lakeBg(g, p, 0.12);
      g.strokeStyle = 'rgba(255,255,255,.8)'; g.lineWidth = 4;
      const w = 460 * seg(tau, 0.2, 0.6);
      g.beginPath(); g.moveTo(540 - w, WATER); g.lineTo(540 + w, WATER); g.stroke();
      const k = seg(t, cue(x, 'xóa') + 0.15, 0.35);
      badge(g, 800, 692, 56, '✕', '#e8452f', k);
      badge(g, 800, 2 * WATER - 692, 56, '✕', '#e8452f', seg(t, cue(x, 'xóa') + 0.15, 0.35));
    },

    days(g, x, tau, t, p) {
      rlPhoto(g, 'glass', [0.5, 0.45, 1.0 + 0.1 * p], 0);
      rlScrim(g, 0.42);
      pill(g, '🗑  MỤC ĐÃ XÓA', 540, 625, '#fff', '#0b1220', 36, seg(tau, 0.25, 0.3));
      [[30, 'iCloud', '#7fe9ff', 690, 'icloud'], [60, 'Google Photos', '#ffd21f', 890, 'google']].forEach((c, i) => {
        const at = cue(x, c[4]) - 0.15, inn = seg(t, at, 0.35);
        if (inn <= 0) return;
        g.save();
        g.globalAlpha = inn; g.translate((1 - inn) * (i ? 420 : -420), 0);
        g.shadowColor = 'rgba(0,0,0,.5)'; g.shadowBlur = 36; g.shadowOffsetY = 16;
        g.fillStyle = 'rgba(9,16,32,.92)'; rrect(g, 80, c[3], 920, 170, 34); g.fill();
        g.shadowColor = 'transparent';
        g.fillStyle = c[2]; rrect(g, 80, c[3], 18, 170, 9); g.fill();
        text(g, String(Math.round(c[0] * clamp((t - at) / 0.7))), 250, c[3] + 90, 130, c[2]);
        text(g, 'ngày', 385, c[3] + 112, 38, '#c9d4ea', 600, 'left');
        text(g, c[1], 560, c[3] + 90, 48, '#fff', 800, 'left');
        g.restore();
      });
    },

    gone(g, x, tau, t, p) {
      rlPhoto(g, 'glass', [0.5, 0.45, 1.12 + 0.14 * p], 0);
      rlScrim(g, 0.55);
      const end = cue(x, 'là') - 0.1;      // đóng dấu sớm một chữ để còn đủ lâu mà đọc
      const left = Math.round(30 * (1 - clamp(tau / Math.max(0.5, end - x.from))));
      if (t < end) pill(g, 'còn ' + left + ' ngày', 540, 1030, left < 8 ? '#e8452f' : '#fff', left < 8 ? '#fff' : '#0b1220', 44, 1);
      const s = seg(t, end + 0.1, 0.25);
      if (s > 0) {
        g.save();
        g.translate(540, 790); g.rotate(-0.09); g.scale(2 - s, 2 - s); g.globalAlpha = s;
        g.strokeStyle = '#ff5a44'; g.lineWidth = 12; rrect(g, -390, -80, 780, 160, 24); g.stroke();
        text(g, 'XÓA VĨNH VIỄN', 0, 6, 74, '#ff5a44');
        g.restore();
      }
    },

    keep(g, x, tau, t, p) {
      driveBg(g, p);
      const into = cue(x, 'chép') + 0.8;
      badge(g, 700, 770, 66, '✓', '#2faa5c', seg(t, into + 0.1, 0.35));
      pill(g, 'KHÔNG ĐỒNG BỘ VỚI AI', 540, 1045, '#ffd21f', '#0b1220', 36, seg(t, cue(x, 'không') - 0.1, 0.3));
    },

    motto(g, x, tau, t, p) {
      lakeBg(g, p, 0.5);
      const box = (y, big, small, color, at, dir, art) => {
        const inn = seg(t, at, 0.4);
        if (inn <= 0) return;
        g.save();
        g.globalAlpha = inn; g.translate((1 - inn) * dir * 500, 0);
        g.shadowColor = 'rgba(0,0,0,.55)'; g.shadowBlur = 36; g.shadowOffsetY = 16;
        g.fillStyle = 'rgba(9,16,32,.92)'; rrect(g, 75, y, 930, 230, 36); g.fill();
        g.shadowColor = 'transparent';
        text(g, big, 130, y + 80, 76, color, 800, 'left');
        text(g, small, 130, y + 168, 52, '#fff', 600, 'left');
        art(y);
        g.restore();
      };
      box(575, 'ĐỒNG BỘ', '= soi gương', '#7fe9ff', cue(x, 'đồng') - 0.15, -1, y => {
        cover(g, 'sunset', 730, y + 26, 220, 86, 12);
        g.save(); g.translate(0, 2 * (y + 115)); g.scale(1, -1); g.globalAlpha *= 0.45;
        cover(g, 'sunset', 730, y + 26, 220, 86, 12); g.restore();
        g.fillStyle = '#7fe9ff'; g.fillRect(715, y + 114, 250, 4);
      });
      box(835, 'SAO LƯU', '= cất đi', '#ffd21f', cue(x, 'sao') - 0.15, 1, y => {
        cover(g, 'drive', 730, y + 35, 220, 160, 18);
        badge(g, 945, y + 50, 34, '✓', '#2faa5c', seg(t, cue(x, 'cất'), 0.3));
      });
    },

    ask(g, x, tau, t, p) {
      const m = printMap(p), im = photos.print;
      g.drawImage(im, 0, 0, im.width, 3, m.x, 0, m.w, Math.max(0, m.y) + 3);
      g.drawImage(im, m.x, m.y, m.w, m.h);
      const [a, b, c] = PRINT.map(q => m.at(q[0], q[1]));          // dán ảnh hoàng hôn vào tấm ảnh in
      const w = 300, h = 520;
      g.save();
      g.transform((b[0] - a[0]) / w, (b[1] - a[1]) / w, (c[0] - a[0]) / h, (c[1] - a[1]) / h, a[0], a[1]);
      cover(g, 'sunset', 0, 0, w, h);
      g.restore();
      rlScrim(g, 0.06);
    },
  };

  /* chỗ đứng của tấm ảnh bay ở từng cảnh, tại thời điểm t */
  const spot = (x, y, w, h, a, border, extra) => Object.assign({ x, y, w, h, a, border, d: 0, mirror: 0 }, extra);
  const HERO = {
    del(x, tau, t) {
      const k = easeIO(clamp((t - cue(x, 'cho') - 0.35) / 0.55));
      return spot(mix(540, 540, k), mix(770, 1040, k), mix(500, 60, k), mix(360, 44, k), 1 - clamp((k - 0.7) / 0.3), 0);
    },
    cloud: (x, tau, t) => spot(540, 715, 390, 275, 1, 10, { d: seg(t, cue(x, 'biến'), 0.9) }),
    devices: () => spot(540, 701, 496, 211, 0, 0),
    mirror: (x, tau, t) => spot(540, 692, 350, 232, 1, 10, { mirror: 1, d: seg(t, cue(x, 'xóa') + 0.35, 0.9) }),
    days: () => spot(540, 1040, 200, 140, 0, 8),
    gone: (x, tau, t) => spot(540, 790, 450, 320, 1, 10, { d: seg(t, cue(x, 'là') - 0.25, 0.8) }),
    keep(x, tau, t) {
      const k = easeIO(clamp((t - cue(x, 'chép')) / 0.8));
      return spot(mix(540, 560, k), mix(725, 950, k) - 60 * Math.sin(Math.PI * k), mix(390, 90, k), mix(275, 64, k),
        1 - clamp((k - 0.85) / 0.15), mix(10, 3, k));
    },
    motto: () => spot(840, 640, 220, 86, 0, 0),
    ask: () => spot(540, 830, 270, 440, 0, 0),
  };

  function heroAt(list, i, t) {
    const x = list[i], tau = t - x.from, cur = HERO[x.b.k](x, tau, t);
    const T = 0.55;
    if (!i || tau >= T) return cur;
    const pv = list[i - 1], prev = HERO[pv.b.k](pv, pv.to - pv.from, pv.to);
    if (prev.d > 0.9) prev.a = 0;                 // đã tan hết thì không bay tiếp
    const k = easeIO(clamp(tau / T)), out = Object.assign({}, cur);
    ['x', 'y', 'w', 'h', 'a', 'border'].forEach(n => { out[n] = mix(prev[n], cur[n], k); });
    return out;
  }

  window.SCENE = {
    draw(g, s) {
      const x = s.list[s.i], prev = s.list[s.i - 1];
      const run = (it, now) => {
        g.save();
        SCENES[it.b.k](g, it, now - it.from, now, clamp((now - it.from) / (it.to - it.from)));
        g.restore();
      };
      const T = 0.45;
      const push = prev && prev.b.img !== x.b.img && s.tau < T;
      g.fillStyle = '#0b1220'; g.fillRect(0, 0, VW, VH);
      if (push) {
        const k = easeIO(clamp(s.tau / T));
        g.save(); g.translate(-0.35 * VW * k, 0); run(prev, prev.to); g.restore();
        g.save(); g.translate(VW * (1 - k), 0);
        g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 60; g.fillStyle = '#0b1220'; g.fillRect(0, 0, VW, VH);
        g.shadowColor = 'transparent';
        g.beginPath(); g.rect(0, 0, VW, VH); g.clip();
        run(x, s.t);
        g.restore();
      } else {
        run(x, s.t);
      }
      photoCard(g, heroAt(s.list, s.i, s.t), s.t);
    },
  };
})();
