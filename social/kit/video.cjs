// Draws the frames of the given video pages and pipes them to ffmpeg:  node video.cjs jobs.json worker workers
const fs = require('fs');
const { spawn } = require('child_process');
const { chromium } = require('playwright');

(async () => {
  const [file, w = '0', n = '1', stills] = process.argv.slice(2);
  const jobs = JSON.parse(fs.readFileSync(file, 'utf8')).filter((_, i) => i % Number(n) === Number(w));
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  for (const j of jobs) {
    if (!stills && fs.existsSync(j.out) && fs.existsSync(j.meta)) continue;
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
    p.on('pageerror', (e) => console.error(j.html, e.message));
    await p.goto('file://' + j.html);
    const meta = await p.evaluate((c) => setup(c), j.cfg);
    const cdp = await p.context().newCDPSession(p);
    const shot = async (f) => { await p.evaluate((x) => seek(x), f); const { data } = await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: 93, optimizeForSpeed: true }); return Buffer.from(data, 'base64'); };
    if (stills) { // a few frames only, to look at
      for (const t of stills.split(',')) fs.writeFileSync(j.out.replace(/\.mp4$/, `-${t}.jpg`), await shot(Math.min(meta.frames - 1, Math.round(Number(t) * 30))));
      console.log(j.out.split('/').pop(), meta.total.toFixed(1), meta.k.join(' '));
      await p.close(); continue;
    }
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-threads', '1', '-movflags', '+faststart', j.out + '.part.mp4'], { stdio: ['pipe', 'inherit', 'inherit'] });
    const t0 = Date.now();
    for (let f = 0; f < meta.frames; f++) { const buf = await shot(f); if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once('drain', r)); }
    ff.stdin.end();
    await new Promise((r, x) => ff.on('close', (c) => (c ? x(new Error('ffmpeg ' + c)) : r())));
    fs.renameSync(j.out + '.part.mp4', j.out); fs.writeFileSync(j.meta, JSON.stringify(meta));
    console.log(j.out.split('/').pop(), meta.frames, 'frames', ((Date.now() - t0) / meta.frames).toFixed(0), 'ms/frame');
    await p.close();
  }
  await b.close();
})().catch((e) => { console.error(e); process.exit(1); });
