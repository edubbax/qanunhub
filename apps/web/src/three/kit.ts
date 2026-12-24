// Shared building blocks of the 3D insignia: procedural cloth, braid and metal materials, and small geometries
// (faceted stars, laurel, beads, gems). Everything is generated in code, so there are no textures to download.
import * as THREE from 'three';

export const COLORS = {
  olive: '#474a22', oliveDark: '#2f3116', red: '#a50d18', braid: '#eeb322', gold: '#f2b632', silver: '#dfe3e8', bronze: '#c07a45',
  iron: '#5a5e66', maroon: '#6d0a20', maroonDeep: '#3d0812', ivory: '#fbf6ea', green: '#1f7a3c', blue: '#0f8fc4',
};

const cache = new Map<string, unknown>();
/** One instance per key: materials and textures are shared by all the meshes of a page. */
function once<T>(key: string, make: () => T): T {
  if (!cache.has(key)) cache.set(key, make());
  return cache.get(key) as T;
}

function canvas(w: number, h: number, draw: (g: CanvasRenderingContext2D, w: number, h: number) => void): HTMLCanvasElement {
  const c = document.createElement('canvas');
  c.width = w;
  c.height = h;
  draw(c.getContext('2d')!, w, h);
  return c;
}

function texture(c: HTMLCanvasElement, srgb: boolean, repeat = 1): THREE.CanvasTexture {
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.repeat.set(repeat, repeat);
  t.anisotropy = 8;
  if (srgb) t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

/** Diagonal twill, the weave of uniform cloth, as a height map. */
const twill = () => once('twill', () => texture(canvas(64, 64, (g, w, h) => {
  g.fillStyle = '#808080';
  g.fillRect(0, 0, w, h);
  const s = 8;
  for (let y = 0; y < h; y += s) for (let x = 0; x < w; x += s) {
    const over = ((x + y) / s) % 4 < 2;
    const gr = over ? g.createLinearGradient(x, y, x + s, y) : g.createLinearGradient(x, y, x, y + s);
    gr.addColorStop(0, '#4a4a4a');
    gr.addColorStop(0.5, over ? '#e6e6e6' : '#b0b0b0');
    gr.addColorStop(1, '#4a4a4a');
    g.fillStyle = gr;
    g.fillRect(x, y, s, s);
  }
}), false, 2.6));

/** Metal-thread braid (galloon): small chevrons in rows. */
const galloon = () => once('galloon', () => texture(canvas(64, 64, (g, w, h) => {
  g.fillStyle = '#303030';
  g.fillRect(0, 0, w, h);
  g.lineCap = 'round';
  for (let i = -1; i < 9; i++) {
    const y = i * 8;
    for (const [c, lw] of [['#8a8a8a', 6], ['#f4f4f4', 2.6]] as const) {
      g.strokeStyle = c;
      g.lineWidth = lw;
      g.beginPath();
      g.moveTo(0, y);
      g.lineTo(w / 4, y + 8);
      g.lineTo(w / 2, y);
      g.lineTo((w * 3) / 4, y + 8);
      g.lineTo(w, y);
      g.stroke();
    }
  }
}), false, 1.6));

const sunray = () => once('sunray', () => texture(canvas(1024, 4, (g, w, h) => {
  let k = 0.5;
  for (let x = 0; x < w; x++) {
    k = 0.5 + 0.5 * Math.sin((x / w) * Math.PI * 2 * 90) * (0.6 + 0.4 * Math.sin((x / w) * Math.PI * 2 * 7));
    const v = Math.round(255 * k);
    g.fillStyle = `rgb(${v},${v},${v})`;
    g.fillRect(x, 0, 1, h);
  }
}), false));

const cloth = (color: string, sheen: string, scale = 1, glow = 0.35) => once(`cloth${color}${scale}`, () => new THREE.MeshPhysicalMaterial({
  color, roughness: 0.92, metalness: 0, sheen: glow, sheenRoughness: 0.5, sheenColor: new THREE.Color(sheen), bumpMap: twill(), bumpScale: 1.6 * scale,
}));

export const mat = {
  olive: () => cloth(COLORS.olive, '#a5a86a'),
  red: () => cloth(COLORS.red, '#ff6b60', 0.7, 0.12),
  white: () => cloth('#f1ece0', '#ffffff', 0.6),
  braid: () => once('braid', () => new THREE.MeshPhysicalMaterial({
    color: COLORS.braid, metalness: 0.6, roughness: 0.38, bumpMap: galloon(), bumpScale: 4, sheen: 0.4, sheenColor: new THREE.Color('#ffe9a0'),
  })),
  metal: (name: 'gold' | 'silver' | 'bronze' | 'iron', roughness = 0.24) => once(`m${name}${roughness}`, () => new THREE.MeshPhysicalMaterial({
    color: COLORS[name], metalness: 1, roughness: name === 'iron' ? Math.max(roughness, 0.36) : roughness, clearcoat: 0.25, clearcoatRoughness: 0.25,
  })),
  flat: (name: 'gold' | 'silver' | 'bronze' | 'iron', roughness = 0.2) => once(`f${name}${roughness}`, () => new THREE.MeshPhysicalMaterial({
    color: COLORS[name], metalness: 0.92, roughness, flatShading: true, clearcoat: 0.3, clearcoatRoughness: 0.2,
  })),
  /** Struck metal with fine rays engraved from the centre: for coin blanks, whose u coordinate runs around the coin. */
  struck: (name: 'gold' | 'silver' | 'bronze' | 'iron') => once(`s${name}`, () => new THREE.MeshPhysicalMaterial({
    color: COLORS[name], metalness: 1, roughness: name === 'iron' ? 0.42 : 0.3, bumpMap: sunray(), bumpScale: 2.2, clearcoat: 0.2, clearcoatRoughness: 0.3,
  })),
  enamel: (color: string) => once(`e${color}`, () => new THREE.MeshPhysicalMaterial({
    color, metalness: 0.1, roughness: 0.3, clearcoat: 0.6, clearcoatRoughness: 0.1, envMapIntensity: 0.55,
  })),
  gem: (color: string) => once(`g${color}`, () => new THREE.MeshPhysicalMaterial({
    color, metalness: 0.35, roughness: 0.04, flatShading: true, clearcoat: 1, clearcoatRoughness: 0.02, emissive: new THREE.Color(color), emissiveIntensity: 0.22, envMapIntensity: 1.9,
  })),
};

export type MetalName = 'gold' | 'silver' | 'bronze' | 'iron';

export function mesh(geo: THREE.BufferGeometry, m: THREE.Material, x = 0, y = 0, z = 0): THREE.Mesh {
  const o = new THREE.Mesh(geo, m);
  o.position.set(x, y, z);
  o.castShadow = true;
  o.receiveShadow = true;
  return o;
}

export function shape(points: [number, number][]): THREE.Shape {
  return new THREE.Shape(points.map(([x, y]) => new THREE.Vector2(x, y)));
}

/** Extrudes with a rounded edge; the front face lies at z = depth. */
export function slab(s: THREE.Shape, depth: number, bevel: number, segments = 4, curveSegments = 32): THREE.ExtrudeGeometry {
  const g = new THREE.ExtrudeGeometry(s, { depth: Math.max(0.001, depth - 2 * bevel), bevelEnabled: bevel > 0, bevelSize: bevel, bevelThickness: bevel, bevelOffset: -bevel, bevelSegments: segments, curveSegments });
  g.translate(0, 0, bevel);
  return g;
}

/** A star with a ridge along every ray, as struck in metal: `n` rays, outer radius r, valleys at r * inner, peak height h. */
export function facetStar(n: number, r: number, inner: number, h: number, base = 0.12 * h, alt = 1): THREE.BufferGeometry {
  const v: number[] = [];
  const at = (i: number, z: number): [number, number, number] => {
    const a = Math.PI / 2 + (i * Math.PI) / n;
    const ray = i % 2 === 0;
    const rad = ray ? r * (i % 4 === 0 ? 1 : alt) : r * inner;
    return [rad * Math.cos(a), rad * Math.sin(a), z];
  };
  for (let i = 0; i < 2 * n; i++) {
    const a = at(i, base);
    const b = at(i + 1, base);
    v.push(0, 0, base + h, ...a, ...b);
    const a0 = at(i, 0);
    const b0 = at(i + 1, 0);
    v.push(...a, ...a0, ...b, ...b, ...a0, ...b0);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3));
  g.computeVertexNormals();
  return g;
}

/** An almond leaf with a raised midrib, pointing along +x, its foot at the origin. */
export function leafGeometry(len: number, wid: number, h: number): THREE.BufferGeometry {
  return once(`leaf${len}${wid}${h}`, () => {
    const N = 7;
    const v: number[] = [];
    const w = (t: number) => wid * Math.sin(Math.PI * Math.pow(t, 0.8));
    const rib = (t: number) => h * (0.35 + 0.65 * Math.sin(Math.PI * t));
    for (let i = 0; i < N; i++) {
      const t0 = i / N;
      const t1 = (i + 1) / N;
      const p = (t: number, side: number): number[] => (side === 0 ? [t * len, 0, rib(t)] : [t * len, side * w(t), 0]);
      for (const s of [1, -1]) {
        const q = [p(t0, 0), p(t0, s), p(t1, 0), p(t1, 0), p(t0, s), p(t1, s)];
        if (s === 1) { [q[1], q[2]] = [q[2], q[1]]; [q[4], q[5]] = [q[5], q[4]]; }
        q.forEach((x) => v.push(...x));
      }
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3));
    g.computeVertexNormals();
    return g;
  });
}

/** Laurel along an ellipse arc (degrees, 0 = right, counter-clockwise): pairs of leaves, a stem and berries. */
export function laurel(o: { rx: number; ry: number; from: number; to: number; n: number; leaf: number; leafMat: THREE.Material; stemMat?: THREE.Material; berries?: boolean; spread?: number }): THREE.Group {
  const g = new THREE.Group();
  const geo = leafGeometry(o.leaf, o.leaf * 0.24, o.leaf * 0.16);
  const dir = Math.sign(o.to - o.from);
  const spread = o.spread ?? 0.5;
  const pts: THREE.Vector3[] = [];
  for (let i = 0; i <= o.n; i++) {
    const th = ((o.from + ((o.to - o.from) * i) / o.n) * Math.PI) / 180;
    const p = new THREE.Vector3(o.rx * Math.cos(th), o.ry * Math.sin(th), 0);
    pts.push(p);
    const tangent = Math.atan2(o.ry * Math.cos(th) * dir, -o.rx * Math.sin(th) * dir);
    const sides = i === o.n ? [0] : [spread, -spread];
    const k = 1 - 0.32 * (i / o.n);
    for (const s of sides) {
      const l = mesh(geo, o.leafMat, p.x, p.y, 0.02);
      l.rotation.z = tangent + s;
      l.rotation.x = s * 0.35;
      l.scale.setScalar(k);
      g.add(l);
    }
    if (o.berries && i > 0 && i < o.n && i % 2 === 1) g.add(mesh(new THREE.SphereGeometry(o.leaf * 0.09, 10, 8), o.leafMat, p.x, p.y, o.leaf * 0.12));
  }
  g.add(mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 24, o.leaf * 0.045, 6), o.stemMat ?? o.leafMat, 0, 0, 0.02));
  return g;
}

/** A ring of small beads, the pearled border of struck medals. */
export function beads(radius: number, count: number, size: number, m: THREE.Material, z = 0): THREE.InstancedMesh {
  const o = new THREE.InstancedMesh(new THREE.SphereGeometry(size, 10, 8), m, count);
  const t = new THREE.Matrix4();
  for (let i = 0; i < count; i++) {
    const a = (i / count) * Math.PI * 2;
    o.setMatrixAt(i, t.makeTranslation(radius * Math.cos(a), radius * Math.sin(a), z));
  }
  o.castShadow = o.receiveShadow = true;
  return o;
}

/** A coin blank: raised rounded rim, sunken field with a slight dome. The field lies near z = `t`. */
export function coin(r: number, t: number, rim = 0.09): THREE.BufferGeometry {
  const p: [number, number][] = [
    [0, 0], [r - 0.03, 0], [r, 0.03], [r, t + rim * 0.55], [r - 0.02, t + rim * 0.9], [r - rim * 0.5, t + rim], [r - rim, t + rim * 0.8], [r - rim * 1.35, t + 0.005], [r * 0.6, t + 0.02], [0, t + 0.045],
  ];
  const g = new THREE.LatheGeometry(p.map(([x, y]) => new THREE.Vector2(x, y)), 96);
  g.rotateX(Math.PI / 2);
  // Lathe winding faces inward after the rotation: flip so the front is lit.
  const idx = g.getIndex()!;
  for (let i = 0; i < idx.count; i += 3) {
    const a = idx.getX(i);
    idx.setX(i, idx.getX(i + 2));
    idx.setX(i + 2, a);
  }
  g.computeVertexNormals();
  return g;
}

/** A brilliant-cut stone seen from above, table facing +z. */
export function brilliant(r: number, h: number, sides = 8): THREE.BufferGeometry {
  const v: number[] = [];
  const ring = (rad: number, z: number, off: number) => Array.from({ length: sides }, (_, i) => {
    const a = ((i + off) / sides) * Math.PI * 2;
    return [rad * Math.cos(a), rad * Math.sin(a), z];
  });
  const table = ring(r * 0.52, h, 0);
  const star = ring(r * 0.78, h * 0.72, 0.5);
  const girdle = ring(r, h * 0.28, 0);
  const low = ring(r * 0.96, 0, 0.5);
  const tri = (a: number[], b: number[], c: number[]) => v.push(...a, ...b, ...c);
  for (let i = 0; i < sides; i++) {
    const j = (i + 1) % sides;
    tri([0, 0, h], table[i], table[j]);
    tri(table[i], star[i], table[j]);
    tri(table[i], girdle[i], star[i]);
    tri(star[i], girdle[i], girdle[j]);
    tri(star[i], girdle[j], table[j]);
    tri(girdle[i], low[i], girdle[j]);
    tri(girdle[j], low[i], low[j]);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3));
  g.computeVertexNormals();
  return g;
}

/** Ribbon cloth with vertical stripes [colour, width share] and fine horizontal ribs. */
export function ribbonMaterial(stripes: [string, number][]): THREE.MeshPhysicalMaterial {
  const key = JSON.stringify(stripes);
  return once(`r${key}`, () => {
    const total = stripes.reduce((a, s) => a + s[1], 0);
    const map = texture(canvas(256, 8, (g, w, h) => {
      let x = 0;
      for (const [c, share] of stripes) {
        const sw = (share / total) * w;
        g.fillStyle = c;
        g.fillRect(Math.floor(x), 0, Math.ceil(sw) + 1, h);
        x += sw;
      }
    }), true);
    const ribs = once('ribs', () => texture(canvas(8, 256, (g, w, h) => {
      for (let y = 0; y < h; y++) {
        const k = 128 + 110 * Math.sin((y / h) * Math.PI * 2 * 32);
        g.fillStyle = `rgb(${k},${k},${k})`;
        g.fillRect(0, y, w, 1);
      }
    }), false));
    return new THREE.MeshPhysicalMaterial({ map, color: '#c4bcbc', bumpMap: ribs, bumpScale: 1.1, roughness: 0.6, sheen: 0.12, sheenRoughness: 0.4, sheenColor: new THREE.Color('#fff4e8'), envMapIntensity: 0.55 });
  });
}
