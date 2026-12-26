// Renders every slide HTML listed in jobs.json to a JPEG (1080x1350, Reels covers 1080x1920), in a few pages at once.
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch();
  const small = [];
  let next = 0;
  await Promise.all(Array.from({ length: 4 }, async () => {
    const p = await (await b.newContext({ viewport: { width: 1080, height: 1350 } })).newPage();
    while (next < jobs.length) {
      const [src, out, height = 1350] = jobs[next++];
      await p.setViewportSize({ width: 1080, height });
      fs.mkdirSync(path.dirname(out), { recursive: true });
      await p.goto('file://' + src);
      await p.waitForFunction(() => document.body.dataset.ready === '1', null, { timeout: 15000 });
      const k = await p.evaluate(() => Number(document.querySelector('.slide').dataset.k));
      if (k < 0.84) small.push(`${path.basename(path.dirname(out))}/${path.basename(out)} k=${k}`);
      await p.screenshot({ path: out, type: 'jpeg', quality: 93 });
    }
  }));
  await b.close();
  console.log(`rendered ${jobs.length}`);
  if (small.length) console.log('shrunk below 0.84:\n' + small.sort().join('\n'));
})();
