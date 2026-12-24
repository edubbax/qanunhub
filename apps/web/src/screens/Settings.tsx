// Settings: account, exam, look and sound, and the rarely used actions.
import type { Category } from '@qanunhub/core';
import { useState } from 'react';
import { useApp } from '../app';
import { formatDate, Modal, toast } from '../ui/components';
import { IconBack, IconChevron, IconLogout } from '../ui/icons';
import { setSound, soundOn } from '../ui/fx';
import { savedTheme, saveTheme, type Theme } from '../ui/theme';
import { ProfileForm } from './CompleteProfile';

export function Settings() {
  const { api, me, meta, nav, refreshMe, profile, signOut } = useApp();
  const [theme, setTheme] = useState<Theme>(savedTheme);
  const [sound, setSoundState] = useState(soundOn);
  const [edit, setEdit] = useState<'exam' | 'name' | 'reset' | null>(null);
  if (!me) return null;
  const fmt = me.category && meta.formats ? meta.formats[me.category] : null;
  return (
    <main className="page stack loose">
      <button className="back-link" onClick={() => nav({ name: 'profile' })}><IconBack />Profil</button>
      <h1>Parametrlər</h1>

      <section className="card stack">
        <h2>Görünüş və səs</h2>
        <div className="seg wide" role="group" aria-label="Tema">
          {(['auto', 'light', 'dark'] as Theme[]).map((t) => (
            <button key={t} className={theme === t ? 'on' : ''} onClick={() => { setTheme(t); saveTheme(t); }}>{t === 'auto' ? 'Sistem' : t === 'light' ? 'İşıqlı' : 'Qaranlıq'}</button>
          ))}
        </div>
        <label className="row between" style={{ cursor: 'pointer' }}>
          <span className="stack none"><b>Səs effektləri</b><span className="small muted">Düz cavabda və təltifdə qısa siqnal</span></span>
          <input type="checkbox" className="switch" checked={sound} onChange={(e) => { setSoundState(e.target.checked); setSound(e.target.checked); }} />
        </label>
      </section>

      <section className="card stack">
        <div className="row between"><h2>İmtahan</h2><button className="btn ghost small" onClick={() => setEdit('exam')}>Dəyiş</button></div>
        <div className="info-list">
          <div><span>Kateqoriya</span><span>{me.category ? `${me.category}${fmt ? `, ${fmt.kindTitle}` : ''}` : '—'}</span></div>
          {fmt && <div><span>Qanunvericilik bölməsi</span><span>{fmt.lawClosed} qapalı{fmt.lawOpen ? ` + ${fmt.lawOpen} açıq` : ''}, {fmt.lawMax} bal</span></div>}
          <div><span>Alt qrup</span><span>{me.subgroup ? `${me.subgroup}, keçid ${meta.subgroups.find((x) => x.code === me.subgroup)?.passPercent ?? '—'}%` : 'seçilməyib'}</span></div>
          <div><span>İmtahan tarixi</span><span>{me.examDate ? formatDate(me.examDate) : 'bilinmir'}</span></div>
          <div><span>Gündəlik hədəf</span><span>{me.dailyGoal} dəqiqə</span></div>
        </div>
      </section>

      <section className="card stack">
        <div className="row between"><h2>Hesab</h2><button className="btn ghost small" onClick={() => setEdit('name')}>Dəyiş</button></div>
        <div className="info-list">
          <div><span>Ad, soyad</span><span>{[profile?.firstName, profile?.lastName].filter(Boolean).join(' ') || '—'}</span></div>
          <div><span>İstifadəçi adı</span><span>@{profile?.username ?? me.nickname}</span></div>
          <div><span>E-poçt</span><span>{me.email}</span></div>
          <div><span>Plan</span><span>{me.premium ? `Premium, ${formatDate(me.premiumUntil)} tarixinədək` : 'Pulsuz'}</span></div>
        </div>
        <p className="tiny muted">Ad və soyad yarış sertifikatlarında yazılır. Reytinqdə yalnız istifadəçi adı görünür.</p>
      </section>

      {(me.role !== 'user' || api.demo) && (
        <section className="card stack">
          <h2>Redaktor paneli</h2>
          {api.demo && (
            <label className="check">
              <input type="checkbox" checked={me.role === 'admin'} onChange={async (e) => { await api.demo!.setAdmin(e.target.checked); await refreshMe(); }} />
              <span>Demo: bu hesaba admin hüququ ver (məzmun, şikayətlər, istifadəçilər, yarışlar).</span>
            </label>
          )}
          {me.role !== 'user' && <button className="btn secondary block" onClick={() => nav({ name: 'admin' })}>Admin panelini aç</button>}
        </section>
      )}

      <section className="stack">
        <button className="tile" onClick={() => nav({ name: 'certificate' })}><b className="grow">Sertifikatı yoxla</b><IconChevron /></button>
        <button className="tile" onClick={signOut}><b className="grow">Çıxış</b><IconLogout /></button>
        {api.demo && <button className="btn ghost" onClick={() => setEdit('reset')}>Demo məlumatlarını sıfırla</button>}
        <p className="tiny muted center">Məzmun versiyası {meta.contentVersion}. Tədris materialıdır, hüquqi məsləhət deyil. Qanunların rəsmi mətni: e-qanun.az.</p>
      </section>

      {edit === 'exam' && <ExamEdit onClose={() => setEdit(null)} />}
      {edit === 'name' && <NameEdit onClose={() => setEdit(null)} />}
      {edit === 'reset' && (
        <Modal onClose={() => setEdit(null)}>
          <h2>Demo sıfırlansın?</h2>
          <p className="muted">Bu brauzerdəki bütün demo hesabları, irəliləyiş və redaktələr silinəcək.</p>
          <div className="actions">
            <button className="btn danger block" onClick={() => { api.demo!.reset(); window.location.reload(); }}>Sıfırla</button>
            <button className="btn secondary block" onClick={() => setEdit(null)}>Ləğv et</button>
          </div>
        </Modal>
      )}
    </main>
  );
}

function NameEdit({ onClose }: { onClose: () => void }) {
  const { profile, setProfile } = useApp();
  return (
    <Modal onClose={onClose}>
      <h2>Şəxsi məlumat</h2>
      <p className="small muted">Artıq verilmiş sertifikatlar dəyişmir; yeni sertifikatlarda yeni ad yazılacaq.</p>
      <ProfileForm
        initial={profile ?? { firstName: null, lastName: null, username: null }}
        submitText="Yadda saxla"
        onSaved={(p) => { setProfile(p); toast('Yadda saxlanıldı.'); onClose(); }}
      />
      <button className="btn ghost block" onClick={onClose}>Ləğv et</button>
    </Modal>
  );
}

function ExamEdit({ onClose }: { onClose: () => void }) {
  const { api, me, meta, setMe } = useApp();
  const [category, setCategory] = useState<Category>(me!.category!);
  const [subgroup, setSubgroup] = useState<string | null>(me!.subgroup);
  const [examDate, setExamDate] = useState(me!.examDate ?? '');
  const [dailyGoal, setDailyGoal] = useState(me!.dailyGoal);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const changed = category !== me!.category;

  const save = async () => {
    setBusy(true);
    setError(null);
    try {
      const m = await api.updateProfile({ ...(changed ? { category } : {}), subgroup, examDate: examDate || null, dailyGoal });
      setMe(m);
      toast('Yadda saxlanıldı.');
      onClose();
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Xəta baş verdi.');
    } finally {
      setBusy(false);
    }
  };

  return (
    <Modal onClose={onClose}>
      <h2>İmtahan parametrləri</h2>
      <div className="field">
        <label htmlFor="pe-cat">Kateqoriya</label>
        <select id="pe-cat" className="input" value={category} onChange={(e) => { const c = e.target.value as Category; setCategory(c); if (subgroup && !subgroup.startsWith(c)) setSubgroup(null); }}>
          {meta.categories.map((c) => {
            const soon = meta.comingSoonCategories.includes(c);
            return <option key={c} value={c} disabled={soon}>{c}{meta.formats ? ` · ${meta.formats[c].kindTitle}` : ''}{soon ? ' (tezliklə)' : ''}</option>;
          })}
        </select>
        {changed && <span className="hint">Kateqoriyanı 30 gündə bir dəfə dəyişmək olar. Öyrəndiyin ortaq mövzular saxlanılır.</span>}
      </div>
      <div className="field">
        <label htmlFor="pe-sub">Alt qrup</label>
        <select id="pe-sub" className="input" value={subgroup ?? ''} onChange={(e) => setSubgroup(e.target.value || null)}>
          <option value="">Bilmirəm</option>
          {meta.subgroups.filter((s) => s.category === category).map((s) => <option key={s.code} value={s.code}>{s.code} · keçid {s.passPercent}%</option>)}
        </select>
      </div>
      <div className="field">
        <label htmlFor="pe-date">İmtahan tarixi</label>
        <input id="pe-date" className="input" type="date" value={examDate} onChange={(e) => setExamDate(e.target.value)} />
      </div>
      <div className="field">
        <label>Gündəlik hədəf</label>
        <div className="seg wide" role="group" aria-label="Gündəlik hədəf">
          {[10, 15, 20, 30].map((m) => <button key={m} type="button" className={dailyGoal === m ? 'on' : ''} onClick={() => setDailyGoal(m)}>{m} dəq</button>)}
        </div>
      </div>
      {error && <div className="banner bad" role="alert">{error}</div>}
      <button className="btn primary block" disabled={busy} onClick={save}>Yadda saxla</button>
      <button className="btn secondary block" onClick={onClose}>Ləğv et</button>
    </Modal>
  );
}
