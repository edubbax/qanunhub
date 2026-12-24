// "Profil": the service card, the record in numbers and the award cabinet. Settings and the rank ladder have their own screens.
import type { AwardDto } from '@qanunhub/core';
import { ROMAN } from '@qanunhub/core';
import { useState } from 'react';
import { useApp } from '../app';
import { formatDate, Modal, Progress } from '../ui/components';
import { IconChevron, IconSettings } from '../ui/icons';
import { Art, Epaulette, Medal } from '../ui/insignia';
import { nextRankLine, rankProgress, StreakCard } from '../ui/standing';
import { Insignia3D } from '../ui/viewer';

export function Profile() {
  const { me, nav, profile } = useApp();
  const [award, setAward] = useState<AwardDto | null>(null);
  if (!me) return null;
  const earned = me.awards.filter((a) => a.tier > 0).length;
  const r = me.rank;
  return (
    <main className="page stack loose">
      <section className="plate id-card">
        <div className="id-top">
          <span className="small">Şəxsi vəsiqə</span>
          <button className="icon-btn on-plate" aria-label="Parametrlər" onClick={() => nav({ name: 'settings' })}><IconSettings /></button>
        </div>
        <button className="id-board" onClick={() => nav({ name: 'ranks', code: r.code })} aria-label={`${r.title}, paqona bax`}><Epaulette code={r.code} size={196} /></button>
        <div className="id-body">
          <h1>{me.fullName || me.nickname}</h1>
          <span className="small">@{profile?.username ?? me.nickname}{me.category ? `, kateqoriya ${me.category}` : ''}</span>
          <span className="rank-title">{r.title}</span>
          {r.next && <><Progress value={rankProgress(me)} /><span className="small">{nextRankLine(me)}</span></>}
          <button className="btn gilt small" onClick={() => nav({ name: 'ranks' })}>Rütbə nərdivanı</button>
        </div>
      </section>

      {r.inactiveDays > 0 && r.decayPerDay > 0 && <div className="banner bad"><span className="grow">{r.inactiveDays} gündür məşq yoxdur. Hər buraxılan gün rütbədən {r.decayPerDay} bal aparır.</span></div>}

      <section className="record">
        <div><Art name="flame" size={46} /><b className="num">{me.streak}</b><span className="tiny muted">ardıcıl gün, rekord {me.longestStreak}</span></div>
        <div><Art name="star" size={46} /><b className="num">{me.xpTotal.toLocaleString('fr-FR')}</b><span className="tiny muted">ümumi XP</span></div>
        <div title={r.merit < 0 ? `Balansın ${r.merit}: səhvlər və fasilələr bal aparıb, düz cavablarla bərpa olunur.` : undefined}><Art name="scales" size={46} /><b className="num">{Math.max(0, r.merit).toLocaleString('fr-FR')}</b><span className="tiny muted">xidmət balı</span></div>
      </section>

      <div className="only-narrow"><StreakCard me={me} /></div>

      <section className="stack">
        <div className="row between">
          <h2 className="group-title">Təltiflər</h2>
          <span className="small muted num">{earned} / {me.awards.length}</span>
        </div>
        <div className="cabinet">
          {me.awards.map((a) => (
            <button key={a.id} className={`slot ${a.tier > 0 ? 'got' : ''}`} onClick={() => setAward(a)}>
              <span className="slot-pic"><Medal id={a.id} tier={a.tier} size={a.shape === 'badge' ? 104 : 124} title={a.title} /></span>
              <b>{a.title}</b>
              <span className="tiny num">{a.tier > 0 ? `${ROMAN[a.tier - 1]} dərəcə` : `${a.value} / ${a.next}`}</span>
            </button>
          ))}
        </div>
      </section>

      <button className="tile" onClick={() => nav({ name: 'premium' })}>
        <span className="grow stack none"><b>{me.premium ? 'Premium aktivdir' : 'Pulsuz plan'}</b><span className="small muted">{me.premium ? `${formatDate(me.premiumUntil)} tarixinədək` : 'Premium nə verəcək? Tezliklə açılır'}</span></span>
        <IconChevron />
      </button>

      {award && <AwardModal a={award} onClose={() => setAward(null)} />}
    </main>
  );
}

function AwardModal({ a, onClose }: { a: AwardDto; onClose: () => void }) {
  const got = a.tier > 0;
  return (
    <Modal onClose={onClose}>
      <div className="show-case">
        {got
          ? <Insignia3D subject={{ kind: 'award', id: a.id, tier: a.tier, hangs: a.shape !== 'badge' }} reveal><Medal id={a.id} tier={a.tier} size={250} title={a.title} /></Insignia3D>
          : <Medal id={a.id} tier={0} size={230} title={a.title} />}
      </div>
      <div className="stack tight center">
        <h2>{a.title}</h2>
        <span className="small muted">{got ? `${ROMAN[a.tier - 1]} dərəcə, ${formatDate(a.earnedAt)}` : 'Hələ qazanılmayıb'}</span>
      </div>
      {a.next != null ? (
        <div className="stack tight">
          <span className="small"><b>{got ? 'Növbəti dərəcə' : 'Necə qazanılır'}:</b> {a.rule}.</span>
          <Progress value={(a.value / a.next) * 100} tone="xp" />
          <span className="tiny muted num">{a.value} / {a.next}</span>
        </div>
      ) : <p className="small center">Bütün dərəcələr qazanılıb.</p>}
      {got && <p className="tiny muted center">Barmağınla fırlat.</p>}
      <button className="btn secondary block" onClick={onClose}>Bağla</button>
    </Modal>
  );
}
