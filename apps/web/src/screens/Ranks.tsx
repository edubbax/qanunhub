// The rank ladder: the chosen shoulder board in 3D on top, every rank below it.
import { useState } from 'react';
import { useApp } from '../app';
import { IconBack } from '../ui/icons';
import { BAS_GIZIR, Epaulette, GIZIR, MILITARY_RANKS } from '../ui/insignia';
import { Insignia3D } from '../ui/viewer';

const LADDER = [GIZIR, BAS_GIZIR, ...MILITARY_RANKS];
const TIERS: Record<string, string> = { nco: 'Gizirlər', junior: 'Kiçik zabitlər', senior: 'Baş zabitlər', general: 'Ali zabitlər', army: 'Ali zabitlər' };

function need(r: (typeof LADDER)[number]): string {
  if (r.code === 'gizir') return 'Hamı bu rütbədən başlayır';
  if (r.code === 'bg') return 'Gizirdən sonrakı rütbə, Premium ilə';
  if (r.code === 'kl') return 'Uzun fasilə versən, zabit rütbəsi bundan aşağı düşmür';
  if (r.code === 'l') return 'Premium ilə başlanğıc rütbə';
  return `${r.minMerit.toLocaleString('fr-FR')} xidmət balı${r.minStreak ? ` və ${r.minStreak} günlük seriya` : ''}`;
}

export function Ranks({ code }: { code?: string }) {
  const { me, nav } = useApp();
  const [pick, setPick] = useState(code ?? me?.rank.code ?? 'gizir');
  if (!me) return null;
  const rank = LADDER.find((r) => r.code === pick) ?? GIZIR;
  const mine = me.rank.code === rank.code;
  return (
    <main className="page stack loose">
      <button className="back-link" onClick={() => nav({ name: 'profile' })}><IconBack />Profil</button>
      <section className="plate rank-stage">
        <div className="rank-view"><Insignia3D subject={{ kind: 'rank', code: rank.code }}><Epaulette code={rank.code} size={330} /></Insignia3D></div>
        <div className="stack tight center">
          {mine && <span className="chip" style={{ alignSelf: 'center' }}>Sənin rütbən</span>}
          <h1>{rank.title}</h1>
          <p className="small">{need(rank)}</p>
        </div>
      </section>
      <div className="ladder" role="list">
        {LADDER.map((r, i) => (
          <div key={r.code} role="listitem" className="ladder-item">
            {(i === 0 || TIERS[LADDER[i - 1].tier] !== TIERS[r.tier]) && <h2 className="group-title">{TIERS[r.tier]}</h2>}
            <button className={`ladder-row ${pick === r.code ? 'on' : ''}`} onClick={() => { setPick(r.code); window.scrollTo({ top: 0, behavior: 'smooth' }); }}>
              <Epaulette code={r.code} size={92} />
              <span className="grow stack none"><b>{r.title}</b><span className="small muted">{need(r)}</span></span>
              {me.rank.code === r.code && <span className="chip primary">Sən</span>}
            </button>
          </div>
        ))}
      </div>
      <section className="card stack tight">
        <h2>Rütbə necə dəyişir?</h2>
        <p className="small muted">Hər dərs və testdən gələn XP xidmət balına çevrilir. Seriya uzandıqca bal artır, 30 gündə iki dəfə çox olur.</p>
        <p className="small muted">Məşq etmədiyin hər gün bal azalır və rütbə tədricən Kiçik leytenanta qədər enə bilər. Ulduzların bitməsi və oxumadan verilən tələsik cavablar da bal aparır.</p>
        <p className="small muted">Hazırda hamı Gizirdir. Zabit rütbələri Premium ilə açılacaq, tezliklə.</p>
      </section>
    </main>
  );
}
