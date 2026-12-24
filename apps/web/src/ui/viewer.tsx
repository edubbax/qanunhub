// The live 3D model of an award or a rank. The still picture is shown until the model is ready, and stays if WebGL is missing.
import { useEffect, useRef, useState, type ReactNode } from 'react';
import type { Subject } from '../three/viewer';

export const reducedMotion = () => typeof matchMedia !== 'undefined' && matchMedia('(prefers-reduced-motion: reduce)').matches;

export function Insignia3D({ subject, reveal = false, children }: { subject: Subject; reveal?: boolean; children: ReactNode }) {
  const host = useRef<HTMLDivElement>(null);
  const [ready, setReady] = useState(false);
  const key = JSON.stringify(subject);
  useEffect(() => {
    let alive = true;
    let off: (() => void) | undefined;
    setReady(false);
    import('../three/viewer').then((m) => {
      if (!alive || !host.current) return;
      try {
        off = m.mountViewer(host.current, JSON.parse(key) as Subject, { reveal, still: reducedMotion(), onReady: () => alive && setReady(true) });
      } catch {
        /* no WebGL: the still picture stays */
      }
    }, () => {});
    return () => { alive = false; off?.(); };
  }, [key, reveal]);
  return <div className={`v3d ${ready ? 'on' : ''}`} ref={host}><div className="v3d-still">{children}</div></div>;
}
