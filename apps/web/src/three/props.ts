// Small 3D objects drawn as stills for the interface: activity icons, the lives' star, the stops on the learning path.
import * as THREE from 'three';
import { beads, COLORS, facetStar, laurel, mat, mesh, shape, slab } from './kit';
import { at, book, circle, court, cup, dart, dial, disc, figures, flame, G, rect, ring, scales, shield } from './medal';

const ivory = () => new THREE.MeshPhysicalMaterial({ color: COLORS.ivory, roughness: 0.4, clearcoat: 0.7 });

/** A thick token lying on the path; the rim is visible because the pictures are taken from slightly above. */
function token(face: THREE.Material, rim: THREE.Material, bead = true): THREE.Group {
  const g = G(mesh(slab(circle(1.3), 0.55, 0.12, 6, 96), rim), disc(1.08, 0.08, face, 0.5, 0.03), ring(1.1, 0.055, rim, 0.56));
  if (bead) g.add(beads(1.2, 40, 0.04, rim, 0.55));
  return g;
}
const steel = () => new THREE.MeshPhysicalMaterial({ color: '#9a9196', metalness: 0.35, roughness: 0.5 });
const steelFace = () => new THREE.MeshPhysicalMaterial({ color: '#bcb3b8', metalness: 0.1, roughness: 0.6 });

function check(): THREE.Shape { return shape([[-0.62, 0.02], [-0.42, 0.22], [-0.14, -0.08], [0.44, 0.52], [0.64, 0.32], [-0.14, -0.48]]); }
function lock(m: THREE.Material): THREE.Group {
  const arc = mesh(new THREE.TorusGeometry(0.24, 0.07, 10, 28, Math.PI), m, 0, 0.12, 0.08);
  return G(at(mesh(slab(rect(0.78, 0.6), 0.16, 0.05, 4), m), 0, -0.22), arc);
}
function triangle(): THREE.Shape { return shape([[-0.32, -0.48], [-0.32, 0.48], [0.54, 0]]); }

export const PROPS: Record<string, () => THREE.Group> = {
  star: () => G(mesh(facetStar(8, 1.45, 0.56, 0.44, 0.14), mat.flat('gold', 0.2))),
  flame: () => { const f = flame(); f.scale.setScalar(1.55); return G(f); },
  book: () => {
    const b = book();
    b.scale.setScalar(1.75);
    return G(b, at(mesh(slab(rect(0.16, 1.1), 0.1, 0.03, 3), mat.enamel('#a10528')), 0.86, -0.5, 0.36));
  },
  target: () => {
    const g = new THREE.Group();
    ([[1.24, COLORS.maroon], [0.93, COLORS.ivory], [0.62, COLORS.maroon], [0.3, '#e2ab2c']] as const).forEach(([r, c], i) => g.add(disc(r, i ? 0.08 : 0.24, mat.enamel(c), i ? 0.2 + i * 0.04 : 0, 0.03), ring(r, 0.035, mat.metal('gold'), 0.24 + i * 0.04)));
    const d = dart();
    d.position.z = 0.4;
    d.scale.setScalar(1.05);
    return G(g, d);
  },
  clock: () => {
    const gold = mat.metal('gold');
    const d = dial();
    d.scale.setScalar(1.28);
    const crown = mesh(new THREE.CylinderGeometry(0.16, 0.16, 0.3, 24), gold, 0, 1.4, 0.1);
    const g = G(d, crown, mesh(new THREE.CylinderGeometry(0.24, 0.24, 0.16, 28), gold, 0, 1.6, 0.1));
    for (const s of [1, -1]) { const b = mesh(new THREE.CylinderGeometry(0.1, 0.1, 0.26, 18), gold, s * 0.92, 1.1, 0.1); b.rotation.z = -s * 0.7; g.add(b); }
    g.position.y = -0.2;
    return G(g);
  },
  hourglass: () => {
    const gold = mat.metal('gold');
    const glass = new THREE.MeshPhysicalMaterial({ color: '#ffffff', roughness: 0.04, metalness: 0, transparent: true, opacity: 0.32, clearcoat: 1, side: THREE.DoubleSide, envMapIntensity: 1.6 });
    const sand = new THREE.MeshPhysicalMaterial({ color: '#a10528', roughness: 0.7 });
    const lathe = (p: [number, number][], m: THREE.Material) => mesh(new THREE.LatheGeometry(p.map(([x, y]) => new THREE.Vector2(x, y)), 48), m);
    const bulb: [number, number][] = [[0.78, -1.05], [0.8, -0.8], [0.62, -0.4], [0.2, -0.12], [0.08, 0], [0.2, 0.12], [0.62, 0.4], [0.8, 0.8], [0.78, 1.05]];
    const g = G(lathe([[0, -1.04], [0.74, -1.04], [0.74, -0.82], [0.4, -0.62], [0, -0.42]], sand), lathe([[0, 0.02], [0.05, 0.04], [0.2, 0.17], [0.54, 0.4], [0.62, 0.52], [0, 0.46]], sand), mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.6, 8), sand, 0, -0.25, 0), lathe(bulb, glass));
    for (const y of [-1.18, 1.18]) { const c = mesh(slab(circle(1.02), 0.24, 0.08, 5, 64), gold, 0, y - 0.12, 0); c.rotation.x = -Math.PI / 2; g.add(c); }
    for (let i = 0; i < 3; i++) { const a = (i * Math.PI * 2) / 3 + 0.5; g.add(mesh(new THREE.CylinderGeometry(0.06, 0.06, 2.2, 14), gold, 0.9 * Math.sin(a), 0, 0.9 * Math.cos(a))); }
    g.rotation.z = -0.2;
    g.rotation.x = 0.22;
    return G(g);
  },
  number: () => {
    const tile = (w: number) => { const s = new THREE.Shape(); const r = 0.3; const h = 2.2; s.moveTo(-w / 2 + r, -h / 2); s.lineTo(w / 2 - r, -h / 2); s.quadraticCurveTo(w / 2, -h / 2, w / 2, -h / 2 + r); s.lineTo(w / 2, h / 2 - r); s.quadraticCurveTo(w / 2, h / 2, w / 2 - r, h / 2); s.lineTo(-w / 2 + r, h / 2); s.quadraticCurveTo(-w / 2, h / 2, -w / 2, h / 2 - r); s.lineTo(-w / 2, -h / 2 + r); s.quadraticCurveTo(-w / 2, -h / 2, -w / 2 + r, -h / 2); return s; };
    return G(mesh(slab(tile(2.6), 0.3, 0.1, 6), mat.metal('gold')), mesh(slab(tile(2.3), 0.12, 0.04, 4), ivory(), 0, 0, 0.24), at(figures('10', 1.5, mat.enamel(COLORS.maroon), 0), 0, 0, 0.36), ...[-0.62, 0.62].map((x) => mesh(new THREE.TorusGeometry(0.16, 0.055, 10, 24), mat.metal('silver'), x, 1.08, 0.24)));
  },
  scales: () => { const s = scales(); s.scale.setScalar(1.72); return G(s); },
  cup: () => { const c = cup(); c.scale.setScalar(1.75); return G(c); },
  court: () => { const c = court('gold', COLORS.maroon); c.scale.setScalar(1.36); return G(c); },
  ai: () => {
    const s = new THREE.Shape();
    s.absarc(0, 0.12, 1.22, -Math.PI * 0.62, Math.PI * 1.22, false);
    s.lineTo(-1.12, -1.32);
    s.closePath();
    const inner = new THREE.Shape();
    inner.absarc(0, 0.12, 1.03, 0, Math.PI * 2, false);
    return G(mesh(slab(s, 0.3, 0.1, 6, 72), mat.metal('gold')), mesh(slab(inner, 0.1, 0.04, 4, 72), mat.enamel(COLORS.maroon), 0, 0, 0.24), mesh(facetStar(4, 0.74, 0.36, 0.26, 0.05), mat.flat('gold', 0.18), 0, 0.12, 0.34), mesh(facetStar(4, 0.26, 0.36, 0.1, 0.04), mat.flat('gold', 0.18), 0.52, 0.66, 0.34));
  },
  // A wax seal pressed with the eight-pointed star: the day's plan is complete.
  seal: () => {
    const wax = new THREE.MeshPhysicalMaterial({ color: '#74061b', roughness: 0.36, clearcoat: 0.55, clearcoatRoughness: 0.22, envMapIntensity: 0.62 });
    const s = new THREE.Shape();
    const N = 90;
    for (let i = 0; i <= N; i++) {
      const a = (i / N) * Math.PI * 2;
      const r = 1.3 + 0.07 * Math.sin(a * 5 + 0.6) + 0.05 * Math.sin(a * 9 + 2) + 0.04 * Math.sin(a * 3);
      if (i === 0) s.moveTo(r * Math.cos(a), r * Math.sin(a)); else s.lineTo(r * Math.cos(a), r * Math.sin(a));
    }
    const l = { rx: 0.8, ry: 0.8, n: 8, leaf: 0.3, leafMat: wax, spread: 0.4 };
    return G(mesh(slab(s, 0.42, 0.18, 8), wax), ring(1.0, 0.07, wax, 0.42), mesh(facetStar(8, 0.5, 0.52, 0.16, 0.06), wax, 0, 0, 0.4), at(laurel({ ...l, from: 264, to: 128 }), 0, 0, 0.4), at(laurel({ ...l, from: 276, to: 412 }), 0, 0, 0.4));
  },

  // Stops on the path.
  'node-done': () => { const gold = mat.metal('gold', 0.26); const t = token(mat.struck('gold'), gold); t.add(mesh(slab(check(), 0.18, 0.06, 5), ivory(), 0, 0, 0.54)); return G(t); },
  'node-now': () => { const t = token(mat.enamel('#8b0a26'), mat.metal('gold', 0.24)); t.add(mesh(slab(triangle(), 0.2, 0.07, 5), mat.metal('gold', 0.2), -0.04, 0, 0.55)); return G(t); },
  'node-locked': () => { const t = token(steelFace(), steel(), false); t.add(at(lock(new THREE.MeshPhysicalMaterial({ color: '#7f767b', roughness: 0.5, metalness: 0.2 })), 0, 0, 0.54)); return G(t); },
  'test-done': () => { const s = G(mesh(slab(shield(1.02), 0.5, 0.12, 6), mat.metal('gold', 0.26)), mesh(slab(shield(0.84), 0.1, 0.04, 4), mat.struck('gold'), 0, 0, 0.44)); s.add(mesh(slab(check(), 0.18, 0.06, 5), ivory(), 0, 0.12, 0.52)); return s; },
  'test-now': () => { const c = court('gold', '#8b0a26'); c.scale.setScalar(0.74); return G(mesh(slab(shield(1.02), 0.5, 0.12, 6), mat.metal('gold', 0.24)), mesh(slab(shield(0.86), 0.1, 0.04, 4), mat.enamel('#8b0a26'), 0, 0, 0.44), at(c, 0, 0.16, 0.52)); },
  'test-locked': () => { const c = lock(new THREE.MeshPhysicalMaterial({ color: '#7f767b', roughness: 0.5, metalness: 0.2 })); return G(mesh(slab(shield(1.02), 0.5, 0.12, 6), steel()), mesh(slab(shield(0.86), 0.1, 0.04, 4), steelFace(), 0, 0, 0.44), at(c, 0, 0.16, 0.52)); },
  final: () => {
    const g = G(at(mesh(facetStar(8, 1.42, 0.68, 0.2, 0.3), mat.flat('gold', 0.18)), 0, 0, 0, Math.PI / 8), mesh(facetStar(8, 1.5, 0.56, 0.24, 0.34), new THREE.MeshPhysicalMaterial({ color: '#8d0a26', roughness: 0.45, metalness: 0.25, clearcoat: 0.4, flatShading: true })), disc(0.74, 0.2, mat.metal('gold'), 0.4, 0.07));
    const c = cup();
    c.scale.setScalar(0.72);
    g.add(disc(0.62, 0.06, mat.enamel(COLORS.maroonDeep), 0.56, 0.02), at(c, 0, 0, 0.72));
    return g;
  },
  'final-locked': () => G(at(mesh(facetStar(8, 1.42, 0.68, 0.2, 0.3), steel()), 0, 0, 0, Math.PI / 8), mesh(facetStar(8, 1.5, 0.56, 0.24, 0.34), new THREE.MeshPhysicalMaterial({ color: '#b3aaaf', roughness: 0.55, flatShading: true })), disc(0.74, 0.2, steelFace(), 0.4, 0.07), at(lock(new THREE.MeshPhysicalMaterial({ color: '#7f767b', roughness: 0.5 })), 0, 0, 0.6)),
};
