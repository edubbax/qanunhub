// 3D awards. Every award has its own body; the degree adds to it: I - the plain award, II - a laurel wreath,
// III - the wreath and red stones. Medals and orders hang on a pentagonal ribbon with one small star per degree.
import * as THREE from 'three';
import { DIGITS } from './digits';
import { beads, brilliant, coin, COLORS, facetStar, laurel, mat, mesh, ribbonMaterial, shape, slab, type MetalName } from './kit';

type Body = (tier: number) => { group: THREE.Group; r: number; metal: MetalName };

export const circle = (r: number) => { const s = new THREE.Shape(); s.absarc(0, 0, r, 0, Math.PI * 2, false); return s; };
export const rect = (w: number, h: number) => shape([[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]]);
export function disc(r: number, h: number, m: THREE.Material, z: number, bevel = 0.03): THREE.Mesh {
  return mesh(slab(circle(r), h, bevel, 4, 72), m, 0, 0, z);
}
export const ring = (r: number, tube: number, m: THREE.Material, z: number) => mesh(new THREE.TorusGeometry(r, tube, 14, 96), m, 0, 0, z);

/** Heater shield, about 2.3 wide and 2.7 high. */
export function shield(k = 1): THREE.Shape {
  const s = new THREE.Shape();
  s.moveTo(0, 1.36 * k);
  s.bezierCurveTo(0.36 * k, 1.16 * k, 0.78 * k, 1.1 * k, 1.12 * k, 1.12 * k);
  s.bezierCurveTo(1.2 * k, 0.2 * k, 1.02 * k, -0.78 * k, 0, -1.42 * k);
  s.bezierCurveTo(-1.02 * k, -0.78 * k, -1.2 * k, 0.2 * k, -1.12 * k, 1.12 * k);
  s.bezierCurveTo(-0.78 * k, 1.1 * k, -0.36 * k, 1.16 * k, 0, 1.36 * k);
  return s;
}

/** Figures such as "100" as an extruded relief, centred. */
export function figures(text: string, size: number, m: THREE.Material, z: number): THREE.Group {
  const g = new THREE.Group();
  const total = [...text].reduce((a, c) => a + DIGITS[c][0], 0) * size;
  let x = -total / 2;
  for (const c of text) {
    const [adv, d] = DIGITS[c];
    const p = new THREE.ShapePath();
    const num = d.match(/[MLQCZ]|-?[\d.]+/g)!;
    const v = (i: number) => Number(num[i]) * size;
    for (let i = 0; i < num.length;) {
      const op = num[i++];
      if (op === 'M') { p.moveTo(v(i), v(i + 1)); i += 2; }
      else if (op === 'L') { p.lineTo(v(i), v(i + 1)); i += 2; }
      else if (op === 'Q') { p.quadraticCurveTo(v(i), v(i + 1), v(i + 2), v(i + 3)); i += 4; }
      else if (op === 'C') { p.bezierCurveTo(v(i), v(i + 1), v(i + 2), v(i + 3), v(i + 4), v(i + 5)); i += 6; }
    }
    // The outer contour of a digit is the longest one; the others are its counters.
    const paths = p.subPaths.filter((s) => s.curves.length > 0).map((s) => s.getPoints(10));
    const area = (q: THREE.Vector2[]) => Math.abs(THREE.ShapeUtils.area(q));
    paths.sort((a, b) => area(b) - area(a));
    const s = new THREE.Shape(paths[0]);
    s.holes.push(...paths.slice(1).map((q) => new THREE.Path(q)));
    g.add(mesh(slab(s, 0.12, 0.025, 3), m, x, -0.35 * size, z));
    x += adv * size;
  }
  return g;
}

export const G = (...o: THREE.Object3D[]) => { const g = new THREE.Group(); g.add(...o); return g; };
export const at = <T extends THREE.Object3D>(o: T, x: number, y: number, z = 0, rz = 0): T => { o.position.set(x, y, z); o.rotation.z = rz; return o; };

/** Rays behind a round centre: long and short facets alternating, like a breast star. */
function sunburst(n: number, r: number, short: number, m: THREE.Material, seed = 0): THREE.Group {
  const g = new THREE.Group();
  for (let i = 0; i < n; i++) {
    const a = (i / n) * Math.PI * 2 + seed;
    const len = i % 2 === 0 ? r : r * short;
    const w = (Math.PI * r * 0.62) / n;
    const v = [0, 0, 0.26, len * 0.6, -w, 0.04, len, 0, 0.02, 0, 0, 0.26, len, 0, 0.02, len * 0.6, w, 0.04, 0, 0, 0, len, 0, 0, len * 0.6, -w, 0, 0, 0, 0, len * 0.6, w, 0, len, 0, 0,
      len * 0.6, -w, 0.04, len * 0.6, -w, 0, len, 0, 0.02, len, 0, 0.02, len * 0.6, -w, 0, len, 0, 0, len, 0, 0.02, len, 0, 0, len * 0.6, w, 0.04, len * 0.6, w, 0.04, len, 0, 0, len * 0.6, w, 0];
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute(v, 3));
    geo.computeVertexNormals();
    const o = mesh(geo, m);
    o.rotation.z = a;
    g.add(o);
  }
  return g;
}

// ---------------------------------------------------------------- motifs, also used on their own (props.ts)

export function book(): THREE.Group {
  const gold = mat.metal('gold');
  const g = new THREE.Group();
  for (const s of [1, -1]) {
    const page = new THREE.Shape();
    page.moveTo(0, -0.42);
    page.bezierCurveTo(0.2, -0.28, 0.5, -0.28, 0.74, -0.36);
    page.lineTo(0.74, 0.34);
    page.bezierCurveTo(0.5, 0.42, 0.2, 0.42, 0, 0.28);
    const leaf = mesh(slab(page, 0.1, 0.03, 3), new THREE.MeshPhysicalMaterial({ color: COLORS.ivory, roughness: 0.5, clearcoat: 0.6 }), 0, 0.06, 0.08);
    leaf.scale.set(0.9, 0.9, 1);
    const p = G(mesh(slab(page, 0.1, 0.03, 3), gold), leaf);
    for (const y of [0.2, 0.08, -0.04, -0.16]) p.add(mesh(slab(rect(0.42, 0.035), 0.03, 0.008, 1), mat.metal('gold', 0.4), 0.36, y + 0.04, 0.17));
    p.scale.x = s;
    p.rotation.y = -s * 0.16;
    g.add(p);
  }
  return g;
}

/** An arrow stuck in the origin, coming from the upper right. */
export function dart(): THREE.Group {
  const gold = mat.metal('gold');
  const g = new THREE.Group();
  const tip = mesh(new THREE.ConeGeometry(0.11, 0.24, 4), mat.flat('gold'), 0, 0.02, 0);
  tip.rotation.x = Math.PI;
  g.add(mesh(new THREE.CylinderGeometry(0.045, 0.045, 1.5, 12), gold, 0, 0.75, 0), tip);
  for (const s of [0, 1, 2]) {
    const f = mesh(slab(shape([[0.02, 1.08], [0.2, 1.24], [0.2, 1.58], [0.02, 1.46]]), 0.03, 0.01, 2), mat.enamel('#b3151f'));
    f.rotation.y = (s * Math.PI * 2) / 3 + 0.5;
    g.add(f);
  }
  g.rotation.set(0.62, 0, -0.78);
  return g;
}

export function court(metal: MetalName = 'bronze', field = '#143a5e'): THREE.Group {
  const t = new THREE.Group();
  const lit = mat.metal(metal, 0.2);
  t.add(mesh(slab(shape([[-0.92, 0.3], [0.92, 0.3], [0, 0.82]]), 0.22, 0.04, 3), lit));
  t.add(mesh(slab(shape([[-0.6, 0.38], [0.6, 0.38], [0, 0.7]]), 0.08, 0.02, 2), mat.enamel(field), 0, 0, 0.17));
  t.add(at(mesh(slab(rect(1.84, 0.12), 0.24, 0.03, 3), lit), 0, 0.22));
  for (const x of [-0.7, -0.35, 0, 0.35, 0.7]) t.add(mesh(new THREE.CylinderGeometry(0.075, 0.09, 0.72, 18), lit, x, -0.2, 0.12));
  for (const [w, y] of [[1.7, -0.6], [1.9, -0.7], [2.08, -0.8]] as const) t.add(at(mesh(slab(rect(w, 0.1), 0.3, 0.02, 2), lit), 0, y));
  return t;
}

export function scales(): THREE.Group {
  const gold = mat.metal('gold', 0.2);
  const s = G(
    at(mesh(slab(rect(0.11, 1.16), 0.12, 0.04, 4), gold), 0, 0.02),
    at(mesh(slab(rect(0.72, 0.12), 0.14, 0.04, 4), gold), 0, -0.62),
    at(mesh(slab(rect(0.44, 0.1), 0.14, 0.04, 4), gold), 0, -0.52),
    mesh(new THREE.SphereGeometry(0.1, 20, 16), gold, 0, 0.62, 0.08),
  );
  const beam = new THREE.CatmullRomCurve3([[-0.7, 0.38], [-0.35, 0.5], [0, 0.46], [0.35, 0.5], [0.7, 0.38]].map(([x, y]) => new THREE.Vector3(x, y, 0.08)));
  s.add(mesh(new THREE.TubeGeometry(beam, 32, 0.045, 10), gold));
  for (const x of [-0.68, 0.68]) {
    for (const dx of [-0.24, 0.24]) s.add(mesh(new THREE.TubeGeometry(new THREE.LineCurve3(new THREE.Vector3(x, 0.38, 0.08), new THREE.Vector3(x + dx, -0.12, 0.08)), 2, 0.014, 6), gold));
    const pan = new THREE.Shape();
    pan.moveTo(-0.29, 0);
    pan.lineTo(0.29, 0);
    pan.bezierCurveTo(0.22, -0.22, -0.22, -0.22, -0.29, 0);
    s.add(mesh(slab(pan, 0.16, 0.05, 5), gold, x, -0.1, 0));
  }
  return s;
}

/** A dial with the 50 minutes of the exam filled in. */
export function dial(): THREE.Group {
  const gold = mat.metal('gold');
  const g = G(disc(0.98, 0.1, gold, 0, 0.04), disc(0.88, 0.05, new THREE.MeshPhysicalMaterial({ color: COLORS.ivory, roughness: 0.3, clearcoat: 1 }), 0.08, 0.02));
  for (let i = 0; i < 12; i++) {
    const a = (i * Math.PI) / 6;
    const big = i % 3 === 0;
    const d = big ? 0.7 : 0.74;
    g.add(at(mesh(slab(rect(big ? 0.07 : 0.035, big ? 0.2 : 0.12), 0.05, 0.012, 2), big ? mat.enamel(COLORS.maroon) : gold), d * Math.sin(a), d * Math.cos(a), 0.12, -a));
  }
  const pie = new THREE.Shape();
  pie.moveTo(0, 0);
  pie.absarc(0, 0, 0.52, Math.PI / 2, Math.PI / 2 - (Math.PI * 2 * 50) / 60, true);
  pie.lineTo(0, 0);
  g.add(mesh(slab(pie, 0.05, 0.015, 2, 48), mat.enamel(COLORS.maroon), 0, 0, 0.11));
  const hand = (w: number, l: number, a: number, z: number) => at(mesh(slab(shape([[-w, -0.12], [w, -0.12], [w * 0.5, l], [-w * 0.5, l]]), 0.05, 0.015, 2), gold), 0, 0, z, a);
  g.add(hand(0.055, 0.42, 0, 0.18), hand(0.045, 0.66, -(Math.PI * 2 * 50) / 60, 0.22), mesh(new THREE.SphereGeometry(0.1, 20, 14), gold, 0, 0, 0.24));
  return g;
}

/** A layered flame: gold edge, red, orange and yellow tongues. */
export function flame(): THREE.Group {
  const f = (k: number) => {
    const s = new THREE.Shape();
    s.moveTo(0.06 * k, 0.92 * k);
    s.bezierCurveTo(0.12 * k, 0.5 * k, 0.62 * k, 0.24 * k, 0.6 * k, -0.24 * k);
    s.bezierCurveTo(0.58 * k, -0.62 * k, 0.28 * k, -0.8 * k, 0, -0.8 * k);
    s.bezierCurveTo(-0.32 * k, -0.8 * k, -0.6 * k, -0.6 * k, -0.6 * k, -0.22 * k);
    s.bezierCurveTo(-0.6 * k, 0.04 * k, -0.46 * k, 0.2 * k, -0.34 * k, 0.38 * k);
    s.bezierCurveTo(-0.28 * k, 0.24 * k, -0.22 * k, 0.16 * k, -0.12 * k, 0.12 * k);
    s.bezierCurveTo(-0.2 * k, 0.42 * k, -0.12 * k, 0.72 * k, 0.06 * k, 0.92 * k);
    return s;
  };
  const hot = (c: string, e: number) => new THREE.MeshPhysicalMaterial({ color: c, roughness: 0.18, clearcoat: 1, emissive: new THREE.Color(c), emissiveIntensity: e });
  return G(
    mesh(slab(f(1), 0.18, 0.07, 6), mat.metal('gold', 0.22)),
    at(mesh(slab(f(0.84), 0.16, 0.06, 6), hot('#e8331a', 0.35)), 0, -0.05, 0.08),
    at(mesh(slab(f(0.56), 0.14, 0.05, 5), hot('#ff8a14', 0.5)), 0.02, -0.22, 0.18),
    at(mesh(slab(f(0.3), 0.12, 0.04, 4), hot('#ffd84a', 0.6)), 0.02, -0.38, 0.27),
  );
}

export function cup(): THREE.Group {
  const gold = mat.metal('gold', 0.18);
  const prof: [number, number][] = [[0, -0.74], [0.36, -0.74], [0.38, -0.64], [0.3, -0.6], [0.3, -0.5], [0.12, -0.44], [0.07, -0.3], [0.07, -0.2], [0.14, -0.12], [0.36, 0.06], [0.47, 0.3], [0.5, 0.62], [0.54, 0.66], [0.47, 0.67], [0.42, 0.4], [0, 0.2]];
  const c = mesh(new THREE.LatheGeometry(prof.map(([x, y]) => new THREE.Vector2(x, y)), 48), new THREE.MeshPhysicalMaterial({ color: COLORS.gold, metalness: 1, roughness: 0.16, side: THREE.DoubleSide, clearcoat: 0.4 }), 0, -0.02, 0);
  c.scale.z = 0.62;
  const g = G(c, at(mesh(facetStar(5, 0.2, 0.45, 0.1, 0.03), mat.flat('silver', 0.12)), 0, 0.28, 0.3));
  for (const s of [1, -1]) {
    const h = mesh(new THREE.TorusGeometry(0.23, 0.05, 10, 32, Math.PI * 1.2), gold, s * 0.5, 0.36, 0);
    h.rotation.z = s === 1 ? -Math.PI * 0.62 : Math.PI * 0.42;
    g.add(h);
  }
  return g;
}

const BODIES: Record<string, Body> = {
  // An open book over a maroon shield: the first lessons.
  lesson: () => {
    const gold = mat.metal('gold');
    const g = G(mesh(slab(shield(), 0.26, 0.09, 6), gold), mesh(slab(shield(0.87), 0.12, 0.04, 4), mat.enamel(COLORS.maroon), 0, 0, 0.2));
    g.add(at(book(), 0, -0.08, 0.36));
    g.add(at(mesh(facetStar(8, 0.3, 0.5, 0.12, 0.04), mat.flat('gold')), 0, 0.72, 0.32));
    return { group: g, r: 1.42, metal: 'gold' };
  },

  // A target with an arrow in the bullseye: lessons without a mistake.
  perfect: () => {
    const sil = mat.metal('silver', 0.2);
    const g = G(mesh(facetStar(12, 1.42, 0.8, 0.12, 0.12), mat.flat('silver', 0.18)), disc(1.08, 0.2, sil, 0.1, 0.06));
    const bands: [number, string][] = [[0.96, COLORS.maroon], [0.72, COLORS.ivory], [0.48, COLORS.maroon], [0.24, '#d8a21f']];
    bands.forEach(([r, c], i) => { g.add(disc(r, 0.06, mat.enamel(c), 0.27 + i * 0.03, 0.02), ring(r, 0.028, sil, 0.32 + i * 0.03)); });
    const arrow = dart();
    arrow.position.z = 0.44;
    g.add(arrow);
    return { group: g, r: 1.42, metal: 'silver' };
  },

  // A court house with columns: section tests.
  section: () => {
    const br = mat.metal('bronze', 0.28);
    const hex = shape(Array.from({ length: 8 }, (_, i) => { const a = Math.PI / 8 + (i * Math.PI) / 4; return [1.4 * Math.cos(a), 1.4 * Math.sin(a)] as [number, number]; }));
    const inner = shape(Array.from({ length: 8 }, (_, i) => { const a = Math.PI / 8 + (i * Math.PI) / 4; return [1.2 * Math.cos(a), 1.2 * Math.sin(a)] as [number, number]; }));
    const g = G(mesh(slab(hex, 0.26, 0.09, 6), br), mesh(slab(inner, 0.08, 0.03, 3), mat.enamel('#143a5e'), 0, 0, 0.22));
    const t = court();
    g.add(at(t, 0, 0.02, 0.28));
    return { group: g, r: 1.42, metal: 'bronze' };
  },

  // The scales of justice on a silver medal: topic finals.
  final: () => {
    const sil = mat.metal('silver', 0.24);
    const g = G(mesh(coin(1.36, 0.2, 0.12), mat.struck('silver')), beads(1.12, 56, 0.035, sil, 0.24), disc(1.02, 0.05, mat.enamel(COLORS.maroon), 0.23, 0.02));
    const s = scales();
    s.scale.setScalar(0.94);
    g.add(at(s, 0, -0.02, 0.28));
    return { group: g, r: 1.36, metal: 'silver' };
  },

  // White-enamel star with "100": a perfect final test.
  final100: () => {
    const gold = mat.metal('gold');
    const white = new THREE.MeshPhysicalMaterial({ color: '#fbf7ee', roughness: 0.18, clearcoat: 1, clearcoatRoughness: 0.05, flatShading: true });
    const back = at(mesh(facetStar(8, 1.5, 0.62, 0.16, 0.06), mat.flat('gold', 0.18)), 0, 0, 0, Math.PI / 8);
    const g = G(back, mesh(facetStar(8, 1.56, 0.5, 0.3, 0.1), white, 0, 0, 0.08));
    for (let i = 0; i < 8; i++) { const a = Math.PI / 2 + (i * Math.PI) / 4; g.add(mesh(new THREE.SphereGeometry(0.075, 18, 14), gold, 1.55 * Math.cos(a), 1.55 * Math.sin(a), 0.14)); }
    g.add(disc(0.78, 0.2, gold, 0.24, 0.07), disc(0.67, 0.08, mat.enamel(COLORS.maroon), 0.4, 0.03), ring(0.7, 0.035, gold, 0.46));
    g.add(figures('100', 0.62, gold, 0.47));
    g.children[g.children.length - 1].position.y = -0.0;
    return { group: g, r: 1.58, metal: 'gold' };
  },

  // A stopwatch: the timed mock exam.
  mock: () => {
    const gold = mat.metal('gold');
    const g = G(mesh(coin(1.36, 0.2, 0.12), mat.struck('gold')), beads(1.13, 60, 0.032, gold, 0.24), at(dial(), 0, 0, 0.22));
    return { group: g, r: 1.36, metal: 'gold' };
  },

  // A sunburst around a golden topaz with "90": mock exams above 90%.
  mock90: () => {
    const gold = mat.metal('gold');
    const g = G(sunburst(24, 1.6, 0.8, mat.flat('gold', 0.16)), disc(0.86, 0.22, gold, 0.16, 0.07), disc(0.74, 0.06, mat.enamel('#0e2d52'), 0.34, 0.02), beads(0.8, 40, 0.032, gold, 0.38));
    g.add(figures('90', 0.86, gold, 0.4));
    for (let i = 0; i < 4; i++) { const a = Math.PI / 4 + (i * Math.PI) / 2; g.add(mesh(brilliant(0.17, 0.17), mat.gem('#ffb300'), 1.12 * Math.cos(a), 1.12 * Math.sin(a), 0.2), ringAt(0.18, 0.03, gold, 1.12 * Math.cos(a), 1.12 * Math.sin(a), 0.22)); }
    return { group: g, r: 1.6, metal: 'gold' };
  },

  // An iron medal with a burning flame: the streak.
  streak: () => {
    const gold = mat.metal('gold', 0.22);
    const g = G(mesh(coin(1.38, 0.22, 0.13), mat.struck('iron')), beads(1.13, 30, 0.05, gold, 0.25), disc(1.0, 0.06, mat.enamel('#1c1d22'), 0.24, 0.02));
    g.add(at(flame(), 0, 0, 0.28));
    return { group: g, r: 1.38, metal: 'iron' };
  },

  // A large ruby in a gold setting: correct answers.
  correct: () => {
    const gold = mat.metal('gold');
    const g = G(mesh(facetStar(16, 1.44, 0.86, 0.1, 0.1), mat.flat('gold', 0.18)), disc(1.16, 0.22, gold, 0.08, 0.08), ring(0.86, 0.09, gold, 0.32));
    for (let i = 0; i < 12; i++) {
      const a = (i * Math.PI) / 6;
      g.add(mesh(i % 2 ? new THREE.SphereGeometry(0.095, 20, 16) : brilliant(0.11, 0.12), i % 2 ? new THREE.MeshPhysicalMaterial({ color: '#fffaf0', roughness: 0.16, clearcoat: 1, sheen: 1, sheenColor: new THREE.Color('#ffd9e6') }) : mat.gem('#f4f8ff'), 1.02 * Math.cos(a), 1.02 * Math.sin(a), i % 2 ? 0.32 : 0.28));
    }
    g.add(mesh(brilliant(0.8, 0.52, 12), mat.gem('#c0052f'), 0, 0, 0.24));
    for (let i = 0; i < 6; i++) { const a = Math.PI / 6 + (i * Math.PI) / 3; g.add(mesh(new THREE.SphereGeometry(0.09, 16, 12), gold, 0.8 * Math.cos(a), 0.8 * Math.sin(a), 0.42)); }
    return { group: g, r: 1.44, metal: 'gold' };
  },

  // A podium: the first three of a competition.
  podium: () => {
    const sil = mat.metal('silver', 0.22);
    const g = G(mesh(coin(1.36, 0.2, 0.12), mat.struck('silver')), beads(1.12, 56, 0.035, sil, 0.24), disc(1.02, 0.05, mat.enamel('#0e3a5c'), 0.23, 0.02));
    const p = new THREE.Group();
    const step = (x: number, h: number, m: THREE.Material, d: number) => at(mesh(slab(rect(0.5, h), d, 0.03, 3), m), x, h / 2);
    p.add(step(0, 0.86, mat.metal('gold', 0.22), 0.34), step(-0.52, 0.58, mat.metal('silver', 0.18), 0.28), step(0.52, 0.4, mat.metal('bronze', 0.24), 0.24));
    g.add(at(p, 0, -0.68, 0.27));
    g.add(at(mesh(facetStar(5, 0.36, 0.45, 0.16, 0.06), mat.flat('gold')), 0, 0.52, 0.32));
    return { group: g, r: 1.36, metal: 'silver' };
  },

  // The winner's cup on a maroon star.
  champion: () => {
    const gold = mat.metal('gold', 0.18);
    const g = G(at(mesh(facetStar(8, 1.5, 0.66, 0.16, 0.06), mat.flat('gold', 0.18)), 0, 0, 0, Math.PI / 8), mesh(facetStar(8, 1.6, 0.52, 0.16, 0.1), new THREE.MeshPhysicalMaterial({ color: '#8d0a26', roughness: 0.5, metalness: 0.25, clearcoat: 0.3, flatShading: true, envMapIntensity: 0.7 }), 0, 0, 0.06));
    g.add(disc(0.96, 0.16, gold, 0.12, 0.06), disc(0.85, 0.05, mat.enamel(COLORS.maroonDeep), 0.25, 0.02));
    g.add(at(cup(), 0, 0, 0.36));
    return { group: g, r: 1.6, metal: 'gold' };
  },

  // An eye with a sapphire iris: confirmed mistake reports.
  report: () => {
    const gold = mat.metal('gold');
    const g = G(mesh(slab(shield(), 0.26, 0.09, 6), gold), mesh(slab(shield(0.87), 0.1, 0.04, 4), mat.enamel('#12324f'), 0, 0, 0.2));
    const lid = (k: number) => { const s = new THREE.Shape(); s.moveTo(-0.92 * k, 0); s.bezierCurveTo(-0.45 * k, 0.62 * k, 0.45 * k, 0.62 * k, 0.92 * k, 0); s.bezierCurveTo(0.45 * k, -0.62 * k, -0.45 * k, -0.62 * k, -0.92 * k, 0); return s; };
    g.add(at(mesh(slab(lid(1), 0.16, 0.06, 5), gold), 0, 0.02, 0.28), at(mesh(slab(lid(0.82), 0.12, 0.05, 5), new THREE.MeshPhysicalMaterial({ color: '#ffffff', roughness: 0.2, clearcoat: 1 })), 0, 0.02, 0.36));
    g.add(at(ring(0.33, 0.035, gold, 0), 0, 0.02, 0.5), at(mesh(brilliant(0.32, 0.2, 14), mat.gem('#1477d4')), 0, 0.02, 0.44), mesh(new THREE.SphereGeometry(0.12, 24, 18), new THREE.MeshPhysicalMaterial({ color: '#05070c', roughness: 0.05, clearcoat: 1 }), 0, 0.02, 0.6), mesh(new THREE.SphereGeometry(0.035, 12, 10), new THREE.MeshBasicMaterial({ color: '#ffffff' }), -0.07, 0.1, 0.72));
    for (const [x, a] of [[-0.42, 0.5], [0, 0], [0.42, -0.5]] as const) g.add(at(mesh(slab(rect(0.07, 0.26), 0.08, 0.03, 3), gold), x, 0.76 - Math.abs(x) * 0.22, 0.28, a));
    return { group: g, r: 1.42, metal: 'gold' };
  },
};

function ringAt(r: number, t: number, m: THREE.Material, x: number, y: number, z: number): THREE.Mesh {
  const o = ring(r, t, m, z);
  o.position.set(x, y, z);
  return o;
}

const RIBBONS: Record<string, [string, number][]> = {
  final: [['#6d0a20', 3], ['#f4efe6', 1], ['#6d0a20', 3], ['#f4efe6', 1], ['#6d0a20', 3]],
  final100: [['#e2ab2c', 1], ['#6d0a20', 4], ['#e2ab2c', 1.4], ['#6d0a20', 4], ['#e2ab2c', 1]],
  mock: [['#12324f', 4], ['#e2ab2c', 1], ['#f4efe6', 1.4], ['#e2ab2c', 1], ['#12324f', 4]],
  mock90: [['#e2ab2c', 3], ['#0e2d52', 2], ['#e2ab2c', 2], ['#0e2d52', 2], ['#e2ab2c', 3]],
  streak: [['#23242a', 3], ['#e8551a', 1.4], ['#ffb020', 1], ['#e8551a', 1.4], ['#23242a', 3]],
  correct: [['#a10528', 2], ['#4a0e17', 2], ['#a10528', 2], ['#4a0e17', 2], ['#a10528', 2]],
  podium: [['#0f6f9f', 3], ['#e9eef2', 2], ['#0f6f9f', 1], ['#e9eef2', 2], ['#0f6f9f', 3]],
  champion: [['#0092bc', 3], ['#d4142a', 3], ['#1f8a3f', 3]],
};

/** Pentagonal ribbon with a metal edge, small stars for the degree, and the ring the award hangs on. */
function suspension(id: string, tier: number, metal: MetalName, dark: boolean): THREE.Group {
  const g = new THREE.Group();
  const pent = (k: number) => shape([[-0.95 * k, 0.95], [-0.95 * k, -0.28], [0, -0.95 * k], [0.95 * k, -0.28], [0.95 * k, 0.95]]);
  const geo = slab(pent(1), 0.12, 0.04, 3);
  const uv = geo.getAttribute('uv');
  for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) / 1.9 + 0.5, uv.getY(i) / 1.9 + 0.5);
  g.add(mesh(geo, ribbonMaterial(RIBBONS[id] ?? RIBBONS.final)));
  const m = mat.metal(metal === 'iron' ? 'gold' : metal);
  g.add(at(mesh(slab(rect(2.02, 0.16), 0.2, 0.05, 4), m), 0, 0.95, -0.03));
  if (!dark) for (let i = 0; i < tier; i++) g.add(at(mesh(facetStar(8, 0.24, 0.5, 0.07, 0.04), mat.flat('gold', 0.3)), (i - (tier - 1) / 2) * 0.52, 0.36, 0.12));
  const r1 = mesh(new THREE.TorusGeometry(0.17, 0.045, 12, 32), m, 0, -1.02, 0.06);
  r1.rotation.y = Math.PI / 2.4;
  g.add(r1);
  return g;
}

export interface AwardModel { group: THREE.Group; height: number; width: number }

/** `locked` keeps the plain body without degree marks (the picture is then toned down in CSS). */
export function buildAward(id: string, tier: number, hangs: boolean): AwardModel {
  const make = BODIES[id] ?? BODIES.final;
  const { group: body, r, metal } = make(tier);
  const shown = Math.max(1, tier);
  const gold = mat.metal(metal === 'silver' ? 'silver' : metal === 'bronze' ? 'bronze' : 'gold', 0.26);
  const root = new THREE.Group();
  if (shown >= 2) {
    const o = { rx: r * 1.16, ry: r * 1.16, n: 11, leaf: 0.46, leafMat: gold, berries: true, spread: 0.44 };
    const w = new THREE.Group();
    const top = hangs ? 142 : 148;
    w.add(laurel({ ...o, from: 264, to: 270 - top }), laurel({ ...o, from: 276, to: 270 + top }));
    const knot = mesh(brilliant(0.17, 0.16), shown >= 3 ? mat.gem('#d10a35') : mat.flat('gold'), 0, -r * 1.16, 0.1);
    w.add(knot);
    w.position.z = 0.02;
    body.add(w);
    if (shown >= 3) {
      for (const d of [-118, -62, -152, -28]) {
        const a = (d * Math.PI) / 180;
        const x = r * 1.16 * Math.cos(a);
        const y = r * 1.16 * Math.sin(a);
        body.add(mesh(brilliant(0.12, 0.12), mat.gem('#d10a35'), x, y, 0.16), ringAt(0.125, 0.026, mat.metal('gold'), x, y, 0.17));
      }
    }
  }
  const pad = shown >= 2 ? 0.42 : 0.08;
  if (hangs) {
    const s = suspension(id, tier, metal, tier === 0);
    s.position.y = r + 1.16;
    // A loop joins the body to the ring.
    const loop = mesh(new THREE.TorusGeometry(0.12, 0.05, 10, 24), mat.metal(metal === 'iron' ? 'iron' : metal), 0, r + 0.04, 0.08);
    body.add(loop);
    const top = r + 1.16 + 1.05;
    const bottom = -(r + pad);
    root.add(body, s);
    body.position.z = 0;
    root.children.forEach((c) => { c.position.y -= (top + bottom) / 2; });
    return { group: root, height: top - bottom, width: 2 * (r + pad) };
  }
  root.add(body);
  return { group: root, height: 2 * (r + pad), width: 2 * (r + pad) };
}
