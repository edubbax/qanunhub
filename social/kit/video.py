#!/usr/bin/env python3
"""The Reels of a month (1080x1920, 30 fps, no sound yet; plan.py adds it). Finished videos are skipped.
Column 1: hook → one scene per fact → all facts on one frame → end card. Column 3: hook → question with a countdown → answer → end card.

    node social/kit/art/render.mjs <sway dir> 660 61 [filter]     # turning 3D objects, once
    python3 social/kit/video.py mart <sway dir> [--stills 0.5,2,6] [NN ...]
"""
import json, os, subprocess, sys

import month as M
import design as D
import render as R

MOTION = open(os.path.join(M.KIT, 'motion.js')).read()
END = {'q': 'Belə izahlı suallarla hər gün məşq et.', 'inst': 'Qurumları və maddələri qısa dərslərlə öyrən.', 'feature': 'Dövlət qulluğu imtahanına hazırlaş.'}


def scenes(p):
    """Returns the scenes and their fixed durations (None: from the amount of text)."""
    if p['kind'] == 'Sual':
        q = p['q']; base = dict(art=q['art'], topic=q['topic'])
        sc = [dict(base, kind='hook', kicker=q['topic'], text=q['hook']), dict(base, kind='q', stem=q['stem'], options=q['options']),
              dict(base, kind='a', options=q['options'], answer=q['answer'][0], explanation=q['explanation'], ref=q['fullref']), dict(kind='end', text=END['q'])]
        return sc, None
    s = p['slides'][0]
    if not p.get('hook'):
        return [s], None
    first, end = R.cover(p), dict(kind='end', text=END['inst' if p['kind'] == 'Qurum' else 'feature'])
    if s['kind'] in ('ranks', 'awards'):
        return [first, s, end], None
    facts = s.get('facts') or s['stats']
    mid = [dict(kind='fact', art=s['art'], title=s['title'], at=i, of=len(facts), value=f[0], text=f[1][0].upper().replace('I', 'İ' if f[1][0] == 'i' else 'I') + f[1][1:], ref=f[2] if len(f) > 2 else None) for i, f in enumerate(facts)]
    return [first] + mid + [dict(s, kicker='Yadda saxla'), end], [2.5] + [None] * len(mid) + [5.2, 2.4]


def main():
    args = sys.argv[1:]
    sway = os.path.abspath(args.pop(0))
    stills = args.pop(args.index('--stills') + 1) if '--stills' in args else None
    only = [a for a in args if not a.startswith('--')]
    os.makedirs(M.VIDEO, exist_ok=True); os.makedirs(M.HTML, exist_ok=True)
    jobs = []
    for p in R.build():
        if p['kind'] == 'Karusel' or (only and f'{p["n"]:02d}' not in only):
            continue
        sc, durs = scenes(p)
        html = D.page([D.slide(s, R.ART, tall=True, layout=R.layout(p)) for s in sc], tall=True, script=MOTION)
        f = os.path.join(M.HTML, p['folder'] + '-video.html'); open(f, 'w').write(html)
        name = sc[0]['art']; frames = os.path.join(sway, name); assert os.path.exists(os.path.join(frames, '60.webp')), frames
        cfg = dict(mood='mem' if p['kind'] == 'Anma' else p['kind'], frames=dict(dir=frames, n=61))
        if durs: cfg['durs'] = durs
        if p['kind'] == 'Sual': cfg['answer'] = p['q']['answer'][0]
        jobs.append(dict(html=f, out=os.path.join(M.VIDEO, p['folder'] + '.mp4'), meta=os.path.join(M.VIDEO, p['folder'] + '.json'), cfg=cfg))
    jf = os.path.join(M.HTML, f'video-{"-".join(only) or "all"}.json'); json.dump(jobs, open(jf, 'w'))
    if '--pages' in sys.argv:
        return
    n = min(4, len(jobs))
    ps = [subprocess.Popen(['node', os.path.join(M.KIT, 'video.cjs'), jf, str(i), str(n)] + ([stills] if stills else [])) for i in range(n)]
    sys.exit(max(x.wait() for x in ps))


if __name__ == '__main__':
    main()
