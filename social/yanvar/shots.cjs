// Renders every slide HTML listed in jobs.json to a 1080x1350 PNG.
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  const p = await ctx.newPage();
  const tight = [];
  for (const [src, out] of jobs) {
    fs.mkdirSync(path.dirname(out), { recursive: true });
    await p.goto('file://' + src);
    await p.waitForFunction(() => document.body.dataset.ready === '1' || !document.querySelector('.main'), null, { timeout: 5000 }).catch(() => {});
    const k = await p.evaluate(() => parseFloat(document.body.dataset.k || '1'));
    if (k < 0.8) tight.push(`${path.basename(path.dirname(out))}/${path.basename(out)} k=${k}`);
    await p.screenshot({ path: out.replace(/\.png$/, '.jpg'), type: 'jpeg', quality: 92 });
  }
  await b.close();
  console.log(`rendered ${jobs.length}`);
  if (tight.length) console.log('shrunk below 0.8:\n' + tight.join('\n'));
})();
