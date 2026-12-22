/* Dựng khung hình xác định cho phim tài liệu 1920x1080: draw(t) vẽ đúng trạng thái tại giây t.
   Ảnh tư liệu luôn chuyển động (Ken Burns), chuyển cảnh mờ chồng, thanh thời gian lịch sử chạy theo nội dung. */
const $ = id => document.getElementById(id);
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ease = x => { x = clamp(x); return 1 - Math.pow(1 - x, 3); };
const easeIO = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const seg = (tl, t0, d) => ease((tl - t0) / d);
const at = (p, a, b) => ease((p - a) / (b - a));
const bob = (t, sp, amp, ph) => Math.sin(t * sp + (ph || 0)) * amp;
const mmss = s => String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(Math.floor(Math.max(0, s) % 60)).padStart(2, '0');

/* Khổ dọc 1080x1920 cho điện thoại: render.py thêm ?v=9 vào địa chỉ trang. */
if (location.search.indexOf('v=9') >= 0) document.documentElement.classList.add('v9');
const VERT = document.documentElement.classList.contains('v9');
const VW = VERT ? 1080 : 1920, VH = VERT ? 1920 : 1080;

// Khoảng năm của thanh thời gian và các mốc in trên đó do chủ đề quy định (conf(era=..., marks=...)).
let ERA0 = 1900, ERA1 = 2030, MARKS = [];
let TL = null, CFG = null, lastIdx = -1, cur = null, groups = [], lastGroup = -2, photos = {};

/* nhiễu phim: một ảnh hạt nhỏ lặp lại, dịch chuyển mỗi khung */
function makeGrain() {
  const c = document.createElement('canvas'); c.width = c.height = 180;
  const x = c.getContext('2d'), d = x.createImageData(180, 180);
  let s = 12345;
  for (let i = 0; i < d.data.length; i += 4) {
    s = (s * 1103515245 + 12345) & 0x7fffffff;
    const v = 120 + (s % 136);
    d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255;
  }
  x.putImageData(d, 0, 0);
  return c.toDataURL();
}

window.setup = async (tl, cfg) => {
  TL = tl; CFG = cfg;
  ERA0 = (cfg.era || [1900, 2030])[0];
  ERA1 = (cfg.era || [1900, 2030])[1];
  MARKS = cfg.marks || [];
  // video ngắn: bỏ HUD, thanh thời gian, nhãn hiện vật, khối dữ kiện (xem player.html)
  if (cfg.kind === 'short') document.documentElement.classList.add('short');
  if (tl.items.some(i => i.beats)) document.documentElement.classList.add('reel');   // reel.js
  // khổ dọc hẹp hơn nên bớt mốc, không thì các năm chồng lên nhau
  if (VERT && MARKS.length > 5) MARKS = MARKS.filter((_, i) => i % 2 === 0 || i === MARKS.length - 1);
  fillCta(cfg);
  $('grain').style.backgroundImage = `url(${makeGrain()})`;
  const bar = $('tlbar');
  MARKS.forEach(y => {
    const m = document.createElement('div');
    m.className = 'tlm';
    m.style.left = ((y - ERA0) / (ERA1 - ERA0) * 100) + '%';
    m.innerHTML = `<b class="mono">${y}</b>`;
    bar.appendChild(m);
  });
  // nạp ảnh TUẦN TỰ và thử lại: nạp song song làm nghẽn máy chủ nội bộ khi dựng nhiều tiến trình,
  // ảnh hỏng âm thầm và cho ra khung hình chỉ có chữ. Thiếu ảnh nào thì ghi lại để bên ngoài báo lỗi.
  const keys = [...new Set(tl.items.flatMap(i => i.media || []))];
  window.__loadError = [];
  for (const k of keys) {
    let ok = false;
    for (let a = 0; a < 6 && !ok; a++) {
      ok = await new Promise(res => {
        const im = new Image();
        im.onload = () => { photos[k] = im; res(im.naturalWidth > 0); };
        im.onerror = () => res(false);
        im.src = 'assets/' + k + '.jpg' + (a ? '?r=' + a : '');
      });
      if (!ok) await new Promise(r => setTimeout(r, 250 * (a + 1)));
    }
    if (!ok) window.__loadError.push(k);
  }
  // đoạn video: clips.py đã tách khung, số khung nằm trong cfg.clipn
  [...new Set(tl.items.flatMap(i => i.clips || []))].forEach(k => {
    if (!(cfg.clipn || {})[k]) window.__loadError.push('clip ' + k);
  });
  await Promise.all([400, 600, 800].map(w => document.fonts.load(w + ' 40px InterX', 'mức 16')));
  await document.fonts.ready;
  return tl.total;
};

/* Lời kêu gọi tương tác ở thẻ cuối: chữ và logo lấy từ cfg nên mỗi chủ đề tự đặt */
function fillCta(cfg) {
  (cfg.cta || []).forEach((line, i) => {
    const e = document.getElementById('cta' + (i + 1));
    if (e) e.querySelector('span').textContent = line;
  });
  for (let i = (cfg.cta || []).length; i < 3; i++) {
    const e = document.getElementById('cta' + (i + 1));
    if (e) e.style.display = 'none';
  }
  const fb = $('ctafollow');
  if (cfg.follow) fb.innerHTML = '★&nbsp; ' + cfg.follow;
  else fb.style.display = 'none';
  const lg = $('ctalogo');
  if (cfg.logo) lg.src = 'assets/' + cfg.logo;
  else lg.style.display = 'none';
}

/* Ken Burns: mỗi ảnh một đường đi riêng, suy ra từ chỉ số nên luôn lặp lại được */
function kb(i, p) {
  const a = i * 2.399, dir = (i % 4);
  const z0 = 1.08 + (i % 3) * 0.02, z1 = z0 + 0.13 + (i % 2) * 0.05;
  const z = z0 + (z1 - z0) * easeIO(p);
  const amp = 46;
  const dx = Math.cos(a) * amp * (dir < 2 ? 1 : -1) * (p - .5) * 2;
  const dy = Math.sin(a) * amp * .62 * (p - .5) * 2;
  return { z, dx, dy };
}

function mountStack(host, media, cls) {
  host.innerHTML = '';
  (media || []).forEach(k => {
    const d = document.createElement('div'); d.className = cls; d.dataset.k = k;
    const im = photos[k];
    // Khổ dọc: cắt ảnh ngang cho vừa 9:16 thì mất hơn nửa bề ngang, chủ thể biến mất.
    // Nên ảnh tư liệu được thu vừa CHIỀU NGANG khung, phía sau là chính ảnh đó phóng to làm nền mờ.
    const fitW = VERT && cls === 'ph';
    if (im) {
      if (fitW) {
        const b = document.createElement('img');
        b.className = 'blurbg';
        b.src = im.src;
        const sb = Math.max(VW / im.naturalWidth, VH / im.naturalHeight) * 1.18;
        b.style.width = im.naturalWidth * sb + 'px'; b.style.height = im.naturalHeight * sb + 'px';
        b.style.transform = 'translate(-50%,-50%)';
        d.appendChild(b);
      }
      const g = document.createElement('img');
      g.className = 'main';
      g.src = im.src;
      // phủ kín khung: lấy cạnh lớn hơn (khổ dọc thì vừa chiều ngang)
      const sc = fitW ? VW / im.naturalWidth
                      : Math.max(VW / im.naturalWidth, VH / im.naturalHeight);
      g.dataset.w = im.naturalWidth * sc; g.dataset.h = im.naturalHeight * sc;
      g.style.width = g.dataset.w + 'px'; g.style.height = g.dataset.h + 'px';
      d.appendChild(g);
    } else {
      d.style.background = 'linear-gradient(135deg,#131824,#0a0d14)';
    }
    host.appendChild(d);
  });
}

/* Chuyen tiep mo chong + Ken Burns cho mot chong anh. fadeEdge: co mo dan dau/cuoi canh hay khong. */
function animLayers(nodes, seed, p, tl, dur, fadeEdge) {
  const n = nodes.length;
  nodes.forEach((d, i) => {
    const slice = 1 / Math.max(1, n);
    const local = clamp((p - i * slice) / slice);
    let o = 1;
    if (n > 1) {
      const fin = clamp((p - (i * slice - 0.06)) / 0.10);
      const fout = (i === n - 1) ? 0 : clamp((p - ((i + 1) * slice - 0.06)) / 0.10);
      o = fin * (1 - fout);
    }
    if (fadeEdge) o *= clamp(tl / 0.7) * (1 - clamp((tl - (dur - 0.6)) / 0.6));
    d.style.opacity = o;
    const img = d.querySelector('img.main');
    if (img) {
      const k = kb(seed * 3 + i, n > 1 ? local : p);
      img.style.transform = `translate(-50%,-50%) translate(${k.dx}px, ${k.dy}px) scale(${k.z})`;
    }
  });
}

function build(it, idx) {
  cur = it; lastGroup = -2;
  const isCard = it.type === 'title' || it.type === 'chapter' || it.type === 'credits' || it.type === 'outro';
  $('ov').style.display = isCard ? 'block' : 'none';
  $('ov').classList.toggle('ot', it.type === 'outro');
  $('ov').classList.toggle('bare', CFG.kind === 'short' && it.type === 'outro' && !it.title);
  ['lt', 'fact', 'src'].forEach(id => $(id).style.opacity = 0);
  mountStack($('media'), it.media, 'ph');

  if (it.type === 'chapter' || it.type === 'title' || it.type === 'outro') {
    $('ovnum').textContent = (it.type === 'title' || it.type === 'outro') ? '' : String(it.ch).padStart(2, '0');
    $('ovkick').textContent = it.kicker || '';
    $('ovtitle').innerHTML = (it.title || '').replace(/\n/g, '<br>');
    $('ovsub').textContent = it.sub || '';
    $('overa').textContent = it.era || '';
    mountStack($('ovbg'), it.media, 'ovph');
  }
  if (it.type === 'credits') {
    $('ovnum').textContent = ''; $('ovkick').textContent = 'NGUỒN TƯ LIỆU';
    $('ovtitle').innerHTML = ''; $('ovsub').textContent = ''; $('overa').textContent = '';
    $('ovbg').innerHTML = '';
  }
  if (it.type === 'scene') {
    $('ltyear').textContent = it.year || '';
    $('ltname').textContent = it.name || '';
    $('ltnote').textContent = it.note || '';
    $('facts').innerHTML = (it.facts || []).map(f => `<div class="fl">${f}</div>`).join('');
    $('fact').style.display = (it.facts || []).length ? 'block' : 'none';
    $('src').textContent = (it.media || []).map(k => (CFG.credits[k] || {}).short).filter(Boolean).join('   ·   ');
  }
  groups = []; let g = [];
  (it.words || []).forEach(w => { g.push(w); if (g.length >= 9 || /[.?!:]$/.test(w[2])) { groups.push(g); g = []; } });
  if (g.length) groups.push(g);
}

/* Cảnh có fx='rgmix': hai chấm đỏ và lục trên nền đen tiến vào nhau, phần chồng ra vàng.
   Dùng pha màu cộng ('screen') đúng như ánh sáng trên màn hình. */
function drawRgMix(it, p) {
  let box = document.getElementById('fxmix');
  if (it.fx !== 'rgmix') {
    if (box) box.style.opacity = 0;
    return;
  }
  const vert = document.documentElement.classList.contains('v9');
  const W = vert ? 900 : 760, H = vert ? 560 : 440, D = vert ? 340 : 260;
  if (!box) {
    box = document.createElement('div');
    box.id = 'fxmix';
    box.style.cssText = `position:absolute;left:calc(50% - ${W / 2}px);top:${vert ? 230 : 130}px;` +
      `width:${W}px;height:${H}px;background:#000;border-radius:28px;overflow:hidden;isolation:isolate;z-index:30`;
    ['#ff0000', '#00ff00'].forEach((color, i) => {
      const dot = document.createElement('div');
      dot.id = 'fxdot' + i;
      dot.style.cssText = `position:absolute;top:${(H - D) / 2 - 36}px;width:${D}px;height:${D}px;` +
        `border-radius:50%;background:${color};mix-blend-mode:screen`;
      box.appendChild(dot);
    });
    const label = document.createElement('div');
    label.id = 'fxlabel';
    label.style.cssText = `position:absolute;left:0;right:0;bottom:26px;text-align:center;` +
      `font-size:${vert ? 52 : 40}px;font-weight:800;color:#fff`;
    box.appendChild(label);
    $('cv').appendChild(box);
  }
  box.style.opacity = clamp((p - 0.42) / 0.06) * (1 - clamp((p - 0.93) / 0.05));
  const near = easeIO(clamp((p - 0.50) / 0.16));          // 0 = tách rời, 1 = chồng nhau
  const gap = (D + 60) * (1 - near) + D * 0.45 * near;    // khoảng cách giữa hai tâm
  $('fxdot0').style.left = (W / 2 - gap / 2 - D / 2) + 'px';
  $('fxdot1').style.left = (W / 2 + gap / 2 - D / 2) + 'px';
  $('fxlabel').innerHTML = p < 0.66
    ? '<span style="color:#ff5a5a">ĐỎ</span> + <span style="color:#4dff4d">LỤC</span>'
    : '<span style="color:#ff5a5a">ĐỎ</span> + <span style="color:#4dff4d">LỤC</span> = <span style="color:#ffff00">VÀNG</span>';
}

/* Hai hình minh họa vẽ bằng canvas (không phải ảnh tư liệu), tính hoàn toàn từ p nên dựng lại ra y hệt.
   'bayer': mỗi ô chỉ đo một màu rồi máy đoán hai màu còn lại.
   'stack': cộng dần 15 khung nhiễu, hạt giảm theo căn bậc hai số khung. */
function fxScene(u, v) {                         // cảnh mẫu: trời, mặt trời, đồi
  if ((u - .74) ** 2 * 2.6 + (v - .26) ** 2 < .022) return [250, 205, 40];
  if (v > .62 + .13 * Math.sin(u * 5.2 + .6)) return [60, 150, 60];
  if (v > .52 + .10 * Math.sin(u * 3.1 + 2.4)) return [150, 80, 55];
  return [90, 160 + v * 60, 225];
}

function fxNoise(x, y, k) {                      // số ngẫu nhiên cố định trong [-1, 1]
  let h = (x * 374761393 + y * 668265263 + k * 1442695041) | 0;
  h = Math.imul(h ^ (h >>> 13), 1274126177);
  return ((h ^ (h >>> 16)) >>> 0) / 2147483648 - 1;
}

function drawCanvasFx(it, p) {
  let box = document.getElementById('fxcv');
  if (it.fx !== 'bayer' && it.fx !== 'stack') {
    if (box) box.style.opacity = 0;
    return;
  }
  const vert = document.documentElement.classList.contains('v9');
  const W = vert ? 900 : 760, H = vert ? 560 : 440;
  if (!box) {
    box = document.createElement('div');
    box.id = 'fxcv';
    box.style.cssText = `position:absolute;left:calc(50% - ${W / 2}px);top:${vert ? 230 : 130}px;` +
      `width:${W}px;height:${H}px;background:#000;border-radius:28px;overflow:hidden;z-index:30`;
    const c = document.createElement('canvas');
    c.id = 'fxcanvas';
    c.width = W;
    c.height = H - 100;
    box.appendChild(c);
    const label = document.createElement('div');
    label.id = 'fxcvlabel';
    label.style.cssText = `position:absolute;left:0;right:0;bottom:24px;text-align:center;` +
      `font-size:${vert ? 44 : 34}px;font-weight:800;color:#fff`;
    box.appendChild(label);
    $('cv').appendChild(box);
  }
  box.style.opacity = clamp((p - 0.36) / 0.06) * (1 - clamp((p - 0.93) / 0.05));
  const g = $('fxcanvas').getContext('2d'), CW = W, CH = H - 100;
  const label = $('fxcvlabel');
  if (it.fx === 'bayer') {
    const nx = 18, ny = 10, sx = CW / nx, sy = CH / ny;
    const full = easeIO(clamp((p - 0.62) / 0.18));
    for (let y = 0; y < ny; y++) for (let x = 0; x < nx; x++) {
      const rgb = fxScene((x + .5) / nx, (y + .5) / ny);
      const ch = (x % 2 === 0 && y % 2 === 0) ? 0 : (x % 2 === 1 && y % 2 === 1) ? 2 : 1;   // RGGB
      const one = rgb.map((val, i) => i === ch ? val : 0);
      const c = one.map((val, i) => Math.round(val + (rgb[i] - val) * full));
      g.fillStyle = `rgb(${c[0]},${c[1]},${c[2]})`;
      g.fillRect(x * sx, y * sy, Math.ceil(sx), Math.ceil(sy));
      g.strokeStyle = `rgba(0,0,0,${0.55 * (1 - full)})`;
      g.strokeRect(x * sx, y * sy, sx, sy);
    }
    label.innerHTML = p < 0.62 ? 'MỖI Ô CHỈ ĐO <span style="color:#ffe600">MỘT</span> MÀU'
      : 'MÁY ĐOÁN <span style="color:#ffe600">HAI</span> MÀU CÒN LẠI';
  } else {
    const nx = 90, ny = 46;
    const n = 1 + Math.round(14 * easeIO(clamp((p - 0.52) / 0.30)));
    const img = g.createImageData(nx, ny);
    for (let y = 0; y < ny; y++) for (let x = 0; x < nx; x++) {
      const rgb = fxScene((x + .5) / nx, (y + .5) / ny);
      for (let i = 0; i < 3; i++) {
        let sum = 0;
        for (let k = 0; k < n; k++) sum += fxNoise(x, y, k * 3 + i + 1);
        img.data[(y * nx + x) * 4 + i] = rgb[i] * .45 + sum / n * 105;
      }
      img.data[(y * nx + x) * 4 + 3] = 255;
    }
    const small = document.createElement('canvas');
    small.width = nx;
    small.height = ny;
    small.getContext('2d').putImageData(img, 0, 0);
    g.imageSmoothingEnabled = false;
    g.drawImage(small, 0, 0, CW, CH);
    label.innerHTML = n === 1 ? '<span style="color:#ffe600">1</span> KHUNG: ĐẦY HẠT'
      : `CỘNG <span style="color:#ffe600">${n}</span> KHUNG`;
  }
}

/* ── fx='teardown': chiếc điện thoại tách thành bốn lớp ───────────────────────
   Dùng cho video ngắn (conf(kind='short')). Vẽ TOÀN KHUNG bằng canvas nên không cần ảnh
   tư liệu — đây là hình động thật, không phải chuỗi ảnh tĩnh. Hình kiểu "bản vẽ tháo rời":
   bốn lớp cùng cỡ lệch nhau theo đường chéo, lớp kính nằm trước, lớp pin nằm sau.
   Mọi thứ tính từ p và t nên dựng lại cho ra khung hình y hệt. */
const TD_NAME = ['KÍNH MÀN HÌNH', 'CON CHIP', 'CỤM CAMERA', 'VIÊN PIN'];
const TD_COL = ['#5ad4e6', '#e8b14e', '#86d882', '#ef7f62'];
const TD_BG = ['#0b1f27', '#241a06', '#0d2010', '#2a1109'];

function rrect(g, x, y, w, h, r) {
  r = Math.min(r, w / 2, h / 2);
  g.beginPath();
  g.moveTo(x + r, y);
  g.arcTo(x + w, y, x + w, y + h, r);
  g.arcTo(x + w, y + h, x, y + h, r);
  g.arcTo(x, y + h, x, y, r);
  g.arcTo(x, y, x + w, y, r);
  g.closePath();
}

/* Mặt của một lớp: mỗi lớp một hình vẽ riêng (không phải thẻ chữ).
   Giữ nguyên globalAlpha của bên gọi để lớp mờ đi được. */
function tdFace(g, x, y, w, h, i, t) {
  const A = g.globalAlpha;
  g.save();
  rrect(g, x, y, w, h, 44);
  g.clip();
  g.fillStyle = TD_BG[i];
  g.fillRect(x, y, w, h);
  if (i === 0) {
    // kính màn hình: sọc đỏ, lục, lam — đúng cách màn hình pha ra màu
    const n = 24, sw = w / n;
    for (let k = 0; k < n; k++) {
      g.fillStyle = ['#ff3b3b', '#36ff52', '#3b7dff'][k % 3];
      g.globalAlpha = A * (0.46 + 0.42 * Math.abs(Math.sin(t * 1.1 + k * 0.42)));
      g.fillRect(x + k * sw, y, Math.ceil(sw) + 1, h);
    }
  } else if (i === 1) {
    // con chip: lưới mạch, đế vuông ở giữa, một xung điện chạy qua
    g.globalAlpha = A * 0.55;
    g.strokeStyle = '#e8b14e';
    g.lineWidth = 3;
    for (let k = 0; k < 13; k++) {
      const yy = y + h * (k + 0.5) / 13;
      g.beginPath(); g.moveTo(x, yy); g.lineTo(x + w, yy); g.stroke();
    }
    for (let k = 0; k < 7; k++) {
      const xx = x + w * (k + 0.5) / 7;
      g.beginPath(); g.moveTo(xx, y); g.lineTo(xx, y + h); g.stroke();
    }
    g.globalAlpha = A;
    const d = Math.min(w, h) * 0.40;
    g.fillStyle = '#f0c268';
    rrect(g, x + w / 2 - d / 2, y + h / 2 - d / 2, d, d, 14);
    g.fill();
    g.strokeStyle = '#fff3cf';
    g.lineWidth = 7;
    const ph = (t * 0.30) % 1;
    g.beginPath(); g.moveTo(x, y + h * ph); g.lineTo(x + w, y + h * ph); g.stroke();
  } else if (i === 2) {
    // cụm camera: ba ống kính, điểm sáng trên mặt kính nhấp nháy nhẹ
    for (let k = 0; k < 3; k++) {
      const ccx = x + w / 2, ccy = y + h * (0.27 + k * 0.23), r = Math.min(w, h) * 0.135;
      [[1, '#c6f2d6'], [0.72, '#3f7f5c'], [0.42, '#0e1c15']].forEach(([q, col]) => {
        g.beginPath(); g.arc(ccx, ccy, r * q, 0, 7);
        g.fillStyle = col; g.fill();
      });
      g.beginPath();
      g.arc(ccx - r * 0.32, ccy - r * 0.32, r * 0.2 * (1 + 0.3 * Math.sin(t * 2 + k)), 0, 7);
      g.fillStyle = '#fff'; g.fill();
    }
  } else {
    // viên pin: vẽ nằm ngang có đầu cực, mức điện dâng dần từ trái sang phải
    const lv = 0.40 + 0.48 * clamp(t / 20);
    const bx = x + w * 0.10, by = y + h * 0.24, bw = w * 0.74, bh = h * 0.52;
    g.fillStyle = '#3b2c10';                       // ruột pin, đủ sáng để không thành ô đen
    rrect(g, bx, by, bw, bh, 20);
    g.fill();
    const grd = g.createLinearGradient(bx, 0, bx + bw, 0);
    grd.addColorStop(0, '#ffdc92');
    grd.addColorStop(1, '#ff8c3d');
    g.fillStyle = grd;
    rrect(g, bx + 9, by + 9, Math.max(14, (bw - 18) * lv), bh - 18, 13);
    g.fill();
    g.fillStyle = '#ffd79a';
    rrect(g, bx + bw + 7, y + h * 0.40, w * 0.045, h * 0.20, 7);
    g.fill();
    g.globalAlpha = A * 0.9;
    g.strokeStyle = '#ffd79a';
    g.lineWidth = 6;
    rrect(g, bx, by, bw, bh, 20);
    g.stroke();
  }
  g.restore();
  g.globalAlpha = A;
  rrect(g, x, y, w, h, 44);
  g.strokeStyle = 'rgba(255,255,255,0.52)';
  g.lineWidth = 4;
  g.stroke();
}

/* Lớp nào đang được nói tới: suy từ MỐC TỪNG CÂU của lời đọc, không chia đều cảnh.
   Chia đều thì chỉ cần sửa một câu dài ngắn khác đi là nhãn lệch khỏi giọng.
   Trả về số thực: 0..1 là câu một (lớp kính), 1..2 là câu hai... Từ 4 trở lên là phần kết. */
function tdSent(it) {                      // [bắt đầu, kết thúc] tuyệt đối của từng câu
  const w = it.words || [];
  const base = it.start + it.vo_start;
  const sent = [];
  let s = 0;
  for (let k = 0; k < w.length; k++) {
    if (/[.?!]$/.test(w[k][2]) || k === w.length - 1) {
      sent.push([base + w[s][0], base + w[k][1]]);
      s = k + 1;
    }
  }
  return sent;
}

function tdSlot(it, t) {
  const sent = tdSent(it);
  for (let i = 0; i < sent.length; i++) {
    const a = sent[i][0], b = sent[i][1];
    if (t < b) return i + clamp((t - a) / Math.max(0.3, b - a));
  }
  return sent.length;
}

/* Thẻ cuối của video ngắn giữ hình của fx làm nền. Xét theo kịch bản chứ không theo "canvas đã có
   chưa": một tiến trình dựng có thể nhảy thẳng tới thẻ cuối mà chưa vẽ cảnh nào trước đó. */
function fxKeep(it, name) {
  return CFG.kind === 'short' && it.type === 'outro' && TL.items.some(x => x.fx === name);
}

function drawTeardown(it, p, t) {
  const live = it.fx === 'teardown';
  let cvs = document.getElementById('fxtd');
  // Thẻ cuối của video ngắn không có ảnh nền nên sẽ là một khung đen. Giữ nguyên hình đã tách
  // làm nền cho thẻ cuối (màn che #ovsh lo phần làm tối để chữ vẫn đọc được).
  if (!live && !fxKeep(it, 'teardown')) {
    if (cvs) cvs.style.opacity = 0;
    return;
  }
  if (!live) p = 1;
  if (!cvs) {
    cvs = document.createElement('canvas');
    cvs.id = 'fxtd';
    cvs.width = VW;
    cvs.height = VH;
    cvs.style.cssText = 'position:absolute;left:0;top:0;z-index:10';
    $('cv').appendChild(cvs);
  }
  cvs.style.opacity = 1;
  const g = cvs.getContext('2d');
  const bg = g.createLinearGradient(0, 0, 0, VH);
  bg.addColorStop(0, '#24395e');
  bg.addColorStop(0.5, '#192844');
  // Mép dưới không được tối quá: Facebook dò viền ở ngưỡng độ sáng 24, tối hơn thì
  // coi như video có viền đen và trượt mục "không có đường viền".
  bg.addColorStop(1, '#1e3050');
  g.fillStyle = bg;
  g.fillRect(0, 0, VW, VH);
  const gl = g.createRadialGradient(VW / 2, VH * 0.47, 30, VW / 2, VH * 0.47, VW * 0.82);
  gl.addColorStop(0, 'rgba(110,166,240,0.40)');
  gl.addColorStop(1, 'rgba(110,166,240,0)');
  g.fillStyle = gl;
  g.fillRect(0, 0, VW, VH);

  const LW = Math.round(VW * 0.56), LH = Math.round(VH * 0.205);
  const cx = VW / 2, cy = VH * 0.47;
  const open = easeIO(clamp((p - 0.06) / 0.17));        // 0 = còn nguyên máy, 1 = tách hết
  const slot = live ? tdSlot(it, t) : 4;                // đang nói tới lớp nào
  const closing = slot >= 4 || slot <= 0;               // chưa vào lớp nào, hoặc đã sang câu kết
  // Lúc chưa tách thì phóng to cho đầy khung: bốn giây đầu mà hình bé thì người xem lướt qua.
  const zoom = 1.28 - 0.28 * open;
  // vẽ từ lớp sau ra lớp trước để lớp kính nằm trên cùng
  for (let i = 3; i >= 0; i--) {
    const hot = clamp(1 - Math.abs(slot - (i + 0.55)) / 0.8);
    const k = i - 1.5;
    const ox = -k * LW * 0.14 * open + bob(t, 0.42, 13, i * 1.1);
    const oy = k * LH * 0.80 * open + bob(t, 0.33, 8, i);
    const s = zoom * (1 + 0.05 * hot);
    const w = LW * s, h = LH * s;
    const X = cx + ox - w / 2, Y = cy + oy - h / 2;
    if (hot > 0.02) {
      g.globalAlpha = 0.30 * hot;
      g.fillStyle = TD_COL[i];
      rrect(g, X - 26, Y - 26, w + 52, h + 52, 64);
      g.fill();
    }
    // Câu kết: sáng đều cả bốn lớp, không làm mờ lớp nào.
    g.globalAlpha = (open < 0.45 || closing) ? 1 : 0.42 + 0.58 * hot;
    tdFace(g, X, Y, w, h, i, t);
    g.globalAlpha = 1;
  }
  // tên lớp đang được nói tới: chỉ một nhãn ngắn mỗi lúc, trên nền tối cho dễ đọc
  if (slot > 0 && slot < 4) {
    const li = Math.min(3, Math.floor(slot)), frac = slot - Math.floor(slot);
    const lv = clamp(frac / 0.14) * (1 - clamp((frac - 0.86) / 0.14));
    const fs = Math.round(VW * 0.055), ly = VH * 0.077;
    g.font = '800 ' + fs + 'px InterX, Segoe UI, sans-serif';
    g.textAlign = 'center';
    g.textBaseline = 'middle';
    const tw = g.measureText(TD_NAME[li]).width;
    g.globalAlpha = lv * 0.78;
    g.fillStyle = '#05070c';
    rrect(g, VW / 2 - tw / 2 - 34, ly - fs * 0.78, tw + 68, fs * 1.56, fs * 0.78);
    g.fill();
    g.globalAlpha = lv;
    g.fillStyle = TD_COL[li];
    g.fillText(TD_NAME[li], VW / 2, ly);
    g.globalAlpha = 1;
  }
}

/* ── fx='storage': một tấm ảnh được giữ bằng cái gì ───────────────────────────
   Video ngắn, toàn khung. Mỗi câu của lời đọc một cảnh (ST_STAGE), thẻ cuối là cảnh sao lưu.
   Mọi thứ tính từ t nên dựng lại ra khung hình y hệt. Đây là minh họa, không phải mô phỏng vật lý. */
const ST_STAGE = [0, 1, 2, 3, 4, 4, 5, 5];
const ST_LABEL = ['NĂM 1956', '50 ĐĨA QUAY', 'MỘT GÓC CON CHIP', 'BẪY ELECTRON', '16 MỨC ĐIỆN', 'RÒ RỈ', 'BẢN THỨ HAI?'];
const ST_COL = ['#ffd56b', '#9fd8ff', '#8fe3a0', '#7fe9ff', '#ffd56b', '#ff9a76', '#8fe3a0'];

const stRand = (i, k) => (fxNoise(i, k, 7) + 1) / 2;       // số cố định trong [0, 1]

function stBg(g) {
  const bg = g.createLinearGradient(0, 0, 0, VH);
  bg.addColorStop(0, '#24395e');
  bg.addColorStop(0.5, '#192844');
  bg.addColorStop(1, '#1e3050');
  g.fillStyle = bg;
  g.fillRect(0, 0, VW, VH);
  const gl = g.createRadialGradient(VW / 2, VH * 0.47, 30, VW / 2, VH * 0.47, VW * 0.82);
  gl.addColorStop(0, 'rgba(110,166,240,0.40)');
  gl.addColorStop(1, 'rgba(110,166,240,0)');
  g.fillStyle = gl;
  g.fillRect(0, 0, VW, VH);
}

/* tấm ảnh: trời, mặt trời, đồi — thứ "ảnh của bạn" đi xuyên suốt video */
function stPhoto(g, cx, cy, w, h) {
  const x = cx - w / 2, y = cy - h / 2, r = w * 0.06;
  g.save();
  rrect(g, x, y, w, h, r);
  g.fillStyle = '#fff'; g.fill();
  const b = w * 0.035;
  rrect(g, x + b, y + b, w - 2 * b, h - 2 * b, r * 0.7);
  g.clip();
  const sky = g.createLinearGradient(0, y, 0, y + h);
  sky.addColorStop(0, '#5aa6ee'); sky.addColorStop(1, '#bfe3ff');
  g.fillStyle = sky; g.fillRect(x, y, w, h);
  g.fillStyle = '#ffd23f';
  g.beginPath(); g.arc(x + w * 0.74, y + h * 0.28, w * 0.1, 0, 7); g.fill();
  g.fillStyle = '#a86a4c';
  g.beginPath(); g.moveTo(x, y + h * 0.72);
  g.quadraticCurveTo(x + w * 0.35, y + h * 0.35, x + w * 0.75, y + h * 0.72);
  g.lineTo(x + w, y + h); g.lineTo(x, y + h); g.fill();
  g.fillStyle = '#4aa356';
  g.beginPath(); g.moveTo(x, y + h * 0.82);
  g.quadraticCurveTo(x + w * 0.5, y + h * 0.56, x + w, y + h * 0.78);
  g.lineTo(x + w, y + h); g.lineTo(x, y + h); g.fill();
  g.restore();
}

function stGlowDot(g, x, y, r) {
  g.fillStyle = 'rgba(127,233,255,0.28)';
  g.beginPath(); g.arc(x, y, r * 2.2, 0, 7); g.fill();
  g.fillStyle = '#d6faff';
  g.beginPath(); g.arc(x, y, r, 0, 7); g.fill();
}

function stCabinet(g, f, t) {                               // cảnh 0: điện thoại → cỗ máy 1956
  const floor = 1420, mw = 690, mh = 590;
  const rise = easeIO(clamp((f - 0.18) / 0.3));
  const mx = 120, my = floor - mh + (1 - rise) * 620;
  g.globalAlpha = clamp((f - 0.18) / 0.1);
  g.fillStyle = '#c9d2de'; rrect(g, mx, my, mw, mh, 26); g.fill();
  g.fillStyle = '#8c98a8'; rrect(g, mx, my + mh - 120, mw, 120, 18); g.fill();
  g.fillStyle = '#16212f'; rrect(g, mx + 40, my + 40, mw - 80, mh - 200, 18); g.fill();
  // chồng đĩa nhìn qua cửa kính
  for (let i = 0; i < 18; i++) {
    const y = my + 70 + i * 19;
    g.fillStyle = i % 2 ? '#b9c4d4' : '#8795aa';
    g.beginPath(); g.ellipse(mx + mw / 2, y, 230, 9, 0, 0, 7); g.fill();
  }
  for (let i = 0; i < 9; i++) {
    g.fillStyle = (Math.sin(t * 5 + i * 1.7) > 0) ? '#ffd56b' : '#5b6a80';
    g.beginPath(); g.arc(mx + 90 + i * 62, my + mh - 62, 14, 0, 7); g.fill();
  }
  // người đứng cạnh cho thấy cỡ: 1,7 m so với máy cao 1,5 m
  const ph = mh * 1.7 / 1.5, px = mx + mw + 125;
  g.fillStyle = '#e9eef7';
  g.beginPath(); g.arc(px, floor - ph + 60 + (1 - rise) * 620, 48, 0, 7); g.fill();
  rrect(g, px - 62, floor - ph + 118 + (1 - rise) * 620, 124, ph * 0.43, 46); g.fill();
  rrect(g, px - 55, floor - ph * 0.43 + (1 - rise) * 620, 46, ph * 0.43, 20); g.fill();
  rrect(g, px + 9, floor - ph * 0.43 + (1 - rise) * 620, 46, ph * 0.43, 20); g.fill();
  g.globalAlpha = clamp((f - 0.6) / 0.12);
  g.fillStyle = '#ffd56b'; rrect(g, mx + mw / 2 - 150, my - 108, 300, 82, 41); g.fill();
  g.fillStyle = '#1a2233'; g.font = '800 50px InterX, Segoe UI, sans-serif';
  g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillText('≈ 1 TẤN', mx + mw / 2, my - 66);
  g.globalAlpha = 1;
  // điện thoại và tấm ảnh bay vào máy
  const fly = easeIO(clamp((f - 0.32) / 0.38));
  g.globalAlpha = 1 - clamp((f - 0.32) / 0.2);
  g.strokeStyle = '#e9eef7'; g.lineWidth = 12;
  rrect(g, VW / 2 - 300, 420 + bob(t, 1.3, 8), 600, 900, 80); g.stroke();
  g.globalAlpha = 1;
  const sx = VW / 2, sy = 830 + bob(t, 1.3, 8), ex = mx + mw / 2, ey = floor - mh + 240;
  const k = 1 - clamp((f - 0.68) / 0.1);
  g.globalAlpha = k;
  const w = 500 + (110 - 500) * fly;
  stPhoto(g, sx + (ex - sx) * fly, sy + (ey - sy) * fly, w, w * 0.75);
  g.globalAlpha = 1;
}

function stPlatters(g, f, t) {                              // cảnh 1: 50 đĩa quay
  const n = Math.max(1, Math.ceil(50 * clamp(f / 0.55)));
  const cx = VW / 2 - 20, top = 440, gap = 17.5;
  g.fillStyle = '#7d8aa0'; rrect(g, cx - 17, top - 40, 34, 49 * gap + 130, 12); g.fill();
  for (let k = 0; k < n; k++) {
    const i = 49 - k;                                       // vẽ từ đĩa dưới cùng lên
    const y = top + i * gap;
    g.fillStyle = i % 2 ? '#b7c3d6' : '#8f9db4';
    g.beginPath(); g.ellipse(cx, y, 370, 56, 0, 0, 7); g.fill();
    g.strokeStyle = '#e8f0ff'; g.lineWidth = 3;
    const a = t * 5 + i * 0.55;
    g.beginPath(); g.ellipse(cx, y, 330, 50, 0, a, a + 0.9); g.stroke();
  }
  const ay = top + 40 + 780 * (0.5 + 0.5 * Math.sin(t * 2.1));     // cánh tay đầu đọc
  g.fillStyle = '#ffd56b'; rrect(g, cx + 300, ay - 10, 300, 20, 10); g.fill();
  g.beginPath(); g.arc(cx + 300, ay, 22, 0, 7); g.fill();
  g.globalAlpha = clamp((f - 0.5) / 0.12);                  // đường kính 24 inch = 61 cm
  g.strokeStyle = '#fff'; g.lineWidth = 6;
  const y = top - 105;
  g.beginPath();
  g.moveTo(cx - 370, y); g.lineTo(cx + 370, y);
  g.moveTo(cx - 370, y - 28); g.lineTo(cx - 370, y + 28);
  g.moveTo(cx + 370, y - 28); g.lineTo(cx + 370, y + 28);
  g.stroke();
  g.fillStyle = '#fff'; g.font = '800 54px InterX, Segoe UI, sans-serif';
  g.textAlign = 'center'; g.textBaseline = 'bottom';
  g.fillText('61 cm', cx, y - 14);
  g.globalAlpha = 1;
}

function stChip(g, f, t) {                                  // cảnh 2: thu vào một góc con chip
  const k = easeIO(clamp(f / 0.45));
  const cx = VW / 2, cy = 870, S = 560;
  g.save();                                                 // chồng đĩa co lại rồi biến mất
  g.globalAlpha = 1 - k;
  g.translate(cx, cy); g.scale(1 - 0.85 * k, 1 - 0.85 * k); g.translate(-cx, -cy);
  for (let i = 49; i >= 0; i -= 2) {
    g.fillStyle = i % 4 === 1 ? '#b7c3d6' : '#8f9db4';
    g.beginPath(); g.ellipse(cx, 480 + i * 16, 370, 56, 0, 0, 7); g.fill();
  }
  g.restore();
  g.globalAlpha = k;
  const s = S * (0.5 + 0.5 * k), x = cx - s / 2, y = cy - s / 2;
  g.fillStyle = '#e8b14e';
  for (let i = 0; i < 9; i++) {
    const q = x + s * (i + 0.5) / 9 - 12;
    g.fillRect(q, y - 54, 24, 54); g.fillRect(q, y + s, 24, 54);
    g.fillRect(x - 54, y + s * (i + 0.5) / 9 - 12, 54, 24); g.fillRect(x + s, y + s * (i + 0.5) / 9 - 12, 54, 24);
  }
  g.fillStyle = '#10161f'; rrect(g, x, y, s, s, 34); g.fill();
  g.strokeStyle = '#4d607c'; g.lineWidth = 4; rrect(g, x, y, s, s, 34); g.stroke();
  for (let i = 0; i < 12; i++) for (let j = 0; j < 12; j++) {
    const on = 0.5 + 0.5 * Math.sin(t * 2.2 + stRand(i, j) * 6.28);
    g.fillStyle = 'rgba(127,233,255,' + (0.14 + 0.28 * on).toFixed(3) + ')';
    g.fillRect(x + 38 + i * (s - 76) / 12, y + 38 + j * (s - 76) / 12, (s - 76) / 12 - 8, (s - 76) / 12 - 8);
  }
  g.globalAlpha = 1;
  const q = easeIO(clamp((f - 0.35) / 0.4));                // tấm ảnh nằm gọn ở một góc
  if (q > 0) {
    const w = 360 + (130 - 360) * q;
    stPhoto(g, cx + (x + s - 100 - cx) * q, 360 + (y + s - 90 - 360) * q, w, w * 0.75);
    g.strokeStyle = '#8fe3a0'; g.lineWidth = 7; g.globalAlpha = clamp((q - 0.8) / 0.2);
    rrect(g, x + s - 180, y + s - 152, 162, 124, 16); g.stroke();
    g.globalAlpha = 1;
  }
}

function stCell(g, x, y, w, h, n, t, seed) {                 // một bẫy với n electron bên trong
  g.fillStyle = '#2b4468'; rrect(g, x, y, w, h, 28); g.fill();       // lớp cách điện
  g.fillStyle = '#0e1a2b'; rrect(g, x + 18, y + 18, w - 36, h - 36, 18); g.fill();
  g.strokeStyle = '#8fb2e8'; g.lineWidth = 4; rrect(g, x, y, w, h, 28); g.stroke();
  for (let i = 0; i < n; i++) {
    const a = stRand(seed, i), b = stRand(i, seed + 31);
    const ex = x + 40 + a * (w - 80) + bob(t, 3 + b * 3, 11, a * 6.28);
    const ey = y + 40 + b * (h - 80) + bob(t, 2.6 + a * 3, 9, b * 6.28);
    stGlowDot(g, ex, ey, 9);
  }
}

function stTraps(g, f, t) {                                  // cảnh 3: lưới bẫy
  const cw = 232, ch = 190, x0 = VW / 2 - (4 * cw + 3 * 26) / 2, y0 = 360;
  for (let j = 0; j < 5; j++) for (let i = 0; i < 4; i++) {
    const idx = j * 4 + i;
    const a = clamp((f * 1.9 - idx / 22) / 0.12);
    if (a <= 0) continue;
    const full = stRand(i + 2, j + 5) > 0.42;
    g.globalAlpha = a;
    stCell(g, x0 + i * (cw + 26), y0 + j * (ch + 26), cw, ch, full ? 7 : 0, t, idx + 3);
    g.fillStyle = full ? '#d6faff' : '#7d95bd';
    g.font = '800 44px InterX, Segoe UI, sans-serif'; g.textAlign = 'right'; g.textBaseline = 'bottom';
    g.fillText(full ? '1' : '0', x0 + i * (cw + 26) + cw - 28, y0 + j * (ch + 26) + ch - 20);
    g.globalAlpha = 1;
  }
}

function stLevels(g, f, t, errors) {                         // cảnh 4: 16 mức trong một bẫy
  const x = 150, y = 390, w = 600, h = 960, step = (h - 60) / 16;
  const yOf = L => y + h - 30 - L * step;
  const seq = [11, 6, 14, 3, 9, 12, 5];
  const k = Math.floor(t / 0.85);
  const cur = errors ? 11 : seq[((k % seq.length) + seq.length) % seq.length];
  const prev = errors ? 11 : seq[(((k - 1) % seq.length) + seq.length) % seq.length];
  const lv = prev + (cur - prev) * easeIO(clamp((t / 0.85 - k) / 0.45));
  g.fillStyle = '#2b4468'; rrect(g, x, y, w, h, 40); g.fill();
  g.fillStyle = '#0e1a2b'; rrect(g, x + 22, y + 22, w - 44, h - 44, 26); g.fill();
  const top = yOf(lv);
  const fill = g.createLinearGradient(0, top, 0, y + h);
  fill.addColorStop(0, 'rgba(127,233,255,0.55)'); fill.addColorStop(1, 'rgba(60,120,190,0.45)');
  g.fillStyle = fill; g.fillRect(x + 28, top, w - 56, y + h - 28 - top);
  for (let i = 0; i < Math.round(lv) * 5; i++) {
    const a = stRand(i, 2), b = stRand(2, i + 9);
    stGlowDot(g, x + 60 + a * (w - 120) + bob(t, 3, 8, a * 6), top + 20 + b * Math.max(0, y + h - 60 - top), 7);
  }
  g.font = '600 30px InterX, Segoe UI, sans-serif'; g.textAlign = 'left'; g.textBaseline = 'middle';
  for (let L = 0; L < 16; L++) {
    g.strokeStyle = 'rgba(255,255,255,0.35)'; g.lineWidth = 3;
    g.beginPath(); g.moveTo(x + 26, yOf(L)); g.lineTo(x + w - 26, yOf(L)); g.stroke();
    g.fillStyle = L === Math.round(lv) ? '#ffd56b' : '#9fb4d8';
    g.fillText(String(L + 1), x + w + 26, yOf(L));
  }
  g.strokeStyle = '#ffd56b'; g.lineWidth = 8;
  g.beginPath(); g.moveTo(x + 10, top); g.lineTo(x + w - 10, top); g.stroke();
  if (!errors) {                                            // bốn bit đọc ra từ mức
    const bits = (Math.round(lv)).toString(2).padStart(4, '0');
    g.font = '800 76px Consolas, monospace'; g.textAlign = 'center';
    for (let i = 0; i < 4; i++) {
      g.fillStyle = '#ffd56b'; rrect(g, 855, 640 + i * 120, 120, 100, 18); g.fill();
      g.fillStyle = '#1a2233'; g.fillText(bits[i], 915, 693 + i * 120);
    }
  } else {                                                  // đọc nhầm giữa hai mức sát nhau, rồi sửa
    const fixed = f > 0.62;
    const guess = fixed ? 11 : (Math.sin(t * 17) > 0 ? 11 : 12);
    const gy = yOf(guess);
    g.fillStyle = fixed ? '#8fe3a0' : '#ff9a76';
    g.beginPath(); g.moveTo(x + w + 70, gy); g.lineTo(x + w + 130, gy - 38); g.lineTo(x + w + 130, gy + 38); g.fill();
    rrect(g, x + w + 130, gy - 52, 150, 104, 20); g.fill();
    g.fillStyle = '#10161f'; g.font = '800 70px InterX, Segoe UI, sans-serif'; g.textAlign = 'center';
    g.fillText(fixed ? '✓' : '?', x + w + 205, gy + 4);
  }
}

function stLeak(g, tau, hotAt, t) {                           // cảnh 5: electron rò ra, nóng thì nhanh hơn
  const heat = clamp((tau - hotAt) / 0.8);
  const leak = tau * 2.2 + Math.max(0, tau - hotAt) * 5.5;    // "thời gian rò" đã tích lại
  const x = 180, y = 620, w = 640, h = 700;
  if (heat > 0) {
    const hg = g.createRadialGradient(VW / 2, 970, 80, VW / 2, 970, 800);
    hg.addColorStop(0, 'rgba(255,120,60,' + (0.55 * heat).toFixed(3) + ')');
    hg.addColorStop(1, 'rgba(255,120,60,0)');
    g.fillStyle = hg; g.fillRect(0, 0, VW, VH);
  }
  stCell(g, x, y, w, h, 0, t, 1);
  let inside = 0;
  for (let i = 0; i < 56; i++) {
    const a = stRand(5, i), b = stRand(i, 77);
    const ix = x + 50 + a * (w - 100), iy = y + 50 + b * (h - 100);
    const out = clamp((leak - (i * 0.78 + 0.6)) / 2.2);       // 0 = còn trong bẫy, 1 = đã thoát hẳn
    if (out <= 0) inside++;
    const dir = a < 0.5 ? -1 : 1;
    const ex = ix + dir * out * out * 130 + bob(t, 3 + b * 3 + heat * 9, 11 + heat * 12, a * 6.28);
    const ey = iy - out * (iy - y + 300) + bob(t, 2.7 + a * 3 + heat * 8, 9 + heat * 10, b * 6.28);
    g.globalAlpha = 1 - clamp((out - 0.6) / 0.4);
    stGlowDot(g, ex, ey, 12);
    g.globalAlpha = 1;
  }
  const lv = inside / 56;                                     // thước đo điện còn lại
  g.fillStyle = '#0e1a2b'; rrect(g, 890, y, 70, h, 24); g.fill();
  g.fillStyle = lv > 0.7 ? '#8fe3a0' : lv > 0.45 ? '#ffd56b' : '#ff9a76';
  rrect(g, 900, y + 10 + (h - 20) * (1 - lv), 50, Math.max(8, (h - 20) * lv), 18); g.fill();
  if (heat > 0) {                                             // nhiệt kế
    g.globalAlpha = heat;
    g.fillStyle = '#fff'; rrect(g, 76, y + 60, 54, 460, 27); g.fill();
    g.beginPath(); g.arc(103, y + 540, 52, 0, 7); g.fill();
    g.fillStyle = '#ff6a3d';
    g.beginPath(); g.arc(103, y + 540, 36, 0, 7); g.fill();
    const m = 140 + 240 * clamp((tau - hotAt) / 3);
    g.fillRect(89, y + 520 - m, 28, m);
    g.globalAlpha = 1;
  }
}

function stBackup(g, slot, t) {                               // thẻ cuối: một bản hay hai bản
  const two = easeIO(clamp((slot - 2) / 0.45));
  const held = clamp(slot - 1) * (1 - two);
  const px = VW / 2 - 250 * two, py = 700 - 60 * two, w = 700 - 340 * two;
  stPhoto(g, px, py + bob(t, 1.2, 10), w, w * 0.75);
  if (held > 0) {                                             // đang được GIỮ: electron quay quanh, vài hạt bay mất
    for (let i = 0; i < 28; i++) {
      const a = t * 0.9 + i * 6.283 / 28;
      const gone = i % 6 === 0 ? ((t * 0.45 + stRand(i, 3)) % 1) : 0;
      g.globalAlpha = held * (1 - gone);
      stGlowDot(g, VW / 2 + Math.cos(a) * (430 + gone * 190), 700 + Math.sin(a) * (360 + gone * 170), 10);
    }
    g.globalAlpha = 1;
  }
  if (two > 0) {
    g.globalAlpha = two;
    const qx = VW / 2 + 260, qy = 640;
    g.strokeStyle = '#8fe3a0'; g.lineWidth = 12; g.setLineDash([34, 24]); g.lineDashOffset = -t * 60;
    rrect(g, qx - 180, qy - 135 + bob(t, 1.2, 10, 2), 360, 270, 30); g.stroke();
    g.setLineDash([]);
    g.fillStyle = '#8fe3a0'; g.font = '800 170px InterX, Segoe UI, sans-serif';
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('?', qx, qy + 10 + bob(t, 1.2, 10, 2));
    // hai nơi chứa: điện thoại và ổ đĩa / đám mây
    g.strokeStyle = '#e9eef7'; g.lineWidth = 12;
    rrect(g, VW / 2 - 350, 970, 200, 340, 36); g.stroke();
    rrect(g, VW / 2 + 120, 1060, 290, 200, 30); g.stroke();
    g.beginPath(); g.arc(VW / 2 + 360, 1210, 14, 0, 7); g.fillStyle = '#e9eef7'; g.fill();
    g.beginPath(); g.moveTo(VW / 2 - 250, 820); g.lineTo(VW / 2 - 250, 940);
    g.moveTo(VW / 2 + 260, 820); g.lineTo(VW / 2 + 260, 1030); g.stroke();
    g.globalAlpha = 1;
  }
}

function drawStorage(it, p, t) {
  let cvs = document.getElementById('fxst');
  const live = it.fx === 'storage';
  if (!live && !fxKeep(it, 'storage')) {
    if (cvs) cvs.style.opacity = 0;
    return;
  }
  if (!cvs) {
    cvs = document.createElement('canvas');
    cvs.id = 'fxst';
    cvs.width = VW;
    cvs.height = VH;
    cvs.style.cssText = 'position:absolute;left:0;top:0;z-index:10';
    $('cv').appendChild(cvs);
  }
  cvs.style.opacity = 1;
  const g = cvs.getContext('2d');
  stBg(g);

  const sent = tdSent(it);
  let si = 0;                                     // câu đang đọc (giữ nguyên trong khoảng nghỉ sau câu)
  for (let i = 0; i < sent.length; i++) if (t >= sent[i][0] - 0.15) si = i;
  const stage = live ? ST_STAGE[Math.min(si, ST_STAGE.length - 1)] : 6;
  const first = live ? Math.max(0, ST_STAGE.indexOf(stage)) : 0;
  const last = live ? ST_STAGE.lastIndexOf(stage) : sent.length - 1;
  const from = stage === 0 || !live ? it.start : sent[first][0] - 0.15;
  const to = live ? (sent[Math.min(last, sent.length - 1)] || [0, it.start + it.dur])[1] : it.start + it.dur;
  const tau = t - from;
  const f = clamp(tau / Math.max(0.5, to - from));

  g.save();
  g.globalAlpha = stage === 0 ? 1 : clamp(tau / 0.22);
  const layer = document.createElement('canvas');           // vẽ riêng rồi mờ cả lớp, khỏi lo alpha lồng nhau
  layer.width = VW; layer.height = VH;
  const c = layer.getContext('2d');
  if (stage === 0) stCabinet(c, f, t);
  else if (stage === 1) stPlatters(c, f, t);
  else if (stage === 2) stChip(c, f, t);
  else if (stage === 3) stTraps(c, f, t);
  else if (stage === 4) {
    const err = si === 5;
    stLevels(c, err ? clamp((t - sent[5][0]) / (sent[5][1] - sent[5][0])) : f, t, err);
  } else if (stage === 5) stLeak(c, tau, sent[7] ? sent[7][0] - from + 1.2 : 3, t);
  else stBackup(c, tdSlot(it, t), t);
  g.drawImage(layer, 0, 0);
  g.restore();

  // một nhãn ngắn mỗi cảnh
  let name = ST_LABEL[stage], col = ST_COL[stage];
  if (stage === 4 && si === 5) name = 'TỰ SỬA LỖI';
  if (stage === 5 && sent[7] && t > sent[7][0] + 1.2) name = 'NÓNG: RÒ NHANH HƠN';
  if (stage === 6 && tdSlot(it, t) < 2) { name = 'ĐANG ĐƯỢC GIỮ'; col = '#7fe9ff'; }
  const fs = 62, ly = 165;
  g.font = '800 ' + fs + 'px InterX, Segoe UI, sans-serif';
  g.textAlign = 'center'; g.textBaseline = 'middle';
  const tw = g.measureText(name).width;
  g.globalAlpha = 0.8; g.fillStyle = '#05070c';
  rrect(g, VW / 2 - tw / 2 - 36, ly - 50, tw + 72, 100, 50); g.fill();
  g.globalAlpha = 1; g.fillStyle = col;
  g.fillText(name, VW / 2, ly);
}

window.draw = t => {
  const items = TL.items;
  // kết phim: mờ dần về đen trong 1,6 giây cuối
  let ef = document.getElementById('endfade');
  if (!ef) {
    ef = document.createElement('div');
    ef.id = 'endfade';
    ef.style.cssText = 'position:absolute;inset:0;background:#000;pointer-events:none;z-index:60';
    $('cv').appendChild(ef);
  }
  // Video ngắn tắt nhanh hơn: đuôi đen 1,6 giây trên phim 25 giây là quá dài, người xem lướt mất.
  const fade = CFG.kind === 'short' ? 0.5 : 1.6;
  ef.style.opacity = clamp((t - (TL.total - fade)) / fade);
  let idx = items.length - 1;
  for (let i = 0; i < items.length; i++) if (t < items[i].start + items[i].dur) { idx = i; break; }
  const it = items[idx];
  if (idx !== lastIdx) { build(it, idx); lastIdx = idx; }
  const tl = Math.max(0, t - it.start), p = clamp(tl / it.dur);

  drawRgMix(it, p);
  drawCanvasFx(it, p);
  drawTeardown(it, p, t);
  drawStorage(it, p, t);
  drawReel(t);

  /* nhiễu phim + đồng hồ */
  $('grain').style.transform = `translate(${(t * 613) % 120 - 60}px, ${(t * 419) % 120 - 60}px)`;
  $('clock').textContent = mmss(t) + ' / ' + mmss(TL.total);
  $('chlabel').textContent = it.chlabel || '';

  /* thanh thời gian lịch sử */
  const yr = it.year_pos || ERA0;
  const px = clamp((yr - ERA0) / (ERA1 - ERA0));
  $('tlfill').style.width = (px * 100) + '%';
  $('tlnow').style.left = (px * 100) + '%';
  const tlv = it.type === 'credits' ? 0 : 1;
  $('tlbar').style.opacity = tlv * (0.35 + 0.65 * clamp(tl / 0.8));
  $('hud').style.opacity = it.type === 'credits' ? 0 : 1;

  /* ảnh tư liệu: luôn trôi, mờ chồng giữa các ảnh trong cùng cảnh */
  animLayers([...document.querySelectorAll('.ph')], idx, p, tl, it.dur, true);

  if (it.type === 'chapter' || it.type === 'title' || it.type === 'credits' || it.type === 'outro') {
    const ov = $('ov');
    const instant = !!it.instant;   // thẻ mở đầu hiện chữ ngay từ khung đầu, không mờ dần vào
    ov.style.opacity = (instant ? 1 : clamp(tl / 0.55)) * (1 - clamp((tl - (it.dur - 0.55)) / 0.55));
    // thẻ chương phải sống: bộ ảnh chạy lần lượt, màn che nhạt dần để ảnh hiện rõ hơn về cuối thẻ
    animLayers([...$('ovbg').querySelectorAll('.ovph')], idx, p, tl, it.dur, false);
    $('ovbg').style.opacity = instant ? 0.82 : 0.44 + 0.22 * easeIO(clamp(tl / Math.max(2, it.dur * 0.8)));
    $('ovsh').style.opacity = 1 - 0.20 * easeIO(clamp(tl / Math.max(2, it.dur * 0.8)));
    let sweep = document.getElementById('ovsweep');
    if (!sweep) {
      sweep = document.createElement('div');
      sweep.id = 'ovsweep';
      sweep.style.cssText = 'position:absolute;top:-20%;bottom:-20%;width:46%;pointer-events:none;' +
        'background:linear-gradient(100deg,transparent,rgba(217,164,65,.085),transparent)';
      $('ov').appendChild(sweep);
    }
    sweep.style.left = (((t * 10.5) % 190) - 50) + '%';
    if (it.type === 'credits') {
      renderCredits(tl, p);
    } else {
      const nv = seg(tl, 0.05, 1.0);
      $('ovnum').style.opacity = nv;
      $('ovnum').style.transform = `translateX(${(1 - nv) * -90}px)`;
      ['ovkick', 'ovtitle', 'ovsub'].forEach((id, k) => {
        const e = $(id), v = instant && k < 2 ? 1 : seg(tl, .25 + k * .30, .7);
        e.style.opacity = v; e.style.transform = `translateY(${(1 - v) * 34}px)`;
      });
      $('ovline').style.width = (420 * easeIO(clamp((tl - .5) / 2.2))) + 'px';
      $('overa').style.opacity = seg(tl, 1.1, .8);
    }
    if (it.type === 'outro') {
      // lời kêu gọi hiện lần lượt, nút theo dõi đập nhẹ để mắt bắt vào
      ['cta1', 'cta2', 'cta3'].forEach((id, k) => {
        const e = $(id), v = seg(tl, 1.5 + k * 0.95, .7);
        e.style.opacity = v; e.style.transform = `translateY(${(1 - v) * 28}px)`;
      });
      const fv = seg(tl, 4.7, .8);
      const fb = $('ctafollow');
      fb.style.opacity = fv;
      fb.style.transform = `scale(${0.93 + 0.07 * fv})`;
      const gl = 0.5 + 0.5 * Math.sin(t * 2.3);
      fb.style.boxShadow = `0 0 ${16 + 20 * gl}px rgba(217,164,65,${(0.20 + 0.22 * gl) * fv})`;
      fb.style.background = `rgba(217,164,65,${0.06 + 0.07 * gl})`;
      const lg = $('ctalogo');
      const lv = seg(tl, 5.8, .9);
      lg.style.opacity = lv;
      lg.style.transform = `translateY(${(1 - lv) * 22}px)`;
    }
    $('cap').innerHTML = ''; lastGroup = -2;
    drawCaption(it, t, 1);
    return;
  }

  /* nhãn hiện vật */
  const lv = at(p, .05, .20) * (1 - at(p, .93, 1.0));
  const lt = $('lt');
  lt.style.opacity = lv;
  lt.style.transform = `translateX(${(1 - lv) * -40}px)`;
  $('ltbar').style.height = (100 * at(p, .07, .26)) + '%';

  /* dữ kiện bên phải: hiện rải đều suốt cảnh */
  const fv = at(p, .30, .42) * (1 - at(p, .93, 1.0));
  $('fact').style.opacity = fv;
  document.querySelectorAll('.fl').forEach((e, i) => {
    const v = at(p, .34 + i * .16, .46 + i * .16);
    e.style.opacity = v;
    e.style.transform = `translateX(${(1 - v) * 26}px)`;
  });
  $('src').style.opacity = at(p, .18, .32) * 0.9 * (1 - at(p, .95, 1.0));

  drawCaption(it, t, 1);
};

function drawCaption(it, t, vis) {
  const cap = $('cap');
  if (!groups.length) { cap.innerHTML = ''; return; }
  const base = it.start + it.vo_start;
  let gi = groups.findIndex(g => t >= base + g[0][0] - 0.06 && t < base + g[g.length - 1][1] + 0.34);
  if (gi < 0 && CFG.holdcap) {
    // khoảng nghỉ giữa hai câu: giữ dòng vừa đọc xong, không nhảy tới dòng cuối của cảnh
    groups.forEach((g, k) => { if (t >= base + g[0][0] - 0.06) gi = k; });
  } else if (gi < 0) gi = (t < base) ? -1 : groups.length - 1;
  if (gi !== lastGroup) {
    lastGroup = gi;
    cap.innerHTML = gi < 0 ? '' : groups[gi].map(w => `<span class="w">${w[2]}</span>`).join('');
  }
  if (gi >= 0) cap.querySelectorAll('.w').forEach((e, k) => {
    const w = groups[gi][k], a = base + w[0], b = base + w[1];
    e.className = 'w' + (t >= a && t < b ? ' on' : t >= b ? ' past' : '');
  });
  cap.style.opacity = vis;
}

function renderCredits(tl, p) {
  const host = $('ovsub');
  if (!host.dataset.built) {
    host.dataset.built = '1';
    host.style.cssText = 'position:absolute;left:118px;right:118px;top:318px;bottom:64px;overflow:hidden;color:#b6c1d0';
    const inner = document.createElement('div');
    inner.id = 'crin';
    inner.style.cssText = 'position:absolute;left:0;right:0;top:0;font-size:24px;line-height:1.8';
    inner.innerHTML = CFG.creditLines.map(l => `<div style="margin:2px 0">${l}</div>`).join('');
    host.appendChild(inner);
  }
  const kick = $('ovkick'), title = $('ovtitle');
  kick.style.cssText = 'position:absolute;left:118px;top:112px;font-size:26px;color:var(--amber);opacity:1';
  title.style.cssText = 'position:absolute;left:112px;top:152px;right:118px;font-size:66px;font-weight:800;line-height:1.05;opacity:1';
  title.innerHTML = 'Nguồn tư liệu';
  const note = document.getElementById('crnote') || (() => {
    const e = document.createElement('div');
    e.id = 'crnote';
    e.style.cssText = 'position:absolute;left:118px;top:242px;right:118px;font-size:25px;color:#8c97a8';
    e.textContent = 'Ảnh từ Wikimedia Commons theo giấy phép cho phép dùng lại · Mốc lịch sử đối chiếu nguồn công khai';
    $('ov').appendChild(e);
    return e;
  })();
  note.style.opacity = 1;
  $('ovline').style.width = '0px';
  const inner = $('crin');
  if (inner) {
    const travel = Math.max(0, inner.scrollHeight - (1080 - 318 - 64) + 40);
    inner.style.transform = `translateY(${-travel * easeIO(clamp((p - .08) / .84))}px)`;
  }
}
