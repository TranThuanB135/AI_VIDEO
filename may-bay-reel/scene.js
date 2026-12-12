/* Biên đạo riêng của video "Quên chế độ máy bay, chuyến bay có gặp nguy không?" (bản 3).
   Nét vẽ chung chép từ plane-reel/scene.js. Ba cảnh hình tự làm (own=True trong script.py):
     hunt  sơ đồ động: máy bay lướt qua dãy trạm, điện thoại đòi nối lại từng trạm
     lab   sơ đồ động: đồng hồ lệch kim khi sóng như điện thoại cách 30 cm
     howto giao diện vẽ lại: vuốt xuống, chạm ô máy bay
   reel.js gọi SCENE.draw() mỗi khung; tiêu đề và phụ đề vẫn do reel.js lo (HTML).
   Chuyển cảnh có nghĩa, không chớp trắng:
     side  câu chuyện đi tiếp (cảnh mới đẩy từ phải sang)
     rise  chuyển sang hướng khác, ngẩng lên khoang máy bay (cảnh mới đẩy từ trên xuống)
   Chiếc điện thoại đang phát sóng là thứ đi xuyên các cảnh. Mọi thứ tính từ t. */
(function () {
  const mix = (a, b, k) => a + (b - a) * k;
  const cue = (x, w) => rlCue(x, w, 0, 1);
  const seg = (t, from, dur) => ease(clamp((t - from) / dur));
  const at = (x, w, d) => cue(x, w) + (d || 0);
  const PHONE = [[0.353, 0.172], [0.771, 0.173], [0.793, 0.838], [0.344, 0.841]];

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
    g.lineWidth = 7; g.strokeStyle = '#fff'; g.stroke();
    text(g, mark, 0, 4, r * 1.15, '#fff');
    g.restore();
  }

  function card(g, x, y, w, h) {
    g.save();
    g.shadowColor = 'rgba(0,0,0,.5)'; g.shadowBlur = 36; g.shadowOffsetY = 16;
    g.fillStyle = 'rgba(8,13,26,.92)'; rrect(g, x, y, w, h, 34); g.fill();
    g.restore();
  }

  const soft = {};
  function backdrop(g, key, dim) {
    let c = soft[key];
    if (!c) {
      const im = photos[key];
      c = soft[key] = document.createElement('canvas'); c.width = 9; c.height = 16;
      const s = Math.max(9 / im.width, 16 / im.height), sw = 9 / s, sh = 16 / s;
      c.getContext('2d').drawImage(im, (im.width - sw) / 2, (im.height - sh) / 2, sw, sh, 0, 0, 9, 16);
    }
    g.imageSmoothingQuality = 'high';
    g.drawImage(c, -60, -60, VW + 120, VH + 120);
    g.fillStyle = 'rgba(5,8,15,' + dim + ')'; g.fillRect(0, 0, VW, VH);
  }

  /* ảnh giữ đủ bề rộng: điểm (fx, fy) của ảnh nằm ở (540, cy), mép trên dưới tan vào nền */
  const feathered = {};
  function band(g, key, w, fx, fy, cy) {
    const im = photos[key], h = w * im.height / im.width;
    let c = feathered[key];
    if (!c) {
      c = feathered[key] = document.createElement('canvas');
      c.width = Math.min(im.width, 2000); c.height = Math.round(c.width * im.height / im.width);
      const q = c.getContext('2d');
      q.drawImage(im, 0, 0, c.width, c.height);
      q.globalCompositeOperation = 'destination-in';
      const m = q.createLinearGradient(0, 0, 0, c.height);
      m.addColorStop(0, 'rgba(0,0,0,0)'); m.addColorStop(0.16, '#000'); m.addColorStop(0.84, '#000'); m.addColorStop(1, 'rgba(0,0,0,0)');
      q.fillStyle = m; q.fillRect(0, 0, c.width, c.height);
    }
    backdrop(g, key, 0.45);
    const x = 540 - fx * w, y = cy - fy * h;
    g.drawImage(c, x, y, w, h);
    rlScrim(g, 0);
    return (u, v) => [x + u * w, y + v * h];
  }

  /* vòng sóng lan ra */
  function waves(g, x, y, t, color, r0, r1, from, to, a) {
    g.save();
    g.lineCap = 'round';
    for (let i = 0; i < 3; i++) {
      const k = (t * 0.85 + i / 3) % 1;
      g.strokeStyle = 'rgba(' + color + ',' + (1 - k) * (a === undefined ? 1 : a) + ')';
      g.lineWidth = 10 - 4 * k;
      g.beginPath(); g.arc(x, y, r0 + (r1 - r0) * k, from, to); g.stroke();
    }
    g.restore();
  }

  function planeIcon(g, x, y, s, angle, color) {
    g.save(); g.translate(x, y); g.rotate(angle || 0); g.scale(s, s);
    g.fillStyle = color || '#fff';
    g.beginPath();
    [[52, 0], [36, -8], [8, -9], [-18, -52], [-28, -52], [-14, -9], [-36, -8], [-46, -24], [-53, -24], [-47, 0],
      [-53, 24], [-46, 24], [-36, 8], [-14, 9], [-28, 52], [-18, 52], [8, 9], [36, 8]]
      .forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1]));
    g.closePath(); g.fill();
    g.restore();
  }

  function mast(g, x, y, t) {                   // cột phát sóng: thân giàn + ăng-ten
    g.save(); g.translate(x, y);
    g.fillStyle = 'rgba(8,13,26,.86)'; g.beginPath(); g.arc(0, -4, 74, 0, 7); g.fill();
    g.strokeStyle = '#e8edf5'; g.lineWidth = 6; g.lineCap = 'round'; g.lineJoin = 'round';
    g.beginPath(); g.moveTo(-24, 46); g.lineTo(-5, -28); g.lineTo(5, -28); g.lineTo(24, 46);
    g.moveTo(-18, 24); g.lineTo(13, 4); g.lineTo(-9, -12);
    g.moveTo(18, 24); g.lineTo(-13, 4); g.lineTo(9, -12);
    g.moveTo(0, -28); g.lineTo(0, -44); g.stroke();
    g.fillStyle = '#ffd21f'; g.beginPath(); g.arc(0, -46, 7, 0, 7); g.fill();
    waves(g, 0, -46, t, '255,210,31', 12, 32, -0.8, 0.8);
    waves(g, 0, -46, t, '255,210,31', 12, 32, Math.PI - 0.8, Math.PI + 0.8);
    g.restore();
  }

  function station(g, x, y, t, k) {             // trạm sóng nhỏ gắn trên trần khoang
    if (k <= 0) return;
    g.save(); g.translate(x, y); g.globalAlpha *= k;
    waves(g, 0, 26, t, '127,233,255', 70, 240, 0.5, Math.PI - 0.5);
    g.fillStyle = '#e8edf5'; rrect(g, -95, -34, 190, 62, 26); g.fill();
    g.fillStyle = '#2faa5c'; g.beginPath(); g.arc(58, -3, 10, 0, 7); g.fill();
    g.strokeStyle = '#8c98a8'; g.lineWidth = 8; g.beginPath(); g.moveTo(-58, -3); g.lineTo(20, -3); g.stroke();
    g.restore();
  }

  function phoneIcon(g, c, t) {                 // c = {x, y, a, on: 0..1 đang phát sóng, s}
    if (c.a <= 0.01) return;
    g.save();
    g.globalAlpha = c.a; g.translate(c.x, c.y); g.scale(c.s, c.s);
    if (c.on > 0.05) {
      const far = 80 + 90 * (c.r === undefined ? 1 : c.r);
      waves(g, 0, 0, t, '255,210,31', 70, far, -0.7, 0.7, c.on);
      waves(g, 0, 0, t, '255,210,31', 70, far, Math.PI - 0.7, Math.PI + 0.7, c.on);
    }
    g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 30; g.shadowOffsetY = 12;
    g.fillStyle = '#0d1018'; rrect(g, -52, -96, 104, 192, 22); g.fill();
    g.shadowColor = 'transparent';
    g.strokeStyle = '#e8edf5'; g.lineWidth = 5; rrect(g, -52, -96, 104, 192, 22); g.stroke();
    g.fillStyle = c.on > 0.5 ? '#ffd21f' : '#2faa5c'; rrect(g, -38, -74, 76, 148, 10); g.fill();
    if (c.on > 0.5) { g.strokeStyle = '#0b1220'; g.lineWidth = 8; g.lineCap = 'round';
      for (let i = 0; i < 4; i++) { g.beginPath(); g.moveTo(-24 + i * 16, 22); g.lineTo(-24 + i * 16, 22 - 12 - i * 12); g.stroke(); } }
    else planeIcon(g, 0, 0, 0.55, -Math.PI / 2, '#fff');
    g.restore();
  }

  function toggle(g, x, y, k, s) {              // công tắc chế độ máy bay, k = 0 tắt, 1 bật
    g.save(); g.translate(x, y); g.scale(s, s);
    g.fillStyle = k > 0.5 ? '#2faa5c' : '#59657c';
    rrect(g, -90, -48, 180, 96, 48); g.fill();
    g.fillStyle = '#fff'; g.beginPath(); g.arc(-42 + 84 * k, 0, 40, 0, 7); g.fill();
    planeIcon(g, -42 + 84 * k, 0, 0.5, -Math.PI / 2, k > 0.5 ? '#2faa5c' : '#59657c');
    g.restore();
  }

  /* ── hình tự làm: nền trời, trạm, giao diện ── */
  function sky(g, t) {
    const s = g.createLinearGradient(0, 0, 0, VH);
    s.addColorStop(0, '#2c5f9a'); s.addColorStop(0.55, '#8fbbe3'); s.addColorStop(1, '#d9e8f5');
    g.fillStyle = s; g.fillRect(0, 0, VW, VH);
    g.fillStyle = 'rgba(255,255,255,.55)';
    [[0.2, 380, 1.0], [0.7, 470, 0.8], [0.45, 560, 1.2]].forEach((c, i) => {
      const x = ((c[0] * VW - t * (30 + i * 12)) % (VW + 400) + VW + 400) % (VW + 400) - 200;
      g.beginPath(); g.ellipse(x, c[1], 150 * c[2], 34 * c[2], 0, 0, 7); g.fill();
    });
  }

  function minimal(g, s) { pill(g, 'hình minh họa', 900, 1200, 'rgba(9,16,32,.85)', '#c9d4ea', 24, s); }

  function tile(g, x, y, w, h, color, on, draw) {
    g.fillStyle = on ? color : 'rgba(255,255,255,.22)';
    rrect(g, x, y, w, h, 30); g.fill();
    g.save(); g.translate(x + w / 2, y + h / 2); draw(on); g.restore();
  }

  function bars(g, x, y, k) {                    // vạch sóng trên thanh trạng thái, k = 0 mất sóng
    for (let i = 0; i < 4; i++) {
      g.fillStyle = k > 0.5 ? '#fff' : 'rgba(255,255,255,.25)';
      rrect(g, x + i * 13, y - 8 - i * 6, 9, 8 + i * 6, 2); g.fill();
    }
  }

  /* ── từng cảnh ── */
  const SCENES = {
    hook(g, x, tau, t, p) {
      band(g, 'vna', 1240 + 120 * p, mix(0.44, 0.56, p), 0.48, mix(740, 830, p));
      pill(g, 'chế độ máy bay: CHƯA BẬT', 450, 1045, '#fff', '#0b1220', 36, seg(tau, 0.15, 0.3));
      const k = seg(tau, 0.5, 0.35);
      badge(g, 200, 650, 66 + bob(t, 5, 4, 0), '?', '#e8452f', k);
    },

    remind(g, x, tau, t, p) {
      rlPhoto(g, 'seat', [0.73, 0.45, 1.0 + 0.09 * p], 0);
      rlScrim(g, 0.18);
      const k = seg(tau, 0.2, 0.35);
      if (k > 0) {
        g.save(); g.globalAlpha = k; g.translate(0, (1 - k) * 40);
        card(g, 90, 640, 900, 170);
        planeIcon(g, 185, 725, 0.9, -Math.PI / 2, '#ffd21f');
        text(g, '“Quý khách vui lòng', 270, 695, 44, '#fff', 700, 'left');
        text(g, 'bật chế độ máy bay”', 270, 758, 44, '#fff', 700, 'left');
        g.restore();
      }
      pill(g, 'mỗi chuyến', 260, 1045, '#ffd21f', '#0b1220', 40, seg(t, at(x, 'chuyến', -0.1), 0.3));
      pill(g, 'vì sao?', 760, 1045, '#fff', '#0b1220', 40, seg(t, at(x, 'lý', -0.2), 0.3));
    },

    hunt(g, x, tau, t, p) {
      sky(g, t);
      const ground = 1130;
      g.fillStyle = '#56704f'; g.fillRect(0, ground, VW, VH - ground);
      g.fillStyle = '#3e5539'; g.fillRect(0, ground, VW, 14);
      const px = 540 + bob(t, 1.2, 18, 0), py = 650 + bob(t, 1.7, 10, 1);
      const gap = 330, shift = (tau * 260) % gap;
      const masts = [];
      for (let i = -1; i < 5; i++) masts.push(i * gap + 120 - shift + 165);
      // trạm gần máy bay nhất là trạm điện thoại đang đòi nối
      let near = masts[0];
      masts.forEach(m => { if (Math.abs(m - px) < Math.abs(near - px)) near = m; });
      const ask = seg(t, at(x, 'đòi', -0.2), 0.3);
      masts.forEach(m => {
        mast(g, m, ground - 50, t);
        if (m === near && ask > 0) badge(g, m + 52, ground - 106, 24, '!', '#e8452f', ask);
      });
      if (ask > 0) {
        g.save(); g.globalAlpha = ask;
        g.strokeStyle = '#ffd21f'; g.lineWidth = 7; g.setLineDash([18, 16]); g.lineDashOffset = -t * 120;
        g.beginPath(); g.moveTo(px, py + 40); g.lineTo(near, ground - 96); g.stroke(); g.setLineDash([]);
        g.restore();
      }
      waves(g, px, py + 30, t, '255,210,31', 60, 240, 0.4, Math.PI - 0.4, 0.9);
      planeIcon(g, px, py, 1.7, 0, '#fff');
      pill(g, 'lướt rất nhanh', 300, 560, '#fff', '#0b1220', 36, seg(t, at(x, 'lướt', -0.1), 0.3));
      pill(g, 'nối lại từng trạm', 540, 1200, '#ffd21f', '#0b1220', 40, seg(t, at(x, 'từng', -0.2), 0.3));
    },

    lab(g, x, tau, t, p) {
      backdrop(g, 'panel', 0.25);
      const cx = 360, cy = 830, R = 210, off = seg(t, at(x, 'làm', -0.3), 0.6);
      g.fillStyle = '#0a0f1c'; g.beginPath(); g.arc(cx, cy, R, 0, 7); g.fill();
      g.strokeStyle = off > 0.3 ? '#ff5a44' : '#c9d4ea'; g.lineWidth = 9; g.stroke();
      g.fillStyle = '#c9d4ea';
      for (let i = 0; i < 36; i++) {
        const a = i * Math.PI / 18, r = i % 3 ? R - 24 : R - 38;
        g.fillRect(cx + Math.cos(a) * r - 3, cy + Math.sin(a) * r - 3, 6, 6);
      }
      const a = -1.9 + Math.sin(t * 1.3) * 0.05 + off * (1.5 + Math.sin(t * 23) * 0.35);
      g.strokeStyle = off > 0.3 ? '#ff5a44' : '#ffd21f'; g.lineWidth = 14; g.lineCap = 'round';
      g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + Math.cos(a) * (R - 55), cy + Math.sin(a) * (R - 55)); g.stroke();
      planeIcon(g, cx, cy, 0.7, -Math.PI / 2, '#7fe9ff');
      const ruler = seg(t, at(x, 'cách', -0.1), 0.4);
      if (ruler > 0) {
        g.save(); g.globalAlpha = ruler;
        g.strokeStyle = '#fff'; g.lineWidth = 6; g.setLineDash([14, 16]);
        g.beginPath(); g.moveTo(cx + R + 14, cy); g.lineTo(830, cy); g.stroke(); g.setLineDash([]);
        g.restore();
        pill(g, '30 cm', 690, cy - 58, '#ffd21f', '#0b1220', 48, ruler);
      }
      pill(g, 'phòng thí nghiệm · Anh', 540, 600, '#fff', '#0b1220', 36, seg(tau, 0.2, 0.3));
      pill(g, 'gần hết kim chỉ sai', 540, 1100, '#ff5a44', '#fff', 40, seg(t, at(x, 'sai', -0.4), 0.3));
      minimal(g, 1);
    },

    study(g, x, tau, t, p) {
      band(g, 'panel', 1650 + 110 * p, 0.33, 0.33, 810);
      g.fillStyle = 'rgba(6,9,16,.12)'; g.fillRect(0, 0, VW, VH);
      pill(g, 'ngoài đời · 2 nghiên cứu ở Mỹ', 540, 615, '#fff', '#0b1220', 36, seg(tau, 0.15, 0.3));
      const k = seg(t, at(x, 'không', -0.1), 0.35);
      badge(g, 180, 1000, 62, '✓', '#2faa5c', k);
      pill(g, 'chưa thấy bằng chứng', 560, 1000, '#2faa5c', '#fff', 42, seg(t, at(x, 'bằng', -0.1), 0.3));
    },

    fine(g, x, tau, t, p) {
      band(g, 'vna', 1220 + 90 * p, 0.5, 0.48, 770);
      const s = seg(t, at(x, 'phạt', -0.1), 0.25);
      if (s > 0) {
        g.save();
        g.translate(540, 985); g.rotate(-0.06); g.scale(1.6 - 0.6 * s, 1.6 - 0.6 * s); g.globalAlpha = s;
        card(g, -420, -100, 840, 200);
        g.strokeStyle = '#ff5a44'; g.lineWidth = 10; rrect(g, -400, -82, 800, 164, 26); g.stroke();
        text(g, '3 – 5 triệu đồng', 0, -12, 76, '#ffd21f');
        text(g, 'Nghị định 162/2018, Điều 8', 0, 48, 30, '#c9d4ea', 600);
        g.restore();
      }
      pill(g, 'cái giá thật', 540, 615, '#ffd21f', '#0b1220', 40, seg(tau, 0.2, 0.3));
      pill(g, 'khi KHÔNG được phép', 540, 1160, '#fff', '#0b1220', 34, seg(t, at(x, 'khi', -0.1), 0.3));
    },

    howto(g, x, tau, t, p) {
      const bg = g.createLinearGradient(0, 0, 0, VH);
      bg.addColorStop(0, '#9fb6d6'); bg.addColorStop(1, '#e6edf6');
      g.fillStyle = bg; g.fillRect(0, 0, VW, VH);
      const X = 330, Y = 560, W = 420, H = 680;       // mép dưới máy 1240, trên vùng phụ đề
      g.save();
      g.shadowColor = 'rgba(0,0,0,.45)'; g.shadowBlur = 40; g.shadowOffsetY = 18;
      g.fillStyle = '#0d1018'; rrect(g, X - 16, Y - 16, W + 32, H + 32, 56); g.fill();
      g.restore();
      g.save(); rrect(g, X, Y, W, H, 44); g.clip();
      const wall = g.createLinearGradient(X, Y, X + W, Y + H);
      wall.addColorStop(0, '#3a2f6b'); wall.addColorStop(1, '#d1647a');
      g.fillStyle = wall; g.fillRect(X, Y, W, H);
      text(g, '09:41', X + W / 2, Y + 190, 92, '#fff', 300);
      const sw = seg(t, at(x, 'vuốt', -0.1), 0.55);       // màn điều khiển kéo xuống
      const tap = seg(t, at(x, 'chạm', 0.1), 0.25);         // ô máy bay sáng lên
      bars(g, X + W - 120, Y + 44, 1 - tap);
      if (sw > 0) {
        g.fillStyle = 'rgba(20,24,34,' + 0.78 * sw + ')'; g.fillRect(X, Y, W, H * sw);
        g.save(); g.translate(0, -H * (1 - sw));
        const tx = X + 40, ty = Y + 110, tw = 155, th = 155, gp = 30;
        tile(g, tx, ty, tw, th, '#ff9f0a', tap > 0.5, on => planeIcon(g, 0, 0, 0.75, -Math.PI / 2, on ? '#fff' : '#fff'));
        tile(g, tx + tw + gp, ty, tw, th, '#2faa5c', tap < 0.5, () => { g.fillStyle = '#fff';
          for (let i = 0; i < 4; i++) { rrect(g, -34 + i * 20, 20 - 14 - i * 12, 12, 14 + i * 12, 3); g.fill(); } });
        tile(g, tx, ty + th + gp, tw, th, '#0a84ff', true, () => {
          g.strokeStyle = '#fff'; g.lineWidth = 9; g.lineCap = 'round';
          [44, 28, 12].forEach(r => { g.beginPath(); g.arc(0, 22, r, -2.3, -0.84); g.stroke(); }); });
        tile(g, tx + tw + gp, ty + th + gp, tw, th, '#0a84ff', true, () => {
          g.strokeStyle = '#fff'; g.lineWidth = 8; g.lineJoin = 'round';
          g.beginPath(); g.moveTo(-18, -22); g.lineTo(18, 14); g.lineTo(0, 32); g.lineTo(0, -32); g.lineTo(18, -14); g.lineTo(-18, 22); g.stroke(); });
        g.restore();
      }
      g.restore();
      // ngón tay: vuốt từ góc trên xuống, rồi chạm ô máy bay
      const fx = sw < 1 ? mix(X + W - 60, X + W - 90, sw) : mix(X + W - 90, X + 40 + 77, seg(t, at(x, 'chạm', -0.5), 0.5));
      const fy = sw < 1 ? mix(Y + 20, Y + 330, sw) : mix(Y + 330, Y + 110 + 77, seg(t, at(x, 'chạm', -0.5), 0.5));
      const press = tap > 0 && tap < 1 ? 0.85 : 1;
      if (tau > 0.25) {
        g.save(); g.globalAlpha = 0.9;
        g.fillStyle = 'rgba(255,255,255,.85)'; g.strokeStyle = 'rgba(0,0,0,.35)'; g.lineWidth = 4;
        g.beginPath(); g.arc(fx, fy, 34 * press, 0, 7); g.fill(); g.stroke();
        g.restore();
      }
      pill(g, 'CHẾ ĐỘ MÁY BAY: BẬT', 540, 470, '#ff9f0a', '#fff', 36, tap);
      minimal(g, 1);
    },

    motto(g, x, tau, t, p) {
      rlPhoto(g, 'window', [0.5, 0.45, 1.0 + 0.06 * p], 0);
      rlScrim(g, 0.3);
      const a = seg(t, at(x, 'thắt', -0.1), 0.3), b = seg(t, at(x, 'tắt', -0.1), 0.3);
      if (a > 0) {
        g.save(); g.globalAlpha = a; card(g, 110, 760, 860, 150);
        g.strokeStyle = '#c9d4ea'; g.lineWidth = 14; g.lineCap = 'round';
        g.beginPath(); g.moveTo(170, 835); g.lineTo(330, 835); g.stroke();
        g.fillStyle = '#c9d4ea'; rrect(g, 230, 808, 60, 54, 10); g.fill();
        text(g, 'Thắt dây an toàn', 380, 835, 46, '#fff', 800, 'left');
        g.restore();
      }
      if (b > 0) {
        g.save(); g.globalAlpha = b; card(g, 110, 950, 860, 150);
        toggle(g, 260, 1025, b, 0.95);
        text(g, 'Tắt sóng', 380, 1025, 46, '#fff', 800, 'left');
        g.restore();
      }
    },

    ask(g, x, tau, t, p) {
      const map = rlPhoto(g, 'phone', [0.567, 0.5, 1.0 + 0.06 * p], 0);
      rlScrim(g, 0.08);
      const q = PHONE.map(c => map(c[0], c[1]));
      g.save();
      g.beginPath(); q.forEach((c, i) => i ? g.lineTo(c[0], c[1]) : g.moveTo(c[0], c[1])); g.closePath(); g.clip();
      g.fillStyle = '#12151b'; g.fillRect(0, 0, VW, VH);
      planeIcon(g, 540, 660, 1.5, -Math.PI / 2, '#c9d4ea');
      text(g, 'Chế độ máy bay', 540, 790, 40, '#fff');
      const pulse = (t * 0.9) % 1;
      g.strokeStyle = 'rgba(255,210,31,' + (1 - pulse) + ')'; g.lineWidth = 8;
      rrect(g, 445 - 30 * pulse, 838 - 30 * pulse, 190 + 60 * pulse, 106 + 60 * pulse, 60); g.stroke();
      toggle(g, 540, 891, 0, 1);
      g.restore();
      pill(g, 'BẬT ?', 890, 890, '#ffd21f', '#0b1220', 44, seg(tau, 0.8, 0.3));
    },
  };

  /* ── chuyển cảnh ── */
  function push(g, k, dir, t, a, b) {
    const layer = (dx, dy, fn) => {
      g.save(); g.translate(dx, dy);
      g.beginPath(); g.rect(0, 0, VW, VH); g.clip();
      g.fillStyle = '#05080f'; g.fillRect(0, 0, VW, VH);
      fn(); g.restore();
    };
    if (k >= 1) return b();
    if (dir === 'side') { layer(-0.35 * VW * k, 0, a); layer(VW * (1 - k), 0, b); return; }
    const s = dir === 'dive' ? 1 : -1;
    layer(0, -s * 0.35 * VH * k, a);
    layer(0, s * VH * (1 - k), b);
    g.fillStyle = 'rgba(0,0,0,.55)'; g.fillRect(0, s > 0 ? VH * (1 - k) - 10 : VH * k, VW, 10);
  }

  function swap(g, t, when, dir, a, b) {
    const k = easeIO(clamp((t - when) / 0.45));
    if (k <= 0) a(); else push(g, k, dir, t, a, b);
  }

  /* chỗ đứng của chiếc điện thoại ở từng cảnh */
  const spot = (x, y, a, on, s, r) => ({ x, y, a, on, s, r: r === undefined ? 1 : r });
  const HERO = {
    hook: () => spot(890, 960, 1, 1, 1),
    remind: () => spot(880, 900, 1, 1, 0.9),
    hunt: () => spot(540, 650, 0, 1, 0.5),
    lab: () => spot(900, 830, 1, 1, 1.05),
    study: () => spot(900, 820, 1, 1, 0.85),
    fine: () => spot(900, 760, 1, 1, 0.85),
    howto: () => spot(540, 900, 0, 1, 1.6),
    motto: (x, t) => spot(880, 640, 1, 1 - seg(t, at(x, 'tắt', 0.1), 0.3), 0.85),
    ask: () => spot(540, 760, 0, 0, 1.4),
  };

  function heroAt(list, i, t) {
    const x = list[i], tau = t - x.from, cur = HERO[x.b.k](x, t);
    const T = 0.55;
    if (!i || tau >= T) return cur;
    const prev = HERO[list[i - 1].b.k](list[i - 1], list[i - 1].to);
    const k = easeIO(clamp(tau / T)), out = {};
    ['x', 'y', 'a', 'on', 's', 'r'].forEach(n => { out[n] = mix(prev[n], cur[n], k); });
    return out;
  }

  const DIR = { remind: 'side', hunt: 'rise', lab: 'side', study: 'side', fine: 'side', howto: 'side', motto: 'side', ask: 'side' };

  window.SCENE = {
    draw(g, s) {
      const x = s.list[s.i], prev = s.list[s.i - 1];
      const run = (it, now) => {
        g.save();
        SCENES[it.b.k](g, it, now - it.from, now, clamp((now - it.from) / (it.to - it.from)));
        g.restore();
      };
      g.fillStyle = '#05080f'; g.fillRect(0, 0, VW, VH);
      const k = prev ? easeIO(clamp(s.tau / 0.45)) : 1;
      push(g, k, DIR[x.b.k], s.t, () => run(prev, prev.to), () => run(x, s.t));
      phoneIcon(g, heroAt(s.list, s.i, s.t), s.t);
    },
  };
})();
