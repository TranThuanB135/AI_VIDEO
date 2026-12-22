/* VIDEO NGẮN dạng "beat": ẢNH THẬT làm nền + hoạt hình gắn lên ảnh + chữ HTML.
   Mỗi câu lời đọc là một beat (khai ở script.py: shot(..., beats=[...])). Mọi thứ tính từ t,
   không dùng ngẫu nhiên hay đồng hồ, nên nhiều tiến trình dựng ra khung hình y hệt.
   Dùng lại hàm của player.js: clamp, ease, easeIO, bob, rrect, stRand, stGlowDot.

   VÙNG AN TOÀN Reels (1080×1920; từ 16/12/2026 riêng phụ đề được hạ xuống phần tư dưới, y≈1330–1490): không đặt chữ khác ở 270 px trên, từ y=1248 trở xuống,
   và 65 px hai bên — giao diện Facebook đè lên đó. Ảnh thì tràn kín khung. */

const RL = { list: null, sents: null, built: -1, cred: -1, cache: new Map(), frame: null };
const RL_LENS = { x: 540, y: 800, r: 236 };

/* câu = các từ tới khi gặp . ? ! (giống tdSent) */
function rlSentences(it) {
  const base = it.start + it.vo_start, out = [];
  let cur = [];
  (it.words || []).forEach((w, k) => {
    cur.push({ a: base + w[0], b: base + w[1], w: w[2] });
    if (/[.?!]$/.test(w[2]) || k === it.words.length - 1) { out.push(cur); cur = []; }
  });
  return out;
}

/* Danh sách hình theo thời gian. Mỗi câu là một beat (RL.sents, scene.js dùng danh sách này);
   beat có `cuts` thì tách thành nhiều hình trong cùng câu. Mỗi phần tử:
   b = beat (chữ của câu), v = hình đang chiếu (cut, hoặc chính beat), si = số thứ tự câu,
   from/to = thời gian của hình, sfrom/sto = thời gian của cả câu. */
function rlList() {
  if (RL.list) return RL.list;
  const sents = [];
  TL.items.forEach(it => {
    if (!it.beats) return;
    const sent = rlSentences(it);
    it.beats.forEach((b, i) => {
      const words = sent[Math.min(i, sent.length - 1)] || [];
      sents.push({ b, words, from: sents.length ? words[0].a - 0.12 : 0 });
    });
  });
  sents.forEach((x, i) => { x.to = sents[i + 1] ? sents[i + 1].from : TL.total; });
  const list = [];
  sents.forEach((s, si) => {
    const cuts = s.b.cuts && s.b.cuts.length ? s.b.cuts : [s.b];
    let last = s.from;
    cuts.forEach((c, k) => {
      let from = s.from;
      if (k) {
        from = c.at ? rlCue(s, c.at, -1, 0) - 0.06 : NaN;      // không thấy cụm từ: chia đều
        if (!(from > last + 0.3 && from < s.to - 0.3)) from = s.from + (s.to - s.from) * k / cuts.length;
        from = Math.max(from, last + 0.3);
      }
      last = from;
      list.push({ b: s.b, v: c, words: s.words, from, sfrom: s.from, sto: s.to, si, ci: k });
    });
  });
  list.forEach((x, i) => { x.to = list[i + 1] ? list[i + 1].from : TL.total; });
  RL.sents = sents;
  RL.list = list;
  return list;
}

function rlAt(list, t) {
  for (let k = 0; k < list.length; k++) if (t < list[k].to) return k;
  return list.length - 1;
}

/* ── đoạn video: khung JPG do clips.py tách sẵn (assets/clips/<khóa>/00001.jpg) ── */
function rlClipUrl(x, t) {
  const v = x.v, n = v && v.clip ? (CFG.clipn || {})[v.clip] || 0 : 0;
  if (!n) return '';
  const k = Math.min(n, 1 + Math.floor(Math.max(0, t - x.from) * (CFG.fps || 24) + 1e-6));
  return 'assets/clips/' + v.clip + '/' + String(k).padStart(5, '0') + '.jpg';
}

function rlLoad(url) {
  return new Promise(res => {
    const im = new Image();
    im.onload = () => res(im.naturalWidth > 0 ? im : null);
    im.onerror = () => res(null);
    im.src = url;
  });
}

async function rlFetch(url) {
  let im = RL.cache.get(url);
  for (let a = 0; !im && a < 5; a++) {
    im = await rlLoad(url + (a ? '?r=' + a : ''));
    if (!im) await new Promise(r => setTimeout(r, 200 * (a + 1)));
  }
  if (!im) throw new Error('không nạp được khung ' + url);
  RL.cache.set(url, im);
  if (RL.cache.size > 48) RL.cache.delete(RL.cache.keys().next().value);
  return im;
}

/* chuyển cảnh: hình mới chồng mờ dần lên hình cũ (hình cũ vẫn chạy), không chớp trắng, không giật zoom */
const RL_MO = 0.3;

/* render.py gọi hàm này thay cho draw(t): nạp xong khung video cần dùng rồi mới vẽ */
window.drawAsync = async t => {
  if (TL.items.some(i => i.beats)) {
    const list = rlList(), i = list.length ? rlAt(list, t) : -1, url = i >= 0 ? rlClipUrl(list[i], t) : '';
    if (url) RL.frame = await rlFetch(url);
    const old = i > 0 && t - list[i].from < RL_MO ? rlClipUrl(list[i - 1], t) : '';
    if (old) RL.prev = await rlFetch(old);
  }
  return window.draw(t);
};

/* mốc đọc tới cụm `cue` trong câu; không thấy thì chia đều theo thứ tự `k` */
function rlCue(x, cue, k, n) {
  const norm = s => s.toLowerCase().replace(/[.,:;?!]/g, '');
  const want = norm(cue || '').split(' ').filter(Boolean);
  for (let i = 0; want.length && i + want.length <= x.words.length; i++)
    if (want.every((w, j) => norm(x.words[i + j].w) === w)) return x.words[i].a;
  return x.from + (x.to - x.from) * (k + 0.5) / (n + 1);
}

function rlEl(id, parent, tag) {
  let e = document.getElementById(id);
  if (!e) {
    e = document.createElement(tag || 'div');
    e.id = id;
    parent.appendChild(e);
  }
  return e;
}

const RL_LOGO = '<svg style="overflow:visible" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 152" role="img" aria-label="Dealy"><g id="rlicon" transform="rotate(0 135 41)"><g transform="translate(90.0 0) scale(1.25)"><g transform="translate(6 0) skewX(-10)"><circle cx="34" cy="38" r="15" fill="none" stroke="#fff" stroke-width="8"/><path d="M53 8V56" stroke="#fff" stroke-width="8" stroke-linecap="round"/><path d="M4 27H14M0 38H10M6 49H14" stroke="#F97316" stroke-width="5" stroke-linecap="round"/></g></g></g><path fill="#fff" d="M76.06084570312501 132.0 74.80325390625 121.708798828125 76.4832421875 118.377603515625 74.822455078125 114.13442578125 77.126443359375 95.03999999999999H87.302291015625L84.47990625 117.542419921875L86.2174921875 132.0ZM78.172833984375 118.3008046875Q77.5200234375 122.659201171875 75.53761816406251 125.91839941406249Q73.555212890625 129.17759765625 70.48801171875 130.982396484375Q67.420810546875 132.7871953125 63.5424140625 132.7871953125Q59.529615234375 132.7871953125 56.4720146484375 130.97279589843748Q53.4144140625 129.158396484375 51.7008134765625 125.884798828125Q49.987212890625 122.611201171875 49.987212890625 118.3008046875Q49.987212890625 113.942408203125 51.7008134765625 110.6784111328125Q53.4144140625 107.4144140625 56.4720146484375 105.60001464843751Q59.529615234375 103.785615234375 63.5424140625 103.785615234375Q67.420810546875 103.785615234375 70.48801171875 105.5760146484375Q73.555212890625 107.3664140625 75.56161816406251 110.61601171875Q77.5680234375 113.86560937499999 78.172833984375 118.3008046875ZM59.894267578125 118.3008046875Q59.894267578125 120.3456328125 60.734279296875 121.91525390625Q61.574291015625 123.484875 63.067110351562505 124.3872861328125Q64.5599296875 125.289697265625 66.499154296875 125.289697265625Q68.48637890625 125.289697265625 70.262396484375 124.3872861328125Q72.03841406250001 123.484875 73.39682812500001 121.91525390625Q74.7552421875 120.3456328125 75.41765625000001 118.3008046875Q74.7552421875 116.2559765625 73.39682812500001 114.6719560546875Q72.03841406250001 113.087935546875 70.262396484375 112.1855244140625Q68.48637890625 111.28311328125 66.499154296875 111.28311328125Q64.5599296875 111.28311328125 63.067110351562505 112.1855244140625Q61.574291015625 113.087935546875 60.734279296875 114.6719560546875Q59.894267578125 116.2559765625 59.894267578125 118.3008046875Z"/><path fill="#fff" d="M105.924775390625 132.7871953125Q100.94238476562501 132.7871953125 97.0303935546875 130.958396484375Q93.11840234375 129.12959765625 90.862408203125 125.8416005859375Q88.60641406250001 122.553603515625 88.60641406250001 118.19520703124999Q88.60641406250001 113.884810546875 90.77120703125001 110.64961230468751Q92.936 107.4144140625 96.7087900390625 105.60001464843751Q100.481580078125 103.785615234375 105.243171875 103.785615234375Q110.14875781250001 103.785615234375 113.6431513671875 105.91201171875Q117.137544921875 108.038408203125 119.01914257812501 111.92160058593751Q120.90074023437501 115.80479296875001 120.90074023437501 121.08478124999999H96.55508984375V115.180828125H115.3904375L112.184041015625 117.24481640625Q112.0112421875 115.161591796875 111.142431640625 113.702373046875Q110.27362109375 112.24315429687499 108.8528017578125 111.47034375Q107.431982421875 110.697533203125 105.473556640625 110.697533203125Q103.313533203125 110.697533203125 101.76311328125001 111.55674316406251Q100.21269335937501 112.415953125 99.36308105468751 113.9327724609375Q98.51346875 115.449591796875 98.51346875 117.436822265625Q98.51346875 120.02883984375 99.679876953125 121.8480556640625Q100.84628515625 123.667271484375 103.1214951171875 124.62728027343749Q105.396705078125 125.5872890625 108.7087109375 125.5872890625Q111.742314453125 125.5872890625 114.74712500000001 124.79048144531251Q117.751935546875 123.993673828125 120.190337890625 122.5344609375V128.774390625Q117.348751953125 130.694390625 113.743953125 131.74079296875Q110.139154296875 132.7871953125 105.924775390625 132.7871953125Z"/><path fill="#fff" d="M148.85444921875 132.0 147.596857421875 122.121591796875 148.93125390625 118.3008046875 147.596857421875 114.528017578125 148.85444921875 104.572810546875H159.030296875L157.30230859375 118.272005859375L159.030296875 132.0ZM151.14883398437502 118.3008046875Q150.4960234375 122.659201171875 148.5136181640625 125.91839941406249Q146.531212890625 129.17759765625 143.46401171875 130.982396484375Q140.396810546875 132.7871953125 136.5184140625 132.7871953125Q132.505615234375 132.7871953125 129.4480146484375 130.97279589843748Q126.3904140625 129.158396484375 124.6768134765625 125.884798828125Q122.963212890625 122.611201171875 122.963212890625 118.3008046875Q122.963212890625 113.942408203125 124.6768134765625 110.6784111328125Q126.3904140625 107.4144140625 129.4480146484375 105.60001464843751Q132.505615234375 103.785615234375 136.5184140625 103.785615234375Q140.396810546875 103.785615234375 143.46401171875 105.5760146484375Q146.531212890625 107.3664140625 148.5376181640625 110.61601171875Q150.54402343750002 113.86560937499999 151.14883398437502 118.3008046875ZM132.870267578125 118.3008046875Q132.870267578125 120.3456328125 133.710279296875 121.91525390625Q134.550291015625 123.484875 136.04311035156252 124.3872861328125Q137.53592968750002 125.289697265625 139.475154296875 125.289697265625Q141.46237890625 125.289697265625 143.23839648437502 124.3872861328125Q145.0144140625 123.484875 146.372828125 121.91525390625Q147.73124218750002 120.3456328125 148.39365625 118.3008046875Q147.73124218750002 116.2559765625 146.372828125 114.6719560546875Q145.0144140625 113.087935546875 143.23839648437502 112.1855244140625Q141.46237890625 111.28311328125 139.475154296875 111.28311328125Q137.53592968750002 111.28311328125 136.04311035156252 112.1855244140625Q134.550291015625 113.087935546875 133.710279296875 114.6719560546875Q132.870267578125 116.2559765625 132.870267578125 118.3008046875Z"/><path fill="#fff" d="M162.76322460937502 95.03999999999999H172.574279296875V132.0H162.76322460937502Z"/><path fill="#F97316" d="M185.98392382812503 140.7071953125Q182.95034960937502 140.7071953125 180.60316601562502 139.963201171875Q178.25598242187502 139.21920703125 176.0288046875 137.644828125V130.848111328125Q178.28478710937503 132.288099609375 180.25757421875002 132.9168955078125Q182.230361328125 133.54569140625 184.58234960937503 133.54569140625Q186.5791484375 133.54569140625 188.10074902343752 132.68649023437501 189.62234960937502 131.8272890625 190.60155078125 129.50409375L201.11362109375003 104.572810546875H211.53906640625002L198.36783007812502 132.53765625Q196.95664062500003 135.57123046875 194.96465820312503 137.3664169921875Q192.97267578125002 139.161603515625 190.67829394531253 139.9343994140625Q188.38391210937502 140.7071953125 185.98392382812503 140.7071953125ZM186.31043750000003 129.436869140625 174.665603515625 104.572810546875H185.47504296875002L195.756705078125 129.436869140625Z"/></svg>';
const RL_LOGO_DPS = 45;   /* độ/giây, quay chậm liên tục, tính theo t nên mỗi lần dựng giống nhau */

function rlHost() {
  const root = rlEl('reel', $('cv'));
  const cv = rlEl('rlbg', root, 'canvas');
  if (cv.width !== VW) { cv.width = VW; cv.height = VH; }
  rlEl('rlui', root); rlEl('rlcap', root); rlEl('rlcredit', root);
  /* Logo Dealy góc trên phải: chỉ biểu tượng "d" quay chậm, chữ đứng yên. Tệp gốc: doc/assets/dealy-stacked-dark.svg */
  rlEl('rllogo', root).innerHTML || ($('rllogo').innerHTML = RL_LOGO);
  rlEl('rlflash', root);
  /* Thẻ cuối chuẩn (21/12/2026): logo Dealy lớn + một dòng chữ trong khoảng lặng cuối phim */
  const en = rlEl('rlend', root);
  if (!en.innerHTML) en.innerHTML = '<div class="rlend-logo">' + RL_LOGO.replace('id="rlicon"', 'id="rlicon2"') + '</div><div class="rlend-txt"></div>';
  return root;
}

/* ── ảnh nền: phủ kín khung, đưa điểm (fx, fy) của ảnh vào giữa vùng nhìn.
   Trả về hàm đổi tọa độ ảnh (0..1) ra tọa độ màn hình để vòng đánh dấu "dính" vào ảnh. */
function rlPhoto(g, key, view, extra, scaleOut) {
  const im = photos[key];
  if (!im) return (u, v) => [u * VW, v * VH];
  const k = scaleOut || 1;
  const s = Math.max(VW / im.width, VH / im.height) * (view[2] || 1) * (1 + (extra || 0));
  const w = im.width * s, h = im.height * s;
  const x = clamp(VW / 2 - view[0] * w, VW - w, 0);
  const y = clamp(VH * 0.42 - view[1] * h, VH - h, 0);
  g.drawImage(im, x * k, y * k, w * k, h * k);
  return (u, v) => [x + u * w, y + v * h];
}

const rlMix = (a, b, p) => [0, 1, 2].map(i => (a[i] === undefined ? 1 : a[i]) +
  ((b[i] === undefined ? 1 : b[i]) - (a[i] === undefined ? 1 : a[i])) * p);

/* mép trên che nhẹ: che đậm thì nền tối thành gần đen ở mọi khung, fbcheck.py báo video có viền */
function rlScrim(g, dim) {
  g.fillStyle = 'rgba(6,9,16,' + dim + ')';
  g.fillRect(0, 0, VW, VH);
  const top = g.createLinearGradient(0, 0, 0, 720);
  top.addColorStop(0, 'rgba(4,6,12,.22)'); top.addColorStop(0.42, 'rgba(4,6,12,.55)');
  top.addColorStop(1, 'rgba(4,6,12,0)');
  g.fillStyle = top; g.fillRect(0, 0, VW, 720);
  const mid = g.createLinearGradient(0, 920, 0, VH);
  mid.addColorStop(0, 'rgba(4,6,12,0)'); mid.addColorStop(0.2, 'rgba(4,6,12,.55)');
  mid.addColorStop(0.55, 'rgba(4,6,12,.25)'); mid.addColorStop(1, 'rgba(4,6,12,.05)');
  g.fillStyle = mid; g.fillRect(0, 920, VW, VH - 920);
}

/* ảnh vỡ thành hạt điện (k: 0 = ảnh nguyên, 1 = toàn hạt) — màu hạt lấy đúng từ ảnh */
function rlShatter(g, key, view, extra, k, t) {
  if (k <= 0) return;
  const cell = 30, nx = Math.ceil(VW / cell), ny = Math.ceil(VH / cell);
  const sm = RL.small || (RL.small = document.createElement('canvas'));
  sm.width = nx; sm.height = ny;
  const s = sm.getContext('2d', { willReadFrequently: true });
  rlPhoto(s, key, view, extra, 1 / cell);
  const px = s.getImageData(0, 0, nx, ny).data;
  g.fillStyle = 'rgba(5,9,18,' + (0.86 * clamp(k * 1.5)).toFixed(3) + ')';
  g.fillRect(0, 0, VW, VH);
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
    const o = (j * nx + i) * 4, a = stRand(i, j), b = stRand(j + 3, i + 11);
    const x = i * cell + cell / 2 + (a - 0.5) * 34 * k + bob(t, 2 + b * 3, 7 * k, a * 6.28);
    const y = j * cell + cell / 2 + (b - 0.5) * 34 * k + bob(t, 1.7 + a * 3, 7 * k, b * 6.28);
    const boost = 1 + 0.7 * k;
    g.fillStyle = 'rgb(' + Math.min(255, px[o] * boost + 20 * k) + ',' +
      Math.min(255, px[o + 1] * boost + 30 * k) + ',' + Math.min(255, px[o + 2] * boost + 55 * k) + ')';
    g.beginPath();
    g.arc(x, y, cell * (0.72 - 0.38 * k) * (0.85 + 0.3 * a), 0, 7);
    g.fill();
  }
  g.strokeStyle = 'rgba(127,233,255,' + (0.30 * k).toFixed(3) + ')';   // chuồng
  g.lineWidth = 4;
  for (let j = 0; j < 13; j++) for (let i = 0; i < 7; i++) {
    rrect(g, i * 160 - 20, j * 160 - 60, 140, 140, 26);
    g.stroke();
  }
}

/* ── kính phóng to: hoạt hình bên trong một vòng tròn đặt trên ảnh chip thật ── */
function rlElectrons(g, x, y, w, h, n, seed, t, r) {
  for (let i = 0; i < n; i++) {
    const a = stRand(seed, i), b = stRand(i, seed + 31);
    stGlowDot(g, x + 28 + a * (w - 56) + bob(t, 3 + b * 3, 12, a * 6.28),
      y + 28 + b * (h - 56) + bob(t, 2.6 + a * 3, 10, b * 6.28), r || 10);
  }
}

function rlTrap(g, x, y, w, h) {
  g.fillStyle = '#35558a'; rrect(g, x, y, w, h, 34); g.fill();
  g.fillStyle = '#0b1526'; rrect(g, x + 20, y + 20, w - 40, h - 40, 20); g.fill();
  g.strokeStyle = '#a9c8ff'; g.lineWidth = 5; rrect(g, x, y, w, h, 34); g.stroke();
}

function rlLensBody(g, mode, x, tau, t, dur) {
  const { x: cx, y: cy } = RL_LENS;
  if (mode === 'cage') {
    for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) {
      const px = cx + i * 262 - 118, py = cy + j * 226 - 100, mid = !i && !j;
      g.globalAlpha = mid ? 1 : 0.55;
      rlTrap(g, px, py, 236, 200);
      rlElectrons(g, px, py, 236, 200, mid ? 11 : 4 + ((i + j + 4) % 3) * 2, 3 + i + j * 5, t, mid ? 13 : 9);
    }
    g.globalAlpha = 1;
  } else if (mode === 'levels') {
    const seq = [11, 6, 14, 3, 9, 12], step = 25, y0 = cy + 200;
    const k = Math.floor(tau / 0.7);
    const cur = seq[k % seq.length], prev = seq[(k + seq.length - 1) % seq.length];
    const lv = prev + (cur - prev) * easeIO(clamp((tau / 0.7 - k) / 0.5));
    rlTrap(g, cx - 175, cy - 235, 270, 465);
    g.fillStyle = 'rgba(127,233,255,.5)';
    g.fillRect(cx - 153, y0 - lv * step, 226, lv * step + 6);
    for (let L = 1; L <= 16; L++) {
      g.strokeStyle = L === Math.round(lv) ? '#ffd56b' : 'rgba(255,255,255,.38)';
      g.lineWidth = L === Math.round(lv) ? 9 : 3;
      g.beginPath(); g.moveTo(cx - 160, y0 - L * step); g.lineTo(cx + 80, y0 - L * step); g.stroke();
    }
    rlElectrons(g, cx - 160, y0 - lv * step, 240, lv * step + 20, Math.round(lv) * 3, 7, t, 8);
    g.fillStyle = '#ffd56b'; g.font = '800 120px InterX'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText(String(Math.round(lv)), cx + 180, cy - 20);
    g.fillStyle = '#c9d7f0'; g.font = '600 36px InterX';
    g.fillText('/ 16', cx + 180, cy + 70);
  } else if (mode === 'error') {
    g.translate(cx, cy); g.scale(0.8, 0.8); g.translate(-cx, -cy);   // vừa trong lòng kính
    const fixed = tau > dur * 0.62;
    const hi = cy - 85, lo = cy + 85;
    g.lineWidth = 7; g.setLineDash([22, 16]);
    g.strokeStyle = 'rgba(255,255,255,.55)';
    [hi, lo].forEach(yy => { g.beginPath(); g.moveTo(cx - 235, yy); g.lineTo(cx + 40, yy); g.stroke(); });
    g.setLineDash([]);
    g.fillStyle = '#c9d7f0'; g.font = '600 38px InterX'; g.textAlign = 'left'; g.textBaseline = 'middle';
    g.fillText('mức 12', cx - 220, hi - 38);
    g.fillText('mức 11', cx - 220, lo + 42);
    const mid = fixed ? lo : cy + Math.sin(tau * 7) * 22;
    g.strokeStyle = '#7fe9ff'; g.lineWidth = 14;
    g.beginPath(); g.moveTo(cx - 245, mid); g.lineTo(cx + 55, mid); g.stroke();
    rlElectrons(g, cx - 230, mid - 40, 270, 80, 9, 4, t, 9);
    const wrong = !fixed && Math.sin(tau * 11) > 0;
    g.fillStyle = fixed ? '#7ee29a' : '#ff8a66';
    g.beginPath(); g.arc(cx + 165, cy, 88, 0, 7); g.fill();
    g.fillStyle = '#0b1526'; g.font = '800 96px InterX'; g.textAlign = 'center';
    g.fillText(fixed ? '✓' : (wrong ? '12' : '11'), cx + 165, cy + 4);
    if (!fixed) { g.fillStyle = '#ff8a66'; g.font = '800 76px InterX'; g.fillText('?', cx + 165, cy - 135); }
  } else if (mode === 'leak') {
    rlTrap(g, cx - 150, cy - 70, 300, 220);
    const heat = clamp((tau - dur * 0.52) / 0.5);
    rlElectrons(g, cx - 150, cy - 70, 300, 220, Math.round(14 - 8 * heat), 5, t, 13);
    g.fillStyle = '#0b1526'; g.fillRect(cx - 36, cy - 76, 72, 30);   // chỗ không kín
  }
}

/* electron thoát khỏi bẫy và bay ra NGOÀI kính, vào ảnh — nóng thì nhiều và nhanh hơn */
function rlLeak(g, tau, hot, t) {
  const { x: cx, y: cy } = RL_LENS;
  const heat = clamp((tau - hot) / 0.5);
  const clock = tau * 0.5 + Math.max(0, tau - hot) * 0.7;
  const n = Math.round(12 + 38 * heat);
  for (let i = 0; i < n; i++) {
    const a = stRand(5, i), b = stRand(i, 77);
    if (i < 12 && clock < i * 0.07) continue;
    const ph = (clock + a * 3.7) % 1;
    const up = clamp(ph / 0.35), far = Math.max(0, ph - 0.35) / 0.65;
    const x = cx + (a - 0.5) * 40 + (b - 0.5) * 900 * far * far + bob(t, 3 + b * 4, 9, a * 6.28);
    const y = cy - 60 - up * 190 + (a - 0.6) * 420 * far + bob(t, 2.7 + a * 4, 8, b * 6.28);
    g.globalAlpha = 1 - clamp((ph - 0.82) / 0.18);
    stGlowDot(g, x, y, 12 + 5 * far);
    g.globalAlpha = 1;
  }
}

function rlLens(g, x, prevLens, point, tau, t) {
  const L = RL_LENS, mode = x.b.lens, dur = x.to - x.from;
  const grow = prevLens ? 1 : easeIO(clamp((tau - 0.25) / 0.55));
  const [px, py] = point;
  if (grow < 1) {                                   // vòng ngắm nhấp nháy trên ảnh, rồi nở thành kính
    const pulse = 46 + 14 * Math.sin(t * 12);
    g.strokeStyle = '#ffd56b'; g.lineWidth = 9;
    g.beginPath(); g.arc(px, py, pulse, 0, 7); g.stroke();
  }
  if (grow <= 0) return;
  const cx = px + (L.x - px) * grow, cy = py + (L.y - py) * grow, r = 46 + (L.r - 46) * grow;
  const hot = dur * 0.52, heat = mode === 'leak' ? clamp((tau - hot) / 0.5) : 0;
  if (heat > 0) {
    const hg = g.createRadialGradient(cx, cy, r, cx, cy, 900);
    hg.addColorStop(0, 'rgba(255,92,40,' + (0.62 * heat).toFixed(3) + ')');
    hg.addColorStop(1, 'rgba(255,92,40,' + (0.12 * heat).toFixed(3) + ')');
    g.fillStyle = hg; g.fillRect(0, 0, VW, VH);
  }
  g.save();
  g.shadowColor = 'rgba(0,0,0,.65)'; g.shadowBlur = 60; g.shadowOffsetY = 24;
  g.fillStyle = '#0a1424';
  g.beginPath(); g.arc(cx, cy, r, 0, 7); g.fill();
  g.restore();
  g.save();
  g.beginPath(); g.arc(cx, cy, r, 0, 7); g.clip();
  g.translate(cx, cy); g.scale(r / L.r, r / L.r); g.translate(-L.x, -L.y);
  rlLensBody(g, mode, x, tau, t, dur);
  g.restore();
  g.strokeStyle = heat > 0.5 ? '#ff8a4d' : '#ffd56b'; g.lineWidth = 12;
  g.beginPath(); g.arc(cx, cy, r, 0, 7); g.stroke();
  if (mode === 'leak' && grow >= 1) rlLeak(g, tau, hot, t);
}

/* ── chữ HTML ── */
const rlRich = s => String(s || '').replace(/\[\[(.+?)\]\]/g, '<em>$1</em>').split('\n')
  .map(line => '<span class="ln">' + line + '</span>').join('');

function rlBuild(x) {
  const b = x.b, ui = $('rlui');
  let html = '';
  if (b.kick) html += '<div class="rlkick"><span>' + b.kick + '</span></div>';
  if (b.head) html += '<div class="rlhead">' + rlRich(b.head) + '</div>';
  if (b.label) html += '<div class="rllabel"><span>' + b.label + '</span></div>';
  if (b.cards) html += '<div class="rlcards">' + b.cards.map((c, i) =>
    '<div class="rlcard c' + i + '"><b>' + c.big + '</b><span>' + c.small + '</span></div>').join('') + '</div>';
  if (b.rows) html += '<div class="rlrows">' + b.rows.map(r =>
    '<div class="rlrow"><b>' + r.n + '</b><span>' + r.text + '</span><canvas width="250" height="170"></canvas></div>')
    .join('') + '</div>';
  ui.innerHTML = html;
  (b.rows || []).forEach((r, i) => {                       // ảnh thật nhỏ trong từng dòng
    const c = ui.querySelectorAll('canvas')[i].getContext('2d');
    const im = photos[r.img];
    if (!im) return;
    const copies = r.copies || 1, w = 250 - (copies - 1) * 24, h = 170 - (copies - 1) * 20;
    for (let k = copies - 1; k >= 0; k--) {
      const ox = k * 24, oy = (copies - 1 - k) * 20;
      const s = Math.max(w / im.width, h / im.height), sw = w / s, sh = h / s;
      c.save(); rrect(c, ox, oy, w, h, 18); c.clip();
      c.drawImage(im, (im.width - sw) / 2, (im.height - sh) / 2, sw, sh, ox, oy, w, h);
      c.restore();
      c.strokeStyle = '#fff'; c.lineWidth = 5; rrect(c, ox + 2, oy + 2, w - 4, h - 4, 16); c.stroke();
    }
  });
}

/* Tên tác giả (chủ chốt 18/12/2026, thay luật 16/12/2026 "không hiện tên tác giả"): CHỈ ảnh có trường "hien"
   trong credits.json (ảnh CC BY chủ cho phép kèm tên tác giả) mới hiện dòng nhỏ dưới chân hình khi ảnh đó đang
   trên màn hình. Ảnh không có "hien" thì không vẽ gì như cũ; nguồn vẫn ghi ở credits.json và research.md. */
function rlCredit(x) {
  const k = x.v && x.v.img, c = k && CFG.credits && CFG.credits[k];
  $('rlcredit').textContent = (c && c.hien) || '';
}

/* hiện: trồi lên + mờ dần vào */
function rlPop(e, tau, delay, dy) {
  const v = ease(clamp((tau - delay) / 0.32));
  e.style.opacity = v;
  e.style.transform = 'translateY(' + ((1 - v) * (dy || 36)) + 'px) scale(' + (0.92 + 0.08 * v) + ')';
}

/* phụ đề: cụm tối đa 4 từ, từ đang đọc được tô */
function rlChunks(words) {
  const out = [];
  let cur = [];
  words.forEach((w, i) => {
    cur.push(w);
    const left = words.length - i - 1;
    if ((/[,.:?!]$/.test(w.w) && cur.length > 1) || (cur.length >= 4 && left !== 1) || !left) {
      out.push(cur); cur = [];
    }
  });
  return out;
}

function rlCaption(x, t) {
  const cap = $('rlcap'), chunks = rlChunks(x.words);
  let gi = -1;
  chunks.forEach((c, i) => { if (t >= c[0].a - 0.05) gi = i; });
  if (gi < 0) { cap.innerHTML = ''; cap.dataset.k = ''; return; }
  const key = x.sfrom.toFixed(2) + ':' + gi;
  if (cap.dataset.k !== key) {
    cap.dataset.k = key;
    cap.innerHTML = chunks[gi].map(w => '<span>' + w.w + '</span>').join(' ');
  }
  [...cap.children].forEach((e, i) => { e.className = t >= chunks[gi][i].a - 0.03 &&
    (i === chunks[gi].length - 1 || t < chunks[gi][i + 1].a - 0.03) ? 'on' : ''; });
  const v = ease(clamp((t - chunks[gi][0].a + 0.05) / 0.14));
  cap.style.transform = 'scale(' + (0.9 + 0.1 * v) + ')';
}

function drawReel(t) {
  const list = rlList();
  if (!list.length) return;
  rlHost();
  const i = rlAt(list, t);
  const x = list[i], b = x.b, v = x.v, prev = list[i - 1];
  const tau = Math.max(0, t - x.from), dur = x.to - x.from, p = clamp(tau / dur);
  const stau = Math.max(0, t - x.sfrom), first = x.si === 0;   // chữ tính theo cả câu, không nhảy ở mỗi cut
  if (RL.built !== x.si) { RL.built = x.si; rlBuild(x); $('rlcap').dataset.k = ''; }
  if (RL.cred !== i) { RL.cred = i; rlCredit(x); }

  // chủ đề có scene.js thì nó tự vẽ hình; cut có clip/img riêng thì vẫn vẽ bằng ảnh/video
  const own = typeof SCENE !== 'undefined' && v === b && !v.clip;
  const prevLens = prev && prev.v.k === 'lens' && v.k === 'lens' && prev.v.img === v.img;
  const cut = i > 0 && !prevLens && !own;
  const mo = cut && tau < RL_MO ? easeIO(clamp(tau / RL_MO)) : 1;   // 0 = còn hình cũ, 1 = hình mới
  const punch = 0;
  const view = rlMix(v.frm || [0.5, 0.5, 1], v.to || (v.clip ? [0.5, 0.5, 1.04] : [0.5, 0.5, 1.12]), p);
  const g = $('rlbg').getContext('2d');
  if (own) {
    const sents = RL.sents;
    SCENE.draw(g, { i: x.si, list: sents, tau: stau, t });
  } else {
  g.fillStyle = '#0b1220'; g.fillRect(0, 0, VW, VH);
  let key = v.img;
  if (v.clip) {                       // khung video: drawAsync đã nạp; xem trực tiếp thì nạp dần
    const url = rlClipUrl(x, t), im = RL.cache.get(url) || RL.frame;
    if (url && !RL.cache.has(url)) rlFetch(url).catch(() => {});
    if (im) { photos.__clip = im; key = '__clip'; } else key = '';
  }
  let dim = v.dim || 0;
  if (mo < 1) {                       // vẽ hình cũ trước, tiếp tục đúng chuyển động của nó
    const o = prev.v, q = clamp((t - prev.from) / (prev.to - prev.from));
    let old = o.img;
    if (o.clip) {
      const url = rlClipUrl(prev, t), im = RL.cache.get(url) || RL.prev;
      if (im) { photos.__prev = im; old = '__prev'; } else old = '';
    }
    rlPhoto(g, old, rlMix(o.frm || [0.5, 0.5, 1], o.to || (o.clip ? [0.5, 0.5, 1.04] : [0.5, 0.5, 1.12]), q), 0);
    dim = (o.dim || 0) + (dim - (o.dim || 0)) * mo;
    g.globalAlpha = mo;
  }
  const map = rlPhoto(g, key, view, punch);
  g.globalAlpha = 1;

  if (v.shatter !== undefined) {
    const c = rlCue(x, v.shatter, 0, 1);
    rlShatter(g, key, view, punch, 0.7 * easeIO(clamp((t - c) / 1.1)), t);
  }
  if (v.gather !== undefined) rlShatter(g, key, view, punch, 1 - easeIO(clamp((tau - 0.15) / 1.3)), t);
  rlScrim(g, dim);
  if (v.k === 'lens') rlLens(g, x, prevLens, map(v.point[0], v.point[1]), tau, t);
  }

  /* chữ */
  const ui = $('rlui');
  const kick = ui.querySelector('.rlkick'), label = ui.querySelector('.rllabel');
  if (kick) rlPop(kick, stau, first ? -1 : 0.05, 20);
  ui.querySelectorAll('.rlhead .ln').forEach((e, k) => rlPop(e, stau, first ? -1 + k * 0.4 : 0.08 + k * 0.16, 46));
  if (label) rlPop(label, stau, prevLens ? 0.35 : 0.8, 30);
  ui.querySelectorAll('.rlcard').forEach((e, k) => {
    const c = rlCue(x, b.cards[k].cue, k, b.cards.length);
    rlPop(e, t, c - 0.1, 60);
    if (b.cards[k].shake && t > c) e.style.transform += ' translateX(' +
      (Math.sin(t * 60) * 18 * (1 - clamp((t - c) / 0.5))) + 'px)';
  });
  ui.querySelectorAll('.rlrow').forEach((e, k) => {          // hiện mờ sẵn, sáng lên đúng lúc đọc tới
    const c = rlCue(x, b.rows[k].cue, k, b.rows.length) - 0.1;
    const inn = ease(clamp((stau - 0.2 - k * 0.12) / 0.3)), lit = ease(clamp((t - c) / 0.25));
    e.style.opacity = inn * (0.38 + 0.62 * lit);
    e.style.transform = 'translateX(' + (1 - inn) * -60 + 'px) scale(' +
      (1 + 0.05 * Math.sin(Math.PI * clamp((t - c) / 0.4))) + ')';
  });

  rlCaption(x, t);
  $('rlflash').style.opacity = 0;
  { // thẻ cuối: hiện dần trong the_cuoi_giay giây cuối của phim
    const D = (CFG.the_cuoi && CFG.the_cuoi_giay) || 0, en = $('rlend');
    const k = D ? clamp((t - (TL.total - D)) / 0.3) : 0;
    en.style.opacity = easeIO(k);
    if (k > 0) en.querySelector('.rlend-txt').textContent = CFG.the_cuoi_chu || '';
  }
  const ic = $('rlicon'); if (ic) ic.setAttribute('transform', 'rotate(' + (t * RL_LOGO_DPS).toFixed(2) + ' 135 41)');
}
