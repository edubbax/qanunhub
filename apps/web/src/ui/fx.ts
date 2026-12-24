// Feedback for the senses: short synthesised sounds, a light vibration and a burst of confetti.
// Everything respects the learner's settings: sound can be turned off, reduced motion skips the confetti.
import { reducedMotion } from './viewer';

const KEY = 'qanunhub-sound';
let on: boolean | null = null;
export function soundOn(): boolean {
  if (on === null) {
    try { on = localStorage.getItem(KEY) !== 'off'; } catch { on = true; }
  }
  return on;
}
export function setSound(v: boolean) {
  on = v;
  try { localStorage.setItem(KEY, v ? 'on' : 'off'); } catch { /* ignore */ }
  if (v) play('right');
}

let ac: AudioContext | null = null;
type Note = [freq: number, at: number, len: number, gain?: number, type?: OscillatorType];

const TUNES: Record<string, Note[]> = {
  tap: [[520, 0, 0.05, 0.05, 'triangle']],
  right: [[659, 0, 0.12, 0.14, 'triangle'], [988, 0.09, 0.22, 0.14, 'triangle'], [1976, 0.09, 0.16, 0.03, 'sine']],
  combo: [[659, 0, 0.1, 0.13, 'triangle'], [831, 0.07, 0.1, 0.13, 'triangle'], [988, 0.14, 0.1, 0.13, 'triangle'], [1319, 0.21, 0.28, 0.14, 'triangle']],
  wrong: [[233, 0, 0.16, 0.12, 'sine'], [185, 0.12, 0.26, 0.12, 'sine']],
  done: [[523, 0, 0.16, 0.12, 'triangle'], [659, 0.12, 0.16, 0.12, 'triangle'], [784, 0.24, 0.16, 0.12, 'triangle'], [1047, 0.36, 0.5, 0.14, 'triangle'], [523, 0.36, 0.5, 0.06, 'sine']],
  award: [[392, 0, 0.18, 0.1, 'triangle'], [587, 0.14, 0.18, 0.1, 'triangle'], [784, 0.28, 0.2, 0.12, 'triangle'], [1175, 0.44, 0.7, 0.13, 'triangle'], [1568, 0.5, 0.7, 0.05, 'sine'], [294, 0.44, 0.7, 0.07, 'sine']],
};

export function play(name: keyof typeof TUNES) {
  if (!soundOn()) return;
  try {
    ac ??= new AudioContext();
    if (ac.state === 'suspended') void ac.resume();
    const t0 = ac.currentTime + 0.01;
    for (const [f, at, len, g = 0.1, type = 'sine'] of TUNES[name]) {
      const o = ac.createOscillator();
      const v = ac.createGain();
      o.type = type;
      o.frequency.value = f;
      v.gain.setValueAtTime(0, t0 + at);
      v.gain.linearRampToValueAtTime(g, t0 + at + 0.012);
      v.gain.exponentialRampToValueAtTime(0.0001, t0 + at + len);
      o.connect(v).connect(ac.destination);
      o.start(t0 + at);
      o.stop(t0 + at + len + 0.02);
    }
  } catch {
    /* no audio */
  }
}

export function buzz(pattern: number | number[]) {
  try { navigator.vibrate?.(pattern); } catch { /* unsupported */ }
}

const PAPER = ['#a50d2c', '#e2ab2c', '#f6d67a', '#fffaf0', '#6d0a20'];
/** One burst of paper strips and eight-pointed stars from the upper middle of the screen. */
export function confetti(count = 90) {
  if (typeof document === 'undefined' || reducedMotion()) return;
  const c = document.createElement('canvas');
  c.className = 'confetti';
  c.setAttribute('aria-hidden', 'true');
  const dpr = Math.min(2, window.devicePixelRatio || 1);
  const W = window.innerWidth;
  const H = window.innerHeight;
  c.width = W * dpr;
  c.height = H * dpr;
  document.body.appendChild(c);
  const g = c.getContext('2d')!;
  g.scale(dpr, dpr);
  const bits = Array.from({ length: count }, (_, i) => {
    const a = -Math.PI / 2 + (Math.random() - 0.5) * 2.2;
    const v = 380 + Math.random() * 520;
    return { x: W / 2 + (Math.random() - 0.5) * 80, y: H * 0.34, vx: Math.cos(a) * v, vy: Math.sin(a) * v, r: Math.random() * 6, w: (Math.random() - 0.5) * 12, s: 5 + Math.random() * 6, c: PAPER[i % PAPER.length], star: i % 4 === 0, f: Math.random() * 6 };
  });
  let last = performance.now();
  const born = last;
  const step = (now: number) => {
    const dt = Math.min(0.04, (now - last) / 1000);
    last = now;
    const age = (now - born) / 1000;
    g.clearRect(0, 0, W, H);
    g.globalAlpha = Math.max(0, Math.min(1, (3 - age) / 0.7));
    for (const b of bits) {
      b.vy += 900 * dt;
      b.vx *= 1 - 1.4 * dt;
      b.vy *= 1 - 1.1 * dt;
      b.x += (b.vx + Math.sin(age * 5 + b.f) * 30) * dt;
      b.y += b.vy * dt;
      b.r += b.w * dt;
      g.save();
      g.translate(b.x, b.y);
      g.rotate(b.r);
      g.fillStyle = b.c;
      if (b.star) {
        g.beginPath();
        for (let i = 0; i < 16; i++) { const rad = i % 2 ? b.s * 0.5 : b.s; const a = (i * Math.PI) / 8; g.lineTo(rad * Math.cos(a), rad * Math.sin(a)); }
        g.fill();
      } else {
        g.scale(1, Math.abs(Math.cos(age * 6 + b.f)) * 0.9 + 0.1);
        g.fillRect(-b.s * 0.7, -b.s * 0.4, b.s * 1.4, b.s * 0.8);
      }
      g.restore();
    }
    if (age < 3) requestAnimationFrame(step); else c.remove();
  };
  requestAnimationFrame(step);
}
