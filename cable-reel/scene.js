/* Biên đạo riêng của video "Internet của bạn không ở trên mây".
   reel.js gọi SCENE.draw() mỗi khung; tiêu đề và phụ đề vẫn do reel.js lo (HTML).
   Chuyển cảnh có nghĩa, không chớp trắng:
     dive  máy quay LẶN xuống (cảnh mới đẩy từ dưới lên, có mép nước)
     side  đi DỌC sợi cáp (cảnh mới đẩy từ phải sang)
     rise  máy quay NGOI lên (cảnh mới đẩy từ trên xuống)
   Một xung sáng ("dữ liệu của bạn") chạy xuyên các cảnh. Mọi thứ tính từ t. */
(function () {
  const mix = (a, b, k) => a + (b - a) * k;
  const cue = (x, w) => rlCue(x, w, 0, 1);
  const seg = (t, from, dur) => ease(clamp((t - from) / dur));
  const PHONE = [[0.353, 0.172], [0.771, 0.173], [0.793, 0.838], [0.344, 0.841]];
  const ZIG = [[0.153, 0.476], [0.305, 0.374], [0.392, 0.374], [0.555, 0.482], [0.645, 0.482], [0.800, 0.375]];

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

  /* nền mờ: chính ảnh đó thu thật nhỏ rồi phóng lên */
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
    g.drawImage(c, -40, -40, VW + 80, VH + 80);
    g.fillStyle = 'rgba(5,8,15,' + dim + ')'; g.fillRect(0, 0, VW, VH);
  }

  /* ảnh ngang giữ đủ bề rộng: điểm (fx, fy) của ảnh nằm ở (540, cy), mép trên dưới tan vào nền */
  const feathered = {};
  function band(g, key, w, fx, fy, cy, dim) {
    const im = photos[key], h = w * im.height / im.width;
    const id = key + '|' + Math.round(w / 40);
    let c = feathered[id];
    if (!c) {
      c = feathered[id] = document.createElement('canvas');
      c.width = Math.min(im.width, 1800); c.height = Math.round(c.width * im.height / im.width);
      const q = c.getContext('2d');
      q.drawImage(im, 0, 0, c.width, c.height);
      q.globalCompositeOperation = 'destination-in';
      const m = q.createLinearGradient(0, 0, 0, c.height);
      m.addColorStop(0, 'rgba(0,0,0,0)'); m.addColorStop(0.16, '#000'); m.addColorStop(0.84, '#000'); m.addColorStop(1, 'rgba(0,0,0,0)');
      q.fillStyle = m; q.fillRect(0, 0, c.width, c.height);
    }
    backdrop(g, key, 0.55);
    const x = 540 - fx * w, y = cy - fy * h;
    g.drawImage(c, x, y, w, h);
    if (dim !== 0) rlScrim(g, dim || 0);
    return (u, v) => [x + u * w, y + v * h];
  }

  function wave(g, y, t) {                  // mép nước chạy ngang giữa hai cảnh
    g.strokeStyle = '#7fe9ff'; g.lineWidth = 7;
    g.shadowColor = '#7fe9ff'; g.shadowBlur = 26;
    g.beginPath();
    for (let x = 0; x <= VW; x += 30) {
      const v = y + Math.sin(x * 0.018 + t * 9) * 16;
      x ? g.lineTo(x, v) : g.moveTo(x, v);
    }
    g.stroke(); g.shadowColor = 'transparent';
  }

  function push(g, k, dir, t, a, b) {       // a = cảnh cũ, b = cảnh mới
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
    wave(g, s > 0 ? VH * (1 - k) : VH * k, t);
  }

  /* chuyển ảnh ngay trong một câu */
  function swap(g, t, at, dir, a, b) {
    const k = easeIO(clamp((t - at) / 0.45));
    if (k <= 0) a(); else push(g, k, dir, t, a, b);
  }

  const at2 = (x, w, d) => cue(x, w) + (d || 0);
  const SAT = [760, 668], HOME = [250, 905];

  function satellite(g, x, y, dead) {
    g.save(); g.translate(x, y); g.rotate(-0.28);
    g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 20;
    g.fillStyle = '#e8edf5'; rrect(g, -30, -34, 60, 68, 10); g.fill();
    g.shadowColor = 'transparent';
    [-1, 1].forEach(s => {
      g.fillStyle = dead ? '#5a6270' : '#3f7be0'; g.fillRect(s > 0 ? 42 : -132, -24, 90, 48);
      g.strokeStyle = '#cfe0ff'; g.lineWidth = 3;
      for (let i = 0; i <= 3; i++) { const px = (s > 0 ? 42 : -132) + i * 30; g.beginPath(); g.moveTo(px, -24); g.lineTo(px, 24); g.stroke(); }
      g.fillStyle = '#e8edf5'; g.fillRect(s > 0 ? 30 : -42, -4, 12, 8);
    });
    g.restore();
  }

  function floorScene(g, p) {               // đáy biển thật, có sợi cáp nằm trên cát
    const map = rlPhoto(g, 'floor', [0.545, 0.56, 1.02 + 0.08 * p], 0);
    rlScrim(g, 0.08);
    return map;
  }

  /* ── từng cảnh ── */
  const SCENES = {
    space(g, x, tau, t, p) {
      const turn = at2(x, 'khoảng', 0.1);
      swap(g, t, turn, 'dive', () => {
        g.fillStyle = '#02040a'; g.fillRect(0, 0, VW, VH);
        for (let i = 0; i < 90; i++) {
          g.fillStyle = 'rgba(255,255,255,' + (0.2 + 0.5 * stRand(i, 3)) + ')';
          g.fillRect(stRand(i, 1) * VW, stRand(i, 2) * VH, 3, 3);
        }
        const w = 880 * (1 + 0.06 * clamp((t - x.from) / 3));
        g.save(); g.beginPath(); g.arc(540, 900, w * 0.497, 0, 7); g.clip();
        g.drawImage(photos.earth, 540 - w / 2, 900 - w / 2, w, w); g.restore();
        rlScrim(g, 0);
        const no = at2(x, 'nhưng', -0.4);
        g.strokeStyle = t > no ? 'rgba(255,90,68,.9)' : 'rgba(127,233,255,.9)';
        g.lineWidth = 11; g.lineCap = 'round'; g.setLineDash([14, 24]); g.lineDashOffset = -t * 90;
        g.beginPath(); g.moveTo(HOME[0], HOME[1]); g.lineTo(SAT[0], SAT[1]); g.lineTo(860, 985); g.stroke();
        g.setLineDash([]);
        satellite(g, SAT[0], SAT[1] + bob(t, 3, 8, 0), t > no);
        pill(g, '📱 bạn', HOME[0], HOME[1] + 62, '#fff', '#0b1220', 36, 1);
        badge(g, SAT[0] + 120, SAT[1] + 55, 60, '✕', '#e8452f', seg(t, no, 0.3));
      }, () => {
        floorScene(g, clamp((t - turn) / 4));
        const n = Math.round(99 * ease(clamp((t - turn - 0.2) / 0.9)));
        g.save(); g.shadowColor = 'rgba(0,0,0,.65)'; g.shadowBlur = 30;
        text(g, n + '%', 540, 690, 210, '#ffd21f');
        g.restore();
        pill(g, 'mạng quốc tế đi ở đây', 540, 845, '#fff', '#0b1220', 40, seg(t, turn + 0.6, 0.3));
      });
    },

    fiber(g, x, tau, t, p) {
      const turn = at2(x, 'chạm', -0.35);
      swap(g, t, turn, 'side', () => {
        g.filter = 'brightness(1.3)';
        const map = band(g, 'hair', 1250 + 90 * clamp(tau / 3), 0.5, 0.55, 790);
        g.filter = 'none';
        const a = map(0.52, 0.84);
        pill(g, 'kẹp giấy', a[0] + 250, a[1] - 5, '#fff', '#0b1220', 34, seg(tau, 0.5, 0.3));
        pill(g, 'SỢI QUANG', 300, 625, '#ffd21f', '#0b1220', 38, seg(t, at2(x, 'sợi', 0), 0.3));
      }, () => {
        band(g, 'tir', 1420, 0.475, 0.43, 835);
        pill(g, 'chạm thành → bật ngược', 540, 668, '#ffd21f', '#0b1220', 40, seg(t, turn + 0.4, 0.3));
        pill(g, 'thử với tia laser trong thanh nhựa trong', 540, 1012, 'rgba(9,16,32,.9)', '#c9d4ea', 28, seg(t, turn + 0.55, 0.3));
      });
    },

    fade(g, x, tau, t, p) {
      band(g, 'spool', 1330 + 80 * p, 0.5, 0.5, 770);
      const km = kmAt(x, t), left = 100 * Math.pow(0.95, km);
      const inn = seg(tau, 0.2, 0.3);
      g.save(); g.globalAlpha = inn;
      g.fillStyle = 'rgba(8,13,26,.92)'; rrect(g, 80, 880, 920, 195, 34); g.fill();
      text(g, 'ĐÃ ĐI', 130, 925, 34, '#c9d4ea', 600, 'left');
      text(g, Math.round(km) + ' km', 270, 927, 54, '#fff', 800, 'left');
      text(g, 'ánh sáng còn', 950, 925, 34, '#c9d4ea', 600, 'right');
      g.fillStyle = '#273248'; rrect(g, 130, 970, 820, 74, 20); g.fill();
      const w = Math.max(16, 820 * left / 100), c = left < 8 ? '#ff5a44' : '#7fe9ff';
      g.fillStyle = c; rrect(g, 130, 970, w, 74, 20); g.fill();
      const label = left < 1 ? 'chưa tới 1%' : Math.round(left) + '%';
      text(g, label, left > 45 ? 130 + w / 2 : 150 + w, 1009, 46, left > 45 ? '#06101f' : c, 800, left > 45 ? 'center' : 'left');
      g.restore();
    },

    amp(g, x, tau, t, p) {
      const turn = at2(x, 'ăn', -0.3);
      swap(g, t, turn, 'side', () => {
        band(g, 'erbium', 1450 + 80 * clamp(tau / 3), 0.42, 0.45, 830);
        pill(g, 'SỢI PHA ERBI', 310, 640, '#ffd21f', '#0b1220', 38, seg(tau, 0.35, 0.3));
        pill(g, 'tiếp sức cho ánh sáng', 540, 1040, '#fff', '#0b1220', 36, seg(t, at2(x, 'khuếch', 0), 0.3));
      }, () => {
        band(g, 'samples', 1240 + 60 * clamp((t - turn) / 3), 0.52, 0.5, 850);
        pill(g, '⚡ 3.000 – 15.000 V', 540, 645, '#ffd21f', '#0b1220', 56, seg(t, turn + 0.4, 0.3));
        pill(g, 'điện gửi từ bờ, đi trong ruột cáp', 540, 1045, '#fff', '#0b1220', 36, seg(t, at2(x, 'bờ', 0), 0.3));
      });
    },

    shark(g, x, tau, t, p) {
      const turn = at2(x, 'khoảng', -0.3);
      swap(g, t, turn, 'side', () => {
        rlPhoto(g, 'shark', [0.5, 0.5, 1.0 + 0.12 * clamp(tau / 3)], 0);
        rlScrim(g, 0.06);
        const k = seg(t, at2(x, 'không'), 0.3);
        badge(g, 540, 800, 150, '✕', 'rgba(232,69,47,.92)', k);
        pill(g, 'CÁ MẬP: hiếm lắm', 540, 1030, '#fff', '#0b1220', 40, seg(t, at2(x, 'cá', 0), 0.3));
      }, () => {
        rlPhoto(g, 'chain', [0.35, 0.5, 1.0 + 0.08 * clamp((t - turn) / 3)], 0);
        rlScrim(g, 0.22);
        const k = ease(clamp((t - turn - 0.3) / 1.1));
        g.save(); g.translate(540, 800);
        g.fillStyle = 'rgba(8,13,26,.9)'; g.beginPath(); g.arc(0, 0, 215, 0, 7); g.fill();
        g.lineWidth = 46; g.strokeStyle = '#313c55'; g.beginPath(); g.arc(0, 0, 170, 0, 7); g.stroke();
        g.strokeStyle = '#ffd21f'; g.beginPath(); g.arc(0, 0, 170, -Math.PI / 2, -Math.PI / 2 + Math.PI * 4 / 3 * k); g.stroke();
        text(g, '2/3', 0, 8, 130, '#fff');
        g.restore();
        pill(g, 'TÀU CÁ + MỎ NEO', 540, 1048, '#ffd21f', '#0b1220', 44, seg(t, at2(x, 'tàu', -0.1), 0.3));
      });
    },

    hook(g, x, tau, t, p) {
      const turn = at2(x, 'cách', -0.2);
      swap(g, t, turn, 'side', () => {
        band(g, 'ship', 1250, 0.5, 0.52, 700);
        const sea = g.createLinearGradient(0, 850, 0, 1500);
        sea.addColorStop(0, 'rgba(14,74,110,.96)'); sea.addColorStop(1, 'rgba(3,12,26,.98)');
        g.fillStyle = sea; g.fillRect(0, 850, VW, VH - 850);
        wave(g, 850, t);
        const bed = 1060;
        g.fillStyle = '#4a4033'; g.fillRect(0, bed + 14, VW, 22);
        const down = seg(t, at2(x, 'thả', -0.2), 0.8), up = seg(t, at2(x, 'câu', 0), 0.7);
        const hy = up > 0 ? mix(bed - 6, 930, up) : mix(870, bed - 6, down);
        const endY = up > 0 ? hy + 8 : bed;                       // đầu cáp đứt đi theo móc
        g.lineCap = 'round'; g.strokeStyle = '#ffb347'; g.lineWidth = 16;
        g.beginPath(); g.moveTo(-20, bed); g.quadraticCurveTo(300, bed, 505, endY); g.stroke();
        g.beginPath(); g.moveTo(600, bed); g.lineTo(1100, bed); g.stroke();
        g.strokeStyle = '#dfe6f0'; g.lineWidth = 6;
        g.beginPath(); g.moveTo(505, 815); g.lineTo(505, hy - 30); g.stroke();
        g.lineWidth = 11;
        g.beginPath(); g.moveTo(505, hy - 34); g.lineTo(505, hy + 12);
        g.arc(478, hy + 12, 27, 0, Math.PI); g.moveTo(505, hy + 12); g.arc(532, hy + 12, 27, Math.PI, 0, true); g.stroke();
        if (up <= 0) badge(g, 600, bed - 2, 26, '!', '#e8452f', seg(tau, 0.3, 0.3));
        pill(g, 'thả móc câu cáp', 800, 940, '#ffd21f', '#0b1220', 36, seg(t, at2(x, 'móc', 0), 0.3));
      }, () => {
        band(g, 'grapnel', 1180 + 70 * clamp((t - turn) / 2.5), 0.5, 0.5, 830);
        pill(g, 'NĂM 1865', 540, 625, '#ffd21f', '#0b1220', 66, seg(t, turn + 0.35, 0.3));
        pill(g, 'thả móc tìm cáp giữa Đại Tây Dương', 540, 1048, '#fff', '#0b1220', 34, seg(t, turn + 0.55, 0.3));
      });
    },

    vn(g, x, tau, t, p) {
      rlPhoto(g, 'cafe', [0.5, 0.42, 1.18 + 0.08 * p], 0);
      rlScrim(g, 0.5);
      const hit = at2(x, 'bốn', 0);
      for (let i = 0; i < 5; i++) {
        const y = LINE(i), cut = i < 4 ? seg(t, hit + i * 0.28, 0.22) : 0;
        g.fillStyle = 'rgba(8,13,26,.82)'; rrect(g, 55, y - 36, 970, 72, 36); g.fill();
        text(g, 'tuyến ' + (i + 1), 150, y + 2, 32, cut > 0.5 ? '#ff8a78' : '#fff');
        g.lineCap = 'round'; g.lineWidth = 12; g.strokeStyle = cut > 0.5 ? '#ff5a44' : '#7fe9ff';
        const gap = 46 * cut, mid = 560 + (i % 2 ? 90 : -60);
        g.beginPath(); g.moveTo(240, y); g.lineTo(mid - gap, y + 16 * cut); g.moveTo(mid + gap, y - 16 * cut); g.lineTo(985, y); g.stroke();
        badge(g, mid, y, 28, '✕', '#e8452f', clamp((cut - 0.5) * 2));
      }
      pill(g, 'VIỆT NAM · ĐẦU 2023', 540, 610, '#fff', '#0b1220', 36, seg(tau, 0.3, 0.3));
      pill(g, '4 / 5 tuyến gặp sự cố', 540, 1062, '#ffd21f', '#0b1220', 40, seg(t, hit + 1.15, 0.3));
    },

    deep(g, x, tau, t, p) {
      const turn = at2(x, 'thật', -0.15);
      swap(g, t, turn, 'dive', () => {
        rlPhoto(g, 'clouds', [0.5, 0.5, 1.02 + 0.1 * clamp(tau / 2)], 0);
        rlScrim(g, 0.12);
        pill(g, '☁  "MÂY"', 540, 780, '#fff', '#0b1220', 72, seg(tau, 0.25, 0.3) * (1 - seg(t, turn - 0.2, 0.2)));
      }, () => {
        floorScene(g, clamp((t - turn) / 4));
        pill(g, 'đây mới là "mây"', 540, 690, '#ffd21f', '#0b1220', 54, seg(t, at2(x, 'sợi', 0), 0.3));
      });
    },

    ask(g, x, tau, t, p) {
      const map = rlPhoto(g, 'phone', [0.567, 0.5, 1.0 + 0.06 * p], 0);
      rlScrim(g, 0.1);
      const q = PHONE.map(c => map(c[0], c[1]));
      g.save();
      g.beginPath(); q.forEach((c, i) => i ? g.lineTo(c[0], c[1]) : g.moveTo(c[0], c[1])); g.closePath(); g.clip();
      g.fillStyle = '#12151b'; g.fillRect(0, 0, VW, VH);
      g.lineWidth = 12; g.lineCap = 'round'; g.strokeStyle = '#2a3140';
      g.beginPath(); g.arc(540, 780, 74, 0, 7); g.stroke();
      text(g, 'Không có mạng', 540, 930, 38, '#fff');
      text(g, 'quốc tế', 540, 980, 38, '#fff');
      g.restore();
      [['Email', 170, 690], ['Video', 905, 720], ['Công việc', 190, 925], ['Game', 905, 975]].forEach((c, i) => {
        const k = seg(tau, 0.6 + i * 0.42, 0.3);
        pill(g, c[0] + ' ?', c[1], c[2] + bob(t, 2.6, 9, i * 1.7), i % 2 ? '#ffd21f' : '#fff', '#0b1220', 40, k);
      });
    },
  };

  const LINE = i => 690 + i * 78;

  function kmAt(x, t) {
    const a = at2(x, 'qua', 0), b = at2(x, 'tới', 0.1);
    return 100 * easeIO(clamp((t - a) / Math.max(0.6, b - a)));
  }

  /* ── xung sáng: vị trí theo thời gian ở từng cảnh ── */
  const along = (pts, k) => {
    const L = [], n = pts.length - 1;
    let sum = 0;
    for (let i = 0; i < n; i++) { L.push(Math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1])); sum += L[i]; }
    let d = clamp(k) * sum;
    for (let i = 0; i < n; i++) {
      if (d <= L[i] || i === n - 1) { const u = d / L[i]; return [mix(pts[i][0], pts[i + 1][0], u), mix(pts[i][1], pts[i + 1][1], u)]; }
      d -= L[i];
    }
  };
  const dot = (p, r, a, c) => ({ x: p[0], y: p[1], r, a: a === undefined ? 1 : a, c: c || '127,233,255' });
  const loop = (t, from, period) => ((Math.max(0, t - from)) / period) % 1;

  /* ánh xạ ảnh → màn hình, cùng công thức với rlPhoto / band, để xung sáng bám đúng ảnh */
  function coverMap(key, fx, fy, zoom) {
    const im = photos[key], s = Math.max(VW / im.width, VH / im.height) * zoom, w = im.width * s, h = im.height * s;
    const x = clamp(VW / 2 - fx * w, VW - w, 0), y = clamp(VH * 0.42 - fy * h, VH - h, 0);
    return (u, v) => [x + u * w, y + v * h];
  }
  const bandMap = (key, w, fx, fy, cy) => {
    const h = w * photos[key].height / photos[key].width;
    return (u, v) => [540 - fx * w + u * w, cy - fy * h + v * h];
  };
  const floorPath = (t, turn) => {
    const m = coverMap('floor', 0.545, 0.56, 1.02 + 0.08 * clamp((t - turn) / 4));
    return [[0.33, 0.775], [0.42, 0.755], [0.50, 0.715], [0.56, 0.69], [0.62, 0.66]].map(q => m(q[0], q[1]));
  };

  const PULSE = {
    space(x, t) {
      const turn = at2(x, 'khoảng', 0.1);
      if (t < turn + 0.22) {
        const no = at2(x, 'nhưng', -0.4);
        return dot(along([HOME, SAT], loop(t, x.from, 1.5)), 13, t < no ? 1 : 0);
      }
      return dot(along(floorPath(t, turn), loop(t, turn + 0.3, 1.4)), 15, seg(t, turn + 0.45, 0.2));
    },
    fiber(x, t) {
      const turn = at2(x, 'chạm', -0.35);
      if (t < turn + 0.22) {
        const m = bandMap('hair', 1250 + 90 * clamp((t - x.from) / 3), 0.5, 0.55, 790);
        return dot(along([m(0.06, 0.41), m(0.3, 0.475), m(0.6, 0.576), m(0.95, 0.697)], loop(t, x.from, 1.3)), 11);
      }
      const m = bandMap('tir', 1420, 0.475, 0.43, 835);
      return dot(along(ZIG.map(q => m(q[0], q[1])), loop(t, turn + 0.3, 1.5)), 16, seg(t, turn + 0.45, 0.2), '150,255,170');
    },
    fade(x, t) {
      const km = kmAt(x, t), left = Math.pow(0.95, km);
      return dot([mix(130, 950, km / 100), 770], 8 + 26 * Math.pow(left, 0.4), 0.25 + 0.75 * Math.pow(left, 0.25));
    },
    amp(x, t) {
      const turn = at2(x, 'ăn', -0.3);
      if (t < turn + 0.22) {
        const boost = at2(x, 'khuếch', 0), k = clamp((t - x.from - 0.3) / Math.max(0.8, turn - x.from - 0.4));
        const strong = seg(t, boost, 0.35);
        return dot([mix(60, 1020, k), 835], mix(8, 28, strong), mix(0.35, 1, strong), '150,255,150');
      }
      return dot([mix(60, 1020, loop(t, turn, 1.5)), 850], 17, seg(t, turn + 0.4, 0.2), '255,210,31');
    },
    vn: (x, t) => dot([mix(240, 985, loop(t, x.from, 1.15)), LINE(4)], 15, seg(t, at2(x, 'bốn', 0), 0.4)),
    deep(x, t) {
      const turn = at2(x, 'thật', -0.15);
      return dot(along(floorPath(t, turn), loop(t, turn + 0.3, 1.4)), 15, seg(t, turn + 0.45, 0.2));
    },
    ask(x, t) {
      const a = t * 5.2;
      return dot([540 + 74 * Math.cos(a), 780 + 74 * Math.sin(a)], 12, seg(t, x.from + 0.45, 0.25));
    },
  };

  function pulse(g, x, t) {
    const fn = PULSE[x.b.k];
    if (!fn || t - x.from < 0.4) return;           // chờ chuyển cảnh xong
    for (let n = 12; n >= 0; n--) {
      const tt = t - n * 0.02;
      if (tt < x.from + 0.4) continue;
      const d = fn(x, tt), head = fn(x, t);
      if (d.a <= 0.02 || Math.hypot(d.x - head.x, d.y - head.y) > 320) continue;   // không kéo đuôi qua chỗ vòng lại
      const k = 1 - n / 14, r = d.r * (0.35 + 0.65 * k);
      const gr = g.createRadialGradient(d.x, d.y, 0, d.x, d.y, r * 3);
      gr.addColorStop(0, 'rgba(255,255,255,' + d.a * k + ')');
      gr.addColorStop(0.28, 'rgba(' + d.c + ',' + d.a * k * 0.85 + ')');
      gr.addColorStop(1, 'rgba(' + d.c + ',0)');
      g.fillStyle = gr; g.beginPath(); g.arc(d.x, d.y, r * 3, 0, 7); g.fill();
    }
  }

  const DIR = { fiber: 'side', fade: 'side', amp: 'side', shark: 'side', hook: 'side', vn: 'rise', deep: 'rise', ask: 'rise' };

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
      pulse(g, x, s.t);
    },
  };
})();
