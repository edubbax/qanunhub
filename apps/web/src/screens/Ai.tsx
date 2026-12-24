// AI Hüquqşünas: anyone (with or without an account) asks about the laws in the programme, and a learner can ask
// for a longer explanation of a test question. Answers come only from QanunHub's law material, with the articles.
import { useEffect, useRef, useState } from 'react';
import { useApp } from '../app';
import type { AiAnswer, AiItem, AiStatus } from '../api/types';
import { ApiError } from '../api/types';
import { Modal, Spinner } from '../ui/components';
import { IconBack, IconSpark, IconX } from '../ui/icons';
import { Art } from '../ui/insignia';

const EXAMPLES = [
  'Milli Məclisin səlahiyyət müddəti neçə ildir?',
  'İnformasiya sorğusuna neçə gün ərzində cavab verilməlidir?',
  'Dövlət qulluqçusuna əlavə məzuniyyət necə verilir?',
  'Ombudsmana kim şikayət edə bilər?',
];

const errText = (e: unknown) => (e instanceof ApiError || e instanceof Error ? e.message : 'Xəta baş verdi.');

function Answer({ a }: { a: AiAnswer }) {
  return (
    <div className="ai-answer stack tight">
      {a.answer.split(/\n{2,}/).map((p, i) => <p key={i} style={{ whiteSpace: 'pre-line' }}>{p}</p>)}
      {a.sources.length > 0 && (
        <p className="tiny muted">Mənbə: {a.sources.map((s) => `${s.law} — ${s.ref}`).join(' · ')}</p>
      )}
    </div>
  );
}

const Disclaimer = () => <p className="tiny muted">AI izahıdır, rəsmi hüquqi məsləhət deyil. Dəqiq mətn üçün qanunun rəsmi mətninə bax.</p>;

interface Turn { q: string; a?: AiAnswer; error?: string }

export function AiScreen() {
  const { api, me, nav, user } = useApp();
  const [status, setStatus] = useState<AiStatus | null>(null);
  const [turns, setTurns] = useState<Turn[]>([]);
  const [text, setText] = useState('');
  const [busy, setBusy] = useState(false);
  const end = useRef<HTMLDivElement>(null);

  useEffect(() => { api.aiStatus().then(setStatus).catch(() => setStatus({ enabled: false, limit: 0, remaining: 0, signedIn: !!user })); }, [api, user]);
  useEffect(() => { end.current?.scrollIntoView({ behavior: 'smooth', block: 'end' }); }, [turns]);

  const ask = async (q: string) => {
    q = q.trim();
    if (!q || busy) return;
    setText('');
    setBusy(true);
    setTurns((t) => [...t, { q }]);
    try {
      const a = await api.aiAsk(q);
      setTurns((t) => t.map((x, i) => (i === t.length - 1 ? { ...x, a } : x)));
      setStatus((s) => (s ? { ...s, remaining: a.remaining, limit: a.limit } : s));
    } catch (e) {
      setTurns((t) => t.map((x, i) => (i === t.length - 1 ? { ...x, error: errText(e) } : x)));
    } finally {
      setBusy(false);
    }
  };

  const back = () => nav(me ? { name: 'home' } : { name: 'landing' });

  return (
    <main className="page no-tabs stack ai-page">
      <div className="row between">
        <button className="back-link" onClick={back}><IconBack />Geri</button>
        {status?.enabled && <span className="chip num">{status.remaining} / {status.limit} sual</span>}
      </div>
      {turns.length === 0 && (
        <header className="ai-head">
          <Art name="ai" size={124} />
          <h1>AI Hüquqşünas</h1>
          <p className="muted">İmtahan proqramındakı qanunlar haqqında soruş. Cavab qanunun mətninə əsaslanır və maddəsi göstərilir.</p>
        </header>
      )}

      {!status ? <Spinner /> : !status.enabled ? (
        <div className="card center">
          <p>AI Hüquqşünas hazırlanır. Tezliklə hamı üçün açılacaq.</p>
        </div>
      ) : (
        <>
          {turns.length === 0 && (
            <div className="stack tight">
              <span className="tiny muted">Nümunə suallar</span>
              {EXAMPLES.map((e) => <button key={e} className="tile" onClick={() => ask(e)}><span className="grow small">{e}</span></button>)}
            </div>
          )}
          <div className="stack">
            {turns.map((t, i) => (
              <div key={i} className="stack tight">
                <div className="ai-q">{t.q}</div>
                {t.a ? <div className="card"><Answer a={t.a} /></div> : t.error ? <div className="card small" role="alert">{t.error}</div> : <Spinner />}
              </div>
            ))}
            <div ref={end} />
          </div>
          {status.remaining === 0 && !status.signedIn && (
            <button className="btn secondary" onClick={() => nav({ name: 'register' })}>Qeydiyyatdan keç, daha çox sual ver</button>
          )}
          <form className="ai-input row" onSubmit={(e) => { e.preventDefault(); ask(text); }}>
            <textarea className="grow" rows={2} maxLength={1000} value={text} placeholder="Sualını yaz…" onChange={(e) => setText(e.target.value)}
              onKeyDown={(e) => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); ask(text); } }} />
            <button className="btn primary" disabled={busy || !text.trim()}>Soruş</button>
          </form>
          <Disclaimer />
        </>
      )}
    </main>
  );
}

/** "AI ilə izah et" under an answered test question: a longer explanation plus follow-up questions. */
export function AiExplainModal({ item, onClose }: { item: AiItem; onClose: () => void }) {
  const { api } = useApp();
  const [turns, setTurns] = useState<Turn[]>([{ q: '' }]);
  const [text, setText] = useState('');
  const [busy, setBusy] = useState(false);

  const run = async (q: string, add: boolean) => {
    setBusy(true);
    if (add) setTurns((t) => [...t, { q }]);
    try {
      const a = await api.aiAsk(q, item);
      setTurns((t) => t.map((x, i) => (i === t.length - 1 ? { ...x, a } : x)));
    } catch (e) {
      setTurns((t) => t.map((x, i) => (i === t.length - 1 ? { ...x, error: errText(e) } : x)));
    } finally {
      setBusy(false);
    }
  };
  // eslint-disable-next-line react-hooks/exhaustive-deps
  useEffect(() => { run('', false); }, []);

  return (
    <Modal onClose={onClose}>
      <div className="stack ai-modal">
        <div className="row"><b className="grow ai-title"><IconSpark />AI izahı</b><button className="btn ghost small" onClick={onClose} aria-label="Bağla"><IconX /></button></div>
        {turns.map((t, i) => (
          <div key={i} className="stack tight">
            {t.q && <div className="ai-q">{t.q}</div>}
            {t.a ? <Answer a={t.a} /> : t.error ? <p className="small" role="alert">{t.error}</p> : <Spinner />}
          </div>
        ))}
        <form className="ai-input row" onSubmit={(e) => { e.preventDefault(); const q = text.trim(); if (q && !busy) { setText(''); run(q, true); } }}>
          <input className="grow" maxLength={1000} value={text} placeholder="Əlavə sual: məs. niyə B yox?" onChange={(e) => setText(e.target.value)} />
          <button className="btn primary small" disabled={busy || !text.trim()}>Soruş</button>
        </form>
        <Disclaimer />
      </div>
    </Modal>
  );
}
