/* Khối hình của từng cảnh. build(stage, params) -> update(tl, p, t).
   tl = giây từ đầu cảnh, p = tiến độ 0..1, t = giây tuyệt đối.
   HAI QUY TẮC: (1) các nhịp hiện ra rải đều theo p, không dồn vào 1,5 giây đầu;
   (2) luôn có chuyển động nền theo t, không khung nào đứng yên. */
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ease = x => { x = clamp(x); return 1 - Math.pow(1 - x, 3); };
const easeIO = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const back = x => { x = clamp(x); const c = 1.70158 + 1; return 1 + c * Math.pow(x - 1, 3) + 1.70158 * Math.pow(x - 1, 2); };
const seg = (tl, t0, d) => ease((tl - t0) / d);        // theo giây
const at = (p, a, b) => ease((p - a) / (b - a));        // theo tiến độ cảnh
const bob = (t, sp, amp, ph) => Math.sin(t * sp + (ph || 0)) * amp;
const money = v => Math.round(v).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.');
function E(parent, css, html, tag = 'div', cls = '') {
  const e = document.createElement(tag);
  e.style.cssText = 'position:absolute;' + (css || '');
  if (cls) e.className = cls;
  if (html != null) e.innerHTML = html;
  parent.appendChild(e);
  return e;
}
const show = (e, v) => { e.style.opacity = v; };
const rise = (e, v, px = 40, extra = '') => { e.style.opacity = v; e.style.transform = `translateY(${(1 - v) * px}px) ${extra}`; };
const COL = { cyan: '#22d3ee', orange: '#f97316', green: '#22c55e', red: '#ef4444', amber: '#f59e0b', line: '#1b3556', dim: '#8da2c0' };
const SVGNS = 'http://www.w3.org/2000/svg';
function svg(parent, css, inner, vb = '0 0 100 100') {
  const s = document.createElementNS(SVGNS, 'svg');
  s.setAttribute('viewBox', vb);
  s.style.cssText = 'position:absolute;overflow:visible;' + css;
  s.innerHTML = inner;
  parent.appendChild(s);
  return s;
}
function avatar(parent, css, label) {
  const a = E(parent, css + ';width:118px;height:150px');
  svg(a, 'left:0;top:0;width:118px;height:118px', `<circle cx="50" cy="50" r="48" fill="#12294a" stroke="#22d3ee" stroke-width="3"/><circle cx="50" cy="38" r="15" fill="#22d3ee"/><path d="M20 82 Q50 48 80 82" fill="#22d3ee"/>`);
  E(a, 'left:0;right:0;top:122px;text-align:center;font-size:22px;color:#22d3ee', label, 'div', 'mono');
  return a;
}
/* thẻ ảnh sản phẩm thật (chỉ mặt lưng máy), luôn trôi nhẹ */
function phoneCard(st, height, cy) {
  const card = E(st, `left:50%;top:${cy}px;width:${Math.round(height * 0.37)}px;height:${height}px;margin-left:${-Math.round(height * 0.185)}px;background:#fff;border-radius:40px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.45)`);
  const img = E(card, 'left:0;top:0;width:100%;height:100%;object-fit:cover', null, 'img');
  img.src = PH.back;
  return card;
}
const PH = {};
const MODS = {};

/* ── C1 ─────────────────────────────────────────────── */
MODS.hero = (st, pr) => {
  const ring = svg(st, 'left:50%;top:30px;width:330px;height:330px;margin-left:-165px',
    `<circle cx="50" cy="50" r="44" fill="none" stroke="#143055" stroke-width="3"/>
     <circle id="rg" cx="50" cy="50" r="44" fill="none" stroke="#f97316" stroke-width="5" stroke-linecap="round" stroke-dasharray="277" stroke-dashoffset="277" transform="rotate(-90 50 50)"/>`);
  const av = avatar(st, 'left:50%;top:76px;margin-left:-59px', 'MINH');
  const lab = E(st, 'left:0;right:0;top:400px;text-align:center;font-size:27px;color:#8da2c0', 'NGÂN SÁCH ĐỔI ĐIỆN THOẠI', 'div', 'mono');
  const num = E(st, 'left:0;right:0;top:436px;text-align:center;font-size:116px;font-weight:800;letter-spacing:-.03em;color:#fff', '0');
  const tag = E(st, 'left:0;right:0;top:584px;text-align:center', `<span class="chip">${pr.tag}</span>`);
  const sub = E(st, 'left:40px;right:40px;top:664px;text-align:center;font-size:34px;color:#8da2c0;line-height:1.35', 'Chọn đúng: dùng 3 năm.<br>Chọn sai: 6 tháng đã tiếc.');
  return (tl, p, t) => {
    const v = at(p, .06, .44);
    num.innerHTML = money(5000000 * v) + `<span style="font-size:66px">${pr.unit}</span>`;
    show(num, at(p, .04, .14)); show(lab, at(p, .02, .12));
    ring.querySelector('#rg').setAttribute('stroke-dashoffset', 277 * (1 - v));
    ring.style.transform = `rotate(${bob(t, .35, 5)}deg)`;
    show(av, at(p, .10, .26));
    av.style.transform = `translateY(${bob(t, .9, 8)}px)`;
    rise(tag, at(p, .48, .64), 24);
    rise(sub, at(p, .68, .86), 24);
  };
};

MODS.batteryday = st => {
  const box = svg(st, 'left:50%;top:40px;width:520px;height:280px;margin-left:-260px',
    `<rect x="3" y="12" width="88" height="76" rx="11" fill="#0a1526" stroke="#22d3ee" stroke-width="2.5"/>
     <rect x="92" y="38" width="5" height="24" rx="2" fill="#22d3ee"/>
     <rect id="bf" x="9" y="18" width="76" height="64" rx="6" fill="#22c55e"/>`);
  const pct = E(st, 'left:0;right:0;top:320px;text-align:center;font-size:132px;font-weight:800', '100%');
  const tm = E(st, 'left:0;right:0;top:470px;text-align:center;font-size:44px;color:#22d3ee', '07:00', 'div', 'mono');
  const bar = E(st, 'left:60px;right:60px;top:560px;height:12px;border-radius:7px;background:#142a47;overflow:hidden');
  const fill = E(bar, 'left:0;top:0;bottom:0;width:0;border-radius:7px;background:linear-gradient(90deg,#22c55e,#f59e0b,#ef4444)');
  const dot = E(st, 'left:60px;top:552px;width:28px;height:28px;border-radius:14px;background:#fff;box-shadow:0 0 18px rgba(255,255,255,.7)');
  E(st, 'left:56px;top:596px;font-size:25px;color:#8da2c0', '07:00 · 100%', 'div', 'mono');
  E(st, 'right:56px;top:596px;font-size:25px;color:#8da2c0', '12:00 · 18%', 'div', 'mono');
  const pb = E(st, 'left:40px;right:40px;top:665px;text-align:center;font-size:37px;color:#f59e0b;font-weight:800', 'Chiều chưa hết đã phải cắm sạc dự phòng');
  return (tl, p, t) => {
    const v = easeIO(clamp((p - .08) / .62));
    const level = 100 - 82 * v;
    const f = box.querySelector('#bf');
    f.setAttribute('width', Math.max(2, 76 * level / 100));
    f.setAttribute('fill', level > 50 ? '#22c55e' : level > 28 ? '#f59e0b' : '#ef4444');
    box.style.transform = `translateY(${bob(t, .75, 6)}px)`;
    pct.textContent = Math.round(level) + '%';
    pct.style.color = level > 28 ? '#fff' : '#ef4444';
    const mins = 7 * 60 + v * 5 * 60;
    tm.textContent = String(Math.floor(mins / 60)).padStart(2, '0') + ':' + String(Math.floor(mins % 60)).padStart(2, '0');
    fill.style.width = (v * 100) + '%';
    dot.style.left = (60 + v * (1000 - 120 - 28)) + 'px';
    show(dot, v > 0.01 ? 1 : 0);
    rise(pb, at(p, .74, .92), 22);
    pb.style.opacity = at(p, .74, .92) * (0.75 + 0.25 * Math.abs(Math.sin(t * 2)));
  };
};

MODS.cards = (st, pr) => {
  const n = pr.items.length, h = 196, gap = 30, top = (772 - (n * h + (n - 1) * gap)) / 2;
  const col = pr.accent === 'orange' ? COL.orange : COL.cyan;
  const cs = pr.items.map((it, i) => {
    const c = E(st, `left:30px;right:30px;top:${top + i * (h + gap)}px;height:${h}px`, null, 'div', 'card');
    c.style.borderColor = col;
    const badge = E(c, `left:28px;top:43px;width:110px;height:110px;border-radius:55px;border:3px solid ${col};display:flex;align-items:center;justify-content:center;font-size:58px;font-weight:800;color:${col}`, it[0]);
    E(c, 'left:170px;right:30px;top:36px;font-size:52px;font-weight:800;line-height:1.1', it[1]);
    E(c, 'left:170px;right:30px;top:110px;font-size:33px;color:#8da2c0', it[2] || '');
    c._b = badge; return c;
  });
  return (tl, p, t) => cs.forEach((c, i) => {
    const v = at(p, .05 + i * .24, .28 + i * .24);
    c.style.opacity = v;
    c.style.transform = `translateX(${(1 - back(v)) * 150}px) translateY(${bob(t, .7, 4, i)}px)`;
    c._b.style.transform = `scale(${1 + 0.05 * Math.sin(t * 2.2 + i)})`;
  });
};

MODS.roadmap = st => {
  const rows = window.CHAPTERS.map((c, i) => {
    const r = E(st, `left:30px;right:30px;top:${16 + i * 148}px;height:122px`, null, 'div', 'card');
    E(r, 'left:28px;top:30px;font-size:44px;font-weight:800;color:#22d3ee', c[0], 'div', 'mono');
    E(r, 'left:146px;right:20px;top:20px;font-size:44px;font-weight:800', c[2]);
    E(r, 'left:146px;right:20px;top:74px;font-size:27px;color:#8da2c0', c[3]);
    const glow = E(r, 'left:0;top:0;bottom:0;width:6px;background:#22d3ee;opacity:0');
    r._g = glow; return r;
  });
  return (tl, p, t) => rows.forEach((r, i) => {
    const v = at(p, .04 + i * .15, .20 + i * .15);
    r.style.opacity = v;
    r.style.transform = `translateX(${(1 - back(v)) * 110}px)`;
    const focus = clamp(1 - Math.abs(p * 5 - i - .5) * 2.2);
    r._g.style.opacity = focus;
    r.style.borderColor = focus > .35 ? COL.cyan : COL.line;
  });
};

/* ── C2 ─────────────────────────────────────────────── */
MODS.product = (st, pr) => {
  const card = phoneCard(st, 520, 30);
  const halo = E(st, 'left:50%;top:60px;width:560px;height:560px;margin-left:-280px;border-radius:50%;background:radial-gradient(circle,rgba(34,211,238,.20),transparent 62%)');
  const name = E(st, 'left:0;right:0;top:580px;text-align:center;font-size:48px;font-weight:800', 'Xiaomi Redmi Note 15');
  const chips = pr.chips.map((c, i) => E(st, `left:${[48, 330, 612, 48][i]}px;top:${i < 3 ? 660 : 740}px`, `<span class="chip" style="font-size:27px;padding:11px 24px">${c}</span>`));
  return (tl, p, t) => {
    const v = at(p, .03, .28);
    card.style.opacity = v;
    card.style.transform = `translateY(${(1 - v) * 90 + bob(t, .8, 9)}px) rotate(${(1 - v) * -5 + bob(t, .5, 1.1)}deg) scale(${.94 + v * .06})`;
    halo.style.opacity = v * (.8 + .2 * Math.sin(t * 1.3));
    halo.style.transform = `scale(${1 + .05 * Math.sin(t * .9)})`;
    rise(name, at(p, .30, .45), 26);
    chips.forEach((c, i) => rise(c, at(p, .46 + i * .11, .58 + i * .11), 22));
  };
};

MODS.screen = (st, pr) => {
  const ph = E(st, 'left:50%;top:10px;width:330px;height:660px;margin-left:-165px;border:6px solid #22d3ee;border-radius:54px;overflow:hidden;background:#05101f;box-shadow:0 0 70px rgba(34,211,238,.35)');
  const scr = E(ph, 'left:0;top:0;right:0;bottom:0');
  E(ph, 'left:50%;top:18px;width:20px;height:20px;margin-left:-10px;border-radius:10px;background:#000;z-index:2');
  const dim = E(st, 'left:0;right:0;top:700px;text-align:center;font-size:33px;color:#22d3ee', `AMOLED 6,77 inch · ${pr.resolution}`, 'div', 'mono');
  const nitL = E(st, 'left:30px;top:250px;font-size:25px;color:#f59e0b', 'ĐỘ SÁNG', 'div', 'mono');
  const nitV = E(st, 'left:30px;top:282px;font-size:76px;font-weight:800;color:#f59e0b', '0');
  const sun = svg(st, 'left:60px;top:400px;width:150px;height:150px', `<circle cx="50" cy="50" r="17" fill="#f59e0b"/>` + [...Array(10)].map((_, i) => `<line x1="50" y1="16" x2="50" y2="6" stroke="#f59e0b" stroke-width="4.5" stroke-linecap="round" transform="rotate(${i * 36} 50 50)"/>`).join(''));
  return (tl, p, t) => {
    scr.style.background = 'linear-gradient(135deg,#7c3aed,#22d3ee,#22c55e,#f97316,#7c3aed)';
    scr.style.backgroundSize = '320% 320%';
    scr.style.backgroundPosition = `${(t * 22) % 100}% ${50 + 30 * Math.sin(t * .6)}%`;
    const v = at(p, .02, .22);
    ph.style.opacity = v;
    ph.style.transform = `translateY(${(1 - v) * 60 + bob(t, .7, 8)}px) scale(${.93 + v * .07})`;
    const nv = at(p, .34, .68);
    show(nitL, at(p, .32, .40)); show(nitV, at(p, .32, .40));
    nitV.textContent = money(Math.round(pr.nits * nv)) + ' nits';
    show(sun, at(p, .36, .52));
    sun.style.transform = `rotate(${t * 22}deg) scale(${.9 + nv * .25 + .05 * Math.sin(t * 2.6)})`;
    sun.style.filter = `drop-shadow(0 0 ${12 + nv * 26}px rgba(245,158,11,${.3 + nv * .5}))`;
    rise(dim, at(p, .74, .88), 20);
  };
};

MODS.battery = (st, pr) => {
  const b = svg(st, 'left:50%;top:30px;width:600px;height:340px;margin-left:-300px',
    `<rect x="3" y="12" width="88" height="76" rx="11" fill="#0a1526" stroke="#22c55e" stroke-width="2.5"/>
     <rect x="92" y="38" width="5" height="24" rx="2" fill="#22c55e"/>
     <rect id="bf" x="9" y="18" width="0" height="64" rx="6" fill="#22c55e"/>
     <path id="bolt" d="M52 26 L38 55 H49 L44 76 L63 45 H51 Z" fill="#04240f" opacity=".75"/>`);
  const val = E(st, 'left:0;right:0;top:380px;text-align:center;font-size:160px;font-weight:800;color:#22c55e', '0');
  E(st, 'left:0;right:0;top:570px;text-align:center;font-size:42px;color:#8da2c0', 'mAh · dung lượng pin', 'div', 'mono');
  const cmp = E(st, 'left:60px;right:60px;top:650px;height:96px;border-radius:18px;border:1.5px solid #22c55e;background:rgba(34,197,94,.09);display:flex;align-items:center;justify-content:center;font-size:36px;font-weight:800;color:#22c55e', `Minh cần tối thiểu ${money(pr.need)} → dư 20%`);
  return (tl, p, t) => {
    const v = at(p, .04, .48);
    b.querySelector('#bf').setAttribute('width', 76 * v);
    b.querySelector('#bolt').setAttribute('opacity', (.55 + .35 * Math.abs(Math.sin(t * 2.4))).toFixed(2));
    b.style.transform = `translateY(${bob(t, .8, 7)}px)`;
    val.textContent = money(pr.value * v);
    val.style.textShadow = `0 0 ${18 + 16 * Math.sin(t * 1.8)}px rgba(34,197,94,.45)`;
    rise(cmp, at(p, .58, .76), 24);
  };
};

MODS.camera = (st, pr) => {
  const isl = E(st, 'left:50%;top:10px;width:400px;height:446px;margin-left:-200px;border-radius:66px;background:#101c33;border:3px solid #1b3556');
  const lens = [[64, 64], [226, 64], [64, 242], [226, 242]].map(([x, y]) =>
    E(isl, `left:${x}px;top:${y}px;width:118px;height:118px;border-radius:50%;background:radial-gradient(circle at 38% 34%,#1b3556 0%,#000 36%,#0a1425 72%);border:4px solid #22d3ee`));
  const flare = E(lens[1], 'left:22px;top:18px;width:28px;height:28px;border-radius:14px;background:rgba(255,255,255,.55);filter:blur(3px)');
  const mp = E(st, 'left:0;right:0;top:468px;text-align:center;font-size:104px;font-weight:800;color:#22d3ee', '0 MP');
  const rows = [['Camera chính', '108 MP · f/1.7'], ['Camera phụ', '2 MP · f/2.4'], ['Camera trước', '20 MP']].map(([a, b], i) => {
    const r = E(st, `left:50px;right:50px;top:${620 + i * 50}px;height:44px;font-size:30px`);
    E(r, 'left:0;top:0;color:#8da2c0', a); E(r, 'right:0;top:0;font-weight:800', b);
    return r;
  });
  return (tl, p, t) => {
    lens.forEach((l, i) => {
      const v = at(p, .03 + i * .07, .16 + i * .07);
      l.style.transform = `scale(${back(v)})`; l.style.opacity = v;
    });
    isl.style.transform = `translateY(${bob(t, .65, 7)}px) rotate(${bob(t, .4, .8)}deg)`;
    flare.style.transform = `translate(${bob(t, 1.1, 16)}px, ${bob(t, .8, 10, 1)}px)`;
    const mv = at(p, .34, .60);
    mp.textContent = Math.round(Number(pr.main) * mv) + ' MP';
    show(mp, at(p, .32, .40));
    rows.forEach((r, i) => rise(r, at(p, .62 + i * .10, .72 + i * .10), 18));
  };
};

MODS.ticks = (st, pr) => {
  const n = pr.items.length, h = 194, gap = 40, top = (772 - (n * h + (n - 1) * gap)) / 2;
  const rows = pr.items.map((it, i) => {
    const r = E(st, `left:30px;right:30px;top:${top + i * (h + gap)}px;height:${h}px`, null, 'div', 'card');
    const ok = it[1] === 'ok', col = ok ? COL.green : COL.amber;
    r.style.borderColor = col;
    const mark = E(r, `left:30px;top:47px;width:100px;height:100px;border-radius:50px;background:${col};color:#04210f;font-size:62px;font-weight:800;display:flex;align-items:center;justify-content:center`, ok ? '✓' : '…');
    E(r, 'left:160px;right:20px;top:36px;font-size:45px;font-weight:800;line-height:1.1', it[0]);
    E(r, 'left:160px;right:20px;top:116px;font-size:31px;color:#8da2c0', it[2]);
    r._m = mark; r._ok = ok; return r;
  });
  return (tl, p, t) => rows.forEach((r, i) => {
    const v = at(p, .06 + i * .23, .26 + i * .23);
    r.style.opacity = v;
    r.style.transform = `scale(${.93 + .07 * back(v)}) translateY(${bob(t, .6, 4, i * 1.4)}px)`;
    r._m.style.transform = `scale(${back(at(p, .14 + i * .23, .30 + i * .23)) * (1 + (r._ok ? .05 : .09) * Math.sin(t * 2.6 + i))})`;
    r.style.boxShadow = `0 0 ${18 * v * (0.6 + 0.4 * Math.sin(t * 1.6 + i))}px ${r._ok ? 'rgba(34,197,94,.26)' : 'rgba(245,158,11,.26)'}`;
  });
};

/* ── C3 ─────────────────────────────────────────────── */
MODS.compare = (st, pr) => {
  const colorOf = l => /HIỂU LẦM|KHÁC|XEM MÁY|SAI/.test(l) ? COL.red : /THỰC TẾ|GIỐNG|ĐÚNG|PHÙ HỢP/.test(l) ? COL.green : COL.amber;
  const mk = (x, d) => {
    const c = E(st, `left:${x}px;top:40px;width:478px;height:690px`, null, 'div', 'card');
    const col = colorOf(d[0]);
    c.style.borderColor = col;
    E(c, `left:30px;top:32px;font-size:58px;font-weight:800;color:${col};line-height:1.05`, d[0]);
    const line = E(c, `left:30px;right:30px;top:146px;height:6px;background:${col};opacity:.55;width:0`);
    E(c, 'left:30px;right:30px;top:188px;font-size:44px;font-weight:600;line-height:1.26', d[1]);
    c._l = line; return c;
  };
  const a = mk(0, pr.left), b = mk(522, pr.right);
  const vs = E(st, 'left:50%;top:360px;margin-left:-44px;width:88px;height:88px;border-radius:44px;background:#0a1526;border:2px solid #1b3556;display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:800;color:#8da2c0', 'VS', 'div', 'mono');
  return (tl, p, t) => {
    const v = at(p, .04, .30), w = at(p, .30, .58);
    a.style.opacity = v; a.style.transform = `translateX(${(1 - back(v)) * -110}px) translateY(${bob(t, .6, 5)}px)`;
    b.style.opacity = w; b.style.transform = `translateX(${(1 - back(w)) * 110}px) translateY(${bob(t, .6, 5, 2)}px)`;
    a._l.style.width = (418 * at(p, .12, .34)) + 'px';
    b._l.style.width = (418 * at(p, .38, .62)) + 'px';
    show(vs, at(p, .58, .70));
    vs.style.transform = `scale(${1 + .08 * Math.sin(t * 2.4)}) rotate(${bob(t, .5, 4)}deg)`;
  };
};

MODS.signal = st => {
  const bars = [0, 1, 2, 3].map(i => E(st, `left:${196 + i * 152}px;top:${300 - i * 68}px;width:112px;height:${92 + i * 68}px;border-radius:14px;background:linear-gradient(180deg,#22d3ee,#0e7490);transform-origin:bottom`));
  const g4 = E(st, 'left:0;right:0;top:330px;text-align:center;font-size:180px;font-weight:800;color:#fff', '4G');
  const g5 = E(st, 'left:0;right:0;top:540px;text-align:center;font-size:140px;font-weight:800;color:#64748b', '5G');
  const strike = E(st, 'left:50%;top:612px;margin-left:-210px;width:0;height:13px;border-radius:7px;background:#ef4444;transform:rotate(-7deg);transform-origin:left');
  const lb = E(st, 'left:0;right:0;top:712px;text-align:center;font-size:35px;color:#ef4444;font-weight:800', 'KHÔNG HỖ TRỢ 5G', 'div', 'mono');
  return (tl, p, t) => {
    bars.forEach((b, i) => {
      const v = at(p, .03 + i * .06, .14 + i * .06);
      const pulse = 1 + .05 * Math.sin(t * 3 + i * .8);
      b.style.transform = `scaleY(${v * pulse})`;
      b.style.opacity = .55 + .45 * Math.abs(Math.sin(t * 1.5 + i * .6));
    });
    rise(g4, at(p, .26, .40), 26);
    show(g5, at(p, .50, .62) * .85);
    strike.style.width = (420 * at(p, .62, .76)) + 'px';
    show(lb, at(p, .78, .88) * (.7 + .3 * Math.abs(Math.sin(t * 2.2))));
  };
};

MODS.memory = st => {
  const mk = (y, name, val, pos) => {
    const lab = E(st, `left:40px;top:${y}px;font-size:44px;font-weight:800`, name);
    const v = E(st, `right:40px;top:${y - 6}px;font-size:58px;font-weight:800;color:#22d3ee`, val);
    const track = E(st, `left:40px;right:40px;top:${y + 96}px;height:40px;border-radius:20px;background:linear-gradient(90deg,#132a46,#0e7490,#22d3ee);overflow:hidden`);
    const shine = E(track, 'left:-30%;top:0;bottom:0;width:30%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.25),transparent)');
    const mark = E(st, `left:${40 + (1000 - 80) * pos / 100}px;top:${y + 72}px;width:8px;height:88px;border-radius:4px;background:#f59e0b`);
    const cap = E(st, `left:${40 + (1000 - 80) * pos / 100 - 90}px;top:${y + 166}px;width:180px;text-align:center;font-size:26px;color:#f59e0b`, 'mức cơ bản', 'div', 'mono');
    ['cơ bản', 'trung bình', 'cao'].forEach((s, i) =>
      E(st, `left:${i === 0 ? 40 : i === 1 ? 430 : 830}px;top:${y + 142}px;font-size:21px;color:#53697f`, s, 'div', 'mono'));
    return { lab, v, track, shine, mark, cap };
  };
  const a = mk(50, 'RAM', '6 GB', 13), b = mk(400, 'BỘ NHỚ', '128 GB', 13);
  return (tl, p, t) => [a, b].forEach((g, i) => {
    const v = at(p, .05 + i * .26, .24 + i * .26);
    [g.lab, g.v, g.track].forEach(e => show(e, v));
    g.track.style.transform = `scaleX(${.6 + .4 * v})`;
    g.track.style.transformOrigin = 'left';
    g.shine.style.transform = `translateX(${((t * 420 + i * 300) % 1400)}px)`;
    const mv = at(p, .17 + i * .26, .34 + i * .26);
    show(g.mark, mv); show(g.cap, mv);
    g.mark.style.transform = `translateY(${bob(t, 2.2, 4, i)}px)`;
  });
};

MODS.qa = (st, pr) => {
  const rows = pr.items.map((it, i) => {
    const r = E(st, `left:30px;right:30px;top:${50 + i * 350}px;height:300px`, null, 'div', 'card');
    E(r, 'left:30px;top:26px;font-size:28px;color:#22d3ee', 'MINH TỰ HỎI', 'div', 'mono');
    E(r, 'left:30px;right:30px;top:76px;font-size:48px;font-weight:800;line-height:1.1', it[0]);
    const ans = E(r, 'left:30px;right:30px;top:186px;font-size:48px;font-weight:800;color:#22c55e', '→ ' + it[1]);
    r._a = ans; return r;
  });
  return (tl, p, t) => rows.forEach((r, i) => {
    const v = at(p, .04 + i * .34, .24 + i * .34);
    r.style.opacity = v;
    r.style.transform = `translateY(${(1 - v) * 46 + bob(t, .6, 4, i * 2)}px)`;
    const av = at(p, .20 + i * .34, .38 + i * .34);
    show(r._a, av);
    r._a.style.transform = `translateX(${(1 - back(av)) * 34}px)`;
  });
};

/* ── C4 ─────────────────────────────────────────────── */
MODS.race = (st, pr) => {
  const P = window.PRICES, MAXV = 6200000, W = 824, X0 = 40;
  const rows = P.map(([name, price], i) => {
    const y = 26 + i * 168;
    const nm = E(st, `left:${X0}px;top:${y}px;font-size:39px;font-weight:800`, name);
    const pl = E(st, `right:40px;top:${y - 6}px;font-size:54px;font-weight:800`, '');
    const track = E(st, `left:${X0}px;top:${y + 64}px;width:${W}px;height:52px;border-radius:26px;background:#122440`);
    const bar = E(track, 'left:0;top:0;bottom:0;width:0;border-radius:26px;overflow:hidden');
    const shine = E(bar, 'left:-35%;top:0;bottom:0;width:35%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.3),transparent)');
    const head = E(track, 'left:0;top:-7px;width:12px;height:66px;border-radius:6px;background:#fff;opacity:0');
    return { name, price, nm, pl, bar, shine, head, i };
  });
  const bx = X0 + W * window.BUDGET / MAXV;
  const bl = E(st, `left:${bx}px;top:0;width:4px;height:700px;background:#f59e0b`);
  const bt = E(st, `left:${bx - 210}px;top:708px;width:420px;text-align:center;font-size:27px;color:#f59e0b;font-weight:800`, 'NGÂN SÁCH CỦA MINH · 5.500.000đ', 'div', 'mono');
  return (tl, p, t) => {
    rows.forEach(r => {
      const visible = pr.show === 0 ? false : r.i < pr.show;
      const isNew = pr.show === 1 ? r.i === 0 : pr.show === 4 ? r.i >= 1 : false;
      const delay = isNew ? .10 + (pr.show === 4 ? (r.i - 1) * .13 : 0) : 0;
      const g = !visible ? 0 : (isNew ? at(p, delay, delay + .40) : 1);
      const len = W * r.price / MAXV * g;
      r.bar.style.width = len + 'px';
      const over = r.price > window.BUDGET;
      r.bar.style.background = r.i === 0 ? 'linear-gradient(90deg,#15803d,#22c55e)' : over ? 'linear-gradient(90deg,#f97316,#ef4444)' : 'linear-gradient(90deg,#c2410c,#f97316)';
      r.shine.style.transform = `translateX(${((t * 360 + r.i * 220) % (len + 400))}px)`;
      r.pl.textContent = visible ? money(r.price * g) + 'đ' : '?';
      r.pl.style.opacity = visible ? Math.max(g, .02) : .35 + .15 * Math.sin(t * 2 + r.i);
      r.pl.style.color = visible ? '#fff' : '#53697f';
      r.nm.style.opacity = visible ? 1 : .45;
      r.head.style.left = (len - 6) + 'px';
      r.head.style.opacity = (g > .02 && g < .99) ? 1 : 0;
      r.nm.style.transform = `translateY(${visible ? bob(t, .8, 2.5, r.i) : 0}px)`;
    });
    const bv = at(p, .02, .18);
    show(bl, bv); show(bt, bv);
    bl.style.boxShadow = `0 0 ${10 + 12 * Math.abs(Math.sin(t * 1.5))}px rgba(245,158,11,.75)`;
  };
};

MODS.diff = st => {
  const P = window.PRICES, lo = P[0][1], hi = P[3][1], H = 430, base = 604;
  const mk = (x, v, name, col) => {
    const wrap = E(st, `left:${x}px;top:${base - H}px;width:250px;height:${H}px`);
    const bar = E(wrap, `left:0;right:0;bottom:0;height:0;border-radius:18px 18px 0 0;background:linear-gradient(180deg,${col},${col}99)`);
    const vl = E(st, `left:${x - 55}px;top:${base + 18}px;width:360px;text-align:center;font-size:44px;font-weight:800`, money(v) + 'đ');
    E(st, `left:${x - 55}px;top:${base + 76}px;width:360px;text-align:center;font-size:28px;color:#8da2c0`, name);
    return { bar, vl, h: H * v / hi };
  };
  const a = mk(90, lo, 'FPT Shop', COL.green), b = mk(690, hi, 'Hoàng Hà Mobile', COL.red);
  const gapLine = E(st, `left:70px;width:880px;height:0;border-top:4px dashed #f59e0b;top:${base - a.h - 4}px;opacity:0`);
  const badge = E(st, 'left:50%;margin-left:-180px;width:360px;top:150px;text-align:center', '<span style="display:inline-block;background:#f59e0b;color:#1a0f00;border-radius:18px;padding:13px 22px;font-size:46px;font-weight:800">+1.000.000đ</span>');
  const pct = E(st, 'left:50%;margin-left:-180px;width:360px;top:250px;text-align:center;font-size:66px;font-weight:800;color:#f59e0b', '≈ +20%');
  const note = E(st, 'left:40px;right:40px;top:734px;text-align:center;font-size:31px;color:#8da2c0', 'Không so giá = trả thêm 1/5 giá chiếc máy');
  return (tl, p, t) => {
    a.bar.style.height = a.h * at(p, .04, .34) + 'px';
    b.bar.style.height = b.h * at(p, .18, .50) + 'px';
    show(gapLine, at(p, .50, .60));
    gapLine.style.transform = `translateY(${bob(t, 1.6, 2.5)}px)`;
    rise(badge, at(p, .54, .68), 22);
    badge.style.transform += ` scale(${1 + .035 * Math.sin(t * 2.3)})`;
    rise(pct, at(p, .66, .80), 22);
    rise(note, at(p, .82, .94), 18);
  };
};

MODS.checklist = (st, pr) => {
  const rows = pr.items.map((it, i) => {
    const label = Array.isArray(it) ? it[0] : it, sub = Array.isArray(it) ? it[1] : '';
    const r = E(st, `left:30px;right:30px;top:${50 + i * 228}px;height:190px`, null, 'div', 'card');
    const box = E(r, 'left:30px;top:48px;width:96px;height:96px;border-radius:20px;border:4px solid #22d3ee;display:flex;align-items:center;justify-content:center;font-size:60px;font-weight:800;color:#22c55e', '');
    E(r, 'left:154px;right:20px;top:40px;font-size:45px;font-weight:800;line-height:1.1', label);
    E(r, 'left:154px;right:20px;top:106px;font-size:29px;color:#8da2c0', sub);
    r._b = box; return r;
  });
  return (tl, p, t) => rows.forEach((r, i) => {
    const v = at(p, .05 + i * .24, .24 + i * .24);
    r.style.opacity = v;
    r.style.transform = `translateX(${(1 - back(v)) * 120}px) translateY(${bob(t, .65, 4, i)}px)`;
    const cv = at(p, .16 + i * .24, .26 + i * .24);
    r._b.textContent = cv > .5 ? '✓' : '';
    r._b.style.transform = `scale(${1 + .5 * (1 - cv) * (cv > .02 ? 1 : 0)})`;
    r._b.style.borderColor = cv > .5 ? COL.green : COL.cyan;
  });
};

/* ── C5 ─────────────────────────────────────────────── */
MODS.decision = (st, pr) => {
  const card = E(st, 'left:40px;right:40px;top:70px;height:600px', null, 'div', 'card');
  card.style.borderColor = COL.green;
  const ck = E(card, 'left:50%;top:56px;width:148px;height:148px;margin-left:-74px;border-radius:74px;background:#22c55e;color:#04210f;font-size:96px;font-weight:800;display:flex;align-items:center;justify-content:center', '✓');
  const tx = E(card, 'left:20px;right:20px;top:248px;text-align:center;font-size:80px;font-weight:800;line-height:1.05', pr.text);
  const pr2 = E(card, 'left:20px;right:20px;top:368px;text-align:center;font-size:64px;font-weight:800;color:#22c55e', pr.price);
  const sb = E(card, 'left:40px;right:40px;top:470px;text-align:center;font-size:40px;color:#8da2c0;line-height:1.2', pr.sub);
  const rays = E(st, 'left:50%;top:40px;width:660px;height:660px;margin-left:-330px;border-radius:50%;background:radial-gradient(circle,rgba(34,197,94,.22),transparent 64%)');
  return (tl, p, t) => {
    const v = at(p, .03, .26);
    card.style.opacity = v;
    card.style.transform = `scale(${.9 + .1 * back(v)}) translateY(${bob(t, .55, 5)}px)`;
    card.style.boxShadow = `0 0 ${50 + 30 * Math.sin(t * 1.4)}px rgba(34,197,94,.3)`;
    ck.style.transform = `scale(${back(at(p, .10, .30))}) rotate(${bob(t, .9, 3)}deg)`;
    rays.style.opacity = v * (.75 + .25 * Math.sin(t * 1.1));
    rays.style.transform = `scale(${1 + .06 * Math.sin(t * .8)})`;
    rise(tx, at(p, .26, .44), 22);
    rise(pr2, at(p, .46, .62), 22);
    rise(sb, at(p, .64, .80), 20);
  };
};

MODS.url = st => {
  const b = E(st, 'left:30px;right:30px;top:20px;height:620px;border-radius:26px;overflow:hidden;background:#091120;border:2px solid #1b3556');
  E(b, 'left:0;right:0;top:0;height:78px;background:#12203a');
  E(b, 'left:84px;right:30px;top:15px;height:48px;border-radius:24px;background:#091120;color:#22d3ee;font-size:29px;padding:8px 24px', '🔒 dealy.com.vn', 'div', 'mono');
  [0, 1, 2].forEach(i => E(b, `left:${22 + i * 26}px;top:32px;width:14px;height:14px;border-radius:7px;background:${['#ef4444', '#f59e0b', '#22c55e'][i]}`));
  const rows = window.PRICES.map(([n, p], i) => {
    const r = E(b, `left:28px;right:28px;top:${108 + i * 118}px;height:98px;border-radius:18px;background:#0d1628;border:1.5px solid #1b3556`);
    E(r, 'left:24px;top:26px;font-size:35px;font-weight:800', n);
    E(r, 'right:24px;top:20px;font-size:43px;font-weight:800;color:' + (i === 0 ? '#22c55e' : '#fff'), money(p) + 'đ');
    return r;
  });
  const cursor = E(st, 'left:0;top:0;width:26px;height:36px;opacity:0', '<svg viewBox="0 0 24 32" width="26" height="36"><path d="M2 2 L2 26 L8 20 L12 30 L16 28 L12 19 L20 19 Z" fill="#fff" stroke="#000" stroke-width="1.5"/></svg>');
  const arrow = E(st, 'left:0;right:0;top:672px;text-align:center;font-size:40px;color:#f59e0b;font-weight:800', '↓ Link ở bình luận đầu tiên');
  const ai = E(st, 'left:40px;right:40px;top:730px;text-align:center;font-size:26px;color:#8da2c0', 'Nội dung do AI tạo · có liên kết tiếp thị · Minh là nhân vật minh họa');
  return (tl, p, t) => {
    show(b, at(p, .02, .14));
    b.style.transform = `translateY(${bob(t, .5, 4)}px)`;
    rows.forEach((r, i) => {
      const v = at(p, .16 + i * .10, .28 + i * .10);
      r.style.opacity = v;
      r.style.transform = `translateX(${(1 - back(v)) * 60}px)`;
      r.style.borderColor = (i === 0 && v > .9) ? COL.green : COL.line;
    });
    const cv = at(p, .58, .80);
    show(cursor, cv);
    cursor.style.left = (300 + 420 * cv) + 'px';
    cursor.style.top = (160 + 300 * cv + bob(t, 2, 6)) + 'px';
    show(arrow, at(p, .74, .86));
    arrow.style.transform = `translateY(${bob(t, 2.1, 7)}px)`;
    rise(ai, at(p, .86, .96), 14);
  };
};
