// The studio around a 3D insignia: renderer, image-based light from softboxes, a key light with soft shadows, camera.
import * as THREE from 'three';

/** A dark studio with softboxes; metals look like metal because they have something bright to reflect. */
function studio(renderer: THREE.WebGLRenderer): THREE.Texture {
  const s = new THREE.Scene();
  s.background = new THREE.Color('#6b5f58');
  const box = (color: string, power: number, w: number, h: number, p: [number, number, number]) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(color).multiplyScalar(power), side: THREE.DoubleSide }));
    m.position.set(...p);
    m.lookAt(0, 0, 0);
    s.add(m);
  };
  // Facets tilted 15-35 degrees reflect a ring 30-70 degrees off the camera axis: light that ring, unevenly.
  box('#fffaf0', 7, 9, 4, [-2, 7, 6]);
  box('#ffffff', 4.2, 4, 7, [-7, 1, 6]);
  box('#ffe9c4', 3, 3, 7, [7, 1, 5.5]);
  box('#ffdca8', 1.5, 9, 3, [1, -7, 6]);
  box('#ffe8bd', 3.4, 4, 3.4, [-2.2, 2.6, 11]);
  box('#ffe2b0', 1.5, 7, 5, [2, -2, 12]);
  box('#b8ccff', 3, 9, 2, [2, 5, -8]);
  const gen = new THREE.PMREMGenerator(renderer);
  const env = gen.fromScene(s, 0.025).texture;
  gen.dispose();
  return env;
}

export interface Stage {
  renderer: THREE.WebGLRenderer;
  scene: THREE.Scene;
  camera: THREE.PerspectiveCamera;
  /** Holds the model: rotate this one. */
  pivot: THREE.Group;
  setModel(m: THREE.Object3D | null, height: number, width: number): void;
  resize(w: number, h: number, dpr: number): void;
  render(): void;
  dispose(): void;
}

export function createStage(canvas: HTMLCanvasElement, opts: { preserve?: boolean; margin?: number } = {}): Stage {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: opts.preserve, powerPreference: 'low-power' });
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFShadowMap;
  const scene = new THREE.Scene();
  scene.environment = studio(renderer);
  scene.environmentIntensity = 0.85;
  const key = new THREE.DirectionalLight('#fff3e0', 2.6);
  key.position.set(-5, 8, 12);
  key.castShadow = true;
  key.shadow.mapSize.set(2048, 2048);
  key.shadow.radius = 5;
  key.shadow.bias = -0.0006;
  key.shadow.normalBias = 0.02;
  Object.assign(key.shadow.camera, { left: -9, right: 9, top: 9, bottom: -9, near: 1, far: 30 });
  scene.add(key);
  const camera = new THREE.PerspectiveCamera(20, 1, 0.1, 200);
  const pivot = new THREE.Group();
  scene.add(pivot);
  let model: THREE.Object3D | null = null;
  let size = { h: 10, w: 5 };
  const fit = () => {
    const m = opts.margin ?? 1.08;
    const t = Math.tan((camera.fov * Math.PI) / 360);
    camera.position.set(0, 0, Math.max((size.h * m) / 2 / t, (size.w * m) / 2 / t / camera.aspect));
    camera.updateProjectionMatrix();
  };
  return {
    renderer, scene, camera, pivot,
    setModel(m, height, width) {
      if (model) pivot.remove(model);
      model = m;
      if (m) pivot.add(m);
      size = { h: height, w: width };
      fit();
    },
    resize(w, h, dpr) {
      renderer.setPixelRatio(dpr);
      renderer.setSize(w, h, false);
      camera.aspect = w / h;
      fit();
    },
    render: () => renderer.render(scene, camera),
    dispose() {
      scene.environment?.dispose();
      renderer.dispose();
    },
  };
}
