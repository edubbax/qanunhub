// Draws the 3D objects of the February posts.
//   node social/fevral/art/render.mjs <outDir> [size] [frames] [filter]
// frames = 1: one still per object (<name>.webp); more: a turn from left to right in N steps (<name>/00.webp …); the videos play it back and forth.
import { build } from 'esbuild';
import { createRequire } from 'node:module';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { createServer } from 'node:http';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const here = dirname(fileURLToPath(import.meta.url));
const root = join(here, '../../..');
const [outDir, size = '900', frames = '1', filter] = process.argv.slice(2);
const S = Number(size), N = Number(frames), re = filter ? new RegExp(`^(${filter})$`) : null;
mkdirSync(outDir, { recursive: true });
const js = (await build({ entryPoints: [join(here, 'page.ts')], bundle: true, write: false, format: 'iife', target: 'es2022', minify: true, nodePaths: [join(root, 'node_modules'), join(root, 'apps/web/node_modules')], alias: { '@qanunhub/core': join(root, 'packages/core/src/index.ts') } })).outputFiles[0].text;
const fonts = {
  '/pf.woff2': join(here, '../fonts/playfair-display-latin-800-normal.woff2'),
  '/pfx.woff2': join(here, '../fonts/playfair-display-latin-ext-800-normal.woff2'),
  '/inter.otf': '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',
};
const css = "@font-face{font-family:PF;font-weight:800;src:url(/pf.woff2);unicode-range:U+0000-00FF,U+2000-206F}@font-face{font-family:PF;font-weight:800;src:url(/pfx.woff2);unicode-range:U+0100-02AF}@font-face{font-family:InterB;font-weight:800;src:url(/inter.otf)}";
const server = createServer((q, r) => {
  if (fonts[q.url]) return r.end(readFileSync(fonts[q.url]));
  r.setHeader('content-type', 'text/html; charset=utf-8');
  r.end(`<!doctype html><style>${css}</style><canvas></canvas><script>${js.replace(/<\/script/g, '<\\/script')}</script>`);
}).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage();
page.on('pageerror', (e) => console.error('page:', e.message));
page.on('console', (m) => m.type() === 'error' && console.error('console:', m.text().slice(0, 300)));
await page.goto(`http://localhost:${server.address().port}/`);
await page.waitForFunction(() => document.title === 'ready', null, { timeout: 30_000 });
await page.evaluate('fonts()');
for (const n of await page.evaluate('names()')) {
  if (re && !re.test(n)) continue;
  try {
    if (N > 1) mkdirSync(join(outDir, n), { recursive: true });
    for (let i = 0; i < N; i++) {
      const url = await page.evaluate(`shot(${JSON.stringify(n)}, ${S}, ${S}, ${N > 1 ? -0.4 + (0.8 * i) / (N - 1) : 0}, 0, ${N > 1 ? 0.86 : 0.93}, ${N > 1 ? 1.5 : 2})`);
      writeFileSync(N > 1 ? join(outDir, n, `${String(i).padStart(2, '0')}.webp`) : join(outDir, `${n}.webp`), Buffer.from(url.split(',')[1], 'base64'));
    }
  } catch (e) { console.error(n, String(e).slice(0, 300)); }
}
await browser.close();
server.close();
