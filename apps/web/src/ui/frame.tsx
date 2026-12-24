// The frame around the learning screens. Phone: status bar on top, five tabs at the bottom.
// Desktop: the menu on the left, the screen in the middle, the learner's standing on the right.
import type { ReactNode } from 'react';
import type { Route } from '../app';
import { useApp } from '../app';
import { Logo } from './logo';
import { IconBolt, IconHome, IconPath, IconSettings, IconSpark, IconTraining, IconTrophy, IconUser } from './icons';
import { Art, LifeStars } from './insignia';
import { GoalCard, RankCard, StreakCard } from './standing';

const TABS: { name: Route['name']; label: string; icon: JSX.Element; also: Route['name'][] }[] = [
  { name: 'home', label: 'Bu gün', icon: <IconHome />, also: [] },
  { name: 'path', label: 'Yol', icon: <IconPath />, also: [] },
  { name: 'practice', label: 'Məşq', icon: <IconTraining />, also: ['weak'] },
  { name: 'leaderboard', label: 'Yarış', icon: <IconTrophy />, also: ['competitions', 'competition'] },
  { name: 'profile', label: 'Profil', icon: <IconUser />, also: ['ranks', 'settings', 'premium'] },
];

export function AppFrame({ children }: { children: ReactNode }) {
  const { route, nav, me } = useApp();
  if (!me) return null;
  const active = (t: (typeof TABS)[number]) => route.name === t.name || t.also.includes(route.name);
  return (
    <div className="app">
      <nav className="side" aria-label="Əsas menyu">
        <button className="brand" onClick={() => nav({ name: 'home' })} aria-label="QanunHub, əsas səhifə"><Logo /></button>
        {TABS.map((t) => (
          <button key={t.name} className={`side-link ${active(t) && route.name !== 'settings' ? 'on' : ''}`} aria-current={active(t) && route.name !== 'settings' ? 'page' : undefined} onClick={() => nav({ name: t.name } as Route)}>{t.icon}{t.label}</button>
        ))}
        <span className="side-rule" />
        <button className="side-link quiet" onClick={() => nav({ name: 'ai' })}><IconSpark />AI Hüquqşünas</button>
        <button className={`side-link quiet ${route.name === 'settings' ? 'on' : ''}`} aria-current={route.name === 'settings' ? 'page' : undefined} onClick={() => nav({ name: 'settings' })}><IconSettings />Parametrlər</button>
      </nav>

      <div className="col">
        <header className="topbar">
          <button className="brand" onClick={() => nav({ name: 'home' })} aria-label="QanunHub, əsas səhifə"><Logo /></button>
          <span className="grow" />
          <button className={`stat ${me.activeToday ? 'lit' : ''}`} onClick={() => nav({ name: 'profile' })} aria-label={`Seriya: ${me.streak} gün`}><Art name="flame" size={26} />{me.streak}</button>
          <span className="stat">{me.hearts ? <LifeStars current={me.hearts.current} max={me.hearts.max} size={23} /> : <LifeStars current={3} infinite size={23} />}</span>
          <span className="stat xp" title="Ümumi XP"><IconBolt />{me.xpTotal.toLocaleString('fr-FR')}</span>
        </header>
        {children}
      </div>

      <aside className="rail" aria-label="Göstəricilər">
        <div className="rail-stats">
          <span className="stat" title="Paqondakı ulduzlar">{me.hearts ? <LifeStars current={me.hearts.current} max={me.hearts.max} size={26} /> : <LifeStars current={3} infinite size={26} />}</span>
          <span className="stat xp" title="Ümumi XP"><IconBolt />{me.xpTotal.toLocaleString('fr-FR')} XP</span>
        </div>
        <RankCard me={me} />
        <StreakCard me={me} />
        <GoalCard me={me} />
      </aside>

      <nav className="tabbar" aria-label="Əsas menyu">
        <div className="tabbar-inner">
          {TABS.map((t) => (
            <button key={t.name} className={`tab ${active(t) ? 'on' : ''}`} onClick={() => nav({ name: t.name } as Route)} aria-current={active(t) ? 'page' : undefined}>
              <span className="tab-ico">{t.icon}</span>{t.label}
            </button>
          ))}
        </div>
      </nav>
    </div>
  );
}
