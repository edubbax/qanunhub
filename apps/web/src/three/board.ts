// 3D shoulder boards. The composition of every board follows the regulation set used since the 2D version:
//   warrant officers  flat chamfered board, red piping, red chevron, two (Gizir) or three (Baş gizir) yellow bars
//   junior officers   pointed board, one to four stars in a column
//   senior officers   the same board with a laurel wreath under one to three stars
//   generals          gold braid with an olive field, one to three stars, a crescent and two silver stars at the foot
//   Army General      red-piped olive board, one large star over the state emblem
// Board units: the 60 x 150 drawing grid, centred and divided by 10.
import { rankByCode } from '@qanunhub/core';
import * as THREE from 'three';
import { COLORS, facetStar, laurel, mat, mesh, slab } from './kit';

const X = (x: number) => (x - 30) / 10;
const Y = (y: number) => (75 - y) / 10;
const DEPTH = 0.5;

function pathShape(kind: 'flat' | 'pointed' | 'arch', inset = 0): THREE.Shape {
  const s = new THREE.Shape();
  const l = 6 + inset;
  const r = 54 - inset;
  const b = 146 - inset;
  const c = 4;
  s.moveTo(X(l + c), Y(b));
  s.lineTo(X(r - c), Y(b));
  s.quadraticCurveTo(X(r), Y(b), X(r), Y(b - c));
  if (kind === 'flat') {
    s.lineTo(X(r), Y(15 + inset));
    s.lineTo(X(43), Y(4 + inset));
    s.lineTo(X(17), Y(4 + inset));
    s.lineTo(X(l), Y(15 + inset));
  } else if (kind === 'pointed') {
    s.lineTo(X(r), Y(40));
    s.lineTo(X(35), Y(8 + inset));
    s.quadraticCurveTo(X(30), Y(2.5 + inset), X(25), Y(8 + inset));
    s.lineTo(X(l), Y(40));
  } else {
    s.lineTo(X(r), Y(30));
    s.absellipse(X(30), Y(30), 2.4 - inset / 10, 2.6 - inset / 10, 0, Math.PI, false, 0);
  }
  s.lineTo(X(l), Y(b - c));
  s.quadraticCurveTo(X(l), Y(b), X(l + c), Y(b));
  return s;
}

/** The olive field inside the generals' braid. */
function generalField(): THREE.Shape {
  const s = new THREE.Shape();
  s.moveTo(X(15), Y(42));
  s.quadraticCurveTo(X(15), Y(24), X(30), Y(11));
  s.quadraticCurveTo(X(45), Y(24), X(45), Y(42));
  s.lineTo(X(45), Y(111));
  s.lineTo(X(30), Y(123));
  s.lineTo(X(15), Y(111));
  s.closePath();
  return s;
}

function tubeAlong(s: THREE.Shape, radius: number, m: THREE.Material, z: number, closed = true): THREE.Mesh {
  const pts = s.getSpacedPoints(160).map((p) => new THREE.Vector3(p.x, p.y, 0));
  if (closed && pts[0].distanceTo(pts[pts.length - 1]) < 1e-3) pts.pop();
  return mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, closed, 'catmullrom', 0.2), 360, radius, 10, closed), m, 0, 0, z);
}

function band(points: [number, number][], m: THREE.Material, depth: number, z: number, bevel = 0.05): THREE.Mesh {
  return mesh(slab(new THREE.Shape(points.map(([x, y]) => new THREE.Vector2(X(x), Y(y)))), depth, bevel, 3), m, 0, 0, z);
}

const star8 = (r: number) => facetStar(8, r, 0.56, r * 0.3, 0.07);

/** Uniform button: a domed disc with a rim, an eight-pointed star and a crescent. */
function button(r: number): THREE.Group {
  const g = new THREE.Group();
  const gold = mat.metal('gold', 0.26);
  const profile: [number, number][] = [[0, 0], [r, 0], [r * 1.02, 0.08], [r * 0.97, 0.15], [r * 0.88, 0.16], [r * 0.84, 0.11], [r * 0.7, 0.18], [r * 0.4, 0.25], [0, 0.28]];
  const geo = new THREE.LatheGeometry(profile.map(([a, b]) => new THREE.Vector2(Math.max(0, a), b)), 48);
  geo.rotateX(Math.PI / 2);
  const dome = mesh(geo, gold.clone());
  (dome.material as THREE.Material).side = THREE.DoubleSide;
  g.add(dome);
  g.add(mesh(facetStar(8, r * 0.3, 0.5, 0.05, 0.02), mat.flat('gold', 0.18), r * 0.16, 0, 0.25));
  const crescent = mesh(new THREE.TorusGeometry(r * 0.44, r * 0.075, 8, 28, Math.PI * 1.35), gold, 0, 0, 0.23);
  crescent.rotation.z = Math.PI * 0.325;
  g.add(crescent);
  return g;
}

/** The laurel wreath of the senior officers. */
function wreath(cy: number): THREE.Group {
  const g = new THREE.Group();
  const gold = mat.metal('gold', 0.26);
  const o = { rx: 1.36, ry: 1.02, n: 7, leaf: 0.62, leafMat: gold, berries: true, spread: 0.46 };
  g.add(laurel({ ...o, from: 262, to: 372 }), laurel({ ...o, from: 278, to: 168 }));
  g.add(mesh(new THREE.SphereGeometry(0.15, 16, 12), gold, 0, -1.02, 0.08));
  for (const s of [1, -1]) {
    const tail = mesh(new THREE.CapsuleGeometry(0.055, 0.32, 4, 8), gold, s * 0.16, -1.2, 0.05);
    tail.rotation.z = s * 0.7;
    g.add(tail);
  }
  g.position.y = Y(cy);
  return g;
}

/** The state emblem on the Army General's board. */
function emblem(r: number): THREE.Group {
  const g = new THREE.Group();
  const gold = mat.metal('gold', 0.24);
  const disc = (rad: number, h: number, m: THREE.Material, z: number) => {
    const c = mesh(new THREE.CylinderGeometry(rad, rad, h, 64), m, 0, 0, z);
    c.rotation.x = Math.PI / 2;
    return c;
  };
  const ring = (rad: number, z: number, t = 0.045) => mesh(new THREE.TorusGeometry(rad, t, 10, 72), gold, 0, 0, z);
  g.add(disc(r, 0.14, gold, 0.07));
  g.add(disc(r * 0.93, 0.05, mat.enamel(COLORS.blue), 0.155), ring(r * 0.95, 0.17));
  g.add(disc(r * 0.76, 0.05, mat.enamel('#c9202c'), 0.18), ring(r * 0.77, 0.2, 0.035));
  g.add(disc(r * 0.6, 0.05, mat.enamel(COLORS.green), 0.2), ring(r * 0.6, 0.22, 0.03));
  g.add(mesh(facetStar(8, r * 0.76, 0.5, 0.1, 0.03), new THREE.MeshPhysicalMaterial({ color: '#ffffff', roughness: 0.3, clearcoat: 1, flatShading: true }), 0, 0, 0.21));
  const f = new THREE.Shape();
  f.moveTo(0, r * 0.4);
  f.bezierCurveTo(r * 0.1, r * 0.2, r * 0.26, r * 0.08, r * 0.2, -r * 0.12);
  f.bezierCurveTo(r * 0.16, -r * 0.26, r * 0.06, -r * 0.28, 0, -r * 0.28);
  f.bezierCurveTo(-r * 0.06, -r * 0.28, -r * 0.16, -r * 0.26, -r * 0.2, -r * 0.12);
  f.bezierCurveTo(-r * 0.26, r * 0.08, -r * 0.1, r * 0.2, 0, r * 0.4);
  g.add(mesh(slab(f, 0.1, 0.035, 4), mat.enamel('#dd1f26'), 0, 0, 0.27));
  // Oak on one side, wheat on the other, tied at the foot.
  g.add(laurel({ rx: r * 1.12, ry: r * 1.12, from: 264, to: 186, n: 7, leaf: r * 0.36, leafMat: mat.enamel('#2f8a3d'), stemMat: gold }));
  g.add(laurel({ rx: r * 1.12, ry: r * 1.12, from: 276, to: 354, n: 8, leaf: r * 0.28, leafMat: gold, spread: 0.34 }));
  return g;
}

/** Star centres on the drawing grid, as on the regulation boards. */
const STARS: Record<string, { ys: number[]; r: number }> = {
  kl: { ys: [112], r: 1.08 }, l: { ys: [112, 88], r: 1.08 }, bl: { ys: [124, 100, 76], r: 1.08 }, kapitan: { ys: [128, 104, 80, 56], r: 1.08 },
  mayor: { ys: [94], r: 1.1 }, pl: { ys: [94, 70], r: 1.1 }, polkovnik: { ys: [94, 70, 46], r: 1.1 },
  gm: { ys: [75], r: 1.2 }, gl: { ys: [62, 90], r: 1.2 }, gp: { ys: [48, 73, 98], r: 1.16 }, og: { ys: [70], r: 1.62 },
};

export function buildBoard(code: string): THREE.Group {
  const rank = rankByCode(code) ?? rankByCode('gizir')!;
  const g = new THREE.Group();
  const nco = rank.tier === 'nco';
  const general = rank.tier === 'general';
  const army = rank.tier === 'army';
  const kind = nco ? 'flat' : general || army ? 'arch' : 'pointed';

  if (general) {
    g.add(mesh(slab(pathShape('arch'), DEPTH, 0.16, 6, 48), mat.braid()));
    const field = generalField();
    g.add(mesh(slab(field, 0.12, 0.05, 3), mat.olive(), 0, 0, DEPTH - 0.06));
    g.add(tubeAlong(field, 0.07, mat.metal('gold', 0.34), DEPTH + 0.03));
    g.add(tubeAlong(pathShape('arch', 0.6), 0.14, mat.red(), DEPTH * 0.5));
    // White chevron, crescent and two silver stars at the foot.
    g.add(band([[15.5, 107], [30, 118.5], [44.5, 107], [44.5, 110.5], [30, 122], [15.5, 110.5]], mat.white(), 0.12, DEPTH + 0.02, 0.03));
    const c = new THREE.Shape();
    c.absarc(0, 0, 1.36, Math.PI * 1.06, Math.PI * 1.94, false);
    c.absarc(0, 0.56, 1.36, Math.PI * 1.83, Math.PI * 1.17, true);
    g.add(mesh(slab(c, 0.3, 0.13, 8, 48), mat.metal('gold', 0.24), 0, Y(126.5), DEPTH));
    for (const x of [18.2, 41.8]) g.add(mesh(facetStar(5, 0.36, 0.45, 0.12, 0.04), mat.flat('silver', 0.16), X(x), Y(137), DEPTH));
  } else {
    g.add(mesh(slab(pathShape(kind), DEPTH, 0.18, 6, 48), mat.olive()));
    if (nco || army) g.add(tubeAlong(pathShape(kind, 0.6), 0.16, mat.red(), DEPTH * 0.52));
    else g.add(tubeAlong(pathShape(kind, 1.8), 0.035, mat.metal('gold', 0.5), DEPTH - 0.02));
  }
  if (nco) {
    const bg = rank.code === 'bg';
    const top = bg ? 66 : 76;
    g.add(band([[7.4, top], [30, top + 28], [52.6, top], [52.6, top + 7.4], [30, top + 35.4], [7.4, top + 7.4]], mat.red(), 0.12, DEPTH - 0.02));
    for (const y of bg ? [102, 114, 126] : [114, 126]) g.add(band([[7.4, y], [52.6, y], [52.6, y + 8.6], [7.4, y + 8.6]], mat.braid(), 0.12, DEPTH - 0.02));
  }

  const b = button(army ? 0.62 : 0.72);
  b.position.set(0, Y(nco ? 23 : general ? 27 : army ? 20 : 25), DEPTH - 0.02);
  g.add(b);

  const st = STARS[rank.code];
  if (st) for (const y of st.ys) g.add(mesh(star8(st.r), mat.flat('gold', 0.2), 0, Y(y), DEPTH));
  if (rank.tier === 'senior') {
    const w = wreath(120);
    w.position.z = DEPTH;
    g.add(w);
  }
  if (army) {
    const e = emblem(1.55);
    e.position.set(0, Y(114), DEPTH);
    g.add(e);
  }
  g.position.z = -DEPTH / 2;
  const root = new THREE.Group();
  root.add(g);
  return root;
}
