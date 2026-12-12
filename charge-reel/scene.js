/* Biên đạo riêng của video "Đang sạc, bạn để điện thoại ở đâu?".
   reel.js gọi SCENE.draw() mỗi khung; tiêu đề và phụ đề vẫn do reel.js lo (HTML).
   Hai nguyên tắc chuyển cảnh:
     1. cảnh mới ĐẨY cảnh cũ sang trái (không chớp trắng);
     2. cây nhiệt kế BAY từ chỗ của nó ở cảnh trước sang chỗ ở cảnh sau,
        tới cảnh "16–22" thì nhập vào cây nhiệt kế thật trong ảnh.
   Mọi thứ tính từ t. Tọa độ trên ảnh thật đo bằng lưới, tính theo tỉ lệ 0..1 của ảnh.
   Mức thủy ngân vẽ ra là minh họa; chỉ hai mốc 16–22 và 35 là số lấy từ nguồn. */
(function () {
  const PHONE = [[0.103, 0.47], [0.206, 0.492], [0.145, 0.843], [0.023, 0.818]];   // máy trên bàn
  const SCALE = t => 0.658 - 0.0092 * t;      // độ C -> v trên ảnh nhiệt kế thật
  const mix = (a, b, k) => a + (b - a) * k;
  const cue = (x, w) => rlCue(x, w, 0, 1);
  const seg = (t, from, dur) => ease(clamp((t - from) / dur));
  const GREEN = '#35c46a', ORANGE = '#ffa21f', RED = '#ff4a34', YELLOW = '#ffd21f', INK = '#0b1220';

  /* ── nét vẽ chung ── */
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

  function badge(g, x, y, r, mark, color, k) {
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

  function ring(g, x, y, r, color, t, k) {                // vòng nhấp nháy chỉ vào một chỗ
    if (k <= 0) return;
    g.save();
    g.globalAlpha *= k;
    g.strokeStyle = color; g.lineWidth = 9;
    g.beginPath(); g.arc(x, y, r, 0, 7); g.stroke();
    const p = (t * 0.9) % 1;
    g.globalAlpha *= 1 - p; g.lineWidth = 6;
    g.beginPath(); g.arc(x, y, r + 70 * p, 0, 7); g.stroke();
    g.restore();
  }

  function heat(g, x, y, w, h, t, k) {                    // hơi nóng bốc lên
    if (k <= 0) return;
    g.save();
    g.lineWidth = 10; g.lineCap = 'round';
    for (let i = 0; i < 5; i++) {
      const p = (t * 0.55 + i * 0.2) % 1, cx = x - w / 2 + (i + 0.5) * w / 5, base = y - p * h;
      g.globalAlpha = k * Math.sin(Math.PI * p) * 0.85;
      g.strokeStyle = i % 2 ? ORANGE : '#ff7a3a';
      g.beginPath();
      for (let j = 0; j <= 16; j++) {
        const py = base - j * 6, px = cx + Math.sin(j * 0.55 + t * 5 + i) * 14;
        j ? g.lineTo(px, py) : g.moveTo(px, py);
      }
      g.stroke();
    }
    g.restore();
  }

  /* ảnh đặt tự do: rộng w, điểm (u, v) của ảnh nằm đúng (sx, sy); phần hở kéo từ mép (hoặc lật gương) */
  function place(g, key, w, u, v, sx, sy, mirrorBottom) {
    const im = photos[key], h = w * im.height / im.width;
    const x = Math.min(0, Math.max(VW - w, sx - u * w)), y = sy - v * h;
    g.fillStyle = INK; g.fillRect(0, 0, VW, VH);
    if (y > 0) g.drawImage(im, 0, 0, im.width, 3, x, 0, w, y + 3);
    if (y + h < VH) {
      if (mirrorBottom === true) { g.save(); g.translate(0, 2 * (y + h)); g.scale(1, -1); g.drawImage(im, x, y, w, h); g.restore(); }
      }
    g.drawImage(im, x, y, w, h);
    if (mirrorBottom === 'edge' && y + h < VH)
      g.drawImage(im, 0, im.height - 3, im.width, 3, x, y + h - 3, w, VH - y - h + 3);
    if (!mirrorBottom && y + h < VH) {
      const d = g.createLinearGradient(0, y + h - 220, 0, y + h);
      d.addColorStop(0, 'rgba(11,18,32,0)'); d.addColorStop(1, 'rgba(11,18,32,1)');
      g.fillStyle = d; g.fillRect(0, y + h - 220, VW, 221);
    }
    return (a, b) => [x + a * w, y + b * h];
  }

  function cover(g, key, x, y, w, h, r, cu, cv, zoom) {
    const im = photos[key];
    const s = Math.max(w / im.width, h / im.height) * (zoom || 1), sw = w / s, sh = h / s;
    const sx = clamp((cu === undefined ? 0.5 : cu) * im.width - sw / 2, 0, im.width - sw);
    const sy = clamp((cv === undefined ? 0.5 : cv) * im.height - sh / 2, 0, im.height - sh);
    g.save();
    rrect(g, x, y, w, h, r || 0); g.clip();
    g.drawImage(im, sx, sy, sw, sh, x, y, w, h);
    g.restore();
    return (a, b) => [x + (a * im.width - sx) * s, y + (b * im.height - sy) * s];
  }

  /* ── cây nhiệt kế bay: c = {x, y, h, a, T, lab} ── */
  const tone = T => T > 35.2 ? RED : T > 22.5 ? ORANGE : GREEN;
  function gauge(g, c) {
    if (c.a <= 0.01) return;
    const H = c.h, tw = H * 0.085, bulb = H * 0.085, top = -H / 2, low = H / 2 - bulb * 2;
    const Y = T => low - (low - top - tw) * clamp(T / 45);
    g.save();
    g.globalAlpha = c.a; g.translate(c.x, c.y);
    g.shadowColor = 'rgba(0,0,0,.5)'; g.shadowBlur = 34; g.shadowOffsetY = 14;
    g.fillStyle = 'rgba(9,16,32,.9)';
    rrect(g, -H * 0.16, top - 30, H * 0.32, H + 56, H * 0.16); g.fill();
    g.shadowColor = 'transparent';
    g.fillStyle = '#e9eef6';
    rrect(g, -tw / 2, top, tw, low - top + bulb, tw / 2); g.fill();
    g.fillStyle = tone(c.T);
    rrect(g, -tw * 0.3, Y(c.T), tw * 0.6, low - Y(c.T) + bulb, tw * 0.3); g.fill();
    g.beginPath(); g.arc(0, low + bulb * 0.75, bulb, 0, 7); g.fill();
    g.lineWidth = 5; g.strokeStyle = '#fff'; g.stroke();
    if (c.lab > 0.01) {
      g.globalAlpha = c.a * c.lab;
      g.fillStyle = 'rgba(53,196,106,.55)';
      g.fillRect(-tw, Y(22), tw * 2, Y(16) - Y(22));
      g.fillStyle = RED; g.fillRect(-tw * 1.4, Y(35) - 4, tw * 2.8, 8);
      pill(g, '35°', -H * 0.28, Y(35), RED, '#fff', 36, c.lab);
      pill(g, '16–22°', -H * 0.31, Y(19), GREEN, INK, 32, c.lab);
    }
    g.restore();
  }

  /* ── từng cảnh ── */
  const SCENES = {
    fear(g, x, tau, t, p) {
      const m = place(g, 'dead', 2400 + 130 * p, 0.556, 0.295, 560, 880);
      rlScrim(g, 0.04);
      const [bx, by] = m(0.556, 0.295);
      ring(g, bx, by, 120, RED, t, seg(tau, 0.15, 0.3));
      pill(g, '🌙  QUA ĐÊM', 270, 1030, '#fff', INK, 42, seg(t, cue(x, 'đêm') - 0.1, 0.3));
      pill(g, 'CHAI PIN?', 810, 650, RED, '#fff', 46, seg(t, cue(x, 'chai') - 0.1, 0.3));
    },

    wrong(g, x, tau, t, p) {
      g.save(); g.filter = 'brightness(1.45)';
      rlPhoto(g, 'bed', [0.62, 0.55, 1.04 + 0.1 * p], 0);
      g.restore();
      rlScrim(g, 0.08);
      const k = seg(t, cue(x, 'nhầm') - 0.1, 0.35);
      pill(g, 'CẮM QUA ĐÊM', 330, 760, 'rgba(255,255,255,.92)', INK, 40, seg(tau, 0.2, 0.3));
      if (k > 0) {
        g.fillStyle = RED; rrect(g, 130, 756, 400 * k, 11, 6); g.fill();       // gạch bỏ nỗi lo cũ
      }
      pill(g, '🌡  CHỖ ĐỂ MÁY', 390, 960, YELLOW, INK, 46, k);
    },

    wait(g, x, tau, t, p) {
      cover(g, 'alarm', 0, 0, VW, VH, 0, 0.5, 0.6);
      rlScrim(g, 0.84);
      const cx = 60, cy = 585, cw = 800, ch = 545;
      g.save(); g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 40; g.shadowOffsetY = 18;
      g.fillStyle = INK; rrect(g, cx, cy, cw, ch, 34); g.fill(); g.restore();
      const m = cover(g, 'alarm', cx, cy, cw, ch, 34, 0.5, 0.55, 1.12 + 0.05 * p);
      const [fx, fy] = m(0.498, 0.623), r = m(0.69, 0.623)[0] - fx + 22;
      const end = cue(x, 'gần') - 0.05;     // đầy gần hết, dừng chờ, rồi đầy đúng lúc cần dùng
      const level = 0.8 * seg(t, x.from + 0.2, 0.8) + 0.2 * seg(t, end, 0.7);
      g.lineWidth = 24; g.lineCap = 'round';
      g.strokeStyle = 'rgba(255,255,255,.35)'; g.beginPath(); g.arc(fx, fy, r, 0, 7); g.stroke();
      g.strokeStyle = level > 0.99 ? GREEN : YELLOW;
      g.beginPath(); g.arc(fx, fy, r, -Math.PI / 2, -Math.PI / 2 + 6.283 * level); g.stroke();
      const wait = t > x.from + 1.0 && t < end;
      pill(g, level > 0.99 ? '🔋 đầy đúng lúc ✓' : wait ? '⏸ khoan, chưa đầy' : '🔋 đang sạc', 460, 1085,
        level > 0.99 ? GREEN : '#fff', INK, 42, seg(tau, 0.25, 0.3));
    },

    stuck(g, x, tau, t, p) {
      const m = rlPhoto(g, 'sunphone', [0.5, 0.5, 1.07 + 0.06 * p], 0);
      rlScrim(g, 0.05);
      const [px, py] = m(0.498, 0.5);
      const hot = seg(t, cue(x, 'nóng') - 0.4, 0.5);
      const glow = g.createRadialGradient(px, py, 80, px, py, 700);
      glow.addColorStop(0, 'rgba(255,110,30,' + 0.42 * hot + ')'); glow.addColorStop(1, 'rgba(255,110,30,0)');
      g.fillStyle = glow; g.fillRect(0, 0, VW, VH);
      heat(g, 175, 1040, 230, 260, t, seg(tau, 0.3, 0.5));
      const k = seg(t, cue(x, 'bò') - 0.1, 0.3);
      if (k > 0) {
        const j = Math.sin(t * 16) * 12;                   // máy "giãy" mà không đi được
        g.globalAlpha = k;
        text(g, '‹‹', px - 280 + j, py + 20, 120, '#fff');
        text(g, '››', px + 280 - j, py + 20, 120, '#fff');
        g.globalAlpha = 1;
      }
      pill(g, 'KHÔNG CÓ CHÂN', 450, 1080, '#fff', INK, 44, seg(t, cue(x, 'chỗ') - 0.1, 0.3));
    },

    comfort(g, x, tau, t, p) {
      const m = rlPhoto(g, 'thermo', [0.46, 0.42, 1.0 + 0.05 * p], 0);
      rlScrim(g, 0.03);
      const k = seg(t, cue(x, 'đến') - 0.35, 0.5);
      // mũi tên dò dọc thang đo từ nóng xuống, dừng đúng vùng dễ chịu
      const scan = seg(t, x.from + 0.5, Math.max(0.6, cue(x, 'đến') - x.from - 0.85));
      const show = seg(tau, 0.45, 0.25) * (1 - k);
      if (show > 0) {
        const tip = m(0.31, SCALE(mix(40, 19, scan)));
        g.save(); g.globalAlpha = show;
        g.fillStyle = YELLOW; g.strokeStyle = INK; g.lineWidth = 7; g.lineJoin = 'round';
        g.beginPath(); g.moveTo(tip[0], tip[1]); g.lineTo(tip[0] - 84, tip[1] - 46); g.lineTo(tip[0] - 84, tip[1] + 46);
        g.closePath(); g.stroke(); g.fill();
        g.restore();
      }
      if (k > 0) {
        const a = m(0.27, SCALE(22)), b = m(0.62, SCALE(16));
        g.save(); g.globalAlpha = k;
        g.fillStyle = 'rgba(53,196,106,.42)'; rrect(g, a[0], a[1], (b[0] - a[0]) * k, b[1] - a[1], 14); g.fill();
        g.strokeStyle = GREEN; g.lineWidth = 7; rrect(g, a[0], a[1], (b[0] - a[0]) * k, b[1] - a[1], 14); g.stroke();
        g.restore();
        pill(g, '16–22 ĐỘ ✓', 850, (a[1] + b[1]) / 2, GREEN, INK, 46, k);
      }
      pill(g, 'Theo Apple', 860, 660, '#fff', INK, 44, seg(t, cue(x, 'Apple') - 0.1, 0.3));
    },

    over(g, x, tau, t, p) {
      const m = place(g, 'car', 2300 + 120 * p, 0.508, 0.79, 450, 920);
      const hot = seg(tau, 0.2, 1.4);
      const sun = g.createRadialGradient(540, 640, 20, 540, 640, 760);
      sun.addColorStop(0, 'rgba(255,170,40,' + 0.75 * hot + ')'); sun.addColorStop(1, 'rgba(255,70,20,' + 0.12 * hot + ')');
      g.fillStyle = sun; g.fillRect(0, 0, VW, VH);
      rlScrim(g, 0.12);
      const [px, py] = m(0.508, 0.79);
      ring(g, px, py, 165, RED, t, seg(t, cue(x, 'hao') - 0.3, 0.3));
      heat(g, px, py - 150, 220, 150, t, hot);
      const s = seg(t, cue(x, 'vĩnh') - 0.1, 0.25);
      if (s > 0) {
        g.save();
        g.translate(350, 680); g.rotate(-0.07); g.scale(1.8 - 0.8 * s, 1.8 - 0.8 * s); g.globalAlpha = s;
        g.fillStyle = 'rgba(40,6,4,.82)'; rrect(g, -290, -85, 580, 170, 24); g.fill();
        g.strokeStyle = RED; g.lineWidth = 10; rrect(g, -290, -85, 580, 170, 24); g.stroke();
        text(g, 'CÓ THỂ HAO', 0, -36, 50, '#fff');
        text(g, 'VĨNH VIỄN', 0, 32, 72, '#ff7a66');
        g.restore();
      }
      pill(g, 'KHÔNG CẮM SẠC CŨNG VẬY', 450, 1100, YELLOW, INK, 38, seg(t, cue(x, 'kể') - 0.1, 0.3));
    },

    smother(g, x, tau, t, p) {
      const m = place(g, 'pillow', 1700 + 90 * p, 0.42, 0.85, 480, 1060, true);
      rlScrim(g, 0.04);
      const [hx, hy] = m(0.55, 0.62);
      heat(g, hx, hy + 60, 480, 230, t, seg(tau, 0.3, 0.6));
      pill(g, 'GỐI', 230, 680, '#fff', INK, 48, seg(t, cue(x, 'Gối') - 0.05, 0.25));
      pill(g, 'CHĂN', 500, 680, '#fff', INK, 48, seg(t, cue(x, 'chăn') - 0.05, 0.25));
      pill(g, 'ỐP DÀY', 330, 800, '#fff', INK, 48, seg(t, cue(x, 'ốp') - 0.05, 0.25));
      pill(g, '+ ĐANG SẠC ⚡', 400, 1090, RED, '#fff', 44, seg(t, cue(x, 'đúng') - 0.1, 0.3));
    },

    fix(g, x, tau, t, p) {
      const m = place(g, 'desk', 2200 + 80 * p, 0.115, 0.655, 300, 880, 'edge');
      rlScrim(g, 0.03);
      const q = PHONE.map(c => m(c[0], c[1]));
      const off = seg(t, cue(x, 'tháo') - 0.05, 0.9);                 // ốp được nhấc ra khỏi máy
      if (off > 0) {
        const cx = (q[0][0] + q[2][0]) / 2, cy = (q[0][1] + q[2][1]) / 2;
        g.save();
        g.translate(150 * off, -40 * off); g.globalAlpha = 1 - 0.55 * seg(t, cue(x, 'đặt'), 0.5);
        g.beginPath();
        q.forEach((c, i) => {
          const X = cx + (c[0] - cx) * 1.1, Y = cy + (c[1] - cy) * 1.07;
          i ? g.lineTo(X, Y) : g.moveTo(X, Y);
        });
        g.closePath();
        g.lineJoin = 'round'; g.lineWidth = 16; g.strokeStyle = '#ff8a3a'; g.stroke();
        g.fillStyle = 'rgba(255,138,58,.2)'; g.fill();
        g.restore();
      }
      [['tháo', '① THÁO ỐP', 690], ['đặt', '② BÀN THOÁNG', 850], ['tránh', '③ TRÁNH NẮNG', 1010]].forEach(c =>
        pill(g, c[1], 610, c[2], c[0] === 'tháo' ? '#ff8a3a' : c[0] === 'đặt' ? '#2fb6e8' : YELLOW, INK, 40,
          seg(t, cue(x, c[0]) - 0.05, 0.3)));
    },

    motto(g, x, tau, t, p) {
      cover(g, 'room', 0, 0, VW, VH, 0, 0.35, 0.5, 1.05 + 0.08 * p);
      rlScrim(g, 0.62);
      const box = (y, big, small, color, at, dir, key, cu, cv) => {
        const inn = seg(t, at, 0.4);
        if (inn <= 0) return;
        g.save();
        g.globalAlpha = inn; g.translate((1 - inn) * dir * 600, 0);
        g.shadowColor = 'rgba(0,0,0,.55)'; g.shadowBlur = 36; g.shadowOffsetY = 16;
        g.fillStyle = 'rgba(9,16,32,.94)'; rrect(g, 70, y, 940, 260, 38); g.fill();
        g.shadowColor = 'transparent';
        cover(g, key, 90, y + 20, 360, 220, 24, cu, cv);
        text(g, big, 495, y + 90, 84, color, 800, 'left');
        text(g, small, 495, y + 185, 60, '#fff', 600, 'left');
        g.restore();
      };
      box(575, 'GIƯỜNG', 'để ngủ', '#b9a8ff', cue(x, 'giường') - 0.15, -1, 'hotel', 0.62, 0.72);
      box(865, 'BÀN', 'để sạc', YELLOW, cue(x, 'bàn') - 0.15, 1, 'books', 0.55, 0.65);
    },

    ask(g, x, tau, t, p) {
      rlPhoto(g, 'night', [0.5, 0.48, 1.0 + 0.1 * p], 0);
      rlScrim(g, 0.28);
      const k = seg(tau, 0.35, 0.35), wave = Math.sin(t * 3.2);
      pill(g, '🛏  GIƯỜNG?', 240 - 8 * wave, 900, '#b9a8ff', INK, 48 + 5 * Math.max(0, wave), k);
      pill(g, '🪑  BÀN?', 850 + 8 * wave, 900, YELLOW, INK, 48 + 5 * Math.max(0, -wave), seg(tau, 0.5, 0.35));
    },
  };

  /* chỗ đứng của nhiệt kế ở từng cảnh, tại thời điểm t */
  const spot = (x, y, h, a, T, lab) => ({ x, y, h, a, T, lab: lab || 0 });
  const HERO = {
    fear: () => spot(1180, 900, 340, 0, 20),
    wrong: (x, tau, t) => spot(860, 840, 440, seg(t, cue(x, 'nhầm') - 0.1, 0.35), 20 + 12 * seg(t, cue(x, 'nhầm'), 0.9)),
    wait: () => spot(955, 840, 340, 1, 24),
    stuck: (x, tau, t) => spot(920, 780, 360, 1, 24 + 10 * seg(t, cue(x, 'bò'), 1.2)),
    comfort: () => spot(503, 852, 590, 0, 19),
    over: (x, tau, t) => spot(915, 800, 450, 1, 22 + 19 * seg(t, x.from + 0.3, cue(x, 'hao') - x.from - 0.3), 1),
    smother: (x, tau) => spot(900, 840, 420, 1, 26 + 8 * clamp(tau / 3)),
    fix: (x, tau, t) => spot(985, 860, 330, 1, 34 - 15 * seg(t, cue(x, 'đặt'), 1.4), 1),
    motto: () => spot(945, 995, 190, 1, 19),
    ask: (x, tau, t) => spot(540, 880, 400, 1, 28 + 11 * Math.sin(t * 3.2 + Math.PI), 0),
  };

  function heroAt(list, i, t) {
    const x = list[i], tau = t - x.from, cur = HERO[x.b.k](x, tau, t);
    const T = 0.6;
    if (!i || tau >= T) return cur;
    const pv = list[i - 1], prev = HERO[pv.b.k](pv, pv.to - pv.from, pv.to);
    const k = easeIO(clamp(tau / T)), out = {};
    Object.keys(cur).forEach(n => { out[n] = mix(prev[n], cur[n], k); });
    if (cur.a === 0) out.a = prev.a * (1 - clamp((k - 0.75) / 0.25));   // còn rõ khi bay, tới nơi mới nhập vào ảnh
    if (prev.a === 0 && i > 1) out.a = cur.a * clamp(k * 4);            // tách ra từ nhiệt kế thật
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
      g.fillStyle = INK; g.fillRect(0, 0, VW, VH);
      if (prev && s.tau < T) {
        const k = easeIO(clamp(s.tau / T));
        g.save(); g.translate(-0.35 * VW * k, 0); run(prev, prev.to); g.restore();
        g.save(); g.translate(VW * (1 - k), 0);
        g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 60; g.fillStyle = INK; g.fillRect(0, 0, VW, VH);
        g.shadowColor = 'transparent';
        g.beginPath(); g.rect(0, 0, VW, VH); g.clip();
        run(x, s.t);
        g.restore();
      } else {
        run(x, s.t);
      }
      gauge(g, heroAt(s.list, s.i, s.t));
    },
  };
})();
