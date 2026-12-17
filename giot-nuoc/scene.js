/* Biên đạo riêng của video "Nhỏ một giọt nước lên màn hình, bạn thấy gì?".
   reel.js gọi SCENE.draw() mỗi khung; tiêu đề và phụ đề vẫn do reel.js lo (HTML).
   Vật đi xuyên suốt là giọt nước. Mỗi cảnh tách làm ba lớp: bg (nền), lens (các giọt/kính), fg (nhãn),
   để khi chuyển cảnh giọt nước bay, tách, nhập từ cảnh cũ sang cảnh mới thay vì cắt hay đẩy khung.
   Các chấm màu là HÌNH VẼ MINH HỌA (ghi rõ trên hình); ảnh thật qua giọt nước chỉ ở cảnh 'real'.
   Mọi thứ tính từ t, không ngẫu nhiên, không đồng hồ. */
(function () {
  const mix = (a, b, k) => a + (b - a) * k;
  const seg = (t, from, dur) => ease(clamp((t - from) / dur));
  const at = (x, w, d) => rlCue(x, w, 0, 1) + (d || 0);

  const SCR = { u0: 0.397, v0: 0.19, u1: 0.603, v1: 0.822 };     // màn hình trong ảnh điện thoại
  const YELLOW = '#ffd800';
  const WHITE = [1, 1, 1], YEL = [1, 1, 0.12];

  /* ── chữ và nhãn ── */
  function text(g, s, x, y, size, color, weight) {
    g.font = (weight || 800) + ' ' + size + 'px InterX, sans-serif';
    g.textAlign = 'center'; g.textBaseline = 'middle';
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
  const note = (g, s, x, y) => pill(g, s, x, y, 'rgba(9,16,32,.9)', '#c9d4ea', 27, 1);

  function ripple(g, x, y, p, color, r) {
    if (p <= 0 || p >= 1) return;
    g.save();
    for (let i = 0; i < 2; i++) {
      const q = clamp(p * 1.3 - i * 0.3);
      if (q <= 0 || q >= 1) continue;
      g.strokeStyle = 'rgba(' + color + ',' + (1 - q) + ')'; g.lineWidth = 14 - 8 * q;
      g.beginPath(); g.arc(x, y, 24 + (r - 24) * q, 0, 7); g.stroke();
    }
    g.restore();
  }

  /* ── chấm màu: shape = bar | dot | diamond; lv = độ sáng [đỏ, lục, lam] ──
     warp > 0: chấm ở rìa bị đẩy ra và to lên, như nhìn qua mặt cong */
  function subpixels(g, cx, cy, r, pitch, lv, shape, warp, drift) {
    const COL = ['255,45,40', '40,235,85', '50,110,255'];
    g.fillStyle = '#05070c'; g.fillRect(cx - r, cy - r, 2 * r, 2 * r);
    const n = Math.ceil(r / pitch) + 1;
    for (let j = -n; j <= n; j++) for (let i = -n; i <= n; i++) {
      for (let c = 0; c < 3; c++) {
        let dx = i * pitch + (c - 1) * pitch / 3 + (drift || 0), dy = j * pitch;
        if (shape === 'dot') { dx = i * pitch + [-0.25, 0.25, 0][c] * pitch; dy = j * pitch + [-0.18, -0.18, 0.25][c] * pitch; }
        if (shape === 'diamond') { dx = i * pitch + [0, 0.5, 0.5][c] * pitch; dy = j * pitch + [0, 0.5, 0][c] * pitch; }
        const d = Math.hypot(dx, dy);
        if (d > r + pitch) continue;
        const m = 1 + (warp || 0) * Math.pow(d / r, 2);
        const x = cx + dx * m, y = cy + dy * m, s = pitch * m;
        g.fillStyle = 'rgba(' + COL[c] + ',' + (0.1 + 0.9 * lv[c]) + ')';
        g.beginPath();
        if (shape === 'dot') g.arc(x, y, s * 0.21, 0, 7);
        else if (shape === 'diamond') {
          const a = s * (c === 1 ? 0.2 : 0.29);
          g.moveTo(x, y - a); g.lineTo(x + a, y); g.lineTo(x, y + a); g.lineTo(x - a, y); g.closePath();
        } else rrect(g, x - s * 0.13, y - s * 0.4, s * 0.26, s * 0.8, s * 0.1);
        g.fill();
      }
    }
  }

  function clipCircle(g, cx, cy, r) { g.beginPath(); g.arc(cx, cy, r, 0, 7); g.clip(); }

  /* kính lúp = giọt nước phóng to */
  function lens(g, cx, cy, r, inside) {
    g.save();
    g.shadowColor = 'rgba(0,0,0,.65)'; g.shadowBlur = 60; g.shadowOffsetY = 24;
    g.fillStyle = '#05070c'; g.beginPath(); g.arc(cx, cy, r, 0, 7); g.fill();
    g.restore();
    g.save(); clipCircle(g, cx, cy, r); inside();
    const sh = g.createRadialGradient(cx, cy, r * 0.62, cx, cy, r);
    sh.addColorStop(0, 'rgba(150,200,255,0)'); sh.addColorStop(1, 'rgba(150,200,255,.34)');
    g.fillStyle = sh; g.fillRect(cx - r, cy - r, 2 * r, 2 * r);
    g.restore();
    g.strokeStyle = '#d8ecff'; g.lineWidth = 9;
    g.beginPath(); g.arc(cx, cy, r, 0, 7); g.stroke();
    g.strokeStyle = 'rgba(255,255,255,.85)'; g.lineWidth = Math.max(5, r * 0.045); g.lineCap = 'round';
    g.beginPath(); g.arc(cx, cy, r * 0.86, 3.55, 4.25); g.stroke();
  }

  /* giọt nước nhỏ nằm trên màn hình */
  function drop(g, x, y, r, lv, squash) {
    g.save();
    g.translate(x, y); g.scale(1 + squash, 1 - squash); g.translate(-x, -y);
    g.save();
    g.shadowColor = 'rgba(20,40,70,.55)'; g.shadowBlur = r * 0.45; g.shadowOffsetX = r * 0.1; g.shadowOffsetY = r * 0.2;
    g.fillStyle = '#9fb7d4'; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill();
    g.restore();
    g.save(); clipCircle(g, x, y, r);
    subpixels(g, x, y, r, r * 0.3, lv, 'bar', 0.45);
    g.fillStyle = 'rgba(225,240,255,.42)'; g.fillRect(x - r, y - r, 2 * r, 2 * r);
    const sh = g.createRadialGradient(x - r * 0.3, y - r * 0.35, r * 0.1, x, y, r);
    sh.addColorStop(0, 'rgba(255,255,255,.34)'); sh.addColorStop(0.6, 'rgba(160,200,255,0)');
    sh.addColorStop(1, 'rgba(30,70,120,.5)');
    g.fillStyle = sh; g.fillRect(x - r, y - r, 2 * r, 2 * r);
    g.restore();
    g.fillStyle = 'rgba(255,255,255,.95)';
    g.beginPath(); g.ellipse(x - r * 0.38, y - r * 0.46, r * 0.22, r * 0.12, -0.6, 0, 7); g.fill();
    g.strokeStyle = 'rgba(255,255,255,.8)'; g.lineWidth = 4;
    g.beginPath(); g.arc(x, y, r, 0, 7); g.stroke();
    g.restore();
  }

  /* ── điện thoại trên tay; fill(g, rect) vẽ nội dung màn hình ── */
  function phone(g, zoom, dim, fill) {
    const map = rlPhoto(g, 'phone', [0.5, 0.5, zoom], 0);
    rlScrim(g, dim);
    const a = map(SCR.u0, SCR.v0), b = map(SCR.u1, SCR.v1);
    const r = { x: a[0], y: a[1], w: b[0] - a[0], h: b[1] - a[1] };
    g.save(); rrect(g, r.x, r.y, r.w, r.h, 14); g.clip();
    fill(g, r);
    const top = g.createLinearGradient(0, r.y, 0, 800);          // nền cho tiêu đề đọc được
    top.addColorStop(0, 'rgba(4,6,12,.93)'); top.addColorStop(0.55, 'rgba(4,6,12,.86)'); top.addColorStop(1, 'rgba(4,6,12,0)');
    g.fillStyle = top; g.fillRect(r.x, r.y, r.w, 800 - r.y);
    g.restore();
    return r;
  }
  const white = (g, r) => { g.fillStyle = '#f7f9ff'; g.fillRect(r.x, r.y, r.w, r.h); };

  function flower(g, r) {
    const im = photos.sunflower;
    g.fillStyle = YELLOW; g.fillRect(r.x, r.y, r.w, r.h);
    if (!im) return;
    const s = Math.max(r.w / im.width, r.h * 0.72 / im.height) * 1.06;
    const sw = r.w / s, sh = r.h * 0.72 / s;
    g.drawImage(im, (im.width - sw) / 2, (im.height - sh) / 2, sw, sh, r.x, r.y + r.h * 0.28, r.w, r.h * 0.72);
  }

  const SPOT = [540, 950];                                        // chỗ giọt nước nằm

  /* ── từng cảnh: bg = nền, lens = danh sách giọt/kính, fg = nhãn ── */
  const dots = (pitch, lv, shape, warp, drift) => (g, cx, cy, r) =>
    subpixels(g, cx, cy, r, typeof pitch === 'function' ? pitch(r) : pitch, lv, shape, warp, drift);
  const inDrop = lv => (g, cx, cy, r) => {                        // ruột giọt nước nhỏ (trong, hơi sáng)
    subpixels(g, cx, cy, r, r * 0.3, lv, 'bar', 0.45);
    g.fillStyle = 'rgba(225,240,255,.42)'; g.fillRect(cx - r, cy - r, 2 * r, 2 * r);
  };
  const L = (cx, cy, r, paint, extra) => Object.assign({ cx, cy, r, paint }, extra || {});

  const zoomLand = (x, tau) => 1 + 0.9 * easeIO(clamp((tau - 0.75) / Math.max(1, x.to - x.from - 0.75)));
  const around = (g, fx, fy, s) => { g.translate(fx, fy); g.scale(s, s); g.translate(-fx, -fy); };

  const CARD = { L: 65, T: 590, W: 950, H: 530 };
  function lcd(g, z) {                                            // ảnh thật, giữ gần cỡ gốc cho nét
    const im = photos.giot_lcd;
    if (!im) return;
    const k = im.width / 1640, cx = 525 * k, cy = 500 * k;
    g.imageSmoothingQuality = 'high';
    g.drawImage(im, cx - CARD.W / 2 * k / z, cy - CARD.H / 2 * k / z, CARD.W * k / z, CARD.H * k / z,
                CARD.L, CARD.T, CARD.W, CARD.H);
  }

  const SCENES = {
    land: {
      bg(g, c) {
        g.save(); around(g, SPOT[0], SPOT[1], zoomLand(c.x, c.tau));
        phone(g, 1.0 + 0.03 * c.p, 0.05, white);
        ripple(g, SPOT[0], SPOT[1], clamp((c.tau - 0.55) / 0.8), '40,110,220', 230);
        g.restore();
        const sc = g.createLinearGradient(0, 0, 0, 760);           // tiêu đề luôn đọc được dù đã phóng
        sc.addColorStop(0, 'rgba(4,6,12,.86)'); sc.addColorStop(0.78, 'rgba(4,6,12,.72)'); sc.addColorStop(1, 'rgba(4,6,12,0)');
        g.fillStyle = sc; g.fillRect(0, 0, VW, 760);
      },
      lens(c) {
        const z = zoomLand(c.x, c.tau), fall = clamp((c.tau - 0.05) / 0.5);
        const squash = c.tau > 0.55 ? 0.3 * Math.exp(-(c.tau - 0.55) * 6) * Math.cos((c.tau - 0.55) * 22) : -0.18;
        return [L(SPOT[0], mix(720, SPOT[1], fall * fall), 74 * z, inDrop(WHITE), { drop: true, squash, lv: WHITE })];
      },
      fg(g, c) {
        pill(g, 'giọt bé bằng đầu tăm', 540, 1085, '#ffd21f', '#0b1220', 38, seg(c.tau, 1.0, 0.3));
        pill(g, 'tránh loa, cổng sạc · xong lau khô', 540, 690, '#fff', '#0b1220', 33, seg(c.tau, 2.0, 0.3));
      },
    },

    real: {                                                        // ảnh thật: giọt nước trên màn LCD
      bg(g, c) {
        phone(g, 1.12, 0.6, white);
        g.fillStyle = 'rgba(5,9,18,.78)'; g.fillRect(0, 0, VW, VH);
        g.save();
        g.shadowColor = 'rgba(0,0,0,.7)'; g.shadowBlur = 50; g.shadowOffsetY = 24;
        g.fillStyle = '#000'; rrect(g, CARD.L, CARD.T, CARD.W, CARD.H, 34); g.fill();
        g.restore();
        g.save(); rrect(g, CARD.L, CARD.T, CARD.W, CARD.H, 34); g.clip();
        lcd(g, 1.0 + 0.12 * c.p);
        g.fillStyle = 'rgba(5,9,18,.38)'; g.fillRect(CARD.L, CARD.T, CARD.W, CARD.H);
        g.restore();
      },
      lens(c) {                                                    // giọt trong ảnh được nhấc sáng lên
        const z = 1.0 + 0.12 * c.p;
        return [L(540, CARD.T + CARD.H / 2, 214 * z, (g, cx, cy) => {
          g.save(); g.translate(cx - 540, cy - (CARD.T + CARD.H / 2)); lcd(g, z); g.restore();
        })];
      },
      fg(g) { note(g, 'ảnh thật · giọt nước trên màn LCD', 540, 1095); },
    },

    split: {
      bg(g) { phone(g, 1.12, 0.55, white); },
      lens(c) {
        const k = easeIO(clamp((c.t - at(c.x, 'tách', -0.2)) / 0.9));
        return [L(540, 820, 250 * (1 + 0.05 * Math.sin(Math.PI * k)), (g, cx, cy, r) => {
          subpixels(g, cx, cy, r, mix(34, 96, k), WHITE, 'bar', 0.3);
          g.fillStyle = 'rgba(247,249,255,' + (1 - k) + ')'; g.fillRect(cx - r, cy - r, 2 * r, 2 * r);
        })];
      },
      fg(g, c) {
        const tags = [['đỏ', '#ff3b33', 'đỏ'], ['xanh lá', '#22c355', 'lá'], ['xanh dương', '#2f6bff', 'dương']];
        tags.forEach((q, i) => pill(g, q[0], [240, 505, 815][i], 1085, q[1], '#fff', 36, seg(c.t, at(c.x, q[2], -0.15), 0.25)));
        note(g, 'hình minh họa', 900, 585);
      },
    },

    size: {
      bg(g) {
        phone(g, 1.18, 0.66, white);
        g.fillStyle = 'rgba(5,9,18,.62)'; g.fillRect(0, 0, VW, VH);
      },
      lens(c) {
        return [L(300, 775, 188, dots(46, WHITE, 'bar', 0.25)),
                L(780, 775, 188, dots(mix(64, 112, seg(c.tau, 1.0, 1.2)), WHITE, 'bar', 0.25))];
      },
      fg(g, c) {
        [[300, false, 0.1], [780, true, 0.3]].forEach(([cx, small, d]) => {
          const k = seg(c.tau, d, 0.3);
          if (k <= 0) return;
          const w = small ? 130 : 330, h = small ? 74 : 46, y = 1035;     // nhìn ngang: giọt nhỏ cong hơn
          g.save(); g.globalAlpha *= k;
          g.fillStyle = 'rgba(127,200,255,.55)'; g.strokeStyle = '#eaf6ff'; g.lineWidth = 6;
          g.beginPath(); g.moveTo(cx - w / 2, y); g.bezierCurveTo(cx - w / 2, y - h * 1.33, cx + w / 2, y - h * 1.33, cx + w / 2, y);
          g.closePath(); g.fill(); g.stroke();
          g.fillStyle = '#cfe6ff'; g.fillRect(cx - 190, y + 2, 380, 9);
          g.restore();
          pill(g, small ? 'giọt nhỏ' : 'giọt to', cx, 1090, small ? '#ffd21f' : '#fff', '#0b1220', 36, k);
        });
        note(g, 'hình minh họa', 900, 560);
      },
    },

    yellow: {
      bg(g, c) {                                                   // màu vàng loang ra từ chỗ giọt rơi
        const flood = easeIO(clamp((c.tau - 0.55) / 0.7));
        phone(g, 1.02 + 0.04 * c.p, 0.25, (g2, r2) => {
          white(g2, r2);
          if (flood <= 0) return;
          g2.save(); clipCircle(g2, SPOT[0], 1040, 1100 * flood); flower(g2, r2); g2.restore();
          if (flood < 1) {
            g2.strokeStyle = 'rgba(255,216,0,.9)'; g2.lineWidth = 34 * (1 - flood) + 6;
            g2.beginPath(); g2.arc(SPOT[0], 1040, 1100 * flood, 0, 7); g2.stroke();
          }
        });
        ripple(g, SPOT[0], 1040, clamp((c.tau - 0.55) / 0.8), '255,216,0', 330);
      },
      lens(c) {
        const open = easeIO(clamp((c.t - at(c.x, 'soi', -0.2)) / 0.6));
        const lv = c.tau > 0.8 ? YEL : WHITE;
        if (open <= 0) return [L(SPOT[0], 1040, 62, inDrop(lv), { drop: true, squash: 0, lv })];
        return [L(540, mix(1040, 815, open), mix(62, 238, open), dots(mix(20, 92, open), YEL, 'bar', 0.3))];
      },
      fg(g, c) {
        const no = seg(c.t, at(c.x, 'không', -0.1), 0.3);
        if (no > 0) {
          g.save(); g.globalAlpha *= no; g.translate(250, 1082);
          g.fillStyle = YELLOW; g.beginPath(); g.arc(0, 0, 52, 0, 7); g.fill();
          g.strokeStyle = '#e8452f'; g.lineWidth = 18; g.lineCap = 'round';
          g.beginPath(); g.moveTo(-46, -46); g.lineTo(46, 46); g.stroke();
          g.restore();
          pill(g, 'không có chấm vàng', 610, 1082, '#fff', '#0b1220', 38, no);
        }
        if (c.t > at(c.x, 'soi', 0.4)) note(g, 'hình minh họa', 900, 585);
      },
    },

    two: {
      bg(g, c) { rlPhoto(g, 'sunflower', [0.5, 0.5, 1.06 + 0.1 * c.p], 0); rlScrim(g, 0.3); },
      lens(c) { return [L(540, 820, 250, dots(96 + 8 * c.p, YEL, 'bar', 0.3, Math.sin(c.tau * 1.2) * 8))]; },
      fg(g, c) {
        const a = seg(c.t, at(c.x, 'đỏ', -0.15), 0.25), b = seg(c.t, at(c.x, 'lá', -0.15), 0.25), d = seg(c.t, at(c.x, 'dương', -0.15), 0.25);
        pill(g, 'đỏ: sáng', 215, 1085, '#ff3b33', '#fff', 36, a);
        pill(g, 'lá: sáng', 470, 1085, '#22c355', '#fff', 36, b);
        pill(g, 'dương: gần tắt', 810, 1085, '#1b2647', '#9fb0d8', 36, d);
        note(g, 'hình minh họa', 900, 585);
      },
    },

    mix: {                                                         // lùi xa dần: hai màu nhòe thành vàng
      far: c => easeIO(clamp((c.tau - 0.5) / Math.max(1, (c.x.to - c.x.from) * 0.55))),
      bg(g, c) { const far = this.far(c); phone(g, 1.12 - 0.1 * far, 0.5 - 0.35 * far, flower); },
      lens(c) {
        const far = this.far(c), pitch = mix(100, 9, Math.pow(far, 0.6));
        return [L(540, 820, mix(250, 180, far), (g, cx, cy, r) => {
          subpixels(g, cx, cy, r, Math.max(9, pitch), YEL, 'bar', 0.3 * (1 - far));
          g.fillStyle = 'rgba(255,216,0,' + clamp((far - 0.55) / 0.45) + ')';
          g.fillRect(cx - r, cy - r, 2 * r, 2 * r);
        })];
      },
      fg(g, c) {
        const far = this.far(c);
        pill(g, 'nhìn sát: đỏ + xanh lá', 540, 1085, '#fff', '#0b1220', 38, seg(c.tau, 0.3, 0.3) * (1 - clamp(far * 2.5)));
        pill(g, 'lùi ra: VÀNG', 540, 1085, '#ffd21f', '#0b1220', 42, clamp((far - 0.6) / 0.3));
      },
    },

    ask: {
      all: [['bar', 'vạch thẳng', 'vạch', 270, 730], ['dot', 'hình tròn', 'tròn', 810, 730], ['diamond', 'hình thoi', 'thoi', 540, 945]],
      bg(g, c) {
        phone(g, 1.0 + 0.05 * c.p, 0.55, white);
        g.fillStyle = 'rgba(5,9,18,.55)'; g.fillRect(0, 0, VW, VH);
      },
      lens(c) {
        return this.all.map((q, i) => {
          const cued = at(c.x, q[2], -0.2);
          const r = 132 * (1 + 0.1 * Math.sin(Math.PI * clamp((c.t - cued) / 0.5)));
          return L(q[3], q[4], r, dots(82, WHITE, q[0], 0.2, Math.sin(c.tau * 1.5 + i) * 10));
        });
      },
      fg(g, c) {
        this.all.forEach((q, i) => {
          const cued = at(c.x, q[2], -0.2), hot = c.t >= cued ? seg(c.t, cued, 0.25) : 0;
          pill(g, (i + 1) + ' · ' + q[1], q[3], q[4] + 128, hot > 0.5 ? '#ffd21f' : '#fff', '#0b1220', 34, seg(c.tau, 0.3 + 0.12 * i, 0.3));
        });
        note(g, 'hình minh họa', 900, 560);
      },
    },
  };

  /* ── chuyển cảnh: giọt nước dẫn từ cảnh cũ sang cảnh mới ── */
  const TRANS = 0.65;
  const BG = { real: 'dive', split: 'wave', size: 'punch', yellow: 'wave', two: 'dive', mix: 'back', ask: 'wave' };
  const outBack = k => 1 + 2.4 * Math.pow(k - 1, 3) + 1.4 * Math.pow(k - 1, 2);   // vượt đích một chút rồi về

  const buf = {};
  function layer(name, paint) {
    const cv = buf[name] || (buf[name] = Object.assign(document.createElement('canvas'), { width: VW, height: VH }));
    const c = cv.getContext('2d');
    c.save(); c.clearRect(0, 0, VW, VH); c.fillStyle = '#05080f'; c.fillRect(0, 0, VW, VH); paint(c); c.restore();
    return cv;
  }

  function stamp(g, cv, fx, fy, s, alpha) {                        // dán nền đã vẽ sẵn, phóng quanh (fx, fy)
    if (alpha <= 0) return;
    g.save(); g.globalAlpha = alpha; around(g, fx, fy, s); g.drawImage(cv, 0, 0); g.restore();
  }

  function paintBg(g, A, B, kind, k, F) {
    const e = easeIO(k);
    if (kind === 'wave') {                                         // sóng nước lan ra, bên trong là cảnh mới
      const r = 60 + 1900 * e;
      stamp(g, A, F.cx, F.cy, 1 + 0.06 * e, 1);
      g.save(); clipCircle(g, F.cx, F.cy, r); stamp(g, B, F.cx, F.cy, 1.18 - 0.18 * e, 1); g.restore();
      [[0, 46, 0.55], [70, 16, 0.35], [130, 8, 0.25]].forEach(([back, w, a]) => {
        if (r - back <= 0) return;
        g.strokeStyle = 'rgba(190,230,255,' + a * (1 - k) + ')'; g.lineWidth = w;
        g.beginPath(); g.arc(F.cx, F.cy, r - back, 0, 7); g.stroke();
      });
      return;
    }
    const out = kind === 'dive' ? 3.2 : kind === 'back' ? 0.35 : 0.9;     // nền cũ lao tới
    const inn = kind === 'dive' ? 0.6 : kind === 'back' ? 1.5 : 0.35;     // nền mới lùi về đúng chỗ
    g.drawImage(B, 0, 0);
    stamp(g, B, F.cx, F.cy, 1 + inn * (1 - e), 1);
    stamp(g, A, F.cx, F.cy, 1 + out * e, 1 - e);
    const v = Math.sin(Math.PI * k);                               // nhòe theo hướng phóng
    stamp(g, A, F.cx, F.cy, 1 + out * e * 1.12, (1 - e) * 0.22 * v);
    stamp(g, B, F.cx, F.cy, 1 + inn * (1 - e) * 1.25, 0.18 * v);
  }

  function still(g, q) {                                           // một giọt/kính ở trạng thái thường
    if (q.drop) drop(g, q.cx, q.cy, q.r, q.lv, q.squash);
    else lens(g, q.cx, q.cy, q.r, () => q.paint(g, q.cx, q.cy, q.r));
  }

  function pose(a, b, k) {
    const e = easeIO(k), eb = outBack(k);
    const cx = mix(a.cx, b.cx, e), r = Math.max(8, mix(a.r, b.r, eb));
    const lift = (b.drop ? 260 : 70) * Math.sin(Math.PI * k);
    return { cx, cy: mix(a.cy, b.cy, e) - lift, r };
  }

  function flying(g, a, b, k, i) {                                 // giọt bay: rung như nước, đổi ruột dần
    const { cx, cy, r } = pose(a, b, k);
    const wob = 0.17 * Math.sin(k * Math.PI * 3 + i) * (1 - k);
    g.save();
    g.translate(cx, cy); g.scale(1 + wob, 1 - wob); g.translate(-cx, -cy);
    lens(g, cx, cy, r, () => {
      a.paint(g, cx, cy, r);
      g.globalAlpha = clamp((k - 0.2) / 0.55); b.paint(g, cx, cy, r); g.globalAlpha = 1;
    });
    g.restore();
  }

  function neck(g, a, b) {                                         // cổ nước nối hai giọt đang tách/nhập
    const d = Math.hypot(b.cx - a.cx, b.cy - a.cy), far = (a.r + b.r) * 1.12;
    if (d < 4 || d > far) return;
    const w = Math.min(a.r, b.r) * (1 - d / far) * 1.2, mx = (a.cx + b.cx) / 2, my = (a.cy + b.cy) / 2;
    g.fillStyle = 'rgba(200,232,255,.85)';
    g.beginPath();
    g.moveTo(a.cx, a.cy - a.r * 0.75);
    g.quadraticCurveTo(mx, my - w * 0.5, b.cx, b.cy - b.r * 0.75);
    g.lineTo(b.cx, b.cy + b.r * 0.75);
    g.quadraticCurveTo(mx, my + w * 0.5, a.cx, a.cy + a.r * 0.75);
    g.closePath(); g.fill();
  }

  function spray(g, F, k, n, seed) {                               // giọt con văng ra
    const e = 1 - Math.pow(1 - k, 3);
    for (let i = 0; i < n; i++) {
      const a = stRand(seed, i) * 6.283, b = stRand(i + 7, seed);
      const d = F.r * 0.9 + (180 + 460 * b) * e;
      const x = F.cx + Math.cos(a) * d, y = F.cy + Math.sin(a) * d + 260 * k * k;
      const r = (10 + 20 * stRand(seed + 3, i)) * (1 - k);
      if (r < 2) continue;
      const h = g.createRadialGradient(x - r * 0.3, y - r * 0.3, 1, x, y, r);
      h.addColorStop(0, 'rgba(255,255,255,.98)'); h.addColorStop(0.55, 'rgba(160,215,255,.85)'); h.addColorStop(1, 'rgba(60,130,210,.7)');
      g.fillStyle = h; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill();
    }
  }

  function ctx(it, now) {
    return { x: it, t: now, tau: now - it.from, p: clamp((now - it.from) / (it.to - it.from)) };
  }

  function topGlow(g) {                                           // mép trên không tối đen (fbcheck dò viền)
    const h = g.createLinearGradient(0, 0, 0, 170);
    h.addColorStop(0, 'rgba(110,150,215,.17)'); h.addColorStop(1, 'rgba(110,150,215,0)');
    g.fillStyle = h; g.fillRect(0, 0, VW, 170);
  }

  window.SCENE = {
    draw(g, s) {
      g.save();
      this.scenes(g, s);
      topGlow(g);
      g.restore();
    },
    scenes(g, s) {
      const x = s.list[s.i], prev = s.list[s.i - 1];
      const S = SCENES[x.b.k], c = ctx(x, s.t);
      const k = prev ? clamp(c.tau / TRANS) : 1;
      g.fillStyle = '#05080f'; g.fillRect(0, 0, VW, VH);
      if (k >= 1) {
        g.save(); S.bg(g, c); g.restore();
        S.lens(c).forEach(q => still(g, q));
        g.save(); S.fg(g, c); g.restore();
        return;
      }
      const P = SCENES[prev.b.k], pc = ctx(prev, prev.to);
      const from = P.lens(pc), to = S.lens(c), F = from[from.length - 1];
      const A = layer('a', h => P.bg(h, pc)), B = layer('b', h => S.bg(h, c));
      paintBg(g, A, B, BG[x.b.k], k, F);

      if (k < 0.3) { g.save(); g.globalAlpha = 1 - k / 0.3; P.fg(g, pc); g.restore(); }

      const n = Math.max(from.length, to.length), now = [];
      for (let i = 0; i < n; i++)
        now.push([from[Math.min(i, from.length - 1)], to[Math.min(i, to.length - 1)]]);
      if (from.length !== to.length) {                             // tách hoặc nhập: vẽ cổ nước ở dưới
        const pos = now.map(([a, b]) => pose(a, b, k));
        for (let i = 1; i < pos.length; i++) neck(g, pos[0], pos[i]);
      }
      now.forEach(([a, b], i) => flying(g, a, b, k, i));
      if (x.b.k === 'ask' || x.b.k === 'real') spray(g, F, k, x.b.k === 'ask' ? 34 : 18, 11);
      if (x.b.k === 'yellow' && k > 0.7) spray(g, { cx: to[0].cx, cy: to[0].cy, r: 40 }, clamp((k - 0.7) / 0.3), 14, 23);

      if (k > 0.65) { g.save(); g.globalAlpha = (k - 0.65) / 0.35; S.fg(g, c); g.restore(); }
    },
  };
})();
