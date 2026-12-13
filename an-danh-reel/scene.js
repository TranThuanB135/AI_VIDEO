/* Biên đạo riêng của video "Tab ẩn danh không giấu bạn khỏi Google".
   Nét vẽ chung (text, pill, badge, card, backdrop, band, push) chép từ may-bay-reel/scene.js.
   Hình tự làm (own=True trong script.py), đều là GIAO DIỆN VẼ LẠI, có nhãn "hình minh họa":
     hook   màn hình ẩn danh vẽ lên điện thoại trong ảnh, gõ dần "quà sinh nhật bí mật"
     close  thẻ tab bị vuốt đi, trang lịch sử trống
     page   trang ẩn danh phóng to, dòng chữ nhỏ sáng lên
     magnify kính lúp đọc dòng chữ (nội dung lấy theo trang trợ giúp Chrome, có dấu …)
     local  sơ đồ: dấu vết TRÊN MÁY bị xóa, còn đường dữ liệu RA NGOÀI vẫn sáng
     wipe   sơ đồ: hàng bản ghi bị gạch và biến mất
   Chuyển cảnh: side (câu chuyện đi tiếp), rise (đổi hướng: nhìn kỹ lại), none (cùng ảnh, đổi ruột).
   Vật đi xuyên các cảnh: biểu tượng ẩn danh (mũ + kính). Hình cuối gần giống hình đầu.
   Mọi thứ tính từ t, không Math.random(). */
(function () {
  const mix = (a, b, k) => a + (b - a) * k;
  const cue = (x, w) => rlCue(x, w, 0, 1);
  const seg = (t, from, dur) => ease(clamp((t - from) / dur));
  const at = (x, w, d) => cue(x, w) + (d || 0);
  // màn hình điện thoại trong ảnh 'phone' (đo bằng ảnh kẻ lưới, tỉ lệ 0..1 của ảnh; như may-bay-reel)
  const PHONE = [[0.353, 0.172], [0.771, 0.173], [0.793, 0.838], [0.344, 0.841]];
  const SW = 400, SH = 850;                     // hệ tọa độ "màn hình" để vẽ giao diện
  const G_LOGO = [0.58, 0.673];                 // chữ G trong ảnh 'google'
  const DARK = '#202124', PANEL = '#303134', GREY = '#9aa0a6';
  const QUERY = 'quà sinh nhật bí mật';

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
  function band(g, key, w, fx, fy, cy, dim) {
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
    rlScrim(g, dim || 0);
    return (u, v) => [x + u * w, y + v * h];
  }

  function minimal(g, s) { pill(g, 'hình minh họa', 190, 322, 'rgba(9,16,32,.85)', '#c9d4ea', 24, s); }

  /* biểu tượng ẩn danh: mũ + kính (vẽ lại, không chép logo) */
  function spy(g, x, y, s, color) {
    g.save(); g.translate(x, y); g.scale(s, s);
    g.fillStyle = color; g.strokeStyle = color;
    g.beginPath(); g.moveTo(-34, -6); g.lineTo(-24, -44); g.quadraticCurveTo(0, -36, 24, -44); g.lineTo(34, -6); g.closePath(); g.fill();
    g.beginPath(); g.ellipse(0, -4, 58, 10, 0, 0, 7); g.fill();
    g.lineWidth = 7;
    g.beginPath(); g.arc(-22, 28, 16, 0, 7); g.stroke();
    g.beginPath(); g.arc(22, 28, 16, 0, 7); g.stroke();
    g.beginPath(); g.moveTo(-6, 26); g.quadraticCurveTo(0, 20, 6, 26); g.stroke();
    g.restore();
  }

  function gLogo(g, x, y, r) {                   // chữ G vẽ lại bốn màu, chỉ để chỉ "Google"
    g.save(); g.translate(x, y); g.lineWidth = r * 0.36; g.lineCap = 'butt';
    [['#4285f4', 0, 0.9], ['#34a853', 0.9, 2.3], ['#fbbc05', 2.3, 3.9], ['#ea4335', 3.9, 5.6]].forEach(a => {
      g.strokeStyle = a[0]; g.beginPath(); g.arc(0, 0, r, a[1], a[2]); g.stroke();
    });
    g.fillStyle = '#4285f4'; g.fillRect(0, -r * 0.18, r * 1.18, r * 0.36);
    g.restore();
  }

  /* vẽ giao diện lên màn hình điện thoại trong ảnh: hệ tọa độ SW × SH, gốc ở góc trên trái màn hình */
  function onScreen(g, map, fn) {
    const q = PHONE.map(c => map(c[0], c[1]));
    g.save();
    g.beginPath(); q.forEach((c, i) => i ? g.lineTo(c[0], c[1]) : g.moveTo(c[0], c[1])); g.closePath(); g.clip();
    const ox = q[0][0], oy = q[0][1];
    g.transform((q[1][0] - ox) / SW, (q[1][1] - oy) / SW, (q[3][0] - ox) / SH, (q[3][1] - oy) / SH, ox, oy);
    fn();
    g.restore();
    return q;
  }

  /* trang ẩn danh vẽ lại (giao diện tối, ô tìm kiếm, biểu tượng, đoạn chữ nhỏ) */
  function incognitoPage(g, typed, hl) {
    g.fillStyle = DARK; g.fillRect(0, 0, SW, SH);
    text(g, '09:41', 34, 26, 18, '#e8eaed', 600, 'left');
    g.fillStyle = PANEL; rrect(g, 20, 58, SW - 40, 54, 27); g.fill();
    const q = QUERY.slice(0, Math.round(QUERY.length * clamp(typed)));
    if (q) text(g, q, 44, 86, 22, '#e8eaed', 600, 'left');
    else text(g, 'Tìm kiếm hoặc nhập URL', 44, 86, 20, GREY, 500, 'left');
    if (typed > 0 && typed < 1) { g.font = '600 22px InterX, sans-serif';
      g.fillStyle = '#8ab4f8'; g.fillRect(46 + g.measureText(q).width, 72, 3, 28); }
    spy(g, SW / 2, 250, 1.25, '#e8eaed');
    text(g, 'Bạn đang ở chế độ ẩn danh', SW / 2, 360, 23, '#e8eaed', 700);
    for (let i = 0; i < 6; i++) {               // đoạn chữ nhỏ: các vạch xám
      const y = 410 + i * 30, w = [330, 300, 320, 250, 310, 180][i];
      const lit = (i === 2 || i === 3) ? hl : 0;
      g.fillStyle = lit > 0 ? 'rgba(255,210,31,' + (0.25 + 0.75 * lit) + ')' : 'rgba(154,160,166,.55)';
      rrect(g, 36, y, w, 12, 6); g.fill();
    }
  }

  /* ── từng cảnh ── */
  const SCENES = {
    hook(g, x, tau, t, p) {
      const map = rlPhoto(g, 'phone', [0.567, 0.5, 1.0 + 0.08 * p], 0);
      rlScrim(g, 0.05);
      onScreen(g, map, () => incognitoPage(g, seg(t, at(x, 'tìm', -0.1), Math.max(0.6, x.to - cue(x, 'tìm') - 0.3)), 0));
    },

    close(g, x, tau, t, p) {
      const map = rlPhoto(g, 'phone', [0.567, 0.5, 1.08 + 0.04 * p], 0);
      rlScrim(g, 0.05);
      const off = seg(t, at(x, 'đóng', 0), 0.5);       // thẻ tab bị vuốt sang trái
      const hist = seg(t, at(x, 'lịch', -0.2), 0.35);  // trang lịch sử hiện ra
      onScreen(g, map, () => {
        g.fillStyle = '#f1f3f4'; g.fillRect(0, 0, SW, SH);
        text(g, 'Lịch sử', 34, 60, 30, '#202124', 800, 'left');
        g.fillStyle = '#dadce0'; g.fillRect(0, 100, SW, 2);
        g.save(); g.globalAlpha = hist;
        g.strokeStyle = '#9aa0a6'; g.lineWidth = 8;
        g.beginPath(); g.arc(SW / 2, 330, 56, 0, 7); g.stroke();
        g.beginPath(); g.moveTo(SW / 2, 330); g.lineTo(SW / 2, 296); g.moveTo(SW / 2, 330); g.lineTo(SW / 2 + 26, 344); g.stroke();
        text(g, 'không có mục ẩn danh', SW / 2, 430, 22, '#5f6368', 600);
        g.restore();
        if (off < 1) {
          g.save();
          g.translate(-SW * 1.1 * off, 40 * off); g.rotate(-0.12 * off);
          g.translate(SW / 2, SH / 2); g.scale(0.78, 0.78); g.translate(-SW / 2, -SH / 2);
          g.shadowColor = 'rgba(0,0,0,.5)'; g.shadowBlur = 30;
          g.fillStyle = DARK; rrect(g, 0, 0, SW, SH, 28); g.fill();
          g.shadowColor = 'transparent';
          rrect(g, 0, 0, SW, SH, 28); g.clip();
          incognitoPage(g, 1, 0);
          g.restore();
        }
      });
      badge(g, 830, 980, 56, '✓', '#2faa5c', seg(t, at(x, 'trống', -0.1), 0.35));
      minimal(g, 1);
    },

    ghost(g, x, tau, t, p) {
      const map = rlPhoto(g, 'sunset', [0.5, 0.47, 1.0 + 0.07 * p], 0);
      rlScrim(g, 0.12);
      const c = map(0.497, 0.48);
      const k = seg(t, at(x, 'tàng', -0.2), 0.5);
      // biểu tượng ẩn danh nổi lên khỏi màn hình điện thoại trong ảnh, mờ dần như "tàng hình"
      g.save(); g.globalAlpha = 0.35 + 0.65 * seg(tau, 0.1, 0.4);
      g.fillStyle = 'rgba(32,33,36,.92)'; g.beginPath(); g.arc(c[0], c[1] - 260 * k, 110, 0, 7); g.fill();
      spy(g, c[0], c[1] - 260 * k - 8, 1.25, '#e8eaed');
      g.restore();
      for (let i = 0; i < 4; i++) {               // vòng tan ra
        const r = (t * 0.7 + i / 4) % 1;
        g.strokeStyle = 'rgba(232,234,237,' + (1 - r) * 0.5 * k + ')'; g.lineWidth = 6;
        g.beginPath(); g.arc(c[0], c[1] - 260 * k, 120 + 160 * r, 0, 7); g.stroke();
      }
    },

    page(g, x, tau, t, p, lit) {
      const bg = g.createLinearGradient(0, 0, 0, VH);
      bg.addColorStop(0, '#1b2233'); bg.addColorStop(1, '#3a4660');
      g.fillStyle = bg; g.fillRect(0, 0, VW, VH);
      const k = seg(tau, 0, 0.5), s = mix(0.9, 1.15, k);
      const X = 540 - SW * s / 2, Y = 600 + (1 - k) * 60;
      g.save();
      g.shadowColor = 'rgba(0,0,0,.5)'; g.shadowBlur = 40; g.shadowOffsetY = 18;
      g.fillStyle = '#0d1018'; rrect(g, X - 14, Y - 14, SW * s + 28, 640 + 28, 50); g.fill();
      g.restore();
      g.save(); rrect(g, X, Y, SW * s, 640, 40); g.clip();
      g.translate(X, Y); g.scale(s, s); g.translate(0, -120);
      incognitoPage(g, 1, lit === undefined ? seg(t, at(x, 'dòng', -0.1), 0.4) : lit);
      g.restore();
      minimal(g, 1);
    },

    magnify(g, x, tau, t, p) {
      SCENES.page(g, x, 9, t, p, 1);              // cùng trang, chữ đã sáng (tau lớn = hết phần mở)
      const s = 1.15, X = 540 - SW * s / 2, Y = 600;
      const lx = X + 36 * s + 160 * s, ly = Y + (410 + 75 - 120) * s;   // giữa hai vạch sáng
      const k = seg(tau, 0.1, 0.45);
      if (k <= 0) return;
      const cx = mix(lx, 540, k), cy = mix(ly, 860, k), R = 270 * k;
      g.save();
      g.beginPath(); g.arc(cx, cy, R, 0, 7);
      g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 40; g.fillStyle = '#f8f9fa'; g.fill();
      g.shadowColor = 'transparent'; g.clip();
      g.fillStyle = DARK; g.fillRect(cx - R, cy - R, 2 * R, 2 * R);
      const lines = ['…không thay đổi cách', 'các trang web bạn truy cập', '… thu thập dữ liệu,', 'kể cả Google.'];
      lines.forEach((l, i) => text(g, l, cx, cy - 93 + i * 62, 34, i === 3 ? '#ffd21f' : '#e8eaed', 700));
      g.restore();
      g.strokeStyle = '#c9d4ea'; g.lineWidth = 16; g.beginPath(); g.arc(cx, cy, R, 0, 7); g.stroke();
      g.strokeStyle = '#c9d4ea'; g.lineWidth = 30; g.lineCap = 'round';
      g.beginPath(); g.moveTo(cx + R * 0.72, cy + R * 0.72); g.lineTo(cx + R * 1.05, cy + R * 1.05); g.stroke();
    },

    local(g, x, tau, t, p) {
      const bg = g.createLinearGradient(0, 0, 0, VH);
      bg.addColorStop(0, '#16233a'); bg.addColorStop(1, '#2b3b58');
      g.fillStyle = bg; g.fillRect(0, 0, VW, VH);
      const PX = 540, PY = 890, PW = 300, PH = 500;
      // đường dữ liệu ra ngoài: vẫn sáng, chạy liên tục
      const out = [[200, 590], [540, 545], [880, 590]];
      out.forEach((o, i) => {
        g.save(); g.strokeStyle = 'rgba(255,210,31,.85)'; g.lineWidth = 6; g.setLineDash([14, 14]); g.lineDashOffset = -t * 90;
        g.beginPath(); g.moveTo(PX + (i - 1) * 70, PY - PH / 2); g.lineTo(o[0], o[1] + 50); g.stroke(); g.restore();
        g.fillStyle = 'rgba(8,13,26,.9)'; g.beginPath(); g.arc(o[0], o[1], 56, 0, 7); g.fill();
        if (i === 1) gLogo(g, o[0], o[1], 26);
        else { g.strokeStyle = '#8ab4f8'; g.lineWidth = 5; g.beginPath(); g.arc(o[0], o[1], 28, 0, 7); g.stroke();
          g.beginPath(); g.ellipse(o[0], o[1], 12, 28, 0, 0, 7); g.moveTo(o[0] - 28, o[1]); g.lineTo(o[0] + 28, o[1]); g.stroke(); }
      });
      // điện thoại vẽ lại; bên trong là dấu vết trên máy: lịch sử, cookie, ô đã điền
      g.save(); g.shadowColor = 'rgba(0,0,0,.5)'; g.shadowBlur = 36;
      g.fillStyle = '#0d1018'; rrect(g, PX - PW / 2, PY - PH / 2, PW, PH, 44); g.fill(); g.restore();
      g.fillStyle = DARK; rrect(g, PX - PW / 2 + 14, PY - PH / 2 + 14, PW - 28, PH - 28, 34); g.fill();
      const wipe = seg(t, at(x, 'lưu', -0.3), 0.6);      // vạch xóa quét từ trên xuống
      const items = ['lịch sử', 'cookie', 'ô đã điền'];
      items.forEach((s, i) => {
        const y = PY - 150 + i * 120, gone = clamp((wipe * 1.3 - i * 0.15) / 0.5);
        g.save(); g.globalAlpha = 1 - gone;
        g.fillStyle = PANEL; rrect(g, PX - 110, y - 40, 220, 80, 20); g.fill();
        text(g, s, PX, y, 30, '#e8eaed', 700);
        g.restore();
      });
      if (wipe > 0 && wipe < 1) {
        const y = PY - PH / 2 + PH * wipe;
        g.fillStyle = 'rgba(255,90,68,.9)'; g.fillRect(PX - PW / 2 + 14, y - 4, PW - 28, 8);
      }
      if (wipe >= 1) spy(g, PX, PY, 1.3, '#e8eaed');
      pill(g, 'chỉ trên máy này', 540, 440, '#2faa5c', '#fff', 36, seg(t, at(x, 'máy', -0.1), 0.3));
      minimal(g, 1);
    },

    collect(g, x, tau, t, p) {
      const map = band(g, 'google', 1500 + 140 * p, G_LOGO[0], G_LOGO[1], 860, 0);
      const G = map(G_LOGO[0], G_LOGO[1]);
      // các chấm dữ liệu bay từ điện thoại ẩn danh (dưới trái) và từ trang web (dưới phải) vào chữ G
      const k = seg(tau, 0.15, 0.4);
      const src = [[170, 1040], [910, 1040]];
      for (let s = 0; s < 2; s++) for (let i = 0; i < 7; i++) {
        const u = (t * 0.55 + i / 7 + s * 0.07) % 1, a = src[s];
        const px = mix(a[0], G[0], u), py = mix(a[1], G[1], u) - Math.sin(u * Math.PI) * 140;
        g.fillStyle = 'rgba(255,210,31,' + k * (1 - u * 0.6) + ')';
        g.beginPath(); g.arc(px, py, 12, 0, 7); g.fill();
      }
      g.save(); g.globalAlpha = k;
      g.fillStyle = 'rgba(32,33,36,.95)'; g.beginPath(); g.arc(170, 1040, 70, 0, 7); g.fill(); spy(g, 170, 1034, 0.9, '#e8eaed');
      g.fillStyle = 'rgba(32,33,36,.95)'; g.beginPath(); g.arc(910, 1040, 70, 0, 7); g.fill();
      g.strokeStyle = '#8ab4f8'; g.lineWidth = 6; g.beginPath(); g.arc(910, 1040, 34, 0, 7); g.stroke();
      g.beginPath(); g.ellipse(910, 1040, 14, 34, 0, 0, 7); g.moveTo(876, 1040); g.lineTo(944, 1040); g.stroke();
      g.restore();
      const ring = (t * 0.9) % 1;
      g.strokeStyle = 'rgba(255,210,31,' + (1 - ring) * k + ')'; g.lineWidth = 8;
      g.beginPath(); g.arc(G[0], G[1], 90 + 90 * ring, 0, 7); g.stroke();
    },

    court(g, x, tau, t, p) {
      band(g, 'google', 1700 + 120 * p, G_LOGO[0], G_LOGO[1], 860, 0.35);
      // búa phán quyết gõ xuống đúng lúc đọc "kiện"
      const hit = at(x, 'kiện', -0.15), up = clamp((hit - t) / 0.35), k = seg(tau, 0, 0.3);
      g.save(); g.globalAlpha = k;
      g.translate(700, 820); g.rotate(-0.9 * up - 0.1);
      g.fillStyle = '#8a5a2b'; rrect(g, -18, 0, 36, 260, 14); g.fill();
      g.fillStyle = '#a8703a'; rrect(g, -110, -70, 220, 110, 26); g.fill();
      g.fillStyle = '#6b4320'; g.fillRect(-110, -40, 220, 14);
      g.restore();
      const thump = t > hit ? clamp(1 - (t - hit) / 0.5) : 0;
      if (thump > 0) { g.strokeStyle = 'rgba(255,255,255,' + thump + ')'; g.lineWidth = 8;
        g.beginPath(); g.arc(560, 1010, 140 * (1.6 - thump), 3.6, 5.8); g.stroke(); }
      g.fillStyle = '#5b3a1c'; rrect(g, 470, 1000, 220, 50, 16); g.fill();
      pill(g, 'vụ kiện ở Mỹ', 540, 640, '#fff', '#0b1220', 40, seg(t, at(x, 'mỹ', -0.2), 0.3));
    },

    wipe(g, x, tau, t, p) {
      backdrop(g, 'google', 0.6);
      const del = seg(t, at(x, 'xóa', -0.1), 1.1);
      const cols = 6, rows = 8, X0 = 150, Y0 = 560, CW = 130, RH = 56;
      for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
        const d = clamp((del * 1.6 - (r + c) * 0.06) / 0.4);
        const x0 = X0 + c * CW, y0 = Y0 + r * RH;
        g.save(); g.globalAlpha = (1 - d) * seg(tau, 0, 0.3);
        g.fillStyle = (r + c) % 3 ? 'rgba(201,212,234,.8)' : 'rgba(255,210,31,.85)';
        rrect(g, x0, y0, CW - 18, 30, 8); g.fill();
        if (d > 0) { g.strokeStyle = '#ff5a44'; g.lineWidth = 6;
          g.beginPath(); g.moveTo(x0 - 4, y0 + 15); g.lineTo(x0 - 4 + (CW - 10) * clamp(d * 3), y0 + 15); g.stroke(); }
        g.restore();
      }
      spy(g, 540, 1060, 1.0, 'rgba(232,234,237,' + seg(t, at(x, 'ẩn', -0.1), 0.3) + ')');
      minimal(g, 1);
    },

    end(g, x, tau, t, p) {
      const map = rlPhoto(g, 'phone', [0.567, 0.5, 1.0 + 0.08 * p], 0);
      rlScrim(g, 0.05);
      const q = onScreen(g, map, () => incognitoPage(g, 1, 0));
      const fam = seg(t, at(x, 'người', -0.1), 0.3), goo = seg(t, at(x, 'google', -0.1), 0.3);
      pill(g, 'người nhà: không biết', 540, 640, '#2faa5c', '#fff', 38, fam);
      // chữ G hiện lên ở góc màn hình, như đang nhìn vào ô tìm kiếm
      const c = q[1];
      if (goo > 0) {
        g.save(); g.globalAlpha = goo;
        g.fillStyle = '#fff'; g.beginPath(); g.arc(c[0] - 40, c[1] + 160, 64 * goo, 0, 7); g.fill();
        gLogo(g, c[0] - 40, c[1] + 160, 34 * goo);
        g.restore();
      }
      pill(g, 'Google: biết', 540, 1050, '#ff5a44', '#fff', 40, goo);
    },

    ask(g, x, tau, t, p) {
      const map = rlPhoto(g, 'phone', [0.567, 0.5, 1.0 + 0.06 * p], 0);
      rlScrim(g, 0.08);
      onScreen(g, map, () => {
        g.fillStyle = DARK; g.fillRect(0, 0, SW, SH);
        const pulse = (t * 0.9) % 1;
        spy(g, SW / 2, 400, 1.6, '#e8eaed');
        g.strokeStyle = 'rgba(255,210,31,' + (1 - pulse) + ')'; g.lineWidth = 6;
        g.beginPath(); g.arc(SW / 2, 400, 110 + 60 * pulse, 0, 7); g.stroke();
      });
      badge(g, 860, 900, 60, '?', '#e8452f', seg(tau, 0.6, 0.3));
    },
  };

  /* ── chuyển cảnh ── */
  function push(g, k, dir, a, b) {
    const layer = (dx, dy, fn) => {
      g.save(); g.translate(dx, dy);
      g.beginPath(); g.rect(0, 0, VW, VH); g.clip();
      g.fillStyle = '#05080f'; g.fillRect(0, 0, VW, VH);
      fn(); g.restore();
    };
    if (k >= 1 || dir === 'none') return b();
    if (dir === 'side') { layer(-0.35 * VW * k, 0, a); layer(VW * (1 - k), 0, b); return; }
    layer(0, 0.35 * VH * k, a);                // rise: cảnh mới đẩy từ trên xuống
    layer(0, -VH * (1 - k), b);
    g.fillStyle = 'rgba(0,0,0,.55)'; g.fillRect(0, VH * k, VW, 10);
  }

  const DIR = { close: 'none', ghost: 'side', page: 'rise', magnify: 'none', local: 'side', collect: 'side',
    court: 'none', wipe: 'side', end: 'side', ask: 'none' };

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
      push(g, k, DIR[x.b.k], () => run(prev, prev.to), () => run(x, s.t));
    },
  };
})();
