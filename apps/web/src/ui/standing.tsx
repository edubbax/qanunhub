// Where the learner stands: the rank, the streak with this week's days, the day's goal.
import type { MeDto } from '@qanunhub/core';
import { useApp } from '../app';
import { Progress } from './components';
import { IconChevron } from './icons';
import { Art, Epaulette, Star } from './insignia';

const DAYS = ['B.e', 'Ç.a', 'Ç', 'C.a', 'C', 'Ş', 'B'];

/** Index of today in the Baku week, Monday = 0. */
export function bakuWeekday(now = Date.now()): number {
  return (new Date(now + 4 * 3600_000).getUTCDay() + 6) % 7;
}

/** The current week; a day is sealed when it belongs to the running streak. */
export function WeekStrip({ streak, activeToday, fresh = false }: { streak: number; activeToday: boolean; fresh?: boolean }) {
  const today = bakuWeekday();
  const last = activeToday ? today : today - 1;
  return (
    <ol className="week" aria-label="Bu həftə">
      {DAYS.map((d, i) => {
        const on = streak > 0 && i <= last && i > last - streak;
        return (
          <li key={d} className={`${on ? 'on' : ''} ${i === today ? 'today' : ''} ${fresh && i === today ? 'fresh' : ''}`}>
            <span className="week-day">{on && <Star size={24} />}</span>
            <span className="tiny">{d}</span>
          </li>
        );
      })}
    </ol>
  );
}

export function streakLine(me: Pick<MeDto, 'streak' | 'activeToday'>): string {
  if (me.activeToday) return me.streak > 1 ? 'Bu günkü məşq sayıldı. Sabah görüşərik.' : 'Seriya başladı. Sabah da gəl.';
  if (me.streak > 0) return 'Bu gün bir dərs və ya təkrar seriyanı saxlayır.';
  return 'Bir dərs bitir, ilk günün sayılsın.';
}

export function StreakCard({ me }: { me: MeDto }) {
  return (
    <section className="card streak-card">
      <div className="row" style={{ gap: 12 }}>
        <Art name="flame" size={50} className={me.activeToday ? '' : 'asleep'} />
        <div className="grow">
          <b className="streak-n">{me.streak > 0 ? `${me.streak} gün ardıcıl` : 'Seriyanı başlat'}</b>
          <p className="small muted">{streakLine(me)}</p>
        </div>
      </div>
      <WeekStrip streak={me.streak} activeToday={me.activeToday} />
    </section>
  );
}

export const goalXp = (me: MeDto) => Math.max(10, me.dailyGoal * 2);

export function GoalCard({ me }: { me: MeDto }) {
  const goal = goalXp(me);
  return (
    <section className="card stack tight">
      <div className="row between"><b>Günün hədəfi</b><span className="small muted num">{Math.min(me.todayXp, goal)} / {goal} XP</span></div>
      <Progress value={(me.todayXp / goal) * 100} tone="xp" />
    </section>
  );
}

/** Share of the way from the current rank to the next one. */
export function rankProgress(me: MeDto): number {
  const r = me.rank;
  if (!r.next) return 100;
  const span = r.next.merit - r.floorMerit || 1;
  return Math.max(0, Math.min(100, ((r.merit - r.floorMerit) / span) * 100));
}

export function nextRankLine({ rank: r }: MeDto): string {
  if (!r.next) return 'Ən yüksək rütbə';
  if (r.next.merit > r.merit) return `${r.next.title} rütbəsinə ${r.next.merit - r.merit} bal`;
  return `${r.next.title} üçün ${r.next.streak} günlük seriya lazımdır`;
}

export function RankCard({ me }: { me: MeDto }) {
  const { nav } = useApp();
  const r = me.rank;
  return (
    <button className="plate rank-card" onClick={() => nav({ name: 'ranks' })}>
      <Epaulette code={r.code} size={112} />
      <span className="grow stack tight">
        <span className="small">Rütbən</span>
        <span className="rank-title">{r.title}</span>
        {r.next
          ? <><Progress value={rankProgress(me)} /><span className="small">{nextRankLine(me)}</span></>
          : <span className="small">Ən yüksək rütbə</span>}
      </span>
      <IconChevron />
    </button>
  );
}

