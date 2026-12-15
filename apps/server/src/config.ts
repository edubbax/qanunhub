// Runtime configuration from environment variables (see .env.example).

function bool(v: string | undefined, def: boolean): boolean {
  if (v == null || v === '') return def;
  return ['1', 'true', 'yes', 'on'].includes(v.toLowerCase());
}

export const config = {
  /** The Supabase Postgres connection string (Project Settings -> Database), or a local Postgres in development. */
  get databaseUrl(): string {
    return process.env.DATABASE_URL ?? 'postgres://qanunhub:qanunhub@localhost:5432/qanunhub';
  },
  /** false for Supabase's transaction pooler (port 6543), which does not support prepared statements. */
  get databasePrepare() {
    return bool(process.env.DATABASE_PREPARE, true);
  },
  get port() {
    return Number(process.env.PORT ?? 8080);
  },
  get appOrigin() {
    return process.env.APP_ORIGIN ?? 'http://localhost:5173';
  },
  /** https://<project-ref>.supabase.co */
  get supabaseUrl() {
    return (process.env.SUPABASE_URL ?? '').replace(/\/+$/, '');
  },
  /** The publishable (or legacy anon) key; handed to the browser through /api/config. */
  get supabasePublishableKey() {
    return process.env.SUPABASE_PUBLISHABLE_KEY ?? process.env.SUPABASE_ANON_KEY ?? '';
  },
  /** Only for projects still signing tokens with the legacy shared secret (HS256). Never sent to the browser. */
  get supabaseJwtSecret() {
    return process.env.SUPABASE_JWT_SECRET ?? '';
  },
  /** When false, learners may change category at any time. */
  get categoryChangeLimit() {
    return bool(process.env.CATEGORY_CHANGE_LIMIT, true);
  },
  /** Accounts with Premium while Premium is closed for everyone else (comma-separated); ADMIN_EMAIL when unset. */
  get premiumEmails(): string[] {
    const raw = process.env.PREMIUM_EMAILS ?? process.env.ADMIN_EMAIL ?? '';
    return raw.split(',').map((e) => e.trim().toLowerCase()).filter(Boolean);
  },
  /** The account with this email becomes admin when it first signs in. */
  get adminEmail() {
    return (process.env.ADMIN_EMAIL ?? '').trim().toLowerCase();
  },
  get webDist() {
    return process.env.WEB_DIST ?? '';
  },
  /** content.json imported on start when the database has no content yet. */
  get contentSeed() {
    return process.env.CONTENT_SEED ?? '';
  },
  /** Turns on the AI law assistant; without it the feature shows as "coming soon". Never sent to the browser. */
  get anthropicApiKey() {
    return process.env.ANTHROPIC_API_KEY ?? '';
  },
  get aiModel() {
    return process.env.AI_MODEL || 'claude-opus-5-5';
  },
  /** Questions per day: visitors without an account, signed-in learners, Premium and admin accounts. */
  get aiDailyLimits() {
    const n = (v: string | undefined, d: number) => (v && Number.isFinite(Number(v)) ? Number(v) : d);
    return { guest: n(process.env.AI_LIMIT_GUEST, 5), user: n(process.env.AI_LIMIT_USER, 15), premium: n(process.env.AI_LIMIT_PREMIUM, 100) };
  },
  get trustProxy() {
    return bool(process.env.TRUST_PROXY, false);
  },
};
