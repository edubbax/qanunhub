// "Bu gün": one clear next step, the day's three tasks, and how ready the learner is for the exam.
import type { CompetitionDto, HomeDto } from '@qanunhub/core';
import { useEffect, useRef, useState } from 'react';
import type { Route } from '../app';
import { useApp } from '../app';
import { ErrorBox, ordinal, Progress, Spinner, toast, untilText, useLoad } from '../ui/components';
import { IconCheck, IconChevron, IconMail } from '../ui/icons';
import { Art, LifeStars, type ArtIcon } from '../ui/insignia';
import { confetti, play } from '../ui/fx';
import { goalXp, RankCard, StreakCard } from '../ui/standing';

export function Home() {
  const { api, auth, nav, setMe, profile } = useApp();
  const { data, error, loading, reload } = useLoad(() => api.home(), []);
  const [sent, setSent] = useState(false);
  const [live, setLive] = useState<CompetitionDto | null>(null);
  useEffect(() => { if (data) setMe(data.me); }, [data, setMe]);
  useEffect(() => {
    api.competitions().then((list) => setLive(list.find((c) => c.status === 'active') ?? null), () => {});
  }, [api]);
  if (loading && !data) return <main className="page"><Spinner /></main>;
  if (error || !data) return <main className="page"><ErrorBox error={error} onRetry={reload} /></main>;
  const h = data;
  const hearts = h.me.hearts;
  const locked = !!(hearts?.lockedUntil && hearts.lockedUntil > Date.now());
  const name = profile?.firstName ?? h.me.nickname;

  return (
    <main className="page stack loose">
      <header className="hello">
        <h1>{greeting()}, {name}</h1>
        {h.examDaysLeft != null && <p className="muted">İmtahana <b className="ink num">{h.examDaysLeft} gün</b> qalıb.</p>}
      </header>

      {!h.me.emailVerified && api.mode === 'server' && (
        <div className="banner warn">
          <IconMail />
          <div className="grow stack tight">
            <span>E-poçt ünvanını təsdiqlə: reytinq, yarışlar və ödəniş bundan sonra açılır.</span>
            <button className="link-btn" disabled={sent} onClick={async () => { try { await auth.resendConfirmation(h.me.email); setSent(true); toast('Təsdiq məktubu yenidən göndərildi.'); } catch (e) { toast(e instanceof Error ? e.message : 'Göndərilmədi.'); } }}>
              {sent ? 'Göndərildi' : 'Məktubu yenidən göndər'}
            </button>
          </div>
        </div>
      )}

      <NextStep h={h} locked={locked} />
      <Missions h={h} />

      {live && (
        <button className="tile" onClick={() => nav({ name: 'competition', id: live.id })}>
          <Art name="cup" size={56} />
          <span className="grow stack none">
            <b>{live.title}</b>
            <span className="small muted">{live.my ? `Nəticən: ${live.my.pct}%${live.my.place ? `, ${ordinal(live.my.place)} yer` : ''}` : `${untilText(live.endsAt)} qalıb, ${live.participants} iştirakçı`}</span>
          </span>
          {!live.my && live.canStart ? <span className="chip primary">Qoşul</span> : <IconChevron />}
        </button>
      )}

      <div className="only-narrow stack">
        <StreakCard me={h.me} />
        <RankCard me={h.me} />
      </div>
      <Readiness h={h} />
    </main>
  );
}

function greeting(): string {
  const hour = new Date(Date.now() + 4 * 3600_000).getUTCHours();
  return hour < 5 ? 'Salam' : hour < 12 ? 'Sabahın xeyir' : hour < 18 ? 'Salam' : 'Axşamın xeyir';
}

function NextStep({ h, locked }: { h: HomeDto; locked: boolean }) {
  const { nav } = useApp();
  if (locked) {
    return (
      <section className="plate next">
        <div className="grow stack">
          <LifeStars current={0} size={34} />
          <h2>Paqonda ulduz qalmayıb</h2>
          <p className="small">Yeni dərslər {untilText(h.me.hearts!.lockedUntil!)} sonra açılacaq. Təkrarda 10 sualdan 8-ni düz cavablandırsan, paqonuna 1 ulduz qayıdır.</p>
          <button className="btn gilt big" onClick={() => nav({ name: 'session', kind: 'review', back: { name: 'home' } })}>Təkrar et, ulduz qaytar</button>
        </div>
      </section>
    );
  }
  if (!h.nextLesson) {
    return (
      <section className="plate next">
        <div className="grow stack">
          <h2>{h.me.premium ? 'Bütün dərslər keçilib' : 'Konstitusiya dərsləri keçilib'}</h2>
          <p className="small">{h.me.premium ? 'İndi bölmə və final testlərini, sınaq imtahanını yoxla.' : 'İndi bölmə testlərini və mövzunun final testini ver. Qalan mövzular Premium ilə, tezliklə.'}</p>
          <button className="btn gilt big" onClick={() => nav({ name: 'path' })}>Yola bax</button>
        </div>
        <Art name="cup" size={132} className="next-art" />
      </section>
    );
  }
  return (
    <section className="plate next">
      <div className="grow stack">
        <span className="small">{h.nextLesson.topicTitle}</span>
        <h2>{h.nextLesson.title}</h2>
        <button className="btn gilt big" onClick={() => nav({ name: 'session', kind: 'lesson', lessonId: h.nextLesson!.id, back: { name: 'home' } })}>Dərsə başla</button>
      </div>
      <Art name="book" size={150} className="next-art" />
    </section>
  );
}

interface Mission { id: string; art: ArtIcon; title: string; note: string; pct: number; done: boolean; go: Route | null }

function missions(h: HomeDto): Mission[] {
  const back: Route = { name: 'home' };
  const goal = goalXp(h.me);
  const review: Route = { name: 'session', kind: 'review', back };
  const lesson: Route | null = h.nextLesson ? { name: 'session', kind: 'lesson', lessonId: h.nextLesson.id, back } : { name: 'path' };
  const list: Mission[] = [
    { id: 'lesson', art: 'book', title: h.nextLesson || h.lessonsToday > 0 ? '1 dərs bitir' : 'Bir test ver', note: h.lessonsToday > 0 ? `Bu gün ${h.lessonsToday} dərs bitirmisən` : h.nextLesson ? 'Yeni maddələr və qısa yoxlama' : 'Bölmə və ya final testi', pct: h.lessonsToday > 0 ? 100 : 0, done: h.lessonsToday > 0, go: lesson },
    { id: 'goal', art: 'target', title: `${goal} XP topla`, note: `${Math.min(h.me.todayXp, goal)} / ${goal} XP`, pct: (h.me.todayXp / goal) * 100, done: h.me.todayXp >= goal, go: h.dueCount > 0 ? review : lesson },
  ];
  if (h.learnedUnits > 0 || h.drillCount === 0) {
    list.push({ id: 'review', art: 'hourglass', title: 'Vaxtı çatan təkrarı bağla', note: h.dueCount > 0 ? `${h.dueCount} sual unudulmağa yaxındır` : 'Hamısı yaddadır', pct: h.dueCount > 0 ? 0 : 100, done: h.dueCount === 0, go: review });
  } else {
    list.push({ id: 'drill', art: 'number', title: 'Rəqəm məşqini yoxla', note: 'Qanunun mətnindən 10 qısa sual', pct: 0, done: false, go: { name: 'session', kind: 'drill', back } });
  }
  return list;
}

const SEAL_KEY = 'qanunhub-sealed-day';

function Missions({ h }: { h: HomeDto }) {
  const { nav } = useApp();
  const list = missions(h);
  const done = list.filter((m) => m.done).length;
  const sealed = done === list.length;
  const [stamp, setStamp] = useState(false);
  const checked = useRef(false);
  // The seal is stamped once a day, the first time the finished plan is seen.
  useEffect(() => {
    if (!sealed || checked.current) return;
    checked.current = true;
    const day = new Date(Date.now() + 4 * 3600_000).toISOString().slice(0, 10);
    try {
      if (localStorage.getItem(SEAL_KEY) === `${h.me.id}:${day}`) return;
      localStorage.setItem(SEAL_KEY, `${h.me.id}:${day}`);
    } catch {
      return;
    }
    setStamp(true);
    play('award');
    confetti(70);
  }, [sealed, h.me.id]);
  return (
    <section className={`card missions ${sealed ? 'sealed' : ''}`}>
      <div className="row between">
        <h2>{sealed ? 'Günün planı möhürləndi' : 'Günün tapşırıqları'}</h2>
        <span className="small muted num">{done} / {list.length}</span>
      </div>
      <div className="mission-list">
        {list.map((m) => (
          <button key={m.id} className={`mission ${m.done ? 'done' : ''}`} onClick={() => m.go && nav(m.go)}>
            <Art name={m.art} size={52} />
            <span className="grow stack tight">
              <span className="row between"><b>{m.title}</b>{m.done && <span className="tick"><IconCheck /></span>}</span>
              <Progress value={m.pct} tone={m.done ? 'ok' : 'xp'} />
              <span className="tiny muted num">{m.note}</span>
            </span>
          </button>
        ))}
      </div>
      {sealed && <Art name="seal" size={118} className={`day-seal ${stamp ? 'stamp' : ''}`} />}
    </section>
  );
}

function Readiness({ h }: { h: HomeDto }) {
  // A half-circle gauge: 0% on the left, 100% on the right, the pass mark as a notch.
  const R = 84;
  const L = Math.PI * R;
  const v = Math.max(0, Math.min(100, h.readiness));
  const a = Math.PI * (1 - h.targetPercent / 100);
  const ok = h.readiness >= h.targetPercent;
  return (
    <section className="card readiness">
      <div className="gauge">
        <svg viewBox="0 0 200 112" role="img" aria-label={`Hazırlıq ${h.readiness}%, hədəf ${h.targetPercent}%`}>
          <path d="M16 100a84 84 0 0 1 168 0" className="g-track" />
          <path d="M16 100a84 84 0 0 1 168 0" className={`g-fill ${ok ? 'ok' : ''}`} style={{ strokeDasharray: L, strokeDashoffset: L * (1 - v / 100), opacity: v ? 1 : 0 }} />
          <line x1={100 + 70 * Math.cos(a)} y1={100 - 70 * Math.sin(a)} x2={100 + 98 * Math.cos(a)} y2={100 - 98 * Math.sin(a)} className="g-mark" />
        </svg>
        <div className="gauge-n"><b className="num">{h.readiness}%</b><span className="tiny muted">keçid {h.targetPercent}%</span></div>
      </div>
      <div className="grow stack tight">
        <h2>İmtahana hazırlıq</h2>
        <div className="info-list">
          <div><span>Yaddaşda olan suallar</span><span className="num">{h.learnedUnits} / {h.totalUnits}</span></div>
          <div><span>Keçilmiş mövzular</span><span className="num">{h.topicsPassed} / {h.topicsTotal}</span></div>
        </div>
        <p className="tiny muted">Təkrarı gecikən suallar faizi aşağı salır.</p>
      </div>
    </section>
  );
}
