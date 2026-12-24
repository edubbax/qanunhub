// Runs in headless Chromium: draws one insignia with the same 3D models the app uses and returns a WebP data URL.
import { buildBoard } from '../../apps/web/src/three/board';
import { buildAward } from '../../apps/web/src/three/medal';
import { PROPS } from '../../apps/web/src/three/props';
import { createStage } from '../../apps/web/src/three/stage';

const canvas = document.querySelector('canvas')!;
const stage = createStage(canvas, { preserve: true, margin: 1.04 });
const out = document.createElement('canvas');

function snap(w: number, h: number, quality: number): string {
  const S = 2; // supersampling
  stage.resize(w * S, h * S, 1);
  stage.render();
  out.width = w;
  out.height = h;
  const g = out.getContext('2d')!;
  g.imageSmoothingQuality = 'high';
  g.drawImage(canvas, 0, 0, w, h);
  return out.toDataURL('image/webp', quality);
}

Object.assign(window, {
  board(code: string, w: number, h: number, ry = 0, rx = 0) {
    stage.setModel(buildBoard(code), 14.5, 5.1);
    stage.pivot.rotation.set(rx, ry, 0);
    return snap(w, h, 0.9);
  },
  props: () => Object.keys(PROPS),
  prop(name: string, w: number, h: number) {
    const lying = /^(node|test|final)/.test(name);
    stage.setModel(PROPS[name](), 3.35, 3.35);
    stage.pivot.rotation.set(lying ? -0.62 : 0.08, lying ? 0 : -0.32, 0);
    return snap(w, h, 0.9);
  },
  award(id: string, tier: number, hangs: boolean, w: number, h: number) {
    const m = buildAward(id, tier, hangs);
    // Every award of a kind uses the same frame, so the bodies stay the same size next to each other.
    stage.setModel(m.group, hangs ? 5.9 : 4.0, hangs ? 4.2 : 4.0);
    stage.pivot.rotation.set(0.05, -0.24, 0);
    return snap(w, h, 0.9);
  },
});
document.title = 'ready';
