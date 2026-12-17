/* Biên đạo riêng của video "Vì sao đeo găng thì màn hình không nhận?".
   reel.js gọi SCENE.draw() mỗi khung; tiêu đề và phụ đề vẫn do reel.js lo (HTML).
   Vật đi xuyên suốt là chiếc điện thoại trong tay: găng, ngón trần, xúc xích lần lượt chạm vào nó.
   Ba vật đó là ảnh thật cắt theo đa giác. Mọi thứ tính từ t, không ngẫu nhiên, không đồng hồ. */
(function () {
  const mix = (a, b, k) => a + (b - a) * k;
  const seg = (t, from, dur) => ease(clamp((t - from) / dur));
  const at = (x, w, d) => rlCue(x, w, 0, 1) + (d || 0);

  /* ── đa giác cắt, đo trên ảnh thu nhỏ có lưới: [x, y] trên khung [W, H] ── */
  const CUT = {
    glove: { w: 618, h: 1100, tip: [268, 106], p: [
      140,1010, 138,990, 148,940, 155,870, 150,800, 125,750, 100,700, 92,650, 98,590, 102,500, 100,430, 108,380,
      92,320, 86,290, 82,245, 72,248, 82,220, 95,185, 108,150, 128,122, 150,116, 170,125, 182,150, 188,200,
      196,250, 205,300, 214,350, 222,382, 224,340, 220,270, 218,190, 222,120, 235,92, 262,80, 292,82, 312,95,
      326,115, 327,170, 330,250, 331,320, 330,372, 338,360, 344,300, 352,230, 358,170, 366,120, 378,100,
      398,93, 420,102, 437,125, 443,150, 442,210, 435,290, 427,370, 424,415, 434,400, 448,340, 470,290,
      490,240, 505,226, 525,222, 545,232, 556,248, 552,280, 540,330, 528,390, 520,440, 518,500, 512,550,
      518,600, 518,700, 510,780, 512,860, 525,912, 545,918, 552,935, 543,950, 545,990, 535,1025, 515,1042,
      450,1045, 380,1052, 300,1058, 220,1055, 170,1048, 142,1030] },
    finger: { w: 733, h: 1100, tip: [484, 204], p: [
      105,1100, 100,900, 95,820, 85,760, 72,700, 70,650, 75,560, 95,490, 112,450, 118,380, 128,300, 135,240,
      150,208, 170,202, 190,210, 196,235, 192,290, 188,360, 184,445, 205,440, 215,390, 235,330, 262,250,
      290,175, 305,145, 328,136, 350,145, 358,165, 350,200, 330,260, 308,330, 285,410, 290,420, 310,360,
      340,280, 370,210, 395,135, 412,120, 432,118, 450,130, 456,155, 445,190, 430,240, 400,330, 370,400,
      350,445, 360,440, 385,390, 410,320, 440,250, 460,200, 475,186, 495,186, 508,200, 510,222, 498,260,
      475,320, 455,380, 430,450, 410,500, 405,560, 410,625, 425,632, 440,630, 470,600, 500,570, 520,545,
      545,525, 580,514, 603,520, 611,535, 600,555, 575,590, 555,630, 525,660, 500,680, 470,720, 440,742,
      400,755, 360,770, 325,795, 312,830, 318,880, 325,940, 340,1000, 352,1060, 357,1100] },
    sausage: { w: 1100, h: 733, tip: [34, 462], p: [
      2,478, 8,455, 25,425, 55,398, 100,375, 150,360, 200,355, 250,362, 300,372, 350,388, 400,408, 450,432,
      490,458, 525,488, 550,520, 565,545, 570,575, 566,600, 555,615, 545,630, 548,655, 535,665, 515,672,
      500,685, 475,690, 455,680, 445,660, 440,640, 420,615, 390,595, 340,580, 300,558, 270,540, 220,528,
      170,527, 120,530, 100,540, 60,540, 30,535, 18,520, 15,505, 0,490] },
  };

  /* vẽ vật cắt: đầu chạm nằm đúng (x, y); height = bề cao ảnh gốc trên màn hình; lift = đang nhấc bao xa */
  function cutout(g, key, x, y, height, angle, lift) {
    const im = photos[key], c = CUT[key];
    if (!im) return null;
    const s = height / im.height, kx = im.width / c.w, ky = im.height / c.h;
    g.save();
    g.translate(x, y); g.rotate(angle); g.scale(s, s);
    g.translate(-c.tip[0] * kx, -c.tip[1] * ky);
    g.beginPath();
    for (let i = 0; i < c.p.length; i += 2) {
      const px = c.p[i] * kx, py = c.p[i + 1] * ky;
      i ? g.lineTo(px, py) : g.moveTo(px, py);
    }
    g.closePath();
    g.save();
    g.shadowColor = 'rgba(0,0,0,.55)';
    g.shadowBlur = 26 + lift * 0.3; g.shadowOffsetX = 10 + lift * 0.25; g.shadowOffsetY = 14 + lift * 0.45;
    g.fillStyle = '#15171c'; g.fill();
    g.restore();
    g.clip();
    g.imageSmoothingQuality = 'high';
    g.drawImage(im, 0, 0);
    g.restore();
    return s;
  }

  /* nhịp gõ: trả về độ nhấc (1 = cao nhất, 0 = đang chạm) và thời điểm trong chu kỳ */
  function tapping(tau, period, phase) {
    const k = ((tau / period + (phase || 0)) % 1 + 1) % 1;
    const up = k < 0.3 ? 0 : k < 0.62 ? easeIO((k - 0.3) / 0.32) : k < 0.72 ? 1 : 1 - easeIO((k - 0.72) / 0.28);
    return { up, k };
  }

  /* ── nét vẽ chung ── */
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

  function badge(g, x, y, r, mark, color, k) {
    if (k <= 0) return;
    g.save();
    g.translate(x, y); g.scale(0.6 + 0.4 * k, 0.6 + 0.4 * k); g.globalAlpha *= clamp(k);
    g.fillStyle = color; g.beginPath(); g.arc(0, 0, r, 0, 7); g.fill();
    g.lineWidth = 7; g.strokeStyle = '#fff'; g.stroke();
    text(g, mark, 0, 4, r * 1.15, '#fff');
    g.restore();
  }

  function ripple(g, x, y, p, color, r) {          // p: 0..1 tính từ lúc chạm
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

  /* ── ảnh điện thoại phủ kín khung; SCR = vùng màn hình trong ảnh ── */
  const SCR = { u0: 0.397, v0: 0.19, u1: 0.603, v1: 0.822 };
  function phoneBg(g, zoom, dim) {
    const map = rlPhoto(g, 'phone', [0.5, 0.5, zoom], 0);
    const a = map(SCR.u0, SCR.v0), b = map(SCR.u1, SCR.v1);
    rlScrim(g, dim);
    return { x: a[0], y: a[1], w: b[0] - a[0], h: b[1] - a[1], map };
  }

  /* lưới điện trên màn hình; hit = {x, y, k} làm đường gần đó sáng và võng vào */
  function grid(g, r, t, reveal, hit) {
    if (reveal <= 0) return;
    g.save();
    rrect(g, r.x, r.y, r.w, r.h, 16); g.clip();
    g.fillStyle = 'rgba(3,12,24,' + 0.72 * reveal + ')'; g.fillRect(r.x, r.y, r.w, r.h);
    const step = r.w / 6, yMax = r.y + r.h * reveal;
    const pull = (x, y) => {
      if (!hit || hit.k <= 0) return [x, y, 0];
      const dx = hit.x - x, dy = hit.y - y, d = Math.hypot(dx, dy);
      const f = hit.k * Math.exp(-d * d / (2 * 130 * 130));
      return [x + dx * f * 0.38, y + dy * f * 0.38, f];
    };
    const line = (pts) => {
      for (let i = 1; i < pts.length; i++) {
        const a = pts[i - 1], b = pts[i], f = Math.max(a[2], b[2]);
        g.strokeStyle = f > 0.12 ? 'rgba(255,210,31,' + (0.55 + 0.45 * f) + ')' : 'rgba(127,233,255,.72)';
        g.lineWidth = 4 + 9 * f;
        g.beginPath(); g.moveTo(a[0], a[1]); g.lineTo(b[0], b[1]); g.stroke();
      }
    };
    for (let x = r.x + step / 2; x < r.x + r.w; x += step) {
      const pts = [];
      for (let y = r.y; y <= yMax; y += 26) pts.push(pull(x, y));
      line(pts);
    }
    for (let y = r.y + step / 2; y < yMax; y += step) {
      const pts = [];
      for (let x = r.x; x <= r.x + r.w + 1; x += 26) pts.push(pull(x, y));
      line(pts);
    }
    let i = 0;
    for (let x = r.x + step / 2; x < r.x + r.w; x += step)
      for (let y = r.y + step / 2; y < yMax; y += step, i++)
        stGlowDot(g, x, y, 4 + 2.5 * Math.sin(t * 5 + i * 0.9));
    if (reveal < 1) {                                // vạch quét
      g.fillStyle = '#eafcff'; g.fillRect(r.x, yMax - 5, r.w, 10);
    }
    g.restore();
    g.strokeStyle = 'rgba(127,233,255,' + reveal + ')'; g.lineWidth = 7;
    rrect(g, r.x, r.y, r.w, r.h, 16); g.stroke();
  }

  const TAP = [540, 925];                            // chỗ chạm: hàng nút trên màn hình

  /* găng gõ lên màn hình mà máy không phản ứng */
  function gloveFails(g, tau, t, o) {
    const q = tapping(tau, o.period, o.phase);
    const lift = q.up * 130;
    const squash = o.hard ? (1 - q.up) * 0.05 : 0;
    const shake = o.hard && q.up < 0.05 ? Math.sin(t * 55) * 7 : 0;
    cutout(g, 'glove', TAP[0] + lift * 0.45 + shake, TAP[1] + lift * 0.85, 1240 * (1 + squash), -0.5, lift);
    if (q.up < 0.05 || q.k < 0.45) badge(g, TAP[0] - 165, TAP[1] - 40, 62, '✕', '#e8452f', 1);
  }

  /* nhìn ngang mặt kính: điện cực, lớp kính, vùng điện nhô lên */
  function sideView(g, t, fieldBend) {
    const top = 930, L = 70, R = 1010;
    g.fillStyle = 'rgba(127,200,255,.22)'; rrect(g, L, top, R - L, 80, 18); g.fill();
    g.strokeStyle = '#cfe6ff'; g.lineWidth = 6; rrect(g, L, top, R - L, 80, 18); g.stroke();
    g.fillStyle = '#0b1526'; rrect(g, L, top + 80, R - L, 56, 14); g.fill();
    for (let i = 0; i < 9; i++) {
      const x = L + 60 + i * 102;
      g.fillStyle = '#7fe9ff'; rrect(g, x - 28, top + 94, 56, 28, 8); g.fill();
    }
    for (let i = 0; i < 8; i++) {                    // đường sức giữa hai điện cực kề nhau
      const x = L + 111 + i * 102, near = Math.exp(-Math.pow((x - 540) / 130, 2)) * fieldBend;
      for (let j = 0; j < 2; j++) {
        const h = 190 + j * 80 - near * 40;
        g.strokeStyle = near > 0.3 ? 'rgba(255,210,31,' + (0.95 - j * 0.3) + ')' : 'rgba(127,233,255,' + (0.75 - j * 0.3) + ')';
        g.lineWidth = 6 - j * 2 + near * 5;
        g.setLineDash([16, 14]); g.lineDashOffset = -t * 60;
        g.beginPath(); g.moveTo(x - 51, top + 94);
        g.bezierCurveTo(x - 51 - j * 26, top + 94 - h, x + 51 + j * 26, top + 94 - h, x + 51, top + 94); g.stroke();
      }
    }
    g.setLineDash([]);
  }

  function capsule(g, x, yTip, w, color, rim) {      // đầu ngón nhìn ngang, chúc xuống
    g.fillStyle = color;
    g.beginPath();
    g.moveTo(x - w / 2, 540); g.lineTo(x - w / 2, yTip - w / 2);
    g.arc(x, yTip - w / 2, w / 2, Math.PI, 0, true); g.lineTo(x + w / 2, 540); g.closePath(); g.fill();
    g.strokeStyle = rim; g.lineWidth = 7; g.stroke();
  }

  /* điện thoại cắt ra khỏi ảnh, dùng trên nền tuyết */
  function phoneCard(g, cx, cy, h) {
    const im = photos.phone;
    if (!im) return;
    const sx = 0.383 * im.width, sy = 0.155 * im.height, sw = 0.233 * im.width, sh = 0.73 * im.height;
    const w = h * sw / sh;
    g.save();
    g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 50; g.shadowOffsetY = 26;
    g.fillStyle = '#0d1018'; rrect(g, cx - w / 2, cy - h / 2, w, h, w * 0.14); g.fill();
    g.shadowColor = 'transparent';
    rrect(g, cx - w / 2, cy - h / 2, w, h, w * 0.14); g.clip();
    g.drawImage(im, sx, sy, sw, sh, cx - w / 2, cy - h / 2, w, h);
    g.restore();
  }

  /* ── từng cảnh ── */
  const SCENES = {
    stuck(g, x, tau, t, p) {
      phoneBg(g, 1.0 + 0.05 * p, 0.06);
      gloveFails(g, tau, t, { period: 0.72, phase: 0.05 });
      pill(g, 'bấm hoài không nhận', 540, 635, '#fff', '#0b1220', 40, seg(tau, 0.45, 0.3));
    },

    force(g, x, tau, t, p) {
      phoneBg(g, 1.05 + 0.03 * p, 0.12);
      const elec = at(x, 'dò', -0.25);
      gloveFails(g, tau, t, { period: 0.95, phase: 0.1, hard: true });
      const k = clamp(tau / Math.max(0.6, at(x, 'lực', 0) - x.from));
      g.save();                                      // thang lực ấn đầy lên mà chẳng được gì
      g.fillStyle = 'rgba(8,13,26,.9)'; rrect(g, 80, 610, 96, 420, 30); g.fill();
      g.fillStyle = '#e8452f'; rrect(g, 96, 626 + 388 * (1 - k), 64, Math.max(20, 388 * k), 20); g.fill();
      g.restore();
      pill(g, 'lực ấn', 128, 570, '#fff', '#0b1220', 32, 1);
      const e = seg(t, elec, 0.3);
      pill(g, 'nó đo ĐIỆN, không đo lực', 560, 635, '#ffd21f', '#0b1220', 40, e);
      if (e > 0) ripple(g, TAP[0], TAP[1], ((t - elec) * 1.1) % 1, '255,210,31', 330);
    },

    grid(g, x, tau, t, p) {
      const r = phoneBg(g, 1.08 + 0.05 * p, 0.3);
      grid(g, r, t, easeIO(clamp((tau - 0.1) / 1.1)), null);
      pill(g, 'mắt thường không thấy', 540, 1035, '#ffd21f', '#0b1220', 38, seg(tau, 1.0, 0.3));
      pill(g, 'hình minh họa', 885, 585, 'rgba(9,16,32,.9)', '#c9d4ea', 26, 1);
    },

    touch(g, x, tau, t, p) {
      const r = phoneBg(g, 1.13 + 0.03 * p, 0.3);
      const hitT = x.from + 0.55;
      const k = seg(t, hitT, 0.25);
      grid(g, r, t, 1, { x: TAP[0], y: TAP[1], k });
      const lift = (1 - easeIO(clamp(tau / 0.55))) * 260;
      cutout(g, 'finger', TAP[0] + lift * 0.45, TAP[1] + lift * 0.85, 1180, -0.72, lift);
      ripple(g, TAP[0], TAP[1], clamp((t - hitT) / 0.9), '255,210,31', 300);
      badge(g, TAP[0] - 170, TAP[1] - 60, 62, '✓', '#2faa5c', seg(t, at(x, 'biết', -0.15), 0.3));
      pill(g, 'biết đúng chỗ chạm', 540, 1035, '#2faa5c', '#fff', 40, seg(t, at(x, 'biết', 0), 0.3));
    },

    block(g, x, tau, t, p) {
      phoneBg(g, 1.18, 0.55);
      g.fillStyle = 'rgba(5,9,18,.72)'; g.fillRect(0, 0, VW, VH);
      const down = easeIO(clamp((tau - 0.25) / 0.8));
      sideView(g, t, 0.04);
      const tip = mix(560, 670, down);               // đầu ngón dừng cao hơn vùng điện
      capsule(g, 540, tip + 92, 270, '#4a5262', '#aab4c8');
      capsule(g, 540, tip, 140, '#c98d6b', '#f0c3a4');
      const gap = seg(t, at(x, 'xa', -0.1), 0.3);
      if (gap > 0) {
        g.save(); g.globalAlpha = gap;
        g.strokeStyle = '#ffd21f'; g.lineWidth = 7;
        g.beginPath(); g.moveTo(790, tip); g.lineTo(790, 930); g.moveTo(762, tip); g.lineTo(818, tip);
        g.moveTo(762, 930); g.lineTo(818, 930); g.stroke();
        g.restore();
        pill(g, 'quá xa', 900, (tip + 930) / 2, '#ffd21f', '#0b1220', 36, gap);
      }
      pill(g, 'găng dày', 215, 680, '#fff', '#0b1220', 36, seg(tau, 0.5, 0.3));
      badge(g, 215, 800, 56, '✕', '#e8452f', seg(t, at(x, 'không', -0.1), 0.3));
      pill(g, 'vùng điện', 190, 1110, '#7fe9ff', '#0b1220', 34, seg(tau, 0.8, 0.3));
    },

    sausage(g, x, tau, t, p) {
      rlPhoto(g, 'snow', [mix(0.76, 0.7, p), 0.5, 1.0 + 0.06 * p], 0);
      rlScrim(g, 0.12);
      phoneCard(g, 400, 940, 600);
      const hit = at(x, 'xúc', -0.2);
      const q = tapping(t - hit, 0.8, 0);
      const inn = easeIO(clamp((t - hit + 1.1) / 1.0));
      const lift = t < hit ? mix(520, 130, inn) : q.up * 120;
      const tx = 430, ty = 980;
      cutout(g, 'sausage', tx + lift * 0.6, ty + lift * 0.6, 640, 0.68, lift);
      if (t > hit && q.k < 0.6) {
        ripple(g, tx, ty, q.k / 0.6, '126,226,154', 230);
        badge(g, tx - 150, ty - 120, 58, '✓', '#2faa5c', 1);
      }
      pill(g, 'HÀN QUỐC · MÙA ĐÔNG 2010', 540, 590, '#fff', '#0b1220', 38, seg(tau, 0.2, 0.3));
      pill(g, 'ảnh minh họa', 870, 1050, 'rgba(9,16,32,.9)', '#c9d4ea', 26, 1);
    },

    tip(g, x, tau, t, p) {
      phoneBg(g, 1.04 + 0.04 * p, 0.18);
      const q = tapping(tau, 1.0, 0.45);
      const lift = q.up * 110;
      const gx = TAP[0] + lift * 0.45, gy = TAP[1] + lift * 0.85, H = 1240, A = -0.5;
      const s = cutout(g, 'glove', gx, gy, H, A, lift);
      const thread = seg(t, at(x, 'sợi', -0.3), 0.5);
      if (s && thread > 0) {                          // chỉ vàng khâu ở đầu ngón
        g.save(); g.translate(gx, gy); g.rotate(A);
        g.strokeStyle = '#ffd21f'; g.lineWidth = 8; g.lineCap = 'round';
        for (let i = 0; i < 7; i++) {
          if (thread < (i + 1) / 7) continue;
          const y = -14 + i * 17;
          g.beginPath(); g.moveTo(-34, y); g.lineTo(-10, y + 14); g.moveTo(10, y); g.lineTo(34, y + 14); g.stroke();
        }
        g.lineWidth = 6; g.setLineDash([10, 16]); g.lineDashOffset = t * 70;
        g.beginPath(); g.moveTo(0, 0); g.lineTo(0, 330 * thread); g.stroke(); g.setLineDash([]);
        g.restore();
        if (q.up < 0.05 || q.k < 0.45) {
          ripple(g, TAP[0], TAP[1], clamp(q.k / 0.45), '126,226,154', 260);
          badge(g, TAP[0] - 165, TAP[1] - 40, 62, '✓', '#2faa5c', 1);
        }
      }
      pill(g, 'đầu ngón dệt sợi dẫn điện', 540, 635, '#ffd21f', '#0b1220', 38, thread);
    },

    ask(g, x, tau, t, p) {
      phoneBg(g, 1.0 + 0.05 * p, 0.08);
      gloveFails(g, tau, t, { period: 0.72, phase: 0.55 });
      pill(g, 'được hay không?', 540, 635, '#ffd21f', '#0b1220', 42, seg(tau, 0.5, 0.3));
    },
  };

  /* ── chuyển cảnh: cảnh mới đẩy cảnh cũ; ba cảnh về lưới điện nối liền, không đẩy ── */
  const PUSH = { sausage: true, tip: true };

  window.SCENE = {
    draw(g, s) {
      const x = s.list[s.i], prev = s.list[s.i - 1];
      const run = (it, now) => {
        g.save();
        SCENES[it.b.k](g, it, now - it.from, now, clamp((now - it.from) / (it.to - it.from)));
        g.restore();
      };
      g.fillStyle = '#05080f'; g.fillRect(0, 0, VW, VH);
      const k = prev && PUSH[x.b.k] ? easeIO(clamp(s.tau / 0.4)) : 1;
      if (k >= 1) return run(x, s.t);
      const layer = (dx, fn) => {
        g.save(); g.translate(dx, 0);
        g.beginPath(); g.rect(0, 0, VW, VH); g.clip();
        g.fillStyle = '#05080f'; g.fillRect(0, 0, VW, VH);
        fn(); g.restore();
      };
      layer(-0.35 * VW * k, () => run(prev, prev.to));
      layer(VW * (1 - k), () => run(x, s.t));
    },
  };
})();
