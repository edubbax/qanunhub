// The live 3D view, loaded only when someone opens an award or a rank: drag to turn it, let go and it settles back.
import { buildBoard } from './board';
import { buildAward } from './medal';
import { createStage } from './stage';

export type Subject = { kind: 'award'; id: string; tier: number; hangs: boolean } | { kind: 'rank'; code: string };

export function mountViewer(host: HTMLElement, subject: Subject, opts: { reveal?: boolean; still?: boolean; onReady?: () => void } = {}): () => void {
  const canvas = document.createElement('canvas');
  canvas.className = 'v3d-canvas';
  const stage = createStage(canvas, { margin: 1.12 });
  if (subject.kind === 'award') {
    const m = buildAward(subject.id, subject.tier, subject.hangs);
    stage.setModel(m.group, m.height, m.width);
  } else {
    stage.setModel(buildBoard(subject.code), 14.4, 5.4);
  }
  host.appendChild(canvas);

  const rest = { x: 0.05, y: -0.24 };
  const rot = { x: rest.x, y: opts.reveal && !opts.still ? rest.y - Math.PI * 4 : rest.y };
  const vel = { x: 0, y: 0 };
  let drag: { x: number; y: number; id: number } | null = null;
  let last = performance.now();
  let frame = 0;
  let ready = false;
  const born = last;

  const resize = () => {
    const r = host.getBoundingClientRect();
    if (!r.width || !r.height) return;
    stage.resize(r.width, r.height, Math.min(2, window.devicePixelRatio || 1));
    draw();
  };
  const draw = () => {
    stage.pivot.rotation.set(rot.x, rot.y, 0);
    stage.render();
    if (!ready) { ready = true; opts.onReady?.(); }
  };
  const tick = (now: number) => {
    frame = requestAnimationFrame(tick);
    const dt = Math.min(0.05, (now - last) / 1000);
    last = now;
    if (!drag) {
      // A damped spring back to the front, plus a slow sway while nobody touches it.
      const sway = Math.sin((now - born) / 1500) * 0.22;
      const home = rest.y + sway;
      const turns = Math.round((rot.y - home) / (Math.PI * 2)) * Math.PI * 2;
      const goal = opts.reveal && now - born < 2600 ? home : home + turns;
      const k = opts.reveal && now - born < 2600 ? 9 : 14;
      vel.y += ((goal - rot.y) * k - vel.y * 5.2) * dt;
      vel.x += ((rest.x - rot.x) * 14 - vel.x * 6) * dt;
      rot.y += vel.y * dt;
      rot.x += vel.x * dt;
    }
    draw();
  };
  const down = (e: PointerEvent) => { drag = { x: e.clientX, y: e.clientY, id: e.pointerId }; canvas.setPointerCapture(e.pointerId); vel.x = vel.y = 0; };
  const move = (e: PointerEvent) => {
    if (!drag || e.pointerId !== drag.id) return;
    const dx = (e.clientX - drag.x) * 0.011;
    const dy = (e.clientY - drag.y) * 0.008;
    rot.y += dx;
    rot.x = Math.max(-0.7, Math.min(0.7, rot.x + dy));
    vel.y = dx * 60;
    vel.x = dy * 60;
    drag.x = e.clientX;
    drag.y = e.clientY;
    if (opts.still) draw();
  };
  const up = () => { drag = null; };
  canvas.addEventListener('pointerdown', down);
  canvas.addEventListener('pointermove', move);
  canvas.addEventListener('pointerup', up);
  canvas.addEventListener('pointercancel', up);
  const ro = new ResizeObserver(resize);
  ro.observe(host);
  resize();
  // With reduced motion the object stands still and only moves under the finger.
  if (!opts.still) frame = requestAnimationFrame(tick);

  return () => {
    cancelAnimationFrame(frame);
    ro.disconnect();
    stage.dispose();
    canvas.remove();
  };
}
