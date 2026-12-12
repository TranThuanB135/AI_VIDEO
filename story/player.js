/* Bộ dựng khung hình xác định: draw(t) vẽ đúng trạng thái của video tại giây t.
   Nguyên tắc: KHÔNG có khung hình nào đứng yên. Mọi thứ đều là hàm của t:
   nền trôi, khung ngắm nhích dần, các ý hiện rải đều suốt cảnh, và cảnh trượt vào/ra khi chuyển. */
let TL = null, lastIdx = -1, upd = null, lastGroup = -2, groups = [], sceneNos = {}, totalScenes = 0;
const $ = id => document.getElementById(id);
const mmss = s => String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(Math.floor(s % 60)).padStart(2, '0');

window.setup = async (tl, cfg) => {
  TL = tl;
  window.PRICES = cfg.prices; window.BUDGET = cfg.budget; window.CHAPTERS = cfg.chapters; PH.back = cfg.backImage;
  let n = 0;
  tl.items.forEach((it, i) => { if (it.type === 'scene') sceneNos[i] = ++n; });
  totalScenes = n;
  $('chs').innerHTML = window.CHAPTERS.map(c => `<div class="chs mono"><i></i><span>${c[0]} ${c[1]}</span></div>`).join('');
  const orbs = [['#1e4fd8', 680], ['#0e7490', 560], ['#b45309', 460]];
  orbs.forEach((o, i) => {
    const e = $('o' + (i + 1));
    e.style.width = e.style.height = o[1] + 'px';
    e.style.background = o[0];
    e.style.opacity = [.20, .17, .10][i];
  });
  await document.fonts.ready;
  await new Promise(res => { const im = new Image(); im.onload = res; im.onerror = res; im.src = PH.back; });
  return tl.total;
};

function build(it, idx) {
  lastGroup = -2; upd = null;
  const ov = $('ov');
  ov.style.display = (it.type === 'title' || it.type === 'chapter') ? 'block' : 'none';
  $('body').style.display = (it.type === 'scene') ? 'block' : 'none';
  if (it.type === 'title') {
    ov.innerHTML = `<div class="abs mono" id="or" style="left:70px;top:300px;font-size:34px;color:#22d3ee">DEALY · CÂU CHUYỆN GIÁ CẢ</div>
      <div class="abs" id="ot" style="left:70px;right:70px;top:400px;font-size:110px;font-weight:800;line-height:1.02;letter-spacing:-.02em">NĂM TRIỆU,<br><span style="color:#22d3ee">MỘT CHIẾC<br>ĐIỆN THOẠI</span></div>
      <div class="abs" id="os" style="left:70px;right:70px;top:1000px;font-size:42px;color:#8da2c0;line-height:1.3">Câu chuyện của Minh và<br>Xiaomi Redmi Note 15</div>
      <div class="abs" id="oc" style="left:70px;top:1210px"><span class="chip" style="font-size:30px">5 CHƯƠNG</span> <span class="chip" style="font-size:30px;border-color:#f97316;color:#f97316">NHÂN VẬT MINH HỌA</span></div>
      <div class="abs" style="left:70px;bottom:130px;font-weight:800;font-size:60px">deal<span style="color:#f97316">y</span></div>`;
    return;
  }
  if (it.type === 'chapter') {
    const c = window.CHAPTERS[it.ch - 1];
    ov.innerHTML = `<div class="num abs" id="on">0${it.ch}</div>
      <div class="cr abs mono" id="or">CHƯƠNG ${it.ch} / 5 · ${mmss(it.range[0])} – ${mmss(it.range[1])}</div>
      <div class="ct abs" id="ot">${c[2]}</div>
      <div class="cs abs" id="os">${c[3]}</div>
      <div class="cn abs mono" id="oc">CHƯƠNG TIẾP THEO CỦA CÂU CHUYỆN</div>
      <div class="bar abs" id="ob"><i></i></div>`;
    return;
  }
  $('tagl').innerHTML = `<b></b>${it.label} // ${String(sceneNos[idx]).padStart(2, '0')}`;
  $('tagr').textContent = `SC ${String(sceneNos[idx]).padStart(2, '0')}/${totalScenes} · ${window.CHAPTERS[it.ch - 1][0]}`;
  $('title').innerHTML = it.title.split(' ').map(w => `<span class="w">${w}</span>`).join('');
  $('stage').innerHTML = '';
  upd = MODS[it.module[0]]($('stage'), it.module[1]);
  $('pts').innerHTML = it.points.map((p, i) => `<div class="pt"><em class="mono">0${i + 1}</em><span>${p}</span></div>`).join('');
  $('tk').textContent = it.take;
  groups = []; let g = [];
  it.words.forEach(w => { g.push(w); if (g.length >= 7 || /[.?!]$/.test(w[2])) { groups.push(g); g = []; } });
  if (g.length) groups.push(g);
}

window.draw = t => {
  const items = TL.items;
  let idx = items.length - 1;
  for (let i = 0; i < items.length; i++) if (t < items[i].start + items[i].dur) { idx = i; break; }
  const it = items[idx];
  if (idx !== lastIdx) { build(it, idx); lastIdx = idx; }
  const tl = Math.max(0, t - it.start), p = clamp(tl / it.dur);

  /* ── nền: luôn trôi ── */
  $('o1').style.transform = `translate(${160 + Math.sin(t * 0.11) * 220}px, ${240 + Math.cos(t * 0.082) * 180}px)`;
  $('o2').style.transform = `translate(${640 + Math.cos(t * 0.067) * 200}px, ${1180 + Math.sin(t * 0.094) * 230}px)`;
  $('o3').style.transform = `translate(${420 + Math.sin(t * 0.053 + 2) * 260}px, ${760 + Math.cos(t * 0.071 + 1) * 300}px)`;
  $('grid').style.transform = `translate(${-(t * 5) % 64}px, ${-(t * 8) % 64}px)`;
  $('scan').style.transform = `translateY(${((t * 170) % 2600) - 500}px)`;

  /* ── HUD ── */
  $('clock').textContent = mmss(t) + ' / ' + mmss(TL.total);
  document.querySelectorAll('.chs').forEach((el, i) => {
    const ch = i + 1, a = TL.chapter_starts[ch], b = TL.chapter_ends[ch];
    el.classList.toggle('on', it.ch === ch);
    el.firstChild.style.width = (t >= b ? 100 : t < a ? 0 : (t - a) / (b - a) * 100) + '%';
  });

  if (it.type === 'title' || it.type === 'chapter') {
    const ov = $('ov');
    ov.style.opacity = clamp(tl / 0.3) * (1 - clamp((tl - (it.dur - 0.32)) / 0.32));
    const zoom = 1 + p * 0.035;
    ov.style.transform = `scale(${zoom})`;
    if (it.type === 'title') {
      ['or', 'ot', 'os', 'oc'].forEach((id, k) => {
        const e = $(id), v = seg(tl, .15 + k * .33, .6);
        e.style.opacity = v;
        e.style.transform = `translateY(${(1 - v) * 44 + Math.sin(t * .8 + k) * 3}px)`;
      });
    } else {
      const n = $('on');
      const nv = seg(tl, 0, .8);
      n.style.transform = `translateX(${(1 - nv) * -240}px) scale(${0.9 + nv * .1})`;
      n.style.opacity = nv;
      ['or', 'ot', 'os', 'oc'].forEach((id, k) => {
        const e = $(id), v = seg(tl, .18 + k * .22, .5);
        e.style.opacity = v;
        e.style.transform = `translateX(${(1 - v) * 56}px)`;
      });
      const ob = $('ob'); if (ob) ob.firstChild.style.width = (p * 100) + '%';
    }
    $('cap').innerHTML = ''; lastGroup = -2;
    return;
  }

  /* ── chuyển cảnh: trượt vào rồi trượt ra ── */
  const IN = 0.52, OUT = 0.38;
  const vIn = ease(tl / IN), vOut = clamp((tl - (it.dur - OUT)) / OUT);
  const bx = (1 - vIn) * 86 - easeIO(vOut) * 64;
  const bo = vIn * (1 - easeIO(vOut));
  const bs = 0.985 + vIn * 0.015 + easeIO(vOut) * 0.012;
  $('body').style.transform = `translateX(${bx}px) scale(${bs})`;
  $('body').style.opacity = bo;

  /* ── tiêu đề: từng chữ bật lên, rồi trôi nhẹ mãi ── */
  document.querySelectorAll('#title .w').forEach((w, i) => {
    const v = seg(tl, .18 + i * .075, .42);
    w.style.opacity = v;
    w.style.transform = `translateY(${(1 - v) * 30 + Math.sin(t * 1.15 + i * .5) * 2.4}px)`;
  });
  $('underline').style.width = (120 + 820 * easeIO(clamp(p / 0.85))) + 'px';

  /* ── khung ngắm: nhích dần suốt cảnh, không bao giờ đứng ── */
  $('stagewrap').style.transform =
    `scale(${1 + p * 0.028}) translateY(${-p * 13 + Math.sin(t * 0.55) * 3}px)`;

  /* ── trọng tâm: rải đều suốt cảnh, không dồn vào 1,5 giây đầu ── */
  document.querySelectorAll('.pt').forEach((e, i) => {
    const v = seg(tl, it.dur * (0.17 + i * 0.21), .5);
    e.style.opacity = v * (0.55 + 0.45 * v);
    e.style.transform = `translateX(${(1 - v) * 46}px)`;
  });
  const tv = seg(tl, it.dur * 0.80, .55);
  $('take').style.opacity = tv;
  $('take').style.transform = `translateY(${(1 - tv) * 18}px)`;
  $('insglow').style.transform = `translateX(${((t * 320) % 2600)}px)`;

  /* ── phụ đề karaoke ── */
  let gi = groups.findIndex(g => t >= it.start + it.vo_start + g[0][0] - 0.05 && t < it.start + it.vo_start + g[g.length - 1][1] + 0.3);
  if (gi < 0) gi = (t < it.start + it.vo_start) ? -1 : groups.length - 1;
  const cap = $('cap');
  if (gi !== lastGroup) { lastGroup = gi; cap.innerHTML = gi < 0 ? '' : groups[gi].map(w => `<span class="w">${w[2]}</span>`).join(''); }
  if (gi >= 0) cap.querySelectorAll('.w').forEach((e, k) => {
    const w = groups[gi][k], a = it.start + it.vo_start + w[0], b = it.start + it.vo_start + w[1];
    e.className = 'w' + (t >= a && t < b ? ' on' : t >= b ? ' past' : '');
  });
  cap.style.opacity = bo;

  if (upd) upd(tl, p, t);
};
