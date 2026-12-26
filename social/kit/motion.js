// Deterministic animation for the vertical videos: seek(frame) draws one frame, nothing depends on the clock.
// One 3D object lives on its own layer and travels between the places the slides reserve for it.
const FPS = 30, TR = 0.62;
const cl = (x) => Math.max(0, Math.min(1, x));
const outCubic = (x) => 1 - (1 - cl(x)) ** 3, outExpo = (x) => (x >= 1 ? 1 : 1 - 2 ** (-10 * cl(x)));
const inOut = (x) => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - (-2 * x + 2) ** 3 / 2; };
const back = (x, s = 1.6) => { x = cl(x) - 1; return 1 + (s + 1) * x * x * x + s * x * x; };
const lerp = (a, b, k) => a + (b - a) * k;
const DUR = { title: .75, up: .55, left: .5, right: .5, pop: .55, step: .5, line: 1.6, row: .55, num: 1.1, bar: 1.1, rule: .6, fade: .45 };
const GAP = { fill: 0, title: .22, up: .16, left: .15, right: .15, pop: .1, step: .34, row: .24, num: .5, fade: .08, rule: .08, bar: .02, line: 0 };
let scenes = [], total = 0, events = [], hero = null, frames = [], ring = null, CFG = {};

function splitWords(el) {
  const walk = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); const nodes = [];
  while (walk.nextNode()) nodes.push(walk.currentNode);
  const out = [];
  for (const n of nodes) {
    const f = document.createDocumentFragment();
    n.textContent.split(/(\s+)/).forEach((p) => {
      if (!p.trim()) { f.append(p); return; }
      const w = document.createElement('span'), i = document.createElement('span'); w.className = 'w'; i.textContent = p; w.append(i); f.append(w); out.push(i);
    });
    n.replaceWith(f);
  }
  return out;
}

async function setup(cfg) {
  CFG = cfg;
  const secs = [...document.querySelectorAll('.slide')];
  document.body.classList.add('live');
  const words = new Map();
  for (const s of secs) for (const e of s.querySelectorAll('[data-a=title]')) words.set(e, splitWords(e));
  await fitAll();
  const artRect = (s) => { const a = s.querySelector('.art'); if (!a) return null; const r = a.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width }; };
  let t = 0;
  secs.forEach((s, si) => {
    const kind = s.dataset.kind, els = [];
    let at = si ? .34 : .12;
    const slow = kind === 'memorial' ? 2.4 : 1;
    for (const e of s.querySelectorAll('[data-a]')) {
      const a = e.dataset.a; if (a === 'art') continue;
      const w = words.get(e);
      const m = a === 'num' && e.textContent.match(/^(\d+)(\D*)$/);
      els.push({ e, a, t: at, w, count: m ? [Number(m[1]), m[2]] : null });
      if (['left', 'row', 'step', 'up', 'pop'].includes(a) && !['q', 'ranks', 'awards', 'end'].includes(kind)) events.push([t + at + .08, 'tap']);
      if (a === 'num' && kind !== 'fact') events.push([t + at, 'rise']);
      if (a === 'num' && kind === 'fact') events.push([t + at, 'pluck' + (si % 4)]);
      at += (GAP[a] ?? .1) * slow * (kind === 'ranks' || kind === 'awards' ? .8 : 1);
    }
    for (const x of els) if (x.a === 'line') x.dur = els.filter((y) => y.a === 'step').length * GAP.step + .2;
    const n = (kind === 'fact' ? s.querySelector('.fv').innerText + ' ' + s.querySelector('.tx').innerText : s.querySelector('.main').innerText).trim().split(/\s+/).length;
    let d = cfg.durs?.[si];
    if (!d) d = kind === 'cover' ? 2.9 : kind === 'cta' ? 4.6 : kind === 'fact' ? Math.max(3.1, Math.min(5.2, 1.3 + n / 2.8)) : kind === 'end' ? 2.4 : kind === 'hook' ? 2.2 : kind === 'memorial' ? 9 : kind === 'special' ? 8 : Math.max(4.6, Math.min(kind === 'a' ? 9 : 10.5, at + n / 3.1));
    for (const x of els) if (x.a === 'fill') { x.t = 0; x.dur = d; }
    const sc = { s, kind, els, start: t, dur: d, rect: artRect(s) };
    if (kind === 'q') {
      const think = 5, read = Math.max(3.6, Math.min(8, n / 3.4)); // read, five seconds to answer, then the answer lights up
      sc.t0 = read; sc.t1 = read + think; sc.dur = sc.t1 + 1.7;
      for (let i = 0; i < think; i++) events.push([t + read + i, i === think - 1 ? 'tock' : 'tick']);
      events.push([t + sc.t1, 'ding']);
      els.filter((x) => x.a === 'left').forEach((x) => events.push([t + x.t + .06, 'tap']));
    }
    if (kind === 'ranks' || kind === 'awards') els.filter((x) => x.a === 'pop').forEach((x, i) => events.push([t + x.t, 'step' + i]));
    if (si) events.push([t - .05, 'whoosh']);
    if (kind === 'end') events.push([t + .5, 'end']);
    scenes.push(sc); t += sc.dur;
    s.style.zIndex = si + 1; s.style.visibility = 'hidden';
  });
  total = t;
  if (cfg.frames) {
    frames = await Promise.all(Array.from({ length: cfg.frames.n }, async (_, i) => { const im = new Image(); im.src = `${cfg.frames.dir}/${String(i).padStart(2, '0')}.webp`; await im.decode(); const c = document.createElement('canvas'); c.width = c.height = 700; const g = c.getContext('2d'); g.imageSmoothingQuality = 'high'; g.shadowColor = 'rgba(20,0,6,.32)'; g.shadowBlur = 40; g.shadowOffsetY = 20; g.drawImage(im, 0, 0, 700, 700); return c; }));
    hero = document.createElement('canvas'); hero.id = 'hero'; hero.width = hero.height = 700; hero.style.zIndex = 99; document.body.append(hero);
  }
  const q = scenes.find((x) => x.kind === 'q');
  if (q) {
    ring = document.createElement('div'); ring.className = 'ring';
    ring.innerHTML = '<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="43" fill="#fff" stroke="rgba(128,0,32,.14)" stroke-width="8"/><circle id="arc" cx="50" cy="50" r="43" fill="none" stroke="#a51b3b" stroke-width="8" stroke-linecap="round" pathLength="100" stroke-dasharray="100"/></svg><b></b>';
    q.s.append(ring); q.ops = [...q.s.querySelectorAll('.op')];
  }
  events.sort((a, b) => a[0] - b[0]);
  return { frames: Math.round(total * FPS), total, events, k: scenes.map((x) => Number(x.s.dataset.k)), mood: cfg.mood };
}

function el(x, lt, slow) {
  const p = (lt - x.t) / ((x.dur ?? DUR[x.a]) * slow), st = x.e.style;
  const o = (v) => { st.opacity = v >= 1 ? '' : v; }, tf = (v) => { st.transform = p >= 1 ? '' : v; };
  switch (x.a) {
    case 'title': x.w.forEach((w, i) => { const q = outExpo((lt - x.t - i * .07 * slow) / (.8 * slow)); w.style.transform = q >= 1 ? '' : `translateY(${(1 - q) * 118}%) rotate(${(1 - q) * 5}deg)`; }); break;
    case 'up': o(outCubic(p * 1.6)); tf(`translateY(${(1 - back(p)) * 74}px) scale(${lerp(.95, 1, outCubic(p))})`); break;
    case 'left': o(outCubic(p * 1.7)); tf(`translateX(${(1 - back(p, 1.2)) * -120}px)`); break;
    case 'right': o(outCubic(p * 1.7)); tf(`translateX(${(1 - back(p, 1.2)) * 120}px)`); break;
    case 'pop': o(outCubic(p * 2.4)); tf(`scale(${lerp(.55, 1, back(p, 2))})`); break;
    case 'step': o(outCubic(p * 1.7)); tf(`translateY(${(1 - outCubic(p)) * 34}px)`); { const n = x.e.querySelector('.n'); n.style.transform = p >= 1 ? '' : `scale(${lerp(.3, 1, back(p, 2.4))})`; } break;
    case 'line': st.transform = `scaleY(${inOut(p)})`; break;
    case 'row': st.clipPath = p >= 1 ? '' : `inset(0 ${(1 - outExpo(p)) * 100}% 0 0)`; { const v = x.e.querySelector('.tl'); v.style.opacity = outCubic((p - .3) * 1.6); } break;
    case 'num': if (x.count) { x.e.textContent = Math.round(x.count[0] * outExpo(p * .9)) + x.count[1]; if (p >= 1) x.e.textContent = x.count[0] + x.count[1]; } o(outCubic(p * 3)); st.transformOrigin = '0 60%'; tf(`scale(${lerp(.7, 1, back(p * 1.4, 1.7))})`); break;
    case 'fill': st.transform = `scaleX(${cl(p)})`; break;
    case 'bar': st.transform = `scaleX(${outExpo(p)})`; break;
    case 'rule': st.transform = `scaleX(${outExpo(p)})`; break;
    default: o(outCubic(p));
  }
}

function seek(f) {
  const t = f / FPS;
  let i = scenes.findIndex((s) => t < s.start + s.dur); if (i < 0) i = scenes.length - 1;
  const sc = scenes[i], lt = t - sc.start, tr = i ? cl(lt / TR) : 1;
  scenes.forEach((s, j) => { s.s.style.visibility = j === i || (j === i - 1 && tr < 1) ? 'visible' : 'hidden'; });
  // The new slide opens from the object itself.
  const from = i ? scenes[i - 1] : null, a = from?.rect ?? sc.rect;
  if (tr < 1) {
    const cx = a ? a.x + a.w / 2 : 540, cy = a ? a.y + a.w / 2 : 960;
    sc.s.style.clipPath = `circle(${inOut(tr) * 2150}px at ${cx}px ${cy}px)`;
    from.els.forEach((x) => el(x, from.dur, 1));
  } else sc.s.style.clipPath = '';
  const slow = sc.kind === 'memorial' ? 2.4 : 1;
  sc.els.forEach((x) => el(x, lt, slow));
  // Living hold: the engraving keeps turning while the object sways; the text stays still so it reads well.
  const bg = sc.s.querySelector('.bg'); bg.style.transform = `rotate(${t * 2.2}deg)`;
  if (sc.kind === 'fact') sc.s.querySelector('.ghost').style.transform = `translate(${-26 * lt}px,${10 * Math.sin(lt)}px)`;
  if (sc.kind === 'memorial') sc.s.style.setProperty('--fl', .86 + .08 * Math.sin(t * 2.3) + .06 * Math.sin(t * 5.1 + 1));
  if (sc.kind === 'q') {
    const c = cl((lt - sc.t0) / (sc.t1 - sc.t0)), left = Math.ceil(sc.t1 - lt - 1e-6), show = back((lt - sc.t0 + .5) / .5, 2), hide = inOut((lt - sc.t1) / .3);
    ring.style.opacity = lt < sc.t0 - .5 ? 0 : 1 - hide;
    const beat = lt > sc.t0 && lt < sc.t1 ? .07 * (1 - outCubic(((lt - sc.t0) % 1) / .45)) : 0;
    ring.style.transform = `scale(${Math.max(.01, show * (1 - hide * .5) + beat)})`;
    ring.querySelector('#arc').setAttribute('stroke-dashoffset', c * 100);
    ring.querySelector('b').textContent = Math.max(1, Math.min(5, left));
    const r = outCubic((lt - sc.t1) / .4);
    sc.ops.forEach((o, j) => {
      const ok = j === CFG.answer; o.classList.toggle('ok', ok && r > 0);
      if (r > 0) { o.style.opacity = ok ? 1 : 1 - .66 * r; o.style.transform = ok ? `scale(${1 + .045 * Math.sin(Math.PI * cl((lt - sc.t1) / .5)) + .02 * r})` : ''; }
    });
  }
  if (hero) {
    const m = sc.rect, e = inOut(tr);
    let x, y, w, o = 1, rot = 0;
    if (i === 0) { const p = (lt - (CFG.mood === 'mem' ? 0 : .02)) / .9, b = CFG.mood === 'mem' ? 1 : back(p, 1.9); o = outCubic(CFG.mood === 'mem' ? lt / 1.6 : p * 3); w = m.w * lerp(.35, 1, b); x = m.x + (m.w - w) / 2; y = m.y + (m.w - w) / 2 + (1 - outCubic(p)) * (CFG.mood === 'mem' ? 0 : 160); rot = CFG.mood === 'mem' ? 0 : (1 - b) * -22; }
    else if (m && a) { w = lerp(a.w, m.w, e) * (1 + .1 * Math.sin(Math.PI * tr)); const cx = lerp(a.x + a.w / 2, m.x + m.w / 2, e), cy = lerp(a.y + a.w / 2, m.y + m.w / 2, e) - 70 * Math.sin(Math.PI * tr); x = cx - w / 2; y = cy - w / 2; rot = 10 * Math.sin(Math.PI * tr); }
    else if (a && !m) { w = a.w * (1 - e * .9); x = a.x + (a.w - w) / 2; y = a.y + (a.w - w) / 2; o = 1 - e; }
    else { o = 0; w = 1; x = y = 0; }
    if (CFG.mood !== 'mem') y += 9 * Math.sin(t * 1.7) * Math.min(1, w / 500);
    hero.style.opacity = o;
    hero.style.transform = `translate(${x}px,${y}px) scale(${w / 700}) translate(350px,350px) rotate(${rot}deg) translate(-350px,-350px)`;
    const spin = i ? Math.sin(Math.PI * tr) * (tr < 1 ? 1 : 0) : 0;
    const s = CFG.mood === 'mem' ? 0 : Math.sin(t * .95) * .82 + .18 * spin, k = Math.round((frames.length - 1) * (.5 + .5 * Math.max(-1, Math.min(1, s))));
    if (hero.dataset.k !== String(k)) { const g = hero.getContext('2d'); g.clearRect(0, 0, 700, 700); g.imageSmoothingQuality = 'high'; g.drawImage(frames[k], 0, 0, 700, 700); hero.dataset.k = k; }
  }
  return true;
}
