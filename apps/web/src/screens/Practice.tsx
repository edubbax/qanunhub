// "Məşq": every way to train outside the lessons. None of them costs a star.
import { useApp } from '../app';
import { comingSoon, ErrorBox, Progress, Spinner, useLoad } from '../ui/components';
import { IconBack, IconChevron } from '../ui/icons';
import { Art, type ArtIcon } from '../ui/insignia';

export function Practice() {
  const { api, nav, me, meta } = useApp();
  const { data: h, error, loading, reload } = useLoad(() => api.home(), []);
  if (loading && !h) return <main className="page"><Spinner /></main>;
  if (error || !h) return <main className="page"><ErrorBox error={error} onRetry={reload} /></main>;
  const premium = !!me?.premium;
  const fmt = me?.category && meta.formats ? meta.formats[me.category] : null;
  const back = { name: 'practice' as const };
  const n = Math.min(10, h.dueCount);
  const cards: { art: ArtIcon; title: string; text: string; go: () => void; soon?: boolean }[] = [
    ...(h.drillCount > 0 ? [{ art: 'number' as const, title: 'Rəqəmlər və müddətlər', text: '10 sual: günlər, səs sayları, faizlər', go: () => nav({ name: 'session', kind: 'drill', back }) }] : []),
    { art: 'target', title: 'Zəif mövzular', text: 'Ən çox səhv etdiyin maddələr', soon: !premium, go: () => (premium ? nav({ name: 'weak' }) : comingSoon('Zəif mövzular')) },
    { art: 'clock', title: 'Sınaq imtahanı', text: fmt ? `${fmt.lawClosed + fmt.lawOpen} tapşırıq, ${fmt.lawMax} bal, vaxtla` : 'Real formatda, vaxtla', soon: !premium, go: () => (premium ? nav({ name: 'session', kind: 'mock', back }) : comingSoon('Sınaq imtahanı')) },
    { art: 'ai', title: 'AI Hüquqşünas', text: 'Qanun haqqında sual ver', go: () => nav({ name: 'ai' }) },
  ];
  return (
    <main className="page stack loose">
      <header className="stack tight">
        <h1>Məşq</h1>
        <p className="muted">Burada səhv etmək olar: paqondan ulduz getmir.</p>
      </header>
      <section className="plate next">
        <div className="grow stack">
          <h2>{n > 0 ? `${h.dueCount} sual təkrar gözləyir` : h.learnedUnits > 0 ? 'Vaxtı çatan təkrar yoxdur' : 'Təkrar ilk dərsdən sonra açılır'}</h2>
          <p className="small">{n > 0 ? 'Onları unutmağa başlayırsan. İndi 5 dəqiqə ayırsan, daha uzun yadda qalacaq.' : h.learnedUnits > 0 ? 'İstəsən, ən zəif xatırladığın 10 sualı indi yoxla.' : 'Dərsdə gördüyün suallar 1, 3, 7 gün sonra burada qayıdacaq.'}</p>
          <button className="btn gilt big" onClick={() => (h.learnedUnits > 0 ? nav({ name: 'session', kind: 'review', back }) : nav({ name: 'path' }))}>{n > 0 ? `${n} sualı təkrar et` : h.learnedUnits > 0 ? 'Əlavə məşq et' : 'İlk dərsə keç'}</button>
        </div>
        <Art name="hourglass" size={150} className="next-art" />
      </section>
      <section className="drills">
        {cards.map((c) => (
          <button key={c.title} className="drill" onClick={c.go}>
            {c.soon && <span className="chip soon-chip">Tezliklə</span>}
            <Art name={c.art} size={92} />
            <b>{c.title}</b>
            <span className="small muted">{c.text}</span>
          </button>
        ))}
      </section>
    </main>
  );
}

export function Weak() {
  const { api, nav } = useApp();
  const { data, error, loading, reload } = useLoad(() => api.weak(), []);
  return (
    <main className="page stack">
      <button className="back-link" onClick={() => nav({ name: 'practice' })}><IconBack />Məşq</button>
      <header className="stack tight">
        <h1>Zəif mövzular</h1>
        <p className="muted small">Unudulmağa yaxın və tez-tez səhv etdiyin suallara görə sıralanıb. Hər gücləndirmə 10 sualdır.</p>
      </header>
      {loading && !data && <Spinner />}
      {error ? <ErrorBox error={error} onRetry={reload} /> : null}
      {data && data.length === 0 && <div className="card empty"><p>Hələ məlumat azdır. Bir neçə dərs keç, zəif mövzuların burada görünəcək.</p></div>}
      {data?.map((w, i) => (
        <button key={w.topicId} className="tile" onClick={() => nav({ name: 'session', kind: 'weak', topicId: w.topicId, back: { name: 'weak' } })}>
          <span className={`count ${i < 3 ? 'bad' : ''}`}>{i + 1}</span>
          <span className="grow stack tight">
            <b>{w.title}</b>
            <Progress value={w.mastery} tone={w.mastery >= 80 ? 'ok' : undefined} />
            <span className="tiny muted num">Yaddaşda {w.mastery}%, səhv {Math.round(w.errorRate * 100)}%{w.leeches ? `, ${w.leeches} inadkar sual` : ''}</span>
          </span>
          <IconChevron />
        </button>
      ))}
    </main>
  );
}
