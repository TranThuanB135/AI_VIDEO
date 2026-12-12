/* Biên đạo riêng của video "Quên bật chế độ máy bay, máy bay có rơi không?".
   reel.js gọi SCENE.draw() mỗi khung; tiêu đề và phụ đề vẫn do reel.js lo (HTML).
   Chuyển cảnh có nghĩa, không chớp trắng:
     side  câu chuyện đi tiếp (cảnh mới đẩy từ phải sang)
     dive  chuyện vụ rơi: hình đi XUỐNG (cảnh mới đẩy từ dưới lên)
     rise  quay về hiện tại, ngẩng lên (cảnh mới đẩy từ trên xuống)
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

  function phoneIcon(g, c, t) {                 // c = {x, y, a, on: 0..1 đang phát sóng, s}
    if (c.a <= 0.01) return;
    g.save();
    g.globalAlpha = c.a; g.translate(c.x, c.y); g.scale(c.s, c.s);
    if (c.on > 0.05) {
      waves(g, 0, 0, t, '255,210,31', 80, 170, -0.7, 0.7, c.on);
      waves(g, 0, 0, t, '255,210,31', 80, 170, Math.PI - 0.7, Math.PI + 0.7, c.on);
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

  /* ── từng cảnh ── */
  const SCENES = {
    land(g, x, tau, t, p) {
      band(g, 'vna', 1240 + 120 * p, mix(0.44, 0.56, p), 0.48, mix(740, 830, p));
      pill(g, 'chế độ máy bay: CHƯA BẬT', 450, 1045, '#fff', '#0b1220', 36, seg(tau, 0.15, 0.3));
      const ok = at(x, 'gần', -0.1);
      badge(g, 180, 640, 62, '✓', '#2faa5c', seg(t, ok, 0.3));
      pill(g, 'vẫn hạ cánh', 420, 640, '#2faa5c', '#fff', 40, seg(t, ok + 0.15, 0.3));
    },

    radio(g, x, tau, t, p) {
      const turn = at(x, 'làm', -0.25);
      swap(g, t, turn, 'side', () => {
        const map = band(g, 'radio', 1780 + 160 * clamp(tau / 5), 0.68, 0.5, 930);
        const q = map(0.745, 0.3);
        waves(g, q[0], q[1], t, '127,233,255', 190, 470, Math.PI - 0.55, Math.PI + 0.55);
        waves(g, q[0], q[1], t, '127,233,255', 190, 470, -0.55, 0.55);
        pill(g, 'NĂM 1966', 215, 660, '#ffd21f', '#0b1220', 44, seg(t, at(x, '1966', -0.1), 0.3));
        pill(g, 'đài radio cầm tay', 540, 1045, '#fff', '#0b1220', 38, seg(t, at(x, 'đài', -0.1), 0.3));
      }, () => {
        const map = band(g, 'panel', 1750 + 90 * clamp((t - turn) / 3), 0.33, 0.3, 800);
        const q = map(0.27, 0.378);
        g.strokeStyle = '#ff5a44'; g.lineWidth = 10;
        g.beginPath(); g.arc(q[0] + Math.sin(t * 34) * 7, q[1] + Math.cos(t * 29) * 5, 128, 0, 7); g.stroke();
        waves(g, 40, q[1], t, '127,233,255', 140, q[0] + 60, -0.45, 0.45);
        pill(g, 'thiết bị dẫn đường bị nhiễu', 540, 1045, '#ff5a44', '#fff', 40, seg(t, turn + 0.4, 0.3));
      });
    },

    allow(g, x, tau, t, p) {
      rlPhoto(g, 'seat', [0.73, 0.45, 1.0 + 0.09 * p], 0);
      rlScrim(g, 0.14);
      pill(g, '2013 · SAU 9 THÁNG NGHIÊN CỨU', 540, 625, '#fff', '#0b1220', 38, seg(tau, 0.3, 0.3));
      const on = at(x, 'bật', -0.1), k = seg(t, on, 0.35), inn = seg(t, at(x, 'miễn', -0.3), 0.3);
      if (inn > 0) {
        g.save(); g.globalAlpha = inn; g.translate((1 - inn) * -500, 0);
        card(g, 80, 920, 920, 150);
        text(g, 'Chế độ máy bay', 140, 997, 52, '#fff', 800, 'left');
        toggle(g, 860, 996, k, 1.05);
        g.restore();
      }
    },

    tower(g, x, tau, t, p) {
      band(g, 'tower', 1200 + 60 * p, 0.465, 0.2, 800);
      g.fillStyle = 'rgba(6,9,16,.18)'; g.fillRect(0, 0, VW, VH);
      const px = 540 + bob(t, 4, 26, 0), py = 635;
      waves(g, px, py, t, '255,210,31', 90, 520, 0.35, Math.PI - 0.35);
      planeIcon(g, px, py, 1.5, 0, '#fff');
      const hit = at(x, 'trạm', 0.2);
      [[150, 990], [350, 1050], [730, 1050], [930, 990]].forEach((q, i) => {
        mast(g, q[0], q[1], t);
        badge(g, q[0] + 52, q[1] - 52, 24, '!', '#e8452f', seg(t, hit + i * 0.18, 0.25));
      });
      pill(g, 'trạm sóng dưới đất bị rối', 540, 800, '#ffd21f', '#0b1220', 40, seg(t, hit + 0.3, 0.3));
    },

    crash(g, x, tau, t, p) {
      const map = band(g, 'navajo', 1200 + 100 * p, 0.5, 0.5, 790);
      /* xóa số đăng ký: đây là máy bay khác, không để người xem gắn tai nạn cho nó */
      const im = photos.navajo, c0 = map(0.672, 0.514), c1 = map(0.787, 0.562);
      g.drawImage(im, 0.660 * im.width, 0.514 * im.height, 0.004 * im.width, 0.048 * im.height, c0[0], c0[1], c1[0] - c0[0], c1[1] - c0[1]);
      g.fillStyle = 'rgba(6,9,16,.22)'; g.fillRect(0, 0, VW, VH);
      pill(g, 'CHRISTCHURCH · 6/6/2003', 540, 615, '#fff', '#0b1220', 40, seg(t, at(x, 'New', -0.1), 0.3));
      pill(g, 'ảnh cùng loại, không phải chiếc gặp nạn', 540, 980, 'rgba(9,16,32,.9)', '#c9d4ea', 28, seg(tau, 0.5, 0.3));
      pill(g, '8 người thiệt mạng', 540, 1055, '#e8452f', '#fff', 46, seg(t, at(x, 'tám', -0.1), 0.3));
    },

    call(g, x, tau, t, p) {
      rlPhoto(g, 'night', [0.55, 0.55, 1.05 + 0.08 * p], 0);
      rlScrim(g, 0.5);
      const inn = seg(t, at(x, 'điện', -0.2), 0.3);
      if (inn > 0) {
        g.save(); g.globalAlpha = inn; g.translate(0, (1 - inn) * -60);
        card(g, 150, 570, 780, 130);
        g.fillStyle = '#2faa5c'; g.beginPath(); g.arc(235, 635, 42, 0, 7); g.fill();
        text(g, '📞', 235, 639, 42, '#fff');
        text(g, 'Đang gọi: Nhà', 305, 637, 46, '#fff', 800, 'left');
        const s = Math.floor(clamp((t - x.from) / (x.to - x.from)) * 189);
        text(g, Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'), 895, 637, 40, '#7fe9ff', 600, 'right');
        g.restore();
      }
      /* đồng hồ dẫn đường hạ cánh: kim ngang bị đẩy lệch */
      const cx = 540, cy = 885, R = 165, off = seg(t, at(x, 'sai', -0.2), 0.7);
      g.fillStyle = '#0a0f1c'; g.beginPath(); g.arc(cx, cy, R, 0, 7); g.fill();
      g.strokeStyle = '#c9d4ea'; g.lineWidth = 8; g.stroke();
      g.fillStyle = '#c9d4ea';
      for (let i = -2; i <= 2; i++) if (i) { g.beginPath(); g.arc(cx + i * 48, cy, 8, 0, 7); g.fill(); g.beginPath(); g.arc(cx, cy + i * 48, 8, 0, 7); g.fill(); }
      const ny = cy - 78 * off + Math.sin(t * 27) * 6 * off;
      g.lineCap = 'round'; g.lineWidth = 11;
      g.strokeStyle = '#fff'; g.beginPath(); g.moveTo(cx, cy - 125); g.lineTo(cx, cy + 125); g.stroke();
      g.strokeStyle = off > 0.3 ? '#ff5a44' : '#ffd21f'; g.beginPath(); g.moveTo(cx - 125, ny); g.lineTo(cx + 125, ny); g.stroke();
      planeIcon(g, cx, cy, 0.55, -Math.PI / 2, '#7fe9ff');
      pill(g, 'có thể đã chỉ sai', 800, 750, '#ff5a44', '#fff', 34, seg(t, at(x, 'sai', 0.1), 0.3));
      pill(g, 'hình minh họa', 540, 1085, 'rgba(9,16,32,.9)', '#c9d4ea', 26, 1);
    },

    verdict(g, x, tau, t, p) {
      rlPhoto(g, 'window', [0.5, 0.45, 1.0 + 0.08 * p], 0);
      rlScrim(g, 0.62);
      card(g, 60, 560, 960, 520);
      const A = [130, 640], B = [950, 990];
      g.setLineDash([18, 20]); g.strokeStyle = '#7fe9ff'; g.lineWidth = 8;
      g.beginPath(); g.moveTo(A[0], A[1]); g.lineTo(B[0], B[1]); g.stroke(); g.setLineDash([]);
      g.fillStyle = '#c9d4ea'; g.fillRect(875, 996, 125, 14);           // đường băng
      for (let i = 0; i < 9; i++) {                                     // cây
        const tx = 480 + i * 34, h = 34 + 26 * stRand(i, 4);
        g.fillStyle = '#245b3c'; g.beginPath(); g.moveTo(tx - 22, 1010); g.lineTo(tx, 1010 - h); g.lineTo(tx + 22, 1010); g.fill();
      }
      const path = [[130, 640], [330, 725], [480, 850], [610, 968]];
      const k = clamp((t - x.from - 0.2) / Math.max(1, (x.to - x.from) * 0.55));
      let n = k * (path.length - 1), i = Math.min(path.length - 2, Math.floor(n)), u = n - i;
      const px = mix(path[i][0], path[i + 1][0], u), py = mix(path[i][1], path[i + 1][1], u);
      g.strokeStyle = '#ffb347'; g.lineWidth = 10; g.lineCap = 'round';
      g.beginPath(); g.moveTo(path[0][0], path[0][1]);
      for (let j = 1; j <= i; j++) g.lineTo(path[j][0], path[j][1]);
      g.lineTo(px, py); g.stroke();
      planeIcon(g, px, py, 0.8, Math.atan2(path[i + 1][1] - path[i][1], path[i + 1][0] - path[i][0]), '#fff');
      text(g, 'đường đúng', 790, 850, 34, '#7fe9ff', 800);
      text(g, 'đường đã bay', 270, 860, 34, '#ffb347', 800);
      const no = at(x, 'quá', -0.1), why = at(x, 'phân', -0.3);
      pill(g, 'sóng điện thoại', 665, 640, '#fff', '#0b1220', 36, seg(t, at(x, 'sóng', -0.1), 0.3));
      badge(g, 915, 640, 38, '✕', '#e8452f', seg(t, no, 0.3));
      pill(g, 'nhiều khả năng: PHÂN TÂM', 540, 1052, '#ffd21f', '#0b1220', 40, seg(t, why, 0.3));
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
      pill(g, 'dùng máy khi KHÔNG được phép', 540, 615, '#fff', '#0b1220', 36, seg(t, at(x, 'khi', -0.1), 0.3));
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
  const spot = (x, y, a, on, s) => ({ x, y, a, on, s });
  const HERO = {
    land: () => spot(890, 960, 1, 1, 1),
    radio: () => spot(900, 930, 0, 1, 0.8),
    allow: (x, t) => spot(890, 760, 1, 1 - seg(t, at(x, 'bật', 0.1), 0.3), 0.95),
    tower: () => spot(540, 635, 0, 1, 0.5),
    crash: () => spot(890, 960, 0, 1, 0.8),
    call: () => spot(890, 960, 0, 1, 0.8),
    verdict: () => spot(890, 960, 0, 1, 0.8),
    fine: () => spot(900, 760, 1, 1, 0.85),
    ask: () => spot(540, 760, 0, 0, 1.4),
  };

  function heroAt(list, i, t) {
    const x = list[i], tau = t - x.from, cur = HERO[x.b.k](x, t);
    const T = 0.55;
    if (!i || tau >= T) return cur;
    const prev = HERO[list[i - 1].b.k](list[i - 1], list[i - 1].to);
    const k = easeIO(clamp(tau / T)), out = {};
    ['x', 'y', 'a', 'on', 's'].forEach(n => { out[n] = mix(prev[n], cur[n], k); });
    return out;
  }

  const DIR = { radio: 'side', allow: 'side', tower: 'side', crash: 'dive', call: 'side', verdict: 'side', fine: 'rise', ask: 'side' };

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
