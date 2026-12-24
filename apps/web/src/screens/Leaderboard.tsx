// "Yarış": the weekly table and the competitions share one tab.
import type { LeaderboardRow, Period, Scope } from '@qanunhub/core';
import { rankByCode } from '@qanunhub/core';
import { useState } from 'react';
import { useApp } from '../app';
import { ErrorBox, ordinal, Spinner, untilText, useLoad } from '../ui/components';
import { IconLock } from '../ui/icons';
import { Epaulette } from '../ui/insignia';

export function LeagueTabs({ on }: { on: 'leaderboard' | 'competitions' }) {
  const { nav } = useApp();
  return (
    <div className="seg wide" role="tablist" aria-label="Yarış">
      <button role="tab" aria-selected={on === 'leaderboard'} className={on === 'leaderboard' ? 'on' : ''} onClick={() => nav({ name: 'leaderboard' }, true)}>Reytinq</button>
      <button role="tab" aria-selected={on === 'competitions'} className={on === 'competitions' ? 'on' : ''} onClick={() => nav({ name: 'competitions' }, true)}>Yarışlar</button>
    </div>
  );
}

const accuracy = (r: LeaderboardRow) => (r.answered ? Math.round((r.correct / r.answered) * 100) : 0);

export function Leaderboard() {
  const { api, me } = useApp();
  const [period, setPeriod] = useState<Period>('week');
  const [scope, setScope] = useState<Scope>('ALL');
  const [rules, setRules] = useState(false);
  const { data, error, loading, reload } = useLoad(() => api.leaderboard(period, scope), [period, scope]);
  const cat = me?.category ?? null;
  const rows = data?.rows ?? [];
  const mine = rows.find((r) => r.userId === me?.id);
  const ahead = mine && mine.rank > 1 ? rows.find((r) => r.rank === mine.rank - 1) : null;
  const top = rows.length >= 3 ? rows.slice(0, 3) : [];

  return (
    <main className="page stack loose">
      <LeagueTabs on="leaderboard" />
      <header className="stack tight">
        <div className="row between wrap">
          <h1>{period === 'week' ? 'Həftənin reytinqi' : 'Ayın reytinqi'}</h1>
          {data && <span className="chip num">{untilText(data.periodEnd)} qalıb</span>}
        </div>
        <div className="row wrap">
          <button className={`pill ${period === 'week' ? 'on' : ''}`} onClick={() => setPeriod('week')}>Həftə</button>
          <button className={`pill ${period === 'month' ? 'on' : ''}`} onClick={() => setPeriod('month')}>Ay</button>
          <span className="pill-gap" />
          <button className={`pill ${scope === 'ALL' ? 'on' : ''}`} onClick={() => setScope('ALL')}>Hamı</button>
          {cat && <button className={`pill ${scope === cat ? 'on' : ''}`} onClick={() => setScope(cat)}>{cat}</button>}
        </div>
      </header>

      {loading && !data && <Spinner />}
      {error ? <ErrorBox error={error} onRetry={reload} /> : null}
      {data && (
        <>
          {!data.eligible && (
            <div className="banner warn">
              <IconLock />
              <span className="grow">
                {me?.emailVerified ? 'Hesabın reytinqdə iştirakdan kənarlaşdırılıb.' : 'Reytinqdə iştirak üçün e-poçt ünvanını təsdiqlə.'}
                {data.previewRank ? ` Bu dövrün XP-si ilə ${ordinal(data.previewRank)} yerdə olardın.` : ''}
              </span>
            </div>
          )}
          {top.length === 3 && (
            <section className="stand" aria-label="İlk üçlük">
              {[top[1], top[0], top[2]].map((r) => (
                <div key={r.userId} className={`stand-col p${r.rank} ${r.userId === me?.id ? 'me' : ''}`}>
                  <Epaulette code={r.rankCode ?? 'gizir'} size={r.rank === 1 ? 118 : 94} />
                  <b className="stand-name">{r.nickname}</b>
                  <span className="tiny num">{r.xp} XP</span>
                  <span className="stand-block">{r.rank}</span>
                </div>
              ))}
            </section>
          )}
          {ahead && mine && <p className="chase">{ordinal(ahead.rank)} yerə <b className="num">{ahead.xp - mine.xp + 1} XP</b> qalıb.</p>}
          <section className="card table">
            {rows.length === 0 && <p className="empty">Bu dövrdə hələ heç kim XP qazanmayıb. İlk sən ol.</p>}
            {rows.slice(top.length).map((r) => <Row key={r.userId} r={r} me={r.userId === me?.id} />)}
            {!mine && data.me && me && <Row r={{ rank: data.me.rank, userId: me.id, nickname: me.nickname, xp: data.me.xp, correct: 0, answered: 0, rankCode: me.rank.code } as LeaderboardRow} me />}
          </section>
          <button className="link-btn" onClick={() => setRules(!rules)} aria-expanded={rules}>Reytinq necə hesablanır?</button>
          {rules && <p className="small muted">Yalnız dərs, təkrar və testlərdən qazanılan XP sayılır, gündə ən çox 600. XP bərabər olduqda daha dəqiq cavab verən, sonra bu XP-yə daha tez çatan irəlidə olur. Dövr Bakı vaxtı ilə bağlanır.</p>}
          {api.mode === 'demo' && <p className="tiny muted">Demo: «nümunə» yazılan istifadəçilər cədvəl boş görünməsin deyə əlavə olunub.</p>}
        </>
      )}
    </main>
  );
}

function Row({ r, me }: { r: LeaderboardRow; me: boolean }) {
  return (
    <div className={`table-row ${me ? 'me' : ''}`}>
      <span className="place num">{r.rank}</span>
      <Epaulette code={r.rankCode ?? 'gizir'} size={52} />
      <span className="grow stack none">
        <b className="cut">{r.nickname}{me ? ' (sən)' : ''}</b>
        <span className="tiny muted cut">{rankByCode(r.rankCode ?? 'gizir')?.title}{r.answered ? `, dəqiqlik ${accuracy(r)}%` : ''}{r.sample ? ', nümunə' : ''}</span>
      </span>
      <b className="num">{r.xp} <span className="tiny muted">XP</span></b>
    </div>
  );
}
