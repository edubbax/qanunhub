// Premium is announced but not on sale yet: the page shows what it will include, with "Tezliklə" on every action.
import { useApp } from '../app';
import { comingSoon } from '../ui/components';
import { IconBack, IconCheck } from '../ui/icons';
import { Epaulette } from '../ui/insignia';

const FEATURES: [string, boolean, boolean][] = [
  ['Konstitusiya mövzusu: dərslər, təkrar, bölmə və final testləri', true, true],
  ['Həftəlik və aylıq reytinq', true, true],
  ['Yarışlar və PDF sertifikatlar', true, true],
  ['Gizir rütbəsi və təltiflər', true, true],
  ['Kateqoriyanın bütün mövzuları', false, true],
  ['Paqondakı ulduzlar tükənmir', false, true],
  ['Zabit rütbələri: Leytenantdan Ordu generalına qədər', false, true],
  ['Real formatda sınaq imtahanı, vaxtla', false, true],
  ['Zəif mövzular üzrə gücləndirmə', false, true],
  ['Ayda 2 buraxılmış gün seriyanı qırmır', false, true],
  ['Final testinə 24 saat gözləmədən təkrar cəhd', false, true],
];

export function Premium() {
  const { meta, nav } = useApp();
  return (
    <main className="page stack loose">
      <button className="back-link" onClick={() => nav({ name: 'profile' })}><IconBack />Profil</button>
      <section className="plate premium-hero">
        <div className="stack tight">
          <span className="chip" style={{ alignSelf: 'flex-start' }}>Tezliklə</span>
          <h1>Premium</h1>
          <p className="small">Bütün proqram, tükənməyən ulduzlar, zabit rütbələri və real formatda sınaq imtahanı.</p>
        </div>
        <div className="boards" aria-hidden="true"><Epaulette code="polkovnik" size={150} /><Epaulette code="og" size={170} /><Epaulette code="gm" size={150} /></div>
      </section>

      <section className="card versus">
        <div className="h"><span>İmkan</span><span className="center">İndi</span><span className="center">Premium</span></div>
        {FEATURES.map(([f, free, prem]) => (
          <div key={f}>
            <span>{f}</span>
            <span className={`v ${free ? '' : 'no'}`} aria-label={free ? 'var' : 'yoxdur'}>{free ? <IconCheck /> : '–'}</span>
            <span className={`v ${prem ? '' : 'no'}`} aria-label={prem ? 'var' : 'yoxdur'}>{prem ? <IconCheck /> : '–'}</span>
          </div>
        ))}
      </section>

      <section className="stack">
        {meta.plans.map((p) => (
          <button key={p.id} className="tile" onClick={() => comingSoon(p.title)}>
            <span className="grow stack none"><b>{p.title}</b><span className="small muted">{p.note}</span></span>
            <span className="chip soon-chip">Tezliklə</span>
          </button>
        ))}
        <p className="small muted center">Hazırda hamı pulsuz planda öyrənir: Konstitusiya mövzusu tam açıqdır.</p>
      </section>
    </main>
  );
}
