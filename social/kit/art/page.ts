// Runs in headless Chromium: draws the objects of the posts with the app's studio lights.
import * as FEB from './props';
import * as MAR from './props-mart';
import { createStage } from '../../../apps/web/src/three/stage';

const ART = { ...FEB.ART, ...MAR.ART }, POSE = { ...FEB.POSE, ...MAR.POSE }, SIZE = { ...FEB.SIZE, ...MAR.SIZE };
const canvas = document.querySelector('canvas')!;
const stage = createStage(canvas, { preserve: true, margin: 1.06 });
const out = document.createElement('canvas');
let current = '';

Object.assign(window, {
  names: () => Object.keys(ART),
  fonts: async () => { await Promise.all([document.fonts.load('800 40px PF', 'Əşğ'), document.fonts.load('800 40px InterB', 'Əşğ')]); return document.fonts.size; },
  /** `sway` is an extra turn around the vertical axis, used by the videos. */
  shot(name: string, w: number, h: number, sway = 0, nod = 0, quality = 0.92, ss = 2) {
    const [rx, ry] = POSE[name] ?? [0.1, -0.32];
    if (current !== name) { const [sh, sw] = SIZE[name] ?? [3.7, 3.7]; stage.setModel(ART[name](), sh, sw); current = name; }
    stage.pivot.rotation.set(rx + nod, ry + sway, 0);
    stage.resize(w * ss, h * ss, 1);
    stage.render();
    out.width = w; out.height = h;
    const g = out.getContext('2d')!;
    g.imageSmoothingQuality = 'high';
    g.drawImage(canvas, 0, 0, w, h);
    return out.toDataURL('image/webp', quality);
  },
});
document.title = 'ready';
