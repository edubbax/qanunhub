// 3D objects added for the March posts. Same materials and size (about 3.2 units) as props.ts.
import * as THREE from 'three';
import { COLORS, facetStar, mat, mesh, shape, slab } from '../../../apps/web/src/three/kit';
import { circle, disc, flame, G, shield } from '../../../apps/web/src/three/medal';
import { PROPS as APP } from '../../../apps/web/src/three/props';
import { ART as OLD, box, calendar, cyl, deep, frame, gavel, gold, lathe, leather, lines, paper, pawn, pen, print, put, ringOf, rot, rr, SANS, satin, scale, seal, SERIF, sheet, silver, std, tick, tube, wine, wood } from './props';

type P3 = [number, number, number];
const ball = (r: number, m: THREE.Material, x = 0, y = 0, z = 0) => mesh(new THREE.SphereGeometry(r, 36, 26), m, x, y, z);
const star8 = (r: number, d = 0.1) => mesh(facetStar(8, r, 0.56, d, 0.04), mat.flat('gold', 0.2));
const green = (c = '#3f8a34') => std(c, 0.5, { clearcoat: 0.5 });
const glass = (c = '#ffffff', o = 0.2) => std(c, 0.03, { transparent: true, opacity: o, clearcoat: 1, envMapIntensity: 1.7, side: THREE.DoubleSide, depthWrite: false });
/** Repeatable "random" numbers: the same object every time. */
const rnd = (seed: number) => { let a = seed; return () => { a = (a * 16807) % 2147483647; return a / 2147483647; }; };
const arcPts = (r: number, a0: number, a1: number, n = 24): P3[] => Array.from({ length: n + 1 }, (_, i) => { const a = a0 + ((a1 - a0) * i) / n; return [r * Math.cos(a), r * Math.sin(a), 0]; });

function tulip(color: string, h = 1.5): THREE.Group { // the bloom sits at the origin, the stem goes down
  const g = new THREE.Group(), m = std(color, 0.42, { clearcoat: 0.6, sheen: 0.5, sheenColor: new THREE.Color('#ffd0d0') });
  for (let i = 0; i < 6; i++) { const a = (i / 6) * Math.PI * 2, o = i % 2 ? 0.13 : 0.17, p = ball(1, m, 0, 0.36, 0); p.scale.set(0.21, 0.44, 0.1); g.add(rot(G(rot(put(G(p), 0, 0, o), 0.12)), 0, a, 0)); }
  g.add(tube([[0, 0, 0], [0.02, -h / 2, 0.02], [0, -h, 0]], 0.045, green('#4f9a3a')));
  return g;
}
function mimosa(seed: number): THREE.Group {
  const r = rnd(seed), g = new THREE.Group(), y = std('#ffcf2e', 0.7, { sheen: 1, sheenColor: new THREE.Color('#fff2a0') });
  for (let i = 0; i < 16; i++) g.add(ball(0.085 + r() * 0.035, y, (r() - 0.5) * 0.55, r() * 1.0 - 0.2, (r() - 0.5) * 0.4));
  g.add(tube([[0, 0.5, 0], [0, -0.4, 0], [0, -1.2, 0]], 0.03, green('#5d8f45')));
  return g;
}
function moon(R: number, r: number, d: number): THREE.Shape {
  const x = (R * R - r * r + d * d) / (2 * d), y = Math.sqrt(R * R - x * x), t = Math.atan2(y, x), f = Math.atan2(y, x - d);
  const s = new THREE.Shape(); s.absarc(0, 0, R, t, 2 * Math.PI - t, false); s.absarc(d, 0, r, 2 * Math.PI - f, f, true); s.closePath(); return s;
}
function lantern(): THREE.Group {
  const g = G(put(lathe([[0, 0.98], [0.1, 0.9], [0.16, 0.74], [0.4, 0.56], [0.44, 0.48], [0, 0.48]], gold(0.24)), 0, 0), put(ringOf(0.11, 0.03), 0, 1.06, 0));
  g.add(lathe([[0.36, 0.46], [0.5, 0.1], [0.36, -0.34]], std('#ffcf73', 0.2, { transparent: true, opacity: 0.86, emissive: new THREE.Color('#ff9d2e'), emissiveIntensity: 0.75, side: THREE.DoubleSide }), 6), put(cyl(0.44, 0.34, 0.12, gold(0.24)), 0, -0.4), put(cyl(0.2, 0.3, 0.12, gold(0.24)), 0, -0.52));
  for (let i = 0; i < 6; i++) { const a = (i / 6) * Math.PI * 2 ; g.add(tube([[0.37 * Math.sin(a), 0.47, 0.37 * Math.cos(a)], [0.51 * Math.sin(a), 0.1, 0.51 * Math.cos(a)], [0.37 * Math.sin(a), -0.35, 0.37 * Math.cos(a)]], 0.028, gold())); }
  return g;
}
function candleStick(c: string): THREE.Group { const f = scale(flame(), 0.26); f.position.set(0, 0.66, 0); return G(put(cyl(0.085, 0.09, 1.0, std(c, 0.45)), 0, 0), f); }
function carnation(): THREE.Group { // the head faces up (+y)
  const g = new THREE.Group(), m = [std('#c4122f', 0.6, { sheen: 1, sheenColor: new THREE.Color('#ff6a7a') }), std('#a50d27', 0.62, { sheen: 1, sheenColor: new THREE.Color('#ff5468') })];
  const petal = (w: number, h: number) => { const s = new THREE.Shape(); s.moveTo(-0.05, 0); s.quadraticCurveTo(-w * 0.6, h * 0.45, -w, h * 0.8); const n = 7; for (let i = 0; i <= n * 2; i++) { const a = -1 + i / n; s.lineTo(a * w, h * (1 - 0.2 * a * a) + (i % 2 ? 0.075 : -0.02)); } s.quadraticCurveTo(w * 0.6, h * 0.45, 0.05, 0); return s; };
  [[11, 0.36, 0.95, 1.18], [10, 0.33, 0.9, 0.85], [9, 0.3, 0.84, 0.55], [7, 0.25, 0.8, 0.28], [5, 0.2, 0.76, 0.1]].forEach(([n, w, h, tilt], l) => { for (let i = 0; i < n; i++) g.add(rot(G(rot(mesh(slab(petal(w, h), 0.02, 0.01, 1, 6), m[(i + l) % 2]), tilt + 0.09 * Math.sin(i * 2.7), 0, 0.1 * Math.sin(i * 1.9))), 0, (i / n) * Math.PI * 2 + l * 0.4, 0)); });
  g.add(put(lathe([[0.05, -0.62], [0.17, -0.5], [0.2, -0.1], [0.26, 0.08], [0, 0.1]], green('#4b7a3f')), 0, 0), tube([[0, -0.55, 0], [0.05, -1.5, 0.03], [-0.02, -2.9, 0]], 0.05, green('#4b7a3f')));
  for (const [y, s] of [[-1.35, 1], [-2.0, -1]]) g.add(tube([[0, y, 0], [s * 0.26, y + 0.36, 0.05], [s * 0.42, y + 0.8, 0.1]], 0.03, green('#5a8a4a')));
  return g;
}
/** The state flag, 1:2, waving. */
function flag(pole = 3.3): THREE.Group {
  const c = document.createElement('canvas'); c.width = 1536; c.height = 768; const x = c.getContext('2d')!;
  ['#0092bc', '#e4002b', '#00ae65'].forEach((k, i) => { x.fillStyle = k; x.fillRect(0, i * 256, 1536, 257); });
  x.fillStyle = '#fff'; x.beginPath(); x.arc(742, 384, 115, 0, 7); x.fill(); x.fillStyle = '#e4002b'; x.beginPath(); x.arc(765, 384, 96, 0, 7); x.fill();
  x.fillStyle = '#fff'; x.beginPath(); for (let i = 0; i < 16; i++) { const a = (i * Math.PI) / 8, r = i % 2 ? 36 : 64; x.lineTo(848 + r * Math.cos(a), 384 + r * Math.sin(a)); } x.fill();
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const geo = new THREE.PlaneGeometry(2.9, 1.45, 90, 30), p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) { const u = p.getX(i) / 2.9 + 0.5, v = p.getY(i); p.setZ(i, 0.2 * Math.sin(u * 8.2 + v * 0.7) * Math.min(1, u * 2.4)); p.setY(i, v - 0.1 * u * u + 0.05 * Math.sin(u * 7)); }
  geo.computeVertexNormals();
  const cloth = new THREE.Mesh(geo, new THREE.MeshPhysicalMaterial({ map: t, side: THREE.DoubleSide, roughness: 0.55, sheen: 0.5, envMapIntensity: 0.6 }));
  return G(put(cloth as THREE.Mesh, 1.45, pole / 2 - 0.86, 0), put(cyl(0.055, 0.06, pole, gold(0.24)), -0.03, 0), put(ball(0.12, gold()), -0.03, pole / 2 + 0.08, 0));
}
function house(w: number, h: number, d: number, wall: THREE.Material, roof: THREE.Material): THREE.Group {
  const g = G(put(box(w, h, d, wall, 0.05, 0.03), 0, h / 2, 0)), k = d + 0.24;
  const r = mesh(slab(shape([[-w / 2 - 0.16, 0], [w / 2 + 0.16, 0], [0, w * 0.52]]), k, 0.04, 2), roof, 0, h, -k / 2);
  return G(g, r);
}
function gearShape(n: number, r: number, t: number): THREE.Shape {
  const s = new THREE.Shape(), w = Math.PI / n;
  for (let i = 0; i < n; i++) { const a = i * 2 * w; ([[a - w * 0.62, r], [a - w * 0.36, r + t], [a + w * 0.36, r + t], [a + w * 0.62, r]] as const).forEach(([q, R], j) => (i || j ? s.lineTo(R * Math.cos(q), R * Math.sin(q)) : s.moveTo(R * Math.cos(q), R * Math.sin(q)))); }
  s.closePath(); const h = new THREE.Path(); h.absarc(0, 0, r * 0.3, 0, Math.PI * 2, true); s.holes.push(h); return s;
}
const gear = (n: number, r: number, m: THREE.Material, trim: THREE.Material) => G(mesh(slab(gearShape(n, r, 0.24), 0.34, 0.06, 3), m), put(ringOf(r * 0.66, 0.05, trim), 0, 0, 0.42), put(ringOf(r * 0.33, 0.06, trim), 0, 0, 0.42));
const arrowHead = (m: THREE.Material, k = 0.3) => mesh(new THREE.ConeGeometry(k, k * 1.7, 36), m);
function envelope(m: THREE.Material, flap: THREE.Material): THREE.Group {
  return G(box(2.1, 1.4, 0.14, m, 0.1, 0.04), mesh(slab(shape([[-1.02, 0.67], [0, -0.14], [1.02, 0.67]]), 0.05, 0.02, 2), flap, 0, 0, 0.07), put(seal(0.27), 0, -0.14, 0.09));
}
function bubble(w: number, h: number, m: THREE.Material, side: 1 | -1): THREE.Group {
  return G(mesh(slab(rr(w, h, 0.32), 0.3, 0.1, 5), m), mesh(slab(shape([[side * w * 0.1, -h / 2 + 0.1], [side * w * 0.42, -h / 2 + 0.1], [side * w * 0.44, -h / 2 - 0.42]]), 0.26, 0.06, 3), m));
}
const card = (n: string, m: THREE.Material, col: string) => G(box(1.5, 1.15, 0.16, m, 0.18, 0.05), put(print(n, 1.3, 0.9, col, SERIF, 0.82), 0, 0, 0.1));

export const ART: Record<string, () => THREE.Group> = {
  calendar31: () => calendar('MART', '31', 'gün'),
  calendarQ: () => calendar('İMTAHAN', '?', 'tarix'),
  bouquet: () => {
    const g = new THREE.Group(), cs = ['#c4122f', '#f6b8c0', '#fff4ea', '#c4122f', '#f29aa8', '#c4122f', '#fff4ea', '#f6b8c0'];
    ([[0, 0.95, 0.3, 0], [-0.52, 0.78, 0.2, 0.3], [0.54, 0.76, 0.2, -0.3], [-0.98, 0.42, 0, 0.58], [1.0, 0.4, 0, -0.58], [-0.28, 1.24, -0.35, 0.14], [0.36, 1.22, -0.35, -0.16], [0.02, 0.4, 0.62, 0]] as const).forEach(([x, y, z, r], i) => g.add(rot(put(tulip(cs[i], 1.1), x, y, z), z * 0.35, i, r)));
    ([[-0.75, 0.75, 0.28, 0.42, 3], [0.8, 0.72, 0.28, -0.42, 5], [0.02, 1.5, -0.5, 0, 9], [0.3, 0.55, 0.62, -0.1, 11], [-0.34, 0.5, 0.62, 0.1, 13]] as const).forEach(([x, y, z, r, s]) => g.add(rot(put(mimosa(s), x, y, z), 0, 0, r)));
    for (const [x, r] of [[-1.05, 0.8], [1.05, -0.8], [-0.55, 0.4], [0.6, -0.42]] as const) { const l = ball(1, green('#4c8f3b'), x, 0.3, -0.12); l.scale.set(0.13, 0.62, 0.04); g.add(rot(l, 0, 0, r)); }
    const wrap = lathe([[0.2, -1.7], [0.24, -0.95], [0.62, -0.35], [1.1, 0.36]], std('#fff3e0', 0.6, { side: THREE.DoubleSide }), 9);
    g.add(wrap, put(cyl(0.3, 0.27, 0.2, wine()), 0, -0.92));
    for (const s of [1, -1]) g.add(tube([[0, -0.92, 0.28], [s * 0.34, -0.66, 0.42], [s * 0.62, -0.86, 0.36], [s * 0.32, -1.0, 0.4], [0, -0.92, 0.3]], 0.065, wine()), tube([[s * 0.04, -0.95, 0.3], [s * 0.2, -1.3, 0.42], [s * 0.3, -1.66, 0.36]], 0.05, wine()));
    return G(put(scale(g, 0.94), 0, -0.3, 0));
  },
  crescent: () => {
    const g = G(rot(mesh(slab(moon(1.42, 1.18, 0.52), 0.3, 0.1, 5, 90), gold(0.2)), 0, 0, 0.42));
    g.add(put(star8(0.44, 0.18), 0.52, 0.5, 0.02), tube([[1.12, 1.02, 0.15], [1.12, 0.66, 0.15], [1.12, 0.34, 0.15]], 0.018, gold()), put(scale(lantern(), 0.92), 1.12, -0.7, 0.2));
    return put(G(g), -0.2, 0, 0);
  },
  semeni: () => {
    const r = rnd(41), g = G(lathe([[0, -0.16], [1.0, -0.14], [1.6, 0.1], [1.66, 0.16], [1.58, 0.17], [1.0, -0.04], [0, -0.05]], gold(0.24), 96));
    const ms = ['#4c9a2b', '#5fae36', '#3f8527', '#74bd45'].map((c) => green(c));
    for (let i = 0; i < 330; i++) { const a = r() * Math.PI * 2, d = 0.72 * Math.sqrt(r()), h = 1.05 + r() * 0.42, b = mesh(new THREE.ConeGeometry(0.032, h, 5), ms[i % 4]); b.position.set(d * Math.cos(a), h / 2, d * Math.sin(a)); b.rotation.set(Math.sin(a) * d * 0.32, 0, -Math.cos(a) * d * 0.32); g.add(b); }
    g.add(put(cyl(0.86, 0.82, 0.24, std('#c4122f', 0.4, { sheen: 1 })), 0, 0.48, 0));
    for (const s of [1, -1]) g.add(tube([[0, 0.48, 0.86], [s * 0.3, 0.72, 0.98], [s * 0.52, 0.5, 0.94], [s * 0.26, 0.4, 0.96], [0, 0.48, 0.88]], 0.06, std('#c4122f', 0.4)));
    const egg = (c: string, x: number, z: number, k = 1) => { const e = ball(0.26 * k, std(c, 0.25, { clearcoat: 1 }), x, 0.26, z); e.scale.set(1, 1.28, 1); const o = G(e); o.add(put(rot(mesh(new THREE.TorusGeometry(0.262 * k, 0.022, 10, 48), gold()), Math.PI / 2), x, 0.27, z)); return o; };
    g.add(egg('#c4122f', -0.82, 1.0), egg('#0f86b4', 0.02, 1.26, 0.96), egg('#e8a21c', 0.84, 0.98), egg('#2f8f4a', 1.28, 0.36, 0.95), egg('#7a2a86', -1.26, 0.38, 0.95));
    for (const [x, z, c] of [[-1.12, -0.5, '#fff6e4'], [1.14, -0.5, '#fff6e4']] as const) g.add(put(candleStick(c), x, 0.62, z));
    return put(G(scale(g, 0.98)), 0, -0.75, 0);
  },
  carnations: () => G(rot(put(scale(carnation(), 0.92), -0.2, 0.86, 0), 0.32, 0, 0.42), rot(put(scale(carnation(), 0.86), 0.72, 0.6, 0.2), 0.42, 0.6, -0.12)),
  flag: () => put(G(flag()), -1.35, -0.05, 0),
  scroll: () => {
    const roll = () => G(rot(cyl(0.24, 0.24, 2.3, paper()), 0, 0, Math.PI / 2), put(rot(cyl(0.13, 0.13, 2.7, wood()), 0, 0, Math.PI / 2), 0, 0, 0), ball(0.19, gold(), -1.42), ball(0.19, gold(), 1.42));
    const g = G(box(2.14, 2.3, 0.06, paper(), 0.03, 0.015), put(roll(), 0, 1.22, 0.06), put(roll(), 0, -1.22, 0.06), put(star8(0.26, 0.05), 0, 0.68, 0.04), put(lines(4, 1.5, 0.23, std('#c9b79c', 0.7), 0.03), 0, 0.22, 0));
    g.add(put(seal(0.36), 0.62, -0.74, 0.05), mesh(slab(shape([[0.44, -0.8], [0.62, -0.8], [0.5, -1.5], [0.4, -1.36], [0.28, -1.44]]), 0.03, 0.01, 1), wine(), 0, 0, 0.3), mesh(slab(shape([[0.64, -0.8], [0.8, -0.8], [0.96, -1.44], [0.82, -1.36], [0.74, -1.5]]), 0.03, 0.01, 1), wine(), 0, 0, 0.3));
    return G(rot(g, 0, 0, 0.07));
  },
  dome: () => {
    const g = G(put(lathe([[0, -0.2], [1.34, -0.2], [1.4, -0.1], [1.34, 0.04], [1.18, 0.1], [0, 0.1]], wood()), 0, -1.35), put(rot(mesh(new THREE.TorusGeometry(1.14, 0.05, 12, 90), gold()), Math.PI / 2), 0, -1.24, 0));
    g.add(put(scale(pawn(wine()), 1.04), 0, -0.2, 0), put(star8(0.2, 0.08), 0, 0.02, 0.62));
    g.add(put(lathe([[1.1, 0], [1.1, 1.3], [1.02, 1.8], [0.78, 2.22], [0.4, 2.46], [0, 2.54]], glass('#fff6ea', 0.2)), 0, -1.22, 0), ball(0.14, gold(), 0, 1.42, 0));
    return g;
  },
  gavelShield: () => { const g = G(scale(OLD.shield(), 1.02)); g.children[0].children.length; return G(put(g, 0, 0.12, -0.3), put(rot(scale(gavel(), 0.82), 0.1, 0.35, 0.98), -0.2, -0.32, 0.62)); },
  town: () => {
    const g = G(put(cyl(1.72, 1.78, 0.18, green('#5b9a45')), 0, -1.1), put(rot(mesh(new THREE.TorusGeometry(1.74, 0.05, 12, 90), gold()), Math.PI / 2), 0, -1.02, 0));
    const win = (x: number, y: number, z: number) => put(box(0.17, 0.22, 0.03, std('#ffe2a0', 0.3, { emissive: new THREE.Color('#ffc65a'), emissiveIntensity: 0.4 }), 0.03, 0.01), x, y, z);
    g.add(put(house(0.86, 0.9, 0.8, paper(), wine()), -0.78, -1.0, 0.42), put(house(1.02, 1.5, 0.86, std('#f0dcb4', 0.6), wine()), 0.24, -1.0, -0.4), put(house(0.78, 0.76, 0.74, paper(), wine()), 0.98, -1.0, 0.56));
    g.add(win(-0.96, -0.5, 0.85), win(-0.6, -0.5, 0.85), win(0.02, 0.05, 0.06), win(0.46, 0.05, 0.06), win(0.02, -0.4, 0.06), win(0.46, -0.4, 0.06), win(0.98, -0.56, 0.96));
    for (const [x, z, k] of [[-0.1, 0.98, 1], [-1.36, -0.2, 0.85], [1.42, -0.12, 0.8]] as const) g.add(put(cyl(0.05, 0.06, 0.4, wood()), x, -0.85, z), ball(0.26 * k, green('#3f8a34'), x, -0.5, z), ball(0.19 * k, green('#57a546'), x + 0.06, -0.26, z));
    return put(G(g), 0, 0.12, 0);
  },
  team: () => {
    const g = G(put(cyl(1.6, 1.68, 0.2, deep()), 0, -0.98), put(rot(mesh(new THREE.TorusGeometry(1.62, 0.055, 12, 90), gold()), Math.PI / 2), 0, -0.88, 0), put(rot(star8(0.62, 0.14), -Math.PI / 2, 0, 0), 0, -0.86, 0));
    for (let i = 0; i < 6; i++) { const a = (i / 6) * Math.PI * 2 + 0.5; g.add(put(scale(i % 2 ? pawn(gold(0.26), wine()) : pawn(wine()), 0.8), 1.16 * Math.sin(a), -0.08, 1.16 * Math.cos(a))); }
    return put(G(g), 0, 0.12, 0);
  },
  cuffs: () => {
    const s = silver(0.18), ringArc = (a: number) => mesh(new THREE.TorusGeometry(0.72, 0.13, 18, 90, a), s);
    const cuff = (open: boolean) => { const g = G(open ? rot(ringArc(Math.PI * 1.42), 0, 0, 0.9) : ringArc(Math.PI * 2), put(box(0.62, 0.5, 0.34, s, 0.1, 0.05), 0, -0.76, 0)); g.add(put(G(disc(0.08, 0.05, std('#17050a', 0.5), 0)), 0, -0.76, 0.18)); return g; };
    const link = (x: number, y: number, z: number, r: number) => rot(put(ringOf(0.17, 0.05, gold()), x, y, 0), r, 0, z);
    return G(rot(put(cuff(false), -0.82, 0.42, 0), 0, 0, 0.42), rot(put(cuff(true), 0.92, -0.06, 0.1), 0, 0, -0.4), link(-0.42, -0.62, 0.4, 0.2), link(-0.16, -0.78, 0.1, 1.2), link(0.12, -0.88, 0, 0.2), link(0.36, -0.94, -0.2, 1.2));
  },
  contract: () => {
    const g = G(rot(put(sheet(2.0, 2.6), -0.32, 0.1, -0.2), 0, 0, 0.14), rot(put(sheet(2.0, 2.6), 0.1, 0, 0), 0, 0, -0.05));
    g.add(tube([[-0.42, -0.86, 0.1], [-0.26, -0.6, 0.1], [-0.2, -0.92, 0.1], [0, -0.68, 0.1], [0.06, -0.9, 0.1], [0.3, -0.74, 0.1], [0.52, -0.82, 0.1]], 0.026, wine()), rot(put(pen(), 1.0, 0.02, 0.5), 0.25, 0, -0.62));
    return G(put(g, -0.1, 0, 0));
  },
  megaphone: () => {
    const horn = G(lathe([[0.24, 0], [0.3, 0.4], [0.52, 1.1], [1.02, 1.9], [1.0, 1.94], [0.46, 1.12], [0.22, 0.4]], wine()), put(lathe([[1.0, -0.06], [1.08, 0], [1.02, 0.07]], gold()), 0, 1.92), put(cyl(0.26, 0.26, 0.5, gold(0.24)), 0, -0.14), put(cyl(0.2, 0.24, 0.3, std('#2a0a12', 0.4)), 0, -0.52));
    const g = G(rot(horn, 0, 0, -Math.PI / 2 + 0.3), rot(put(box(0.24, 0.92, 0.3, leather('#4a0817'), 0.1, 0.05), 0.08, -0.62, 0), 0, 0, 0.12));
    [0.5, 0.86].forEach((r, i) => g.add(rot(put(tube(arcPts(r, -0.6, 0.6), 0.055 - i * 0.006, gold()), 1.62, 0.52, 0), 0, 0, 0.3)));
    return put(G(scale(g, 0.98)), -0.8, -0.1, 0);
  },
  voteCard: () => {
    const g = G(box(2.2, 2.9, 0.1, paper(), 0.1, 0.03), put(box(2.2, 0.56, 0.05, wine(), 0.1, 0.015), 0, 1.16, 0.05), put(print('BÜLLETEN', 1.7, 0.34, '#f6dc9c', SANS, 0.7), 0, 1.16, 0.085));
    [0.46, -0.24, -0.94].forEach((y, i) => { g.add(put(box(0.42, 0.42, 0.05, i === 1 ? gold() : std('#e8dcc4', 0.6), 0.08, 0.015), -0.68, y, 0.07), put(lines(2, 1.05, 0.18, std('#cbb99e', 0.7), 0, 0.09, 0, 0.7), 0.26, y, 0.07)); });
    g.add(put(scale(mesh(slab(tick(), 0.18, 0.06, 3), wine()), 0.46), -0.66, -0.22, 0.12));
    return G(rot(g, 0, 0, 0.08), rot(put(scale(pen(), 0.95), 1.06, -0.1, 0.55), 0.2, 0, -0.5));
  },
  letters: () => G(rot(put(envelope(satin(), gold(0.4)), 0.5, 0.86, -0.3), 0, 0, -0.16), rot(put(envelope(wine(), leather('#6b0c22')), -0.46, 0.14, 0), 0, 0, 0.14), rot(put(envelope(paper(), std('#f0e3c8', 0.6)), 0.24, -0.72, 0.3), 0, 0, -0.06)),
  caseTulip: () => { const g = G(put(scale(OLD.briefcase(), 0.88), 0, -0.6, 0)); [[-0.42, 1.3, 0.2, '#c4122f'], [0.05, 1.5, 0, '#f6b8c0'], [0.5, 1.26, -0.22, '#c4122f']].forEach(([x, y, r, c], i) => g.add(rot(put(scale(tulip(c as string, 1.7), 0.98), x as number, y as number, -0.42), 0, i, r as number))); return put(G(g), 0, -0.3, 0); },
  capitolLock: () => put(G(put(scale(OLD.capitol(), 0.98), -0.12, 0.12, -0.2), put(scale(OLD.padlock(), 0.5), 0.92, -0.86, 0.75)), 0, -0.18, 0),
  compass: () => {
    const g = G(mesh(slab(circle(1.4), 0.36, 0.12, 6, 96), gold(0.24)), disc(1.2, 0.08, paper(), 0.3), put(ringOf(1.2, 0.05, wine()), 0, 0, 0.4), put(ringOf(0.2, 0.06), 0, 1.6, 0.18));
    for (let i = 0; i < 24; i++) { const a = (i / 24) * Math.PI * 2, b = i % 6 === 0; g.add(rot(put(box(b ? 0.07 : 0.035, b ? 0.24 : 0.12, 0.03, b ? wine() : std('#b9a488', 0.6), 0.01, 0.005), (b ? 0.98 : 1.04) * Math.sin(a), (b ? 0.98 : 1.04) * Math.cos(a), 0.41), 0, 0, -a)); }
    const n = G(mesh(slab(shape([[-0.17, 0], [0.17, 0], [0, 0.86]]), 0.08, 0.02, 2), std('#c4122f', 0.3)), mesh(slab(shape([[-0.17, 0], [0.17, 0], [0, -0.86]]), 0.08, 0.02, 2), silver()));
    g.add(rot(put(n, 0, 0, 0.44), 0, 0, -0.62), disc(0.12, 0.08, gold(), 0.5, 0.03));
    return put(G(g), 0, -0.14, 0);
  },
  oath: () => put(G(rot(put(scale(OLD.constitution(), 0.9), -0.35, -0.24, 0.35), 0, 0.12, 0.05), put(scale(flag(3.6), 0.72), 0.62, 0.42, -0.5), put(cyl(0.42, 0.5, 0.14, gold(0.24)), 0.6, -0.98, -0.5)), -0.55, 0, 0),
  gears: () => G(rot(put(gear(12, 0.92, wine(), gold()), -0.72, 0.5, 0), 0, 0, 0.1), rot(put(gear(9, 0.66, satin(), wine()), 0.94, -0.62, 0.06), 0, 0, 0.32)),
  chair: () => {
    const w = wine(), g = G(put(box(1.7, 1.9, 0.34, gold(0.28), 0.42, 0.08), 0, 0.62, -0.55), put(box(1.48, 1.68, 0.3, w, 0.36, 0.08), 0, 0.62, -0.4), put(box(1.76, 0.34, 1.5, w, 0.14, 0.08), 0, -0.42, 0.16), put(box(1.84, 0.14, 1.58, gold(0.28), 0.06, 0.04), 0, -0.64, 0.16));
    for (const s of [1, -1]) { g.add(put(box(0.24, 0.2, 1.4, w, 0.08, 0.05), s * 0.98, 0.14, 0.2), put(box(0.16, 0.66, 0.16, gold(), 0.05, 0.03), s * 0.98, -0.24, 0.72)); for (const z of [-0.45, 0.78]) g.add(put(lathe([[0, -0.72], [0.07, -0.72], [0.1, -0.5], [0.08, -0.2], [0.13, 0]], gold()), s * 0.76, -0.68, z)); }
    g.add(put(star8(0.36, 0.1), 0, 0.82, -0.2));
    return put(G(g), 0, 0.05, 0);
  },
  officebox: () => {
    const c = std('#c98f4e', 0.75, { clearcoat: 0 }), g = G(put(box(2.3, 1.3, 0.08, c, 0.02, 0.01), 0, -0.7, 0.72), put(box(2.3, 1.3, 0.08, c, 0.02, 0.01), 0, -0.7, -0.72), put(box(0.08, 1.3, 1.5, c, 0.02, 0.01), -1.13, -0.7, 0), put(box(0.08, 1.3, 1.5, c, 0.02, 0.01), 1.13, -0.7, 0), put(box(2.3, 0.08, 1.5, c, 0.02, 0.01), 0, -1.32, 0));
    g.add(put(box(0.7, 0.2, 0.05, std('#8d5a28', 0.8), 0.09, 0.01), 0, -0.45, 0.77), rot(put(sheet(1.2, 1.7), -0.2, 0.1, -0.3), 0, 0, 0.1), rot(put(box(0.9, 1.2, 0.08, gold(), 0.04, 0.02), -0.72, 0.2, 0.12), -0.1, 0.2, 0.18), rot(put(box(0.74, 1.04, 0.04, wine(), 0.03, 0.01), -0.72, 0.2, 0.18), -0.1, 0.2, 0.18));
    g.add(put(lathe([[0, -0.4], [0.26, -0.4], [0.36, 0.1], [0, 0.1]], wine()), 0.62, 0.1, 0.1));
    for (let i = 0; i < 9; i++) { const l = ball(1, green(i % 2 ? '#4c9a2b' : '#3f8527'), 0, 0.44, 0); l.scale.set(0.12, 0.46, 0.05); g.add(put(rot(G(rot(G(l), 0.12 + (i % 3) * 0.26)), 0, i * 0.7, 0), 0.62, 0.16, 0.1)); }
    return put(G(scale(g, 1.05)), 0, 0.22, 0);
  },
  act: () => {
    const g = G(sheet(2.2, 2.9), put(G(ringOf(0.44, 0.035, wine()), ringOf(0.35, 0.018, wine()), scale(mesh(facetStar(8, 0.24, 0.56, 0.03, 0.015), wine()), 1)), 0.46, -0.9, 0.06));
    g.add(tube([[-0.72, 1.2, 0.09], [-0.72, 1.68, 0.09], [-0.52, 1.68, 0.09], [-0.52, 0.98, 0.09], [-0.82, 0.98, 0.09], [-0.82, 1.6, 0.09]], 0.032, silver()), put(lines(2, 0.8, 0.16, std('#8b0a26', 0.6), 0), -0.5, -0.84, 0.05));
    return G(rot(g, 0, 0, -0.07));
  },
  columns: () => {
    const col = (x: number, z: number) => put(G(lathe([[0, -0.86], [0.26, -0.86], [0.26, -0.76], [0.19, -0.7], [0.17, 0.62], [0.27, 0.74], [0.27, 0.84], [0, 0.84]], paper())), x, -0.1, z);
    const g = G(put(box(3.1, 0.18, 1.3, gold(0.28), 0.05, 0.03), 0, -1.12), put(box(2.8, 0.16, 1.1, wine(), 0.05, 0.03), 0, -1.0), col(-1.08, 0.2), col(-0.36, 0.2), col(0.36, 0.2), col(1.08, 0.2), put(box(2.8, 0.2, 1.1, gold(0.28), 0.05, 0.03), 0, 0.84));
    g.add(mesh(slab(shape([[-1.5, 0], [1.5, 0], [0, 0.82]]), 0.9, 0.06, 3), wine(), 0, 0.96, -0.45), put(star8(0.24, 0.08), 0, 1.24, 0.5));
    return put(G(g), 0, -0.12, 0);
  },
  whistle: () => {
    const s = circle(0.86), g = G(mesh(slab(s, 0.8, 0.1, 6, 80), gold(0.2), -0.5, -0.2, -0.4), put(box(1.75, 0.6, 0.86, gold(0.2), 0.08, 0.08), 0.62, 0.36, 0), put(box(0.36, 0.1, 0.6, std('#2a0a12', 0.5), 0.03, 0.01), -0.1, 0.66, 0), put(box(0.3, 0.5, 0.74, std('#2a0a12', 0.5), 0.05, 0.02), 1.4, 0.36, 0));
    g.add(put(disc(0.6, 0.05, wine(), 0), -0.5, -0.2, 0.5), put(star8(0.4, 0.1), -0.5, -0.2, 0.54), put(ringOf(0.2, 0.05, silver()), -1.4, 0.44, 0), tube([[-1.5, 0.56, 0], [-1.66, 1.2, 0.2], [-0.9, 1.62, 0.3], [0.2, 1.42, 0.1], [0.9, 1.7, -0.1]], 0.06, mat.enamel('#8b0a26')));
    return put(G(rot(g, 0, 0, 0.1)), 0, -0.18, 0);
  },
  calClock: () => G(put(scale(calendar('MÜDDƏT', '?', 'gün'), 0.95), -0.32, 0.22, 0), put(scale(APP.clock(), 0.56), 0.9, -0.82, 0.62)),
  umbrella: () => {
    const g = new THREE.Group(), R = 1.58;
    for (let i = 0; i < 8; i++) { const a = i * (Math.PI / 4), m = i % 2 ? std('#f4e6c6', 0.5, { side: THREE.DoubleSide }) : std('#8b0a26', 0.42, { side: THREE.DoubleSide, clearcoat: 0.5 }); const s = mesh(new THREE.SphereGeometry(R, 14, 26, a, Math.PI / 4, 0, Math.PI / 2.35), m); s.scale.y = 0.82; g.add(s); g.add(tube(Array.from({ length: 13 }, (_, k) => { const t = (k / 12) * (Math.PI / 2.35); return [-R * 1.004 * Math.cos(a) * Math.sin(t), R * 0.823 * Math.cos(t), R * 1.004 * Math.sin(a) * Math.sin(t)] as P3; }), 0.024, gold())); }
    g.add(put(cyl(0.05, 0.05, 2.5, silver()), 0, 0.1), ball(0.1, gold(), 0, 1.42, 0), tube([[0, -1.1, 0], [0, -1.62, 0], [0.18, -1.86, 0], [0.42, -1.8, 0], [0.5, -1.56, 0]], 0.09, wood()));
    return put(G(rot(g, 0, 0, 0.2)), 0, 0.16, 0);
  },
  bubbles: () => G(put(G(bubble(2.0, 1.45, wine(), -1), put(print('?', 1.0, 1.2, '#f4d68c', SERIF, 0.95), 0, 0, 0.42)), -0.58, 0.66, -0.2), put(G(bubble(1.9, 1.35, satin(), 1), put(scale(mesh(slab(tick(), 0.16, 0.05, 3), wine()), 0.86), 0, -0.02, 0.4)), 0.64, -0.62, 0.3)),
  houseLock: () => {
    const g = G(put(house(2.2, 1.6, 1.3, paper(), wine()), 0, -1.4, 0), put(box(0.72, 1.1, 0.08, wine(), 0.1, 0.02), 0, -0.82, 0.68), put(box(0.32, 0.6, 0.3, wine(), 0.03, 0.02), 0.72, 1.0, -0.2));
    g.add(put(G(disc(0.13, 0.05, gold(), 0), mesh(slab(shape([[-0.06, 0], [0.06, 0], [0.1, -0.32], [-0.1, -0.32]]), 0.05, 0.015, 2), gold(), 0, -0.04, 0)), 0, -0.7, 0.73), put(ringOf(0.22, 0.045), 0, 0.56, 0.78), put(disc(0.2, 0.03, std('#ffe2a0', 0.3, { emissive: new THREE.Color('#ffc65a'), emissiveIntensity: 0.5 }), 0), 0, 0.56, 0.75));
    for (const x of [-0.74, 0.74]) g.add(put(box(0.42, 0.5, 0.05, gold(0.3), 0.04, 0.015), x, -0.62, 0.66), put(box(0.32, 0.4, 0.05, std('#ffe2a0', 0.3, { emissive: new THREE.Color('#ffc65a'), emissiveIntensity: 0.4 }), 0.03, 0.01), x, -0.62, 0.69));
    return put(G(g), 0, 0.06, 0);
  },
  numbersMart: () => G(rot(put(card('16', satin(), '#5d0a1d'), -0.75, 0.95, 0), 0, 0, 0.08), rot(put(card('126', paper(), '#7a0a22'), 0.85, 0.8, -0.1), 0, 0, -0.1), rot(put(card('20', wine(), '#f4d68c'), -0.8, -0.42, 0.1), 0, 0, -0.05), rot(put(card('7', paper(), '#7a0a22'), 0.8, -0.55, 0.12), 0, 0, 0.07), rot(put(card('83', wine(), '#f4d68c'), 0, 0.18, 0.4), 0, 0, 0)),
  marker: () => {
    const g = G(box(2.3, 2.7, 0.08, paper(), 0.1, 0.02)); const ln = std('#cbb99e', 0.7);
    [0.98, 0.7, 0.1, -0.18, -0.78, -1.02].forEach((y, i) => g.add(put(box(i % 2 ? 1.2 : 1.7, 0.08, 0.03, ln, 0.03, 0.005), i % 2 ? -0.25 : 0, y, 0.05)));
    g.add(put(box(1.0, 0.24, 0.03, std('#f3bd45', 0.4), 0.05, 0.005), -0.35, 0.98, 0.04), put(box(1.2, 0.06, 0.03, std('#8b0a26', 0.4), 0.02, 0.005), 0.1, -0.02, 0.06), put(box(0.8, 0.12, 0.05, std('#d21f3c', 0.35), 0.05, 0.005), -0.45, -0.78, 0.07));
    const p = G(put(cyl(0.24, 0.24, 1.5, std('#f3bd45', 0.35)), 0, 0.9), put(cyl(0.25, 0.25, 0.34, wine()), 0, 0.12), put(cyl(0.2, 0.12, 0.3, std('#2a0a12', 0.5)), 0, -0.18), put(box(0.14, 0.26, 0.1, std('#ffdf6b', 0.6), 0.02, 0.01), 0, -0.42), put(cyl(0.25, 0.25, 0.16, wine()), 0, 1.7));
    return put(G(rot(put(g, -0.2, 0, -0.2), 0, 0, 0.08), rot(put(p, 0.46, 0.62, 0.5), 0.25, 0, -0.72)), 0, -0.3, 0);
  },
  stopwatch: () => {
    const g = G(mesh(slab(circle(1.3), 0.36, 0.12, 6, 96), gold(0.22)), disc(1.12, 0.08, paper(), 0.3), put(box(0.3, 0.34, 0.3, gold(), 0.06, 0.04), 0, 1.5, 0.18), put(box(0.56, 0.2, 0.36, wine(), 0.08, 0.04), 0, 1.72, 0.18), rot(put(box(0.24, 0.3, 0.26, gold(), 0.06, 0.04), 1.02, 1.08, 0.18), 0, 0, -0.76));
    for (let i = 0; i < 12; i++) { const a = (i / 12) * Math.PI * 2; g.add(rot(put(box(0.05, 0.16, 0.03, wine(), 0.01, 0.005), 0.96 * Math.sin(a), 0.96 * Math.cos(a), 0.41), 0, 0, -a)); }
    const w = new THREE.Shape(); w.moveTo(0, 0); w.absarc(0, 0, 0.8, Math.PI / 2, 0, true); w.closePath();
    g.add(mesh(slab(w, 0.04, 0.01, 1, 40), std('#c4122f', 0.35), 0, 0, 0.39), put(print('15', 0.7, 0.5, '#7a0a22', SERIF, 0.95), -0.24, -0.36, 0.42), rot(put(mesh(slab(shape([[-0.045, -0.2], [0.045, -0.2], [0.02, 0.86], [-0.02, 0.86]]), 0.06, 0.015, 2), std('#2a0a12', 0.3)), 0, 0, 0.45), 0, 0, -Math.PI / 2), disc(0.11, 0.08, gold(), 0.5, 0.03));
    return put(G(g), 0, -0.18, 0);
  },
  starReturn: () => { const a0 = 0.7, a1 = a0 + Math.PI * 1.62, r = 1.42, h = arrowHead(wine(), 0.3); h.position.set(r * Math.cos(a1), r * Math.sin(a1), 0); h.rotation.z = a1; return G(scale(APP.star(), 0.86), tube(arcPts(r, a0, a1, 60), 0.13, wine()), h); },
  boomerang: () => {
    const s = new THREE.Shape(); s.moveTo(-1.42, -1.02); s.quadraticCurveTo(-1.6, -0.62, -1.2, -0.42); s.quadraticCurveTo(0.1, 0.1, 0.46, 1.22); s.quadraticCurveTo(0.72, 1.62, 1.12, 1.28); s.quadraticCurveTo(1.0, -0.6, -1.42, -1.02);
    const g = G(mesh(slab(s, 0.22, 0.12, 6, 40), wood('#8b1a24')), rot(put(box(0.14, 0.72, 0.52, gold(), 0.05, 0.03), -0.86, -0.56, 0.11), 0, 0, 0.32), rot(put(box(0.14, 0.76, 0.52, gold(), 0.05, 0.03), 0.8, 0.78, 0.11), 0, 0, -1.28), put(star8(0.27, 0.1), 0.24, -0.02, 0.32));
    [1.5, 1.78].forEach((r, i) => g.add(put(tube(arcPts(r, -0.95 + i * 0.12, 0.1 - i * 0.1), 0.045, gold()), -0.2, -0.1, 0)));
    return put(G(g), -0.1, 0, 0);
  },
  tea: () => {
    const g = G(put(lathe([[0, 0], [0.5, 0], [1.3, 0.16], [1.42, 0.26], [1.36, 0.28], [0.55, 0.1], [0, 0.1]], std('#fff8ec', 0.2, { clearcoat: 1 }), 90), 0, -1.45), put(rot(mesh(new THREE.TorusGeometry(1.38, 0.03, 10, 90), gold()), Math.PI / 2), 0, -1.18, 0));
    const pr: [number, number][] = [[0.36, 0], [0.56, 0.12], [0.66, 0.42], [0.58, 0.8], [0.44, 1.12], [0.44, 1.4], [0.56, 1.84], [0.64, 2.1]];
    g.add(put(lathe([[0, 0.04], [0.34, 0.05], [0.52, 0.15], [0.62, 0.42], [0.54, 0.8], [0.4, 1.12], [0.4, 1.4], [0.49, 1.7], [0, 1.7]], std('#a8380c', 0.08, { transparent: true, opacity: 0.94, clearcoat: 1, emissive: new THREE.Color('#b1400a'), emissiveIntensity: 0.3 })), 0, -1.32), put(lathe(pr, glass('#fff', 0.24)), 0, -1.33), put(rot(mesh(new THREE.TorusGeometry(0.64, 0.028, 10, 80), gold()), Math.PI / 2), 0, 0.78, 0), put(rot(mesh(new THREE.TorusGeometry(0.45, 0.03, 10, 80), gold()), Math.PI / 2), 0, -0.1, 0));
    const lemon = G(mesh(slab(circle(0.4), 0.08, 0.02, 2, 60), std('#f5d020', 0.4)), disc(0.33, 0.02, std('#fff2a8', 0.5), 0.09)); g.add(rot(put(lemon, 0.62, 0.9, 0.12), 0, 0.5, 0.2));
    g.add(rot(put(box(0.3, 0.3, 0.3, std('#ffffff', 0.5), 0.03, 0.02), 0.86, -1.02, 0.5), 0.1, 0.5, 0), rot(put(box(0.28, 0.28, 0.28, std('#ffffff', 0.5), 0.03, 0.02), 0.96, -1.03, 0.02), 0, 1.0, 0));
    [-0.2, 0.12].forEach((x, i) => g.add(tube([[x, 1.0, 0], [x + 0.12, 1.24, 0], [x - 0.08, 1.46, 0], [x + 0.06, 1.72, 0]], 0.035, std('#ffffff', 0.9, { transparent: true, opacity: 0.4 - i * 0.08 }))));
    return put(G(g), 0, 0.02, 0);
  },
  quotes: () => { const ch = (m: THREE.Material, s: 1 | -1) => mesh(slab(shape(([[-0.44, 0], [0.22, 0.9], [0.56, 0.9], [-0.04, 0], [0.56, -0.9], [0.22, -0.9]] as [number, number][]).map(([x, y]) => [x * s, y] as [number, number])), 0.34, 0.09, 4), m); return G(put(ch(wine(), 1), -1.2, 0.2, 0), put(ch(satin(), 1), -0.62, 0.2, 0.05), put(ch(satin(), -1), 0.62, -0.1, 0.05), put(ch(wine(), -1), 1.2, -0.1, 0)); },
  bolt: () => { const p: [number, number][] = [[0.36, 1.62], [-0.86, -0.18], [-0.12, -0.18], [-0.42, -1.62], [0.92, 0.42], [0.16, 0.42]]; return G(mesh(slab(shape(p.map(([x, y]) => [x * 1.12, y * 1.04])), 0.3, 0.14, 5), wine()), mesh(slab(shape(p.map(([x, y]) => [x * 0.92, y * 0.92])), 0.16, 0.07, 4), satin(), 0, 0, 0.4)); },
  barsUp: () => {
    const g = G(put(box(3.0, 0.14, 1.0, gold(0.28), 0.05, 0.03), 0, -1.42));
    [0.6, 1.05, 1.55, 2.1].forEach((h, i) => g.add(put(box(0.52, h, 0.6, i === 3 ? satin() : wine(), 0.08, 0.05), -1.08 + i * 0.72, -1.35 + h / 2, 0)));
    const e = arrowHead(gold(), 0.2); e.position.set(1.18, 1.42, 0.3); e.rotation.z = -0.72;
    g.add(tube([[-1.3, -0.34, 0.3], [-0.7, 0.0, 0.3], [-0.1, 0.38, 0.3], [0.5, 0.82, 0.3], [1.1, 1.36, 0.3]], 0.07, gold()), e);
    return put(G(g), 0, 0.12, 0);
  },
  mic: () => {
    const head = G(ball(0.68, silver(0.35), 0, 0, 0)); for (let i = 0; i < 9; i++) head.add(rot(ringOf(0.69, 0.014, std('#5a4a4e', 0.5)), 0, (i / 9) * Math.PI, 0)); for (const y of [-0.4, -0.2, 0, 0.2, 0.4]) head.add(put(rot(mesh(new THREE.TorusGeometry(Math.sqrt(0.69 * 0.69 - y * y), 0.014, 8, 64), std('#5a4a4e', 0.5)), Math.PI / 2), 0, y, 0));
    const g = G(put(head, 0, 1.0, 0), put(cyl(0.62, 0.56, 0.24, gold()), 0, 0.48), put(cyl(0.46, 0.28, 2.0, wine()), 0, -0.6), put(cyl(0.29, 0.29, 0.12, gold()), 0, -1.62), put(box(0.14, 0.34, 0.1, gold(), 0.05, 0.02), 0, -0.1, 0.42));
    return G(rot(g, 0.1, 0, -0.42));
  },
  pricetag: () => {
    const s = shape([[-1.42, -0.86], [0.72, -0.86], [1.42, -0.2], [1.42, 0.2], [0.72, 0.86], [-1.42, 0.86]]); const h = new THREE.Path(); h.absarc(0.98, 0, 0.17, 0, Math.PI * 2, true); s.holes.push(h);
    const g = G(mesh(slab(s, 0.18, 0.07, 4), wine()), put(ringOf(0.22, 0.05), 0.98, 0, 0.27), put(print('%', 1.5, 1.3, '#f4d68c', SERIF, 0.98), -0.44, 0, 0.26), tube([[0.98, 0, 0.1], [1.42, 0.5, 0.3], [1.3, 1.1, 0.1], [0.8, 1.3, -0.1]], 0.04, gold()));
    return put(G(rot(g, 0, 0, 0.52)), 0, -0.1, 0);
  },
  dict: () => {
    const g = G(put(box(2.1, 2.8, 0.12, leather('#7a0f26'), 0.12, 0.04), 0, 0, 0.42), put(box(2.0, 2.66, 0.74, paper(), 0.06, 0.02), 0.03, 0, 0), put(box(2.1, 2.8, 0.12, leather('#7a0f26'), 0.12, 0.04), 0, 0, -0.42), put(box(0.14, 2.8, 0.94, leather('#560819'), 0.05, 0.03), -1.02, 0, 0));
    g.add(put(frame(1.8, 2.5, 0.03), 0.04, 0, 0.49), put(print('Ə', 1.3, 1.3, '#f4d68c', SERIF, 1.0), 0.04, 0.32, 0.49), put(print('LÜĞƏT', 1.2, 0.32, '#f4d68c', SERIF, 0.9), 0.04, -0.72, 0.49), put(box(0.2, 0.7, 0.04, satin(), 0.02, 0.01), 0.6, -1.6, 0.1));
    return G(g);
  },
  plaque: () => {
    const g = G(box(3.0, 2.0, 0.2, gold(0.24), 0.16, 0.07), put(box(2.74, 1.74, 0.12, wine(), 0.12, 0.03), 0, 0, 0.12), put(frame(2.5, 1.5, 0.03), 0, 0, 0.21), put(print('AZƏRBAYCAN', 2.0, 0.34, '#f4d68c', SERIF, 0.9), 0, 0.4, 0.2), put(print('RESPUBLİKASI', 2.0, 0.32, '#f4d68c', SERIF, 0.9), 0, 0.04, 0.2), put(lines(2, 1.4, 0.2, gold(0.3), 0), 0, -0.32, 0.18));
    for (const x of [-1.22, 1.22]) for (const y of [-0.74, 0.74]) g.add(put(mesh(new THREE.SphereGeometry(0.08, 20, 14), gold(0.18)), x, y, 0.2));
    return G(g);
  },
};
export const POSE: Record<string, [number, number]> = {
  calendar31: [0.12, -0.36], calendarQ: [0.12, -0.36], calClock: [0.12, -0.3], bouquet: [0.12, -0.2], crescent: [0.04, -0.2], semeni: [0.36, -0.2], carnations: [0.1, 0.1], flag: [0.04, -0.28], scroll: [0.08, -0.3], dome: [0.18, -0.3],
  gavelShield: [0.14, -0.2], town: [0.42, -0.35], team: [0.5, -0.2], cuffs: [0.1, -0.2], megaphone: [0.06, -0.2], caseTulip: [0.16, -0.32], oath: [0.1, 0.24], chair: [0.2, -0.5], officebox: [0.34, -0.42], columns: [0.2, -0.36], whistle: [0.2, -0.4],
  umbrella: [0.06, -0.3], houseLock: [0.2, -0.45], tea: [0.22, -0.2], barsUp: [0.22, -0.42], dict: [0.12, 0.42], mic: [0.08, -0.2], boomerang: [0.05, -0.2], officeBox: [0.3, -0.4],
};
export const SIZE: Record<string, [number, number]> = { semeni: [3.5, 3.7], town: [3.4, 3.8], flag: [3.6, 3.5], bouquet: [4.15, 3.9], caseTulip: [4.3, 4.0], oath: [3.9, 4.3], capitolLock: [3.9, 3.9], marker: [4.1, 4.0], bubbles: [3.8, 3.8] };
void COLORS; void shield;
