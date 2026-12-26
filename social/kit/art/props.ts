// 3D objects for the social posts, built from the same materials as the app's insignia (apps/web/src/three).
// Every object fits a box of about 3.2 units around the origin.
import * as THREE from 'three';
import { coin, COLORS, facetStar, laurel, mat, mesh, shape, slab } from '../../../apps/web/src/three/kit';
import { at, book, circle, court, cup, disc, flame, G, rect, ring, scales, shield } from '../../../apps/web/src/three/medal';
import { buildAward } from '../../../apps/web/src/three/medal';
import { buildBoard } from '../../../apps/web/src/three/board';
import { PROPS as APP } from '../../../apps/web/src/three/props';

type Obj = THREE.Object3D;
export const gold = (r = 0.24) => mat.metal('gold', r);
export const silver = (r = 0.24) => mat.metal('silver', r);
export const wine = () => std('#8b0a26', 0.42, { envMapIntensity: 0.42, clearcoat: 0.35, clearcoatRoughness: 0.32 });
/** Satin gold for large flat faces, which would otherwise mirror the dark studio. */
export const satin = () => std('#f3bd45', 0.36, { metalness: 0.55, envMapIntensity: 0.95, clearcoat: 0.3 });
export const deep = () => mat.enamel(COLORS.maroonDeep);
export const std = (color: string, roughness = 0.5, o: THREE.MeshPhysicalMaterialParameters = {}) => new THREE.MeshPhysicalMaterial({ color, roughness, clearcoat: 0.4, clearcoatRoughness: 0.3, envMapIntensity: 0.7, ...o });
export const paper = () => std('#fbf4e4', 0.62);
export const leather = (c = '#7a0f26') => std(c, 0.48, { clearcoat: 0.25, sheen: 0.4, sheenColor: new THREE.Color('#ff9a9a') });
export const wood = (c = '#6b2a1c') => std(c, 0.36, { clearcoat: 0.8, clearcoatRoughness: 0.18 });

export function rr(w: number, h: number, r: number): THREE.Shape {
  const s = new THREE.Shape();
  s.moveTo(-w / 2 + r, -h / 2); s.lineTo(w / 2 - r, -h / 2); s.quadraticCurveTo(w / 2, -h / 2, w / 2, -h / 2 + r);
  s.lineTo(w / 2, h / 2 - r); s.quadraticCurveTo(w / 2, h / 2, w / 2 - r, h / 2);
  s.lineTo(-w / 2 + r, h / 2); s.quadraticCurveTo(-w / 2, h / 2, -w / 2, h / 2 - r);
  s.lineTo(-w / 2, -h / 2 + r); s.quadraticCurveTo(-w / 2, -h / 2, -w / 2 + r, -h / 2);
  return s;
}
/** A rounded box centred on the origin. */
export function box(w: number, h: number, d: number, m: THREE.Material, r = 0.12, b = 0.05): THREE.Mesh {
  const g = slab(rr(w, h, r), d, b, 5);
  g.translate(0, 0, -d / 2);
  return mesh(g, m);
}
export const cyl = (r1: number, r2: number, h: number, m: THREE.Material, seg = 48) => mesh(new THREE.CylinderGeometry(r1, r2, h, seg), m);
export const lathe = (p: [number, number][], m: THREE.Material, seg = 64) => mesh(new THREE.LatheGeometry(p.map(([x, y]) => new THREE.Vector2(x, y)), seg), m);
export const rot = <T extends Obj>(o: T, x = 0, y = 0, z = 0): T => { o.rotation.set(x, y, z); return o; };
export const put = <T extends Obj>(o: T, x = 0, y = 0, z = 0): T => { o.position.set(x, y, z); return o; };
export const scale = <T extends Obj>(o: T, k: number): T => { o.scale.setScalar(k); return o; };
export const tube = (pts: [number, number, number][], r: number, m: THREE.Material, closed = false) => mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(...p)), closed), 80, r, 14, closed), m);

/** Lettering printed on a face: a transparent plane with the text drawn on a canvas. */
export function print(text: string, w: number, h: number, color: string, font: string, size = 0.78): THREE.Mesh {
  const c = document.createElement('canvas');
  c.width = 1024; c.height = Math.round((1024 * h) / w);
  const g = c.getContext('2d')!;
  g.textAlign = 'center'; g.textBaseline = 'alphabetic'; g.fillStyle = color;
  let px = c.height * size;
  g.font = `${font.replace('$', `${px}px`)}`;
  const tw = g.measureText(text).width;
  if (tw > c.width * 0.94) { px *= (c.width * 0.94) / tw; g.font = `${font.replace('$', `${px}px`)}`; }
  const m = g.measureText(text);
  g.fillText(text, c.width / 2, c.height / 2 + (m.actualBoundingBoxAscent - m.actualBoundingBoxDescent) / 2);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const o = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshPhysicalMaterial({ map: t, transparent: true, roughness: 0.42, metalness: 0.05, envMapIntensity: 0.5, polygonOffset: true, polygonOffsetFactor: -2 }));
  return o;
}
export const SERIF = '800 $ PF';
export const SANS = '800 $ InterB';
export const lines = (n: number, w: number, step: number, m: THREE.Material, z: number, y0 = 0, x0 = 0, last = 0.6) => G(...Array.from({ length: n }, (_, i) => { const lw = i === n - 1 ? w * last : w; return mesh(slab(rr(lw, 0.07, 0.03), 0.03, 0.01, 1), m, x0 - (w - lw) / 2, y0 - i * step, z); }));
export const tick = () => shape([[-0.62, 0.02], [-0.42, 0.22], [-0.14, -0.08], [0.44, 0.52], [0.64, 0.32], [-0.14, -0.48]]);

export function sheet(w = 1.9, h = 2.5): THREE.Group {
  const g = G(box(w, h, 0.07, paper(), 0.08, 0.02));
  g.add(put(mesh(facetStar(8, 0.2, 0.56, 0.06, 0.03), mat.flat('gold', 0.2)), 0, h / 2 - 0.42, 0.03));
  g.add(lines(5, w * 0.68, 0.24, std('#c9b79c', 0.7), 0.03, h / 2 - 0.86));
  return g;
}
export const seal = (k = 0.26) => scale(APP.seal(), k);
export function pen(): THREE.Group { // points down (-y)
  const g = new THREE.Group();
  g.add(put(cyl(0.17, 0.17, 1.35, wine()), 0, 0.75), put(cyl(0.185, 0.185, 0.1, gold()), 0, 0.08), put(cyl(0.18, 0.18, 0.07, gold()), 0, 1.44), put(cyl(0.14, 0.17, 0.2, wine()), 0, 1.57));
  g.add(put(cyl(0.155, 0.1, 0.42, std('#22080f', 0.3)), 0, -0.18));
  g.add(put(box(0.06, 0.8, 0.05, gold(), 0.02, 0.01), 0, 1.12, 0.2));
  const nib = mesh(slab(shape([[-0.11, 0], [0.11, 0], [0.13, -0.16], [0, -0.52], [-0.13, -0.16]]), 0.06, 0.02, 2), gold(0.18), 0, -0.38, -0.03);
  g.add(nib);
  return g;
}
export function pawn(m: THREE.Material, trim: THREE.Material = gold()): THREE.Group {
  return G(lathe([[0, -1], [0.56, -1], [0.58, -0.9], [0.5, -0.78], [0.34, -0.66], [0.22, -0.2], [0.18, 0.12], [0.32, 0.2], [0.3, 0.28], [0, 0.3]], m), put(mesh(new THREE.SphereGeometry(0.36, 40, 30), m), 0, 0.56, 0), put(rot(mesh(new THREE.TorusGeometry(0.24, 0.05, 12, 48), trim), Math.PI / 2), 0, 0.21, 0), put(rot(mesh(new THREE.TorusGeometry(0.54, 0.04, 12, 64), trim), Math.PI / 2), 0, -0.86, 0));
}
export function gavel(): THREE.Group {
  const w = wood();
  const head = G(rot(lathe([[0, -0.78], [0.42, -0.78], [0.5, -0.72], [0.5, -0.52], [0.4, -0.46], [0.4, 0.46], [0.5, 0.52], [0.5, 0.72], [0.42, 0.78], [0, 0.78]], w), 0, 0, Math.PI / 2));
  for (const x of [-0.42, 0.42]) head.add(put(rot(mesh(new THREE.TorusGeometry(0.41, 0.05, 12, 64), gold()), 0, Math.PI / 2), x, 0, 0));
  const handle = G(lathe([[0, -2.1], [0.13, -2.1], [0.17, -1.98], [0.14, -1.8], [0.1, -1.6], [0.12, -0.9], [0.09, -0.4], [0.09, 0], [0, 0]], w), put(cyl(0.12, 0.12, 0.1, gold()), 0, -0.52), put(cyl(0.125, 0.125, 0.08, gold()), 0, -1.7));
  return G(head, handle);
}
export function calendar(top: string, big: string, small = ''): THREE.Group {
  const g = G(box(2.6, 2.6, 0.34, gold(0.28), 0.32, 0.1), put(box(2.36, 2.36, 0.2, paper(), 0.24, 0.05), 0, 0, 0.12), put(box(2.36, 0.62, 0.1, wine(), 0.2, 0.04), 0, 0.88, 0.24));
  g.add(put(print(top, 2.1, 0.46, '#f6dc9c', SANS, 0.62), 0, 0.87, 0.3));
  g.add(put(print(big, 2.2, small ? 1.2 : 1.6, '#7a0a22', SERIF, 0.92), 0, small ? -0.12 : -0.32, 0.235));
  if (small) g.add(put(print(small, 2.0, 0.36, '#6e5d61', SANS, 0.66), 0, -0.9, 0.235));
  for (const x of [-0.68, 0.68]) g.add(put(rot(mesh(new THREE.TorusGeometry(0.17, 0.055, 12, 32), silver()), 0, Math.PI / 2.4), x, 1.28, 0.2));
  return g;
}
function clipboard(marks: boolean[]): THREE.Group {
  const g = G(box(2.1, 2.8, 0.16, leather(), 0.2, 0.05), put(box(1.84, 2.4, 0.06, paper(), 0.08, 0.02), 0, -0.1, 0.1), put(box(0.9, 0.34, 0.2, gold(), 0.12, 0.05), 0, 1.3, 0.16), put(cyl(0.12, 0.12, 0.2, gold()), 0, 1.5, 0.16));
  marks.forEach((ok, i) => {
    const y = 0.68 - i * 0.56;
    g.add(put(box(0.36, 0.36, 0.05, ok ? gold() : std('#e6d8c0', 0.6), 0.08, 0.015), -0.62, y, 0.14));
    if (ok) g.add(put(scale(mesh(slab(tick(), 0.18, 0.05, 3), wine()), 0.26), -0.62, y, 0.16));
    g.add(put(lines(2, 0.95, 0.16, std('#cbb99e', 0.7), 0, 0.08, 0, 0.65), 0.22, y, 0.13));
  });
  return g;
}
function phone(): THREE.Group {
  const g = G(box(1.6, 3.1, 0.2, gold(0.2), 0.28, 0.07), put(box(1.48, 2.98, 0.12, std('#1c0a10', 0.15, { clearcoat: 1 }), 0.24, 0.03), 0, 0, 0.07), put(box(1.36, 2.8, 0.03, std('#fbf4e4', 0.5), 0.18, 0.01), 0, 0, 0.135));
  g.add(put(box(1.36, 0.86, 0.03, wine(), 0.16, 0.01), 0, 0.97, 0.15), put(scale(APP.star(), 0.2), 0, 1.0, 0.17));
  [0.3, -0.22, -0.74].forEach((y, i) => g.add(put(box(1.16, 0.42, 0.05, i === 0 ? gold(0.3) : std('#ffffff', 0.5), 0.1, 0.02), 0, y, 0.16)));
  g.add(put(box(0.4, 0.06, 0.03, std('#1c0a10', 0.4), 0.03, 0.005), 0, 1.34, 0.17));
  return g;
}

export const ART: Record<string, () => THREE.Group> = {
  ballot: () => {
    const b = G(box(2.5, 1.9, 1.7, wine(), 0.14, 0.06), put(box(2.7, 0.22, 1.9, gold(0.26), 0.1, 0.05), 0, 1.0, 0), put(box(2.7, 0.18, 1.9, gold(0.26), 0.08, 0.05), 0, -0.98, 0), put(box(1.3, 0.1, 0.2, std('#1b050b', 0.7), 0.04, 0.01), 0, 1.09, 0));
    b.add(put(mesh(facetStar(8, 0.58, 0.56, 0.16, 0.06), mat.flat('gold', 0.2)), 0, 0, 0.86));
    const p = G(box(1.05, 1.4, 0.05, paper(), 0.05, 0.015), put(scale(mesh(slab(tick(), 0.1, 0.03, 3), wine()), 0.55), 0, 0.26, 0.02));
    b.add(rot(put(p, 0.05, 1.5, 0), 0, 0, -0.12));
    b.position.y = -0.5;
    return G(scale(b, 0.92));
  },
  gavel: () => {
    const block = G(cyl(1.0, 1.08, 0.26, wood()), put(rot(mesh(new THREE.TorusGeometry(1.0, 0.05, 12, 80), gold()), Math.PI / 2), 0, 0.12, 0));
    return G(put(block, -0.35, -1.15, 0), put(rot(gavel(), 0.1, 0.35, 0.98), -0.42, 0.12, 0.15));
  },
  law: () => {
    const g = G(rot(put(sheet(), -0.2, 0, -0.1), 0, 0, 0.08), rot(put(seal(0.34), 0.42, -0.86, 0.02), 0, 0, 0.2));
    return G(g, rot(put(pen(), 0.98, -0.24, 0.55), 0.2, 0, -0.55));
  },
  folder: () => {
    const g = new THREE.Group();
    const back = mesh(slab(shape([[-1.4, -1], [1.4, -1], [1.4, 0.95], [-0.2, 0.95], [-0.42, 1.2], [-1.4, 1.2]]), 0.1, 0.03, 3), leather('#5d0a1d'), 0, 0, -0.3);
    g.add(back);
    [[-0.1, 0.45, 0.05], [0.12, 0.3, -0.04]].forEach(([x, y, r], i) => g.add(rot(put(sheet(2.1, 1.9), x, y, -0.16 + i * 0.1), 0, 0, r)));
    const front = G(box(2.8, 1.75, 0.12, leather(), 0.12, 0.04), put(box(1.2, 0.34, 0.05, gold(), 0.06, 0.02), 0, 0.42, 0.07), put(scale(APP.star(), 0.24), 0, -0.24, 0.06));
    g.add(rot(put(front, 0, -0.2, 0.2), 0.12));
    return g;
  },
  envelope: () => {
    const g = G(box(2.9, 1.95, 0.18, paper(), 0.12, 0.05));
    g.add(mesh(slab(shape([[-1.42, 0.94], [0, -0.2], [1.42, 0.94]]), 0.07, 0.025, 2), std('#f0e3c8', 0.6), 0, 0, 0.09));
    g.add(tube([[-1.4, 0.93, 0.17], [-0.7, 0.36, 0.18], [0, -0.21, 0.19]], 0.018, gold()), tube([[1.4, 0.93, 0.17], [0.7, 0.36, 0.18], [0, -0.21, 0.19]], 0.018, gold()));
    g.add(put(seal(0.4), 0, -0.2, 0.12));
    return G(rot(g, 0, 0, 0.09));
  },
  padlock: () => {
    const g = G(box(2.1, 1.7, 0.75, gold(0.26), 0.3, 0.12), put(box(1.6, 1.2, 0.1, wine(), 0.2, 0.03), 0, 0, 0.38));
    const key = G(disc(0.2, 0.06, std('#17050a', 0.5), 0, 0.02), mesh(slab(shape([[-0.09, 0], [0.09, 0], [0.15, -0.46], [-0.15, -0.46]]), 0.06, 0.02, 2), std('#17050a', 0.5), 0, 0, 0));
    g.add(put(ringOf(0.3, 0.05), 0, 0.1, 0.44), put(key, 0, 0.1, 0.42));
    g.position.y = -0.55;
    return G(g, tube([[-0.62, 0.2, 0], [-0.62, 0.72, 0], [-0.44, 1.2, 0], [0, 1.42, 0], [0.44, 1.2, 0], [0.62, 0.72, 0], [0.62, 0.2, 0]], 0.16, silver(0.2)));
  },
  key: () => {
    const m = gold();
    const g = G(mesh(new THREE.TorusGeometry(0.52, 0.15, 18, 64), m, 0, 1, 0), put(mesh(facetStar(8, 0.3, 0.56, 0.1, 0.06), mat.flat('gold')), 0, 1, -0.05), put(cyl(0.12, 0.12, 2.2, m), 0, -0.55, 0), put(cyl(0.2, 0.2, 0.12, m), 0, 0.42, 0), put(cyl(0.18, 0.18, 0.08, m), 0, 0.26, 0));
    g.add(put(box(0.56, 0.2, 0.16, m, 0.03, 0.02), 0.32, -1.5), put(box(0.42, 0.2, 0.16, m, 0.03, 0.02), 0.26, -1.16), put(box(0.18, 0.2, 0.16, m, 0.03, 0.02), 0.5, -1.33));
    return G(rot(g, 0, 0, -0.72));
  },
  calendar65: () => calendar('YAŞ HƏDDİ', '65'),
  calendar9: () => calendar('STAJ + SINAQ', '6+3', 'ay'),
  calendarH: () => calendar('BAYRAM', '18', 'oktyabr'),
  calendar28: () => calendar('FEVRAL', '28', 'gün'),
  briefcase: () => {
    const g = G(box(2.9, 1.95, 0.8, leather(), 0.28, 0.1), put(box(2.94, 0.12, 0.84, leather('#4a0817'), 0.05, 0.03), 0, 0.12, 0));
    for (const x of [-0.8, 0.8]) g.add(put(box(0.36, 0.4, 0.1, gold(), 0.07, 0.03), x, 0.12, 0.43), put(box(0.14, 0.12, 0.06, std('#2a0a12', 0.4), 0.03, 0.01), x, 0.06, 0.49));
    g.add(put(scale(APP.star(), 0.26), 0, -0.4, 0.4));
    g.add(tube([[-0.55, 0.95, 0], [-0.52, 1.28, 0], [-0.3, 1.42, 0], [0.3, 1.42, 0], [0.52, 1.28, 0], [0.55, 0.95, 0]], 0.1, gold()));
    g.position.y = -0.22;
    return G(g);
  },
  idbadge: () => {
    const g = G(box(2.1, 2.6, 0.14, paper(), 0.2, 0.04), put(box(2.1, 0.66, 0.05, wine(), 0.18, 0.015), 0, 0.97, 0.07), put(print('QanunHub', 1.7, 0.4, '#f6dc9c', SERIF, 0.7), 0, 0.96, 0.105));
    const face = G(disc(0.44, 0.05, std('#ead9b8', 0.6), 0), mesh(new THREE.SphereGeometry(0.19, 30, 22), wine(), 0, 0.12, 0.06), mesh(slab(shapeBust(), 0.1, 0.03, 3), wine(), 0, -0.36, 0.03));
    g.add(put(face, 0, 0.14, 0.07), put(ringOf(0.45, 0.03), 0, 0.14, 0.12), put(lines(2, 1.3, 0.24, std('#cbb99e', 0.7), 0, 0, 0, 0.55), 0, -0.68, 0.08));
    g.add(put(box(0.5, 0.12, 0.2, std('#2a0a12', 0.4), 0.05, 0.02), 0, 1.24, 0), tube([[-0.06, 1.26, 0.04], [-0.5, 1.9, 0], [-0.8, 2.3, -0.2]], 0.07, mat.enamel('#5d0a1d')), tube([[0.06, 1.26, 0.04], [0.5, 1.9, 0], [0.8, 2.3, -0.2]], 0.07, mat.enamel('#5d0a1d')));
    g.position.y = -0.42;
    return G(scale(g, 0.95));
  },
  gift: () => {
    const g = G(box(2.1, 1.55, 1.9, wine(), 0.1, 0.05), put(box(2.35, 0.5, 2.15, wine(), 0.1, 0.05), 0, 0.98, 0), put(box(0.42, 1.6, 1.96, gold(0.3), 0.05, 0.03), 0, 0, 0), put(box(0.44, 0.56, 2.21, gold(0.3), 0.05, 0.03), 0, 0.98, 0), put(box(2.16, 1.6, 0.42, gold(0.3), 0.05, 0.03), 0, 0, 0), put(box(2.41, 0.56, 0.44, gold(0.3), 0.05, 0.03), 0, 0.98, 0));
    for (const s of [1, -1]) g.add(tube([[0, 1.3, 0], [s * 0.4, 1.95, 0.1], [s * 0.95, 1.92, 0.05], [s * 0.85, 1.48, 0], [0, 1.28, 0]], 0.12, gold(0.3)));
    g.add(put(mesh(new THREE.SphereGeometry(0.2, 26, 20), gold(0.3)), 0, 1.36, 0));
    g.position.y = -0.5;
    return G(scale(g, 0.9));
  },
  coins: () => {
    const c = (z: number, x: number, y: number) => { const o = G(mesh(coin(0.78, 0.12), satin())); o.add(put(print('₼', 0.8, 0.8, '#7a4a00', SANS, 0.78), 0, 0, 0.2)); return rot(put(o, x, y, z), -Math.PI / 2, 0, 0); };
    const g = new THREE.Group();
    for (let i = 0; i < 5; i++) g.add(c(0, 0.72 + 0.03 * Math.sin(i * 2), -1.2 + i * 0.24));
    for (let i = 0; i < 3; i++) g.add(c(0.5, -0.8 + 0.04 * Math.cos(i * 3), -1.2 + i * 0.24));
    const up = G(mesh(coin(1.02, 0.14), satin())); up.add(put(print('₼', 1.1, 1.1, '#7a4a00', SANS, 0.8), 0, 0, 0.22));
    g.add(rot(put(up, -0.35, 0.72, 0.1), -0.1, 0.1, 0.12));
    return g;
  },
  stairs: () => {
    const g = new THREE.Group();
    [0.5, 1.0, 1.5, 2.0].forEach((h, i) => g.add(put(box(0.76, h, 1.1, i === 3 ? satin() : wine(), 0.06, 0.04), -1.18 + i * 0.79, -1.4 + h / 2, 0), put(box(0.8, 0.09, 1.16, gold(0.26), 0.03, 0.02), -1.18 + i * 0.79, -1.4 + h + 0.03, 0)));
    g.add(put(scale(APP.star(), 0.42), 1.19, 1.28, 0));
    return g;
  },
  siren: () => {
    const glass = std('#c1142f', 0.08, { transparent: true, opacity: 0.82, clearcoat: 1, emissive: new THREE.Color('#ff1e3c'), emissiveIntensity: 0.42, envMapIntensity: 1.5 });
    const g = G(cyl(1.15, 1.25, 0.36, gold(0.28)), put(cyl(1.0, 1.0, 0.14, std('#2a0a12', 0.4)), 0, 0.24, 0), put(lathe([[0.86, 0], [0.86, 0.9], [0.78, 1.24], [0.5, 1.52], [0, 1.62]], glass), 0, 0.3, 0), put(cyl(0.3, 0.36, 0.9, mat.metal('gold', 0.2)), 0, 0.7, 0));
    for (const a of [-0.95, -0.48, 0, 0.48, 0.95]) g.add(put(rot(box(0.12, 0.42, 0.12, gold(0.3), 0.05, 0.03), 0, 0, -a), Math.sin(a) * 1.85, 0.75 + Math.cos(a) * 1.65, 0));
    g.position.y = -1.15;
    return G(scale(g, 0.95));
  },
  shield: () => G(mesh(slab(shield(1.25), 0.4, 0.12, 6), gold(0.24)), mesh(slab(shield(1.06), 0.1, 0.04, 4), wine(), 0, 0, 0.34), mesh(facetStar(8, 0.62, 0.56, 0.2, 0.08), mat.flat('gold', 0.18), 0, 0.14, 0.42)),
  arms: () => {
    const sword = () => G(mesh(slab(shape([[-0.12, 0], [0.12, 0], [0.1, 2.1], [0, 2.42], [-0.1, 2.1]]), 0.09, 0.035, 2), silver(0.18)), put(box(0.8, 0.14, 0.18, gold(), 0.06, 0.03), 0, -0.02, 0.04), put(cyl(0.09, 0.09, 0.5, leather('#4a0817')), 0, -0.32, 0.04), put(mesh(new THREE.SphereGeometry(0.13, 24, 18), gold()), 0, -0.6, 0.04));
    const g = G(rot(put(scale(sword(), 1.28), 1.18, -1.12, -0.15), 0, 0, 0.78), rot(put(scale(sword(), 1.28), -1.18, -1.12, -0.3), 0, 0, -0.78));
    g.add(scale(ART.shield(), 0.66));
    return g;
  },
  gauge: () => {
    const g = G(mesh(slab(circle(1.45), 0.34, 0.12, 6, 96), gold(0.26)), disc(1.26, 0.08, paper(), 0.28));
    const cols = ['#b5122f', '#d8672a', '#e0a92c', '#8aa23a', '#1f7a4d'];
    cols.forEach((c, i) => {
      const a0 = Math.PI * (1.18 - (i * 1.36) / 5); const a1 = Math.PI * (1.18 - ((i + 0.93) * 1.36) / 5);
      const s = new THREE.Shape(); s.absarc(0, 0, 1.12, a0, a1, true); s.absarc(0, 0, 0.78, a1, a0, false); s.closePath();
      g.add(mesh(slab(s, 0.08, 0.02, 2, 24), mat.enamel(c), 0, 0, 0.34));
    });
    g.add(rot(put(mesh(slab(shape([[-0.09, -0.16], [0.09, -0.16], [0.03, 0.96], [-0.03, 0.96]]), 0.08, 0.02, 2), wine()), 0, 0, 0.44), 0, 0, -0.62), disc(0.19, 0.16, gold(), 0.42, 0.05));
    return g;
  },
  puzzle: () => {
    const piece = (tab: 1 | -1) => { const s = new THREE.Shape(); const h = 0.95; s.moveTo(-h, -h); s.lineTo(h, -h); s.lineTo(h, -0.24); if (tab === 1) s.absarc(h + 0.2, 0, 0.31, -2.25, 2.25, false); s.lineTo(h, h); s.lineTo(0.24, h); s.absarc(0, h + 0.2, 0.31, -0.68, 3.82, false); s.lineTo(-h, h); s.lineTo(-h, 0.24); if (tab === -1) s.absarc(-h + 0.2, 0, 0.33, 2.25, -2.25, true); s.lineTo(-h, -h); return s; };
    return G(rot(put(scale(mesh(slab(piece(1), 0.4, 0.09, 5), wine()), 0.8), -0.98, -0.06, 0), 0, 0, 0.12), rot(put(scale(mesh(slab(piece(-1), 0.4, 0.09, 5), satin()), 0.8), 1.02, -0.3, 0.05), 0, 0, -0.12));
  },
  stamp: () => {
    const g = G(lathe([[0, 1.9], [0.36, 1.88], [0.56, 1.66], [0.56, 1.4], [0.36, 1.12], [0.24, 0.8], [0.26, 0.4], [0.7, 0.16], [0.74, 0], [0, 0]], wood()), put(cyl(0.98, 0.98, 0.26, satin()), 0, -0.12), put(cyl(0.92, 0.92, 0.14, std('#3a0712', 0.7)), 0, -0.32));
    const paperSheet = rot(put(box(3.0, 2.3, 0.06, paper(), 0.06, 0.02), 0, -1.32, 0), -Math.PI / 2 + 0.0, 0, 0.12);
    const mark = G(ringOf(0.72, 0.035, wine()), ringOf(0.58, 0.02, wine()), scale(mesh(facetStar(8, 0.36, 0.56, 0.04, 0.02), wine()), 1));
    return G(rot(put(g, 0.42, -0.2, 0.05), 0.08, 0, -0.3), paperSheet, rot(put(mark, -0.62, -1.27, 0.36), -Math.PI / 2, 0, 0.12));
  },
  podium: () => {
    const g = G(mesh(slab(shape([[-0.95, -1.3], [0.95, -1.3], [1.12, 0.55], [-1.12, 0.55]]), 0.8, 0.07, 4), wood('#5d1a16'), 0, 0, -0.4), put(box(2.6, 0.16, 1.15, gold(0.26), 0.06, 0.04), 0, 0.64, 0), put(box(2.2, 0.16, 1.05, gold(0.26), 0.06, 0.04), 0, -1.36, 0));
    g.add(put(scale(court('gold', COLORS.maroon), 0.52), 0, -0.3, 0.4));
    for (const x of [-0.4, 0.4]) { g.add(tube([[x, 0.7, 0.2], [x * 0.9, 1.05, 0.25], [x * 0.6, 1.36, 0.42]], 0.035, silver())); g.add(rot(put(cyl(0.1, 0.13, 0.32, std('#1c0a10', 0.6)), x * 0.56, 1.5, 0.48), 0.6, 0, x * 0.4)); }
    return G(g);
  },
  speech: () => {
    const s = rr(2.8, 2.1, 0.5);
    const tail = shape([[-0.8, -0.95], [-0.1, -0.95], [-0.95, -1.62]]);
    const g = G(mesh(slab(s, 0.36, 0.12, 6), gold(0.24)), mesh(slab(tail, 0.3, 0.08, 4), gold(0.24)), mesh(slab(rr(2.5, 1.8, 0.4), 0.12, 0.04, 4), wine(), 0, 0, 0.28));
    g.add(put(print('Ə', 1.7, 1.7, '#f4d68c', SERIF, 1.0), 0, 0.02, 0.41));
    g.position.y = 0.24;
    return G(g);
  },
  note: () => {
    const m = gold(0.2);
    const head = (x: number, y: number) => rot(put(scale(mesh(new THREE.SphereGeometry(0.42, 40, 28), m), 1), x, y, 0), 0, 0, 0.35);
    const h1 = head(-0.88, -1.02); h1.scale.set(1.15, 0.82, 0.7); const h2 = head(0.82, -0.72); h2.scale.set(1.15, 0.82, 0.7);
    return G(h1, h2, put(box(0.15, 2.2, 0.15, m, 0.05, 0.03), -0.46, 0.16, 0), put(box(0.15, 2.2, 0.15, m, 0.05, 0.03), 1.24, 0.46, 0), rot(put(box(1.86, 0.42, 0.24, wine(), 0.05, 0.05), 0.39, 1.38, 0), 0, 0, 0.176), rot(put(box(1.76, 0.2, 0.18, m, 0.05, 0.04), 0.39, 0.82, 0), 0, 0, 0.176));
  },
  passport: () => {
    const g = G(put(box(2.05, 2.75, 0.1, leather('#5d0a1d'), 0.16, 0.04), 0.06, 0, -0.16), put(box(1.94, 2.6, 0.18, paper(), 0.1, 0.03), 0.04, 0, -0.04), put(box(2.05, 2.75, 0.1, leather(), 0.16, 0.04), 0, 0, 0.1));
    g.add(put(print('PASPORT', 1.5, 0.3, '#f0cf83', SANS, 0.72), 0, -0.86, 0.155), put(scale(mesh(facetStar(8, 0.62, 0.56, 0.1, 0.04), mat.flat('gold', 0.2)), 1), 0, 0.3, 0.14), put(ringOf(0.78, 0.035), 0, 0.3, 0.16), put(ringOf(0.86, 0.018), 0, 0.3, 0.16));
    return G(rot(g, 0, 0, 0.1));
  },
  pawns: () => G(put(scale(pawn(gold(0.26), wine()), 1.18), 0, 0.12, 0.35), put(scale(pawn(wine()), 0.98), -1.02, -0.05, -0.3), put(scale(pawn(wine()), 0.98), 1.02, -0.05, -0.3)),
  loupe: () => {
    const g = G(sheetTilt(), ringG(1.02, 0.13), disc(0.98, 0.06, std('#ffffff', 0.02, { transparent: true, opacity: 0.16, clearcoat: 1, envMapIntensity: 1.8 }), 0.3), rot(put(G(cyl(0.12, 0.12, 0.34, gold()), put(cyl(0.17, 0.2, 1.2, wine()), 0, -0.7), put(cyl(0.21, 0.21, 0.1, gold()), 0, -1.32)), 0.88, -0.94, 0.33), 0, 0, 0.76));
    return G(put(scale(g, 0.84), -0.22, 0.2, 0));
  },
  diploma: () => {
    const g = G(box(2.9, 2.1, 0.08, paper(), 0.06, 0.02), put(frame(2.66, 1.86, 0.035), 0, 0, 0.05), put(print('SERTİFİKAT', 1.7, 0.34, '#7a0a22', SERIF, 0.86), 0, 0.56, 0.05), put(lines(3, 1.7, 0.2, std('#cbb99e', 0.7), 0, 0, 0, 0.5), 0, 0.14, 0.05));
    const m = buildAward('champion', 2, false).group;
    g.add(put(scale(m, 0.34), 0.95, -0.62, 0.12));
    return G(rot(g, 0, 0, 0.06));
  },
  stop: () => {
    const g = G(mesh(slab(circle(1.45), 0.3, 0.1, 6, 96), gold(0.26)), disc(1.3, 0.08, wine(), 0.26), mesh(slab(rr(1.75, 0.46, 0.1), 0.14, 0.05, 4), paper(), 0, 0, 0.32));
    return g;
  },
  pin: () => {
    const m = wine();
    const g = G(lathe([[0, -1.5], [0.08, -1.42], [0.42, -0.62], [0.86, 0.1], [0.98, 0.55], [0.86, 1.0], [0.5, 1.36], [0, 1.48]], m), put(disc(0.52, 0.12, satin(), 0), 0, 0.54, 0.86), put(scale(mesh(facetStar(8, 0.36, 0.56, 0.12, 0.05), paper()), 1), 0, 0.54, 0.98));
    const base = G(); [1.3, 0.92].forEach((r, i) => base.add(put(rot(mesh(new THREE.TorusGeometry(r, 0.05, 12, 80), i ? gold() : gold(0.4)), Math.PI / 2), 0, -1.5, 0)));
    return G(scale(G(g, base), 0.98));
  },
  door: () => {
    const g = G(frameDoor(), rot(put(G(put(box(1.5, 2.6, 0.12, wine(), 0.05, 0.03), 0.75, 0, 0), put(box(1.0, 0.9, 0.05, deep(), 0.05, 0.02), 0.75, 0.62, 0.07), put(box(1.0, 1.0, 0.05, deep(), 0.05, 0.02), 0.75, -0.6, 0.07), put(mesh(new THREE.SphereGeometry(0.1, 24, 18), gold()), 1.34, -0.02, 0.14)), -0.75, -0.08, 0.1), 0, -0.85, 0));
    return g;
  },
  chain: () => {
    const link = (m: THREE.Material) => { const p: [number, number, number][] = []; for (let i = 0; i < 28; i++) { const a = (i / 28) * Math.PI * 2; p.push([0.95 * Math.cos(a) + 0.22 * Math.sign(Math.cos(a)), 0.62 * Math.sin(a), 0]); } return tube(p, 0.2, m, true); };
    return G(rot(put(link(gold(0.2)), -0.62, 0.34, 0), 0.3, 0.12, 0.5), rot(put(link(wine()), 0.62, -0.36, 0), -0.85, 0.2, 0.5));
  },
  rocket: () => {
    const body = std('#fffaf0', 0.3, { clearcoat: 1 });
    const g = G(lathe([[0, 1.75], [0.12, 1.62], [0.4, 1.08], [0.56, 0.4], [0.56, -0.35], [0.42, -0.95], [0, -0.95]], body), lathe([[0, 1.78], [0.13, 1.63], [0.36, 1.18], [0.37, 1.12], [0, 1.12]], mat.enamel('#00a0d2')), put(lathe([[0.572, 0.22], [0.572, 0.02]], mat.enamel('#e0263a')), 0, -0.4, 0), put(lathe([[0.566, 0.02], [0.548, -0.2]], mat.enamel('#4c9a2f')), 0, -0.42, 0));
    g.add(put(ringOf(0.25, 0.06), 0, 0.5, 0.54), put(disc(0.23, 0.05, mat.enamel('#0f6f9c'), 0), 0, 0.5, 0.52), put(cyl(0.34, 0.42, 0.18, gold()), 0, -1.03));
    for (const a of [0, 2.09, 4.19]) g.add(rot(G(put(mesh(slab(shape([[0.44, -0.2], [0.98, -0.95], [0.95, -1.28], [0.4, -0.9]]), 0.1, 0.03, 3), wine()), 0, 0, -0.05)), 0, a + 0.5, 0));
    const f = scale(flame(), 0.9); f.rotation.z = Math.PI; f.position.set(0, -1.62, 0); g.add(f);
    g.position.y = 0.14;
    return G(rot(scale(g, 0.95), 0, 0, -0.5));
  },
  candle: () => {
    const g = G(put(cyl(0.42, 0.44, 1.9, std('#f3ead9', 0.5, { clearcoat: 0.6 })), 0, -0.5), put(cyl(0.02, 0.02, 0.24, std('#1a1010', 0.9)), 0, 0.55), put(cyl(0.86, 0.95, 0.12, std('#4a3f3c', 0.45, { metalness: 0.7 })), 0, -1.48));
    const f = lathe([[0, 0], [0.16, 0.12], [0.2, 0.3], [0.13, 0.55], [0.04, 0.78], [0, 0.86]], new THREE.MeshBasicMaterial({ color: '#ffcf7a' }) as unknown as THREE.Material);
    const inner = lathe([[0, 0], [0.09, 0.08], [0.11, 0.2], [0.05, 0.42], [0, 0.48]], new THREE.MeshBasicMaterial({ color: '#fff6dc' }) as unknown as THREE.Material);
    g.add(put(f, 0, 0.56, 0), put(inner, 0, 0.6, 0.12));
    return g;
  },
  mortar: () => { // graduate's cap for the trainee period
    const g = G(rot(box(2.7, 2.7, 0.14, wine(), 0.1, 0.04), -Math.PI / 2, 0, Math.PI / 4), put(lathe([[0.86, 0.02], [0.92, -0.7], [0.8, -0.72], [0.78, 0.02]], deep()), 0, 0, 0), put(cyl(0.12, 0.12, 0.12, gold()), 0, 0.12, 0), tube([[0, 0.16, 0], [0.8, 0.16, 0.7], [1.2, 0.05, 1.05], [1.24, -0.5, 1.1]], 0.04, gold()), put(cyl(0.09, 0.16, 0.5, gold(0.4)), 1.24, -0.76, 1.1));
    return G(rot(g, 0.42, 0, 0));
  },
  ballots: () => {
    const card = (n: string, m: THREE.Material, col: string) => G(box(1.35, 1.75, 0.14, m, 0.18, 0.05), put(print(n, 1.1, 1.0, col, SERIF, 0.95), 0, 0, 0.09));
    return G(rot(put(card('63', paper(), '#7a0a22'), -0.98, -0.18, -0.2), 0, 0.1, 0.16), rot(put(card('95', satin(), '#5d0a1d'), 0.98, -0.18, -0.2), 0, -0.1, -0.16), put(card('83', wine(), '#f4d68c'), 0, 0.16, 0.18));
  },
  numbers: () => {
    const card = (n: string, m: THREE.Material, col: string) => G(box(1.5, 1.15, 0.16, m, 0.18, 0.05), put(print(n, 1.3, 0.9, col, SERIF, 0.82), 0, 0, 0.1));
    return G(rot(put(card('63', wine(), '#f4d68c'), -0.75, 0.95, 0), 0, 0, 0.08), rot(put(card('14', paper(), '#7a0a22'), 0.85, 0.8, -0.1), 0, 0, -0.1), rot(put(card('56', satin(), '#5d0a1d'), -0.8, -0.42, 0.1), 0, 0, -0.05), rot(put(card('24', wine(), '#f4d68c'), 0.8, -0.55, 0.12), 0, 0, 0.07), rot(put(card('95', paper(), '#7a0a22'), 0, 0.18, 0.4), 0, 0, 0));
  },
  constitution: () => {
    const g = G(put(box(2.1, 2.8, 0.12, leather('#6b0c22'), 0.12, 0.04), 0, 0, 0.3), put(box(2.0, 2.66, 0.5, paper(), 0.06, 0.02), 0.03, 0, 0), put(box(2.1, 2.8, 0.12, leather('#6b0c22'), 0.12, 0.04), 0, 0, -0.3), put(box(0.14, 2.8, 0.7, leather('#560819'), 0.05, 0.03), -1.02, 0, 0));
    g.add(put(frame(1.8, 2.5, 0.03), 0.04, 0, 0.37), put(mesh(facetStar(8, 0.5, 0.56, 0.1, 0.04), mat.flat('gold', 0.2)), 0.04, 0.5, 0.35), put(print('KONSTİTUSİYA', 1.55, 0.3, '#f4d68c', SERIF, 0.9), 0.04, -0.42, 0.37));
    return g;
  },
  bookLock: () => G(put(scale(ART.constitution(), 0.92), -0.25, 0.1, -0.2), put(scale(ART.padlock(), 0.46), 0.86, -0.92, 0.5)),
  boards: () => {
    const g = new THREE.Group();
    ([['gizir', -1.2, -0.12, 0.2, -0.5], ['kapitan', -0.42, 0.06, 0.07, -0.15], ['polkovnik', 0.42, 0.06, -0.07, -0.05], ['og', 1.2, -0.12, -0.2, 0.1]] as const).forEach(([c, x, y, r, z]) => g.add(rot(put(scale(buildBoard(c), 0.2), x, y, z), 0, 0, r)));
    return g;
  },
  awards: () => {
    const g = new THREE.Group();
    ([['streak', 3, true, -1.12, -0.1, -0.2], ['champion', 3, true, 0, 0.12, 0.2], ['perfect', 3, false, 1.12, -0.35, -0.2]] as const).forEach(([id, t, h, x, y, z]) => g.add(put(scale(buildAward(id, t, h).group, 0.48), x, y, z)));
    return g;
  },
  milli: () => { const c = scale(court('gold', COLORS.maroon), 1.42); return G(put(c, 0, 0.1, 0)); },
  capitol: () => {
    const c = scale(court('gold', COLORS.maroon), 1.3); c.position.y = -0.35;
    return G(c, put(lathe([[0.62, 0], [0.6, 0.25], [0.48, 0.5], [0.24, 0.68], [0, 0.72]], wine()), 0, 0.62, 0.18), put(cyl(0.68, 0.68, 0.1, gold()), 0, 0.62, 0.18), put(cyl(0.03, 0.03, 0.6, gold()), 0, 1.55, 0.18), put(mesh(facetStar(8, 0.18, 0.56, 0.06, 0.03), mat.flat('gold')), 0, 1.8, 0.16));
  },
  laurelStar: () => { const m = gold(0.26); const l = { rx: 1.3, ry: 1.3, n: 11, leaf: 0.46, leafMat: m, spread: 0.5, berries: true }; return G(laurel({ ...l, from: 262, to: 118 }), laurel({ ...l, from: 278, to: 422 }), scale(APP.star(), 0.62)); },
  cup: () => G(scale(cup(), 1.75)),
  book: () => { const b = scale(book(), 1.75); return G(b); },
  scales: () => G(scale(scales(), 1.72)),
  star: APP.star, flame: APP.flame, target: APP.target, clock: APP.clock, hourglass: APP.hourglass, seal: APP.seal,
  clipboard: () => clipboard([true, true, true, false]),
  clipboardDone: () => clipboard([true, true, true, true]),
  phone,
  testDone: APP['test-done'],
};

export function ringOf(r: number, t: number, m: THREE.Material = gold()): THREE.Mesh { return mesh(new THREE.TorusGeometry(r, t, 14, 72), m); }
function ringG(r: number, t: number): THREE.Mesh { return mesh(new THREE.TorusGeometry(r, t, 18, 96), gold(), 0, 0, 0.33); }
export function frame(w: number, h: number, t: number): THREE.Group { const m = gold(0.3); return G(put(box(w, t, t, m, t / 3, t / 6), 0, h / 2), put(box(w, t, t, m, t / 3, t / 6), 0, -h / 2), put(box(t, h, t, m, t / 3, t / 6), w / 2, 0), put(box(t, h, t, m, t / 3, t / 6), -w / 2, 0)); }
function frameDoor(): THREE.Group { const m = gold(0.28); return G(put(box(0.2, 3.0, 0.3, m, 0.04, 0.03), -0.92, 0), put(box(0.2, 3.0, 0.3, m, 0.04, 0.03), 0.92, 0), put(box(2.04, 0.22, 0.3, m, 0.04, 0.03), 0, 1.42), put(box(1.64, 2.7, 0.04, std('#fff1cf', 0.6, { emissive: new THREE.Color('#ffd98a'), emissiveIntensity: 0.45 }), 0.02, 0.01), 0, -0.05, -0.1), put(box(2.5, 0.14, 0.7, m, 0.04, 0.03), 0, -1.52, 0.1)); }
function sheetTilt(): THREE.Group { return rot(put(sheet(2.1, 2.7), -0.1, 0.1, -0.25), 0, 0, 0.12); }
function shapeBust(): THREE.Shape { const s = new THREE.Shape(); s.moveTo(-0.32, 0); s.bezierCurveTo(-0.32, 0.3, -0.12, 0.34, 0, 0.34); s.bezierCurveTo(0.12, 0.34, 0.32, 0.3, 0.32, 0); s.closePath(); return s; }
/** Extra turn for objects that read better from another side: [rx, ry]. */
export const POSE: Record<string, [number, number]> = {
  ballot: [0.34, -0.5], gift: [0.36, -0.55], stairs: [0.28, -0.5], siren: [0.2, -0.3], stamp: [0.36, -0.35], coins: [0.42, -0.3], podium: [0.18, -0.42],
  briefcase: [0.2, -0.42], pawns: [0.2, -0.25], pin: [0.3, -0.3], mortar: [0.06, -0.35], gavel: [0.3, -0.25], door: [0.1, 0.35], calendar65: [0.12, -0.36], calendar9: [0.12, -0.36], calendarH: [0.12, -0.36], calendar28: [0.12, -0.36],
  constitution: [0.12, 0.42], bookLock: [0.12, 0.36], candle: [0.14, 0], boards: [0.06, -0.12], awards: [0.05, -0.14], chain: [0.1, -0.2], loupe: [0.1, -0.22], rocket: [0.05, -0.25], phone: [0.1, -0.42], hourglass: [0.08, -0.3],
};
export const SIZE: Record<string, [number, number]> = { boards: [3.5, 3.6], awards: [3.7, 4.0] };
void disc; void ring; void rect; void at;
