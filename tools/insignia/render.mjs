// Draws the still pictures of the shoulder boards and awards from the app's 3D models.
//   node tools/insignia/render.mjs [outDir] [filter]
// Needs Playwright with Chromium (software WebGL is enough). Run again after changing apps/web/src/three/*.
import { build } from 'esbuild';
import { createRequire } from 'node:module';
import { mkdirSync, writeFileSync } from 'node:fs';
import { createServer } from 'node:http';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.argv[2] ?? join(here, '../../apps/web/src/assets/insignia');
const filter = process.argv[3] ? new RegExp(process.argv[3]) : null;
mkdirSync(outDir, { recursive: true });

async function loadCore() {
  const r = await build({ entryPoints: [join(here, '../../packages/core/src/military.ts')], bundle: true, write: false, format: 'esm', platform: 'node' });
  return import(`data:text/javascript;base64,${Buffer.from(r.outputFiles[0].text).toString('base64')}`);
}

const js = (await build({ entryPoints: [join(here, 'page.ts')], bundle: true, write: false, format: 'iife', target: 'es2022', minify: true, alias: { '@qanunhub/core': join(here, '../../packages/core/src/index.ts') } })).outputFiles[0].text;
const server = createServer((_, r) => { r.setHeader('content-type', 'text/html'); r.end(`<!doctype html><canvas></canvas><script>${js.replace(/<\/script/g, '<\\/script')}</script>`); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage();
page.on('pageerror', (e) => console.error('page:', e.message));
page.on('console', (m) => m.type() === 'error' && console.error('console:', m.text().slice(0, 300)));
await page.goto(`http://localhost:${server.address().port}/`);
await page.waitForFunction(() => document.title === 'ready', null, { timeout: 30_000 });

const RANKS = ['gizir', 'bg', 'kl', 'l', 'bl', 'kapitan', 'mayor', 'pl', 'polkovnik', 'gm', 'gl', 'gp', 'og'];
const jobs = RANKS.map((code) => [`rank-${code}`, `board(${JSON.stringify(code)}, 176, 480, -0.2, 0.06)`]);
// id, hangs on a ribbon, number of degrees: as in AWARDS (packages/core/src/military.ts).
const { AWARDS } = await loadCore();
for (const a of AWARDS) for (let t = 1; t <= a.tiers.length; t++) {
  const hangs = a.shape !== 'badge';
  jobs.push([`award-${a.id}-${t}`, `award(${JSON.stringify(a.id)}, ${t}, ${hangs}, ${hangs ? '256, 360' : '256, 256'})`]);
}
for (const n of await page.evaluate('props()')) jobs.push([n.includes('-') || n === 'final' ? n : `i-${n}`, `prop(${JSON.stringify(n)}, 192, 192)`]);
for (const [name, call] of jobs) {
  if (filter && !filter.test(name)) continue;
  const url = await page.evaluate(call);
  const buf = Buffer.from(url.split(',')[1], 'base64');
  writeFileSync(join(outDir, `${name}.webp`), buf);
  console.log(name, `${(buf.length / 1024).toFixed(1)} KB`);
}
await browser.close();
server.close();
