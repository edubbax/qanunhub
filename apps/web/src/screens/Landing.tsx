// The public front page: what QanunHub is, how a lesson works, why it sticks, and a way in.
// Shown at "/" to visitors who are not signed in; signed-in learners go straight to the app.
import { useEffect, useRef, useState, type ReactNode } from 'react';
import { AWARDS } from '@qanunhub/core';
import homeShot from '../assets/landing/home.webp';
import cardShot from '../assets/landing/card.webp';
import answerShot from '../assets/landing/answer.webp';
import millinetBadge from '../assets/landing/millinet.webp';
import pathShot from '../assets/landing/path.webp';
import resultShot from '../assets/landing/result.webp';
import { IconCheck } from '../ui/icons';
import { Art, Epaulette, Medal, type ArtIcon } from '../ui/insignia';
import { Logo } from '../ui/logo';
import { useApp } from '../app';

interface Props {
  onStart: () => void;
  onLogin: () => void;
}

function Phone({ src, alt, className = '' }: { src: string; alt: string; className?: string }) {
  return (
    <div className={`lp-phone ${className}`}>
      <div className="lp-screen"><img src={src} alt={alt} loading="lazy" decoding="async" /></div>
    </div>
  );
}

function Section({ id, title, lead, children, tone }: { id?: string; title: string; lead?: string; children: ReactNode; tone?: 'dark' | 'white' }) {
  return (
    <section id={id} className={`lp-section ${tone ? `lp-${tone}` : ''}`}>
      <div className="lp-inner">
        <div className="lp-head">
          <h2>{title}</h2>
          {lead && <p className="lp-lead">{lead}</p>}
        </div>
        {children}
      </div>
    </section>
  );
}

const STATS: [string, string][] = [['18', 'qanun və məcəllə'], ['384', 'qısa dərs'], ['1 872', 'izah kartı'], ['3 700+', 'yoxlanılmış sual']];

const STEPS: { title: string; text: string; shot: string; alt: string }[] = [
  { title: 'Öyrən', text: 'Qanunun öz mətni qısa kartlarda. Müddətlər, orqanlar və qadağalar rənglə seçilir, imtahanda çox soruşulan maddələr nişanlanır.', shot: cardShot, alt: 'İzah kartı: Konstitusiyanın 1-ci maddəsi' },
  { title: 'Yoxla', text: 'Dərhal test sualı. Cavabın altında qanunun həmin cümləsi yazılır, səhv etdiyin sual dərsin sonunda yenidən gəlir.', shot: answerShot, alt: 'Düz cavab və qanundan sitat' },
  { title: 'Yadda saxla', text: 'Yekunda səhvlərin izahı qalır. Sonra həmin suallar 1, 3 və 7 gün sonra, unudulmağa başlayanda təkrara qayıdır.', shot: resultShot, alt: 'Dərsin yekunu' },
];

const FEATURES: { art: ArtIcon; title: string; text: string }[] = [
  { art: 'hourglass', title: 'Aralıqlı təkrar', text: 'Sual unudulmağa başlayanda yenidən qarşına çıxır. İmtahan tarixini yazsan, plan ona uyğunlaşır.' },
  { art: 'number', title: 'Rəqəmlər və müddətlər', text: '«14 gün», «83 səs», «24 saat»: imtahanda ən çox çaşdıran rəqəmlərə ayrıca məşq.' },
  { art: 'clock', title: 'Sınaq imtahanı', text: 'Bölmə testi, mövzunun final testi və vaxt sayğacı ilə 40 tapşırıqlıq sınaq.' },
  { art: 'flame', title: 'Gündəlik seriya', text: 'Gündə 10–20 dəqiqə. Hər məşq günü alovu bir gün də yanar saxlayır.' },
  { art: 'cup', title: 'Reytinq və yarışlar', text: 'Həftəlik və aylıq lövhə, eyni suallarla yarışlar, qaliblərə yoxlanıla bilən PDF sertifikat.' },
  { art: 'scales', title: 'Yoxlanılmış məzmun', text: 'Cavablar qanunun mətni ilə tutuşdurulub. Hər sualda «Sualda səhv var» düyməsi açıqdır.' },
];

const RANKS: [string, string][] = [
  ['gizir', 'Gizir'], ['bg', 'Baş gizir'], ['kl', 'Kiçik leytenant'], ['l', 'Leytenant'], ['bl', 'Baş leytenant'], ['kapitan', 'Kapitan'],
  ['mayor', 'Mayor'], ['pl', 'Polkovnik-leytenant'], ['polkovnik', 'Polkovnik'], ['gm', 'General-mayor'], ['gl', 'General-leytenant'],
  ['gp', 'General-polkovnik'], ['og', 'Ordu generalı'],
];

// The MilliNet ad banner. The partner's script is loaded inside a sandboxed iframe (no same-origin access), so it
// can run but cannot read the learner's session. The frame reports its content height so it fits the banner.
const END = '<' + '/script>';
const BANNER_DOC =
  '<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;background:transparent}body{display:flex;justify-content:center;overflow:hidden}</style></head><body>' +
  '<!--MilliNet --> <script type="text/javascript" src="https://millinet.az/">' + END +
  '<script>(function(){var send=function(){parent.postMessage({qhBannerHeight:Math.ceil(document.body.getBoundingClientRect().height)},"*")};' +
  'if(window.ResizeObserver)new ResizeObserver(send).observe(document.body);addEventListener("load",send);setInterval(send,1500);})();' + END +
  '</body></html>';

function MilliNetBanner() {
  const frame = useRef<HTMLIFrameElement>(null);
  const [height, setHeight] = useState(0);
  const [fallback, setFallback] = useState(false);
  // If the partner's script renders nothing (blocked, offline, wrong protocol), show the participant badge as a link.
  useEffect(() => {
    const t = window.setTimeout(() => setFallback(true), 5000);
    return () => window.clearTimeout(t);
  }, []);
  useEffect(() => {
    const onMessage = (e: MessageEvent) => {
      if (e.source !== frame.current?.contentWindow) return;
      const h = (e.data as { qhBannerHeight?: unknown } | null)?.qhBannerHeight;
      if (typeof h === 'number' && Number.isFinite(h)) setHeight(Math.max(0, Math.min(Math.round(h), 400)));
    };
    window.addEventListener('message', onMessage);
    return () => window.removeEventListener('message', onMessage);
  }, []);
  return (
    <aside className={`lp-ad ${height > 0 || fallback ? 'on' : ''}`} aria-label="MilliNet 2026">
      {fallback && height === 0 && (
        <a className="lp-millinet" href="http://millinet.az/site.php?id=842" target="_blank" rel="noopener noreferrer">
          <img src={millinetBadge} alt="MilliNet 2026, Milli İnternet Mükafatı. İştirakçı" width={200} height={103} loading="lazy" />
        </a>
      )}
      <iframe
        ref={frame} title="Reklam" srcDoc={BANNER_DOC} style={{ height }}
        sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox"
      />
    </aside>
  );
}

export function Landing({ onStart, onLogin }: Props) {
  const { nav } = useApp();
  const go = (id: string) => (e: React.MouseEvent) => {
    e.preventDefault();
    document.getElementById(id)?.scrollIntoView({ behavior: 'smooth', block: 'start' });
  };
  return (
    <div className="lp">
      <header className="lp-nav">
        <div className="lp-inner lp-nav-row">
          <a href="/" className="lp-brand" aria-label="QanunHub"><Logo /></a>
          <nav className="lp-links" aria-label="Bölmələr">
            <a href="#nece-isleyir" onClick={go('nece-isleyir')}>Necə işləyir</a>
            <a href="#imkanlar" onClick={go('imkanlar')}>İmkanlar</a>
            <a href="#imtahan" onClick={go('imtahan')}>İmtahan</a>
            <a href="/ai-huquqsunas" onClick={(e) => { e.preventDefault(); nav({ name: 'ai' }); }}>AI Hüquqşünas</a>
          </nav>
          <div className="lp-nav-cta">
            <button className="btn ghost" onClick={onLogin}>Daxil ol</button>
            <button className="btn primary lp-hide-sm" onClick={onStart}>Pulsuz başla</button>
          </div>
        </div>
      </header>

      <section className="lp-hero">
        <div className="lp-inner lp-hero-grid">
          <div className="lp-hero-copy">
            <h1>Qanunları əzbərləmə. Anla və yadda saxla.</h1>
            <p className="lp-lead">
              Dövlət qulluğuna qəbul imtahanının qanunvericilik bölməsinə telefonda hazırlıq. Qanunun öz mətnindən qısa dərslər, gündə 15 dəqiqə.
            </p>
            <div className="lp-cta-row">
              <button className="btn gilt big" onClick={onStart}>Pulsuz başla</button>
              <button className="btn lp-btn-outline big" onClick={() => nav({ name: 'ai' })}>AI-dan soruş</button>
            </div>
            <p className="lp-note"><IconCheck />Konstitusiya dərsləri pulsuzdur, kart tələb olunmur</p>
          </div>
          <div className="lp-hero-art" aria-hidden>
            <span className="lp-float lp-f1"><Epaulette code="og" size={300} /></span>
            <span className="lp-float lp-f2"><Medal id="mock90" tier={2} size={210} title="" /></span>
            <Phone src={homeShot} alt="" />
            <span className="lp-float lp-f3"><Medal id="streak" tier={3} size={190} title="" /></span>
          </div>
        </div>
        <div className="lp-inner lp-stats">
          {STATS.map(([n, l]) => <div key={l}><b>{n}</b><span>{l}</span></div>)}
        </div>
      </section>

      <Section id="nece-isleyir" title="Bir dərs, 10 dəqiqə" lead="Hər dərs 3–5 maddədir. Oxuduğun mətn dərhal yoxlanır, sonda yalnız yadda saxlamalı olduğun qalır.">
        <ol className="lp-steps">
          {STEPS.map((s) => (
            <li key={s.title} className="lp-step">
              <Phone src={s.shot} alt={s.alt} />
              <h3>{s.title}</h3><p>{s.text}</p>
            </li>
          ))}
        </ol>
      </Section>

      <Section title="Gizirdən Ordu generalına" lead="Hər düz cavab xidmət balı gətirir, bal yığıldıqca paqon dəyişir. Uzun fasilə versən, rütbə enə bilər." tone="dark">
        <div className="lp-ranks" role="list" tabIndex={0} aria-label="Rütbələr">
          {RANKS.map(([code, title]) => (
            <div key={code} className="lp-rank" role="listitem"><Epaulette code={code} size={196} /><span>{title}</span></div>
          ))}
        </div>
        <p className="lp-foot-note">Hamı Gizir rütbəsindən başlayır. Zabit rütbələri Premium ilə tezliklə açılacaq.</p>
      </Section>

      <Section title="12 təltif, 3 dərəcəyə qədər" lead="Dərslər, dəqiqlik, seriya və yarışlar üçün. Hər təltif profilindəki vitrində asılır, barmağınla fırlada bilərsən.">
        <div className="cabinet lp-cabinet">
          {AWARDS.map((a, i) => (
            <div key={a.id} className="slot got">
              <span className="slot-pic"><Medal id={a.id} tier={Math.min((i % 3) + 1, a.tiers.length)} size={a.shape === 'badge' ? 112 : 134} title="" /></span>
              <b>{a.title}</b>
            </div>
          ))}
        </div>
      </Section>

      <Section id="imkanlar" title="Öyrəndiyin yadda qalsın deyə" tone="white">
        <div className="lp-features">
          {FEATURES.map((f) => (
            <div key={f.title} className="lp-feature"><Art name={f.art} size={84} /><div><h3>{f.title}</h3><p>{f.text}</p></div></div>
          ))}
        </div>
      </Section>

      <Section id="imtahan" title="Real imtahan formatında yoxla" lead="Hər mövzu addım-addım bağlanır. Sınaq imtahanı kateqoriyanın real formatını və alt qrupunun keçid faizini təkrarlayır.">
        <div className="lp-exam">
          <ol className="lp-flow">
            {[
              ['Dərslər', '3–5 maddə, izah kartları. Cəmi 21 mövzu, 71 bölmə.'],
              ['Bölmə testi', '10 sual, keçid 80%.'],
              ['Mövzunun final testi', '20 sual, keçid 80%.'],
              ['Sınaq imtahanı', '40 tapşırıq, 50 dəqiqə.'],
            ].map(([t, x]) => <li key={t}><h3>{t}</h3><p>{x}</p></li>)}
          </ol>
          <Phone src={pathShot} alt="Mövzunun dərs yolu" />
          <dl className="lp-formats">
            <div><dt>AB və BA</dt><dd>48 bal</dd><p>32 qapalı və 8 açıq tapşırıq</p></div>
            <div><dt>AC və BB</dt><dd>40 bal</dd><p>40 qapalı tapşırıq</p></div>
            <div><dt>Keçid</dt><dd>65–85%</dd><p>alt qrupdan asılıdır</p></div>
          </dl>
        </div>
        <p className="lp-foot-note">Hazırda AC, BA və BB kateqoriyaları açıqdır. AB tezliklə.</p>
      </Section>

      <section className="lp-final">
        <div className="lp-inner">
          <div className="plate lp-final-box">
            <Art name="book" size={150} />
            <h2>Birinci dərs səni gözləyir</h2>
            <p>Qeydiyyat bir dəqiqə çəkir, Konstitusiya mövzusu tam pulsuzdur.</p>
            <div className="lp-cta-row center">
              <button className="btn gilt big" onClick={onStart}>Pulsuz başla</button>
              <button className="btn lp-btn-outline big" onClick={onLogin}>Hesabım var</button>
            </div>
          </div>
        </div>
      </section>

      <footer className="lp-footer">
        <div className="lp-inner lp-footer-row">
          <Logo className="lp-footer-logo" />
          <MilliNetBanner />
          <p className="lp-founder">Təsisçi - Ömər Heydər</p>
          <p className="lp-small">© {new Date().getFullYear()} QanunHub. Qanunların rəsmi mətni: e-qanun.az</p>
        </div>
      </footer>
    </div>
  );
}
