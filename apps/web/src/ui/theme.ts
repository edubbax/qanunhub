export type Theme = 'auto' | 'light' | 'dark';

// A host page (e.g. an embedding viewer) may set data-theme itself; "auto" restores its value.
const hostTheme = typeof document !== 'undefined' ? document.documentElement.getAttribute('data-theme') : null;

export function applyTheme(t: Theme) {
  if (t !== 'auto') document.documentElement.setAttribute('data-theme', t);
  else if (hostTheme) document.documentElement.setAttribute('data-theme', hostTheme);
  else document.documentElement.removeAttribute('data-theme');
}

export function savedTheme(): Theme {
  try {
    const t = localStorage.getItem('qanunhub-theme');
    return t === 'light' || t === 'dark' ? t : 'auto';
  } catch {
    return 'auto';
  }
}

export function saveTheme(t: Theme) {
  applyTheme(t);
  try {
    localStorage.setItem('qanunhub-theme', t);
  } catch {
    /* ignore */
  }
}
