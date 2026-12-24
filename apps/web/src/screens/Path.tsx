// "Yol": one topic at a time as a winding road. Lessons are tokens, section tests are shields, the topic final is an order.
import type { PathDto, PathLessonDto, PathSectionDto, PathTopicDto } from '@qanunhub/core';
import { useEffect, useMemo, useRef, useState } from 'react';
import type { Route } from '../app';
import { useApp } from '../app';
import { comingSoon, ErrorBox, Modal, Progress, Spinner, untilText, useLoad } from '../ui/components';
import { IconChevron, IconLock } from '../ui/icons';
import { art } from '../ui/insignia';

export function PathScreen({ topicId }: { topicId?: string }) {
  const { api, nav } = useApp();
  const { data, error, loading, reload } = useLoad(() => api.path(), []);
  if (loading && !data) return <main className="page"><Spinner /></main>;
  if (error || !data) return <main className="page"><ErrorBox error={error} onRetry={reload} /></main>;
  const open = (t: PathTopicDto) => !t.locked && !t.comingSoon && t.lessons.length > 0;
  const topic = data.topics.find((t) => t.id === topicId) ?? data.topics.find((t) => open(t) && !t.final.passed) ?? data.topics.find(open) ?? data.topics[0];
  const others = data.topics.filter((t) => t.id !== topic.id);
  return (
    <main className="page stack loose">
      <TopicHead data={data} t={topic} />
      {topic.locked && (
        <div className="banner warn">
          <IconLock />
          <div className="grow stack tight">
            <span>Bu mövzu Premium planına daxildir. Premium tezliklə açılacaq; indi Konstitusiya mövzusu hamı üçün açıqdır.</span>
          </div>
        </div>
      )}
      {topic.note && <p className="small muted">{topic.note}</p>}
      {topic.lessons.length > 0 && <Road key={topic.id} t={topic} />}
      <section className="stack">
        <h2 className="group-title">Başqa mövzular</h2>
        <div className="topics">
          {others.map((t) => (
            <button key={t.id} className={`topic-card ${open(t) ? '' : 'shut'}`} onClick={() => (t.lessons.length ? nav({ name: 'path', topicId: t.id }) : comingSoon(t.shortTitle))}>
              <span className="topic-no num">{data.topics.indexOf(t) + 1}</span>
              <span className="grow stack none">
                <b>{t.shortTitle}</b>
                <span className="tiny muted num">{t.lessons.length ? `${t.lessons.length} dərs` : 'Material hazırlanır'}{open(t) && t.doneLessons > 0 ? `, ${t.doneLessons} keçilib` : ''}</span>
              </span>
              {open(t) ? <IconChevron /> : <span className="chip soon-chip"><IconLock />Tezliklə</span>}
            </button>
          ))}
        </div>
      </section>
    </main>
  );
}

function TopicHead({ data, t }: { data: PathDto; t: PathTopicDto }) {
  const pct = t.lessons.length ? (t.doneLessons / t.lessons.length) * 100 : 0;
  return (
    <header className="plate topic-head">
      <div className="row between">
        <span className="small">Mövzu {data.topics.indexOf(t) + 1} / {data.topics.length}, kateqoriya {data.category}</span>
        {t.free && <span className="chip ok">Pulsuz</span>}
      </div>
      <h1>{t.shortTitle}</h1>
      {t.lessons.length > 0 && (
        <>
          <Progress value={pct} />
          <span className="small num">{t.doneLessons} / {t.lessons.length} dərs{t.mastery > 0 ? `, yaddaşda ${t.mastery}%` : ''}</span>
        </>
      )}
    </header>
  );
}

interface Stop {
  id: string;
  kind: 'lesson' | 'test' | 'final';
  state: 'done' | 'now' | 'locked';
  title: string;
  note: string;
  lesson?: PathLessonDto;
  section?: PathSectionDto;
}

/** The stops of one section in order: its lessons, then the section test. */
function sectionStops(t: PathTopicDto, sec: PathSectionDto): Stop[] {
  const lessons = sec.lessonIds.map((id) => t.lessons.find((l) => l.id === id)).filter((l): l is PathLessonDto => !!l);
  const stops: Stop[] = lessons.map((l) => ({
    id: l.id, kind: 'lesson', lesson: l, title: l.title.replace(/\s*\((\d+)\)$/, ''),
    state: t.locked ? 'locked' : l.state === 'available' ? 'now' : l.state,
    note: refsText(l.refs),
  }));
  if (sec.test.questionCount > 0 && t.sections.length > 1) {
    stops.push({ id: `${sec.id}-test`, kind: 'test', section: sec, title: 'Bölmə testi', state: sec.test.passed ? 'done' : sec.test.available ? 'now' : 'locked', note: sec.test.passed ? `Keçilib, ${sec.test.bestPct}%` : `${sec.test.questionCount} sual, keçid 80%` });
  }
  return stops;
}

function refsText(refs: string[]): string {
  if (!refs.length) return '';
  const nums = refs.map((r) => r.match(/^m\. (\S+)$/)?.[1]);
  if (nums.every(Boolean)) return refs.length === 1 ? `Maddə ${nums[0]}` : `Maddə ${nums[0]} – ${nums[nums.length - 1]}`;
  return refs.length <= 2 ? refs.join(', ') : `${refs[0]} – ${refs[refs.length - 1]}`;
}

const ROW = 116;

function Road({ t }: { t: PathTopicDto }) {
  const [pick, setPick] = useState<Stop | null>(null);
  const now = useRef<HTMLButtonElement>(null);
  const groups = useMemo(() => {
    const g = t.sections.map((sec, i) => ({ sec: sec as PathSectionDto | null, no: i + 1, stops: sectionStops(t, sec) }));
    const f = t.final;
    g.push({ sec: null, no: 0, stops: [{ id: 'final', kind: 'final', title: 'Mövzunun final testi', state: f.passed ? 'done' : f.available ? 'now' : 'locked', note: f.passed ? `Keçilib, ${f.bestPct}%` : f.available ? `${f.questionCount} sual, keçid 80%` : 'Bütün dərslərdən sonra' }] });
    return g.filter((x) => x.stops.length > 0);
  }, [t]);
  const current = groups.flatMap((g) => g.stops).find((s) => s.state === 'now')?.id;
  useEffect(() => {
    // Bring the learner to where they stopped, unless that is already near the top.
    const y = now.current?.getBoundingClientRect().top ?? 0;
    if (y > window.innerHeight * 0.8) window.scrollTo({ top: y + window.scrollY - window.innerHeight * 0.45 });
  }, []);
  let index = 0;
  return (
    <section className="road">
      {groups.map((g) => {
        const from = index;
        index += g.stops.length;
        const complete = g.stops.every((s) => s.state === 'done');
        return (
          <div key={g.sec?.id ?? 'final'} className="road-part">
            {g.sec && t.sections.length > 1 && (
              <header className={`road-sign ${complete ? 'done' : ''}`}>
                <b>{g.no}. {g.sec.title}</b>
                <span className="tiny num">{g.sec.doneLessons} / {g.sec.lessonIds.length} dərs</span>
              </header>
            )}
            <div className="road-lane" style={{ height: g.stops.length * ROW }}>
              <Ribbon stops={g.stops} from={from} />
              {g.stops.map((s, i) => {
                const left = (from + i) % 2 === 0;
                return (
                  <button key={s.id} ref={s.id === current ? now : undefined} className={`stop ${s.kind} ${s.state} ${left ? 'l' : 'r'} ${s.id === current ? 'current' : ''}`} style={{ top: i * ROW }} onClick={() => setPick(s)}>
                    <img className="stop-pic" src={art(s.kind === 'final' ? (s.state === 'locked' ? 'final-locked' : 'final') : `${s.kind === 'test' ? 'test' : 'node'}-${s.state}`)} alt="" width={96} height={96} draggable={false} />
                    <span className="stop-text">
                      <b>{s.title}</b>
                      <span className="tiny muted">{s.note}</span>
                      {s.id === current && <span className="stop-go">{s.kind === 'lesson' ? 'Başla' : 'Testə başla'}</span>}
                    </span>
                  </button>
                );
              })}
            </div>
          </div>
        );
      })}
      {pick && <StopSheet t={t} s={pick} onClose={() => setPick(null)} />}
    </section>
  );
}

/** The road under the stops: a braid that is already laid up to the current stop and only marked out after it. */
function Ribbon({ stops, from }: { stops: Stop[]; from: number }) {
  const x = (i: number) => ((from + i) % 2 === 0 ? 17 : 83);
  const y = (i: number) => i * ROW + ROW / 2 - 4;
  const seg = stops.slice(1).map((s, i) => ({ laid: stops[i].state === 'done' && s.state !== 'locked', d: `M${x(i)} ${y(i)}C${x(i)} ${y(i) + ROW * 0.66} ${x(i + 1)} ${y(i + 1) - ROW * 0.66} ${x(i + 1)} ${y(i + 1)}` }));
  return (
    <svg className="ribbon" viewBox={`0 0 100 ${stops.length * ROW}`} preserveAspectRatio="none" aria-hidden="true">
      {[...seg].sort((a, b) => Number(a.laid) - Number(b.laid)).map((s) => (
        <g key={s.d} className={s.laid ? 'laid' : ''}>
          <path d={s.d} className="rb-edge" /><path d={s.d} className="rb-cloth" /><path d={s.d} className="rb-dash" />
        </g>
      ))}
    </svg>
  );
}

function StopSheet({ t, s, onClose }: { t: PathTopicDto; s: Stop; onClose: () => void }) {
  const { nav } = useApp();
  const back: Route = { name: 'path', topicId: t.id };
  const waiting = s.kind === 'final' && t.final.nextAttemptAt && t.final.nextAttemptAt > Date.now() ? t.final.nextAttemptAt : null;
  const test = s.kind === 'final' ? t.final : s.section?.test;
  const start = () => nav(
    s.kind === 'lesson' ? { name: 'session', kind: 'lesson', lessonId: s.lesson!.id, back }
      : s.kind === 'test' ? { name: 'session', kind: 'section', sectionId: s.section!.id, back }
        : { name: 'session', kind: 'final', topicId: t.id, back });
  const l = s.lesson;
  return (
    <Modal onClose={onClose}>
      <div className="stop-sheet">
        <img src={art(s.kind === 'final' ? (s.state === 'locked' ? 'final-locked' : 'final') : `${s.kind === 'test' ? 'test' : 'node'}-${s.state}`)} alt="" width={120} height={120} />
        <h2>{l ? l.title : s.kind === 'test' ? `Bölmə testi: ${s.section!.title}` : `${t.shortTitle}: final testi`}</h2>
        {l && <p className="muted small">{l.refs.join(', ')}</p>}
        <div className="row wrap" style={{ justifyContent: 'center' }}>
          {l && <span className="chip">{l.estMinutes} dəqiqə</span>}
          {l && l.unitCount > 0 && <span className="chip num">{l.seen} / {l.unitCount} sual görülüb</span>}
          {test && <span className="chip">{test.questionCount} sual</span>}
          {test && <span className="chip">keçid 80%</span>}
          {test && test.bestPct > 0 && <span className="chip ok num">ən yaxşı {test.bestPct}%</span>}
        </div>
      </div>
      <div className="actions">
        {t.locked ? <button className="btn secondary block" onClick={() => { onClose(); comingSoon(t.shortTitle); }}>Premium ilə, tezliklə</button>
          : s.state === 'locked' ? <p className="center muted small">{s.kind === 'lesson' ? 'Əvvəlki dərsi bitirəndə açılır.' : s.kind === 'test' ? 'Bölmənin bütün dərslərini bitirəndə açılır.' : 'Mövzunun bütün dərslərini bitirəndə açılır.'}</p>
            : waiting ? <p className="center muted small">Növbəti cəhd {untilText(waiting)} sonra.</p>
              : <button className="btn primary big block" onClick={start} autoFocus>{s.state === 'done' ? (l ? (l.seen < l.unitCount ? 'Qalan suallarla davam et' : 'Dərsi təkrarla') : 'Yenidən ver') : l ? 'Dərsə başla' : 'Testə başla'}</button>}
        <button className="btn ghost block" onClick={onClose}>Bağla</button>
      </div>
    </Modal>
  );
}
