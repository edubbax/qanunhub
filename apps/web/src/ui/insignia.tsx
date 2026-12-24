// Pictures of the 3D insignia: shoulder boards, awards, the stars used as lives and the activity icons.
// The stills are drawn from src/three by tools/insignia/render.mjs; <Insignia3D> shows the live model.
import { BAS_GIZIR, GIZIR, MILITARY_RANKS, rankByCode } from '@qanunhub/core';

const FILES = import.meta.glob<string>('../assets/insignia/*.webp', { eager: true, query: '?url', import: 'default' });
export function art(name: string): string {
  return FILES[`../assets/insignia/${name}.webp`] ?? '';
}

/** A vertical shoulder board for a rank code ("gizir", "bg", "l", "polkovnik", "og", ...). `size` is the height. */
export function Epaulette({ code, size = 48, title }: { code: string; size?: number; title?: string }) {
  const rank = rankByCode(code) ?? GIZIR;
  return <img className="epaulette" src={art(`rank-${rank.code}`)} alt={title ?? rank.title} width={Math.round((size * 176) / 480)} height={size} draggable={false} decoding="async" />;
}

/** An award picture. Not earned yet: only its dark outline is visible. */
export function Medal({ id, tier, size = 96, title }: { id: string; tier: number; size?: number; title: string }) {
  const src = art(`award-${id}-${Math.max(1, tier)}`);
  return <img className={`medal ${tier > 0 ? '' : 'locked'}`} src={src} alt={title} style={{ height: size, width: 'auto' }} draggable={false} decoding="async" />;
}

export type ArtIcon = 'star' | 'flame' | 'book' | 'target' | 'clock' | 'hourglass' | 'number' | 'scales' | 'cup' | 'court' | 'ai' | 'seal';

export function Art({ name, size = 56, className = '' }: { name: ArtIcon; size?: number; className?: string }) {
  return <img className={`art ${className}`} src={art(`i-${name}`)} alt="" width={size} height={size} draggable={false} decoding="async" />;
}

// The board's eight-pointed star drawn flat, for sizes where the 3D picture would blur: each ray has a lit and a shaded side.
const RAYS = Array.from({ length: 8 }, (_, i) => {
  const at = (r: number, a: number) => `${(12 + r * Math.sin(a)).toFixed(2)} ${(12 - r * Math.cos(a)).toFixed(2)}`;
  const a = (i * Math.PI) / 4;
  return { tip: at(11.6, a), left: at(5.9, a - Math.PI / 8), right: at(5.9, a + Math.PI / 8), i };
});

export function Star({ size = 24, className }: { size?: number; className?: string }) {
  return (
    <svg className={className} viewBox="0 0 24 24" width={size} height={size} aria-hidden="true">
      {RAYS.map((r) => <path key={`l${r.i}`} d={`M12 12L${r.left}L${r.tip}z`} fill={r.i > 4 || r.i === 0 ? '#fbe08f' : r.i < 3 ? '#efbe45' : '#c98f1a'} />)}
      {RAYS.map((r) => <path key={`r${r.i}`} d={`M12 12L${r.right}L${r.tip}z`} fill={r.i > 5 ? '#eab63a' : r.i < 2 ? '#c4850f' : '#9c6408'} />)}
    </svg>
  );
}

/** The free plan's "lives": three stars on a strip of uniform cloth; lost stars go dark. */
export function LifeStars({ current, max = 3, infinite = false, size = 28 }: { current: number; max?: number; infinite?: boolean; size?: number }) {
  const label = infinite ? 'Premium: ulduzlar tükənmir' : `Ulduzlar: ${current} / ${max}`;
  return (
    <span className="life-stars" role="img" aria-label={label} title={label} style={{ height: size }}>
      {Array.from({ length: max }, (_, i) => (
        <Star key={i} className={infinite || i < current ? 'on' : 'off'} size={size} />
      ))}
    </span>
  );
}

export { MILITARY_RANKS, GIZIR, BAS_GIZIR };
