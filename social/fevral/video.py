#!/usr/bin/env python3
"""Vertical videos (1080x1920, 30 fps) of every February post: TikTok versions of all of them, and the explained questions as Reels.

    node social/fevral/art/render.mjs <sway dir> 660 61     # turning 3D objects, once
    python3 social/fevral/video.py <sway dir> [--stills 0.5,2,6] [NN ...]
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import design as D  # noqa: E402
import render as R  # noqa: E402

OUT = os.path.join(HERE, 'video')
MOTION = open(os.path.join(HERE, 'motion.js')).read()
END = {'q': 'Belə izahlı suallarla hər gün məşq et.', 'inst': 'Qurumları və maddələri qısa dərslərlə öyrən.', 'feature': 'Dövlət qulluğu imtahanına hazırlaş.'}


def scenes(p):
    if p['kind'] == 'Sual':
        q = p['q']
        base = dict(art=q['art'], topic=q['topic'])
        return [dict(base, kind='hook', kicker=q['topic'], text=q['hook']), dict(base, kind='q', stem=q['stem'], options=q['options']),
                dict(base, kind='a', options=q['options'], answer=q['answer'][0], explanation=q['explanation'], ref=q['fullref']), dict(kind='end', text=END['q'])]
    if p['kind'] in ('QanunHub', 'Qurum'):
        return p['slides'] + [dict(kind='end', text=END['inst' if p['kind'] == 'Qurum' else 'feature'])]
    return p['slides']


def main():
    args = sys.argv[1:]
    sway = os.path.abspath(args.pop(0))
    stills = args.pop(args.index('--stills') + 1) if '--stills' in args else None
    only = [a for a in args if not a.startswith('--')]
    os.makedirs(OUT, exist_ok=True); os.makedirs(R.HTML, exist_ok=True)
    jobs = []
    for p in R.build():
        if only and f'{p["n"]:02d}' not in only:
            continue
        sc = scenes(p)
        dots = len(sc) if p['kind'] == 'Karusel' else 1
        html = D.page([D.slide(s, R.ART, i if dots > 1 else 0, dots, tall=True, layout=R.layout(p)) for i, s in enumerate(sc)], tall=True, script=MOTION)
        f = os.path.join(R.HTML, p['folder'] + '-video.html'); open(f, 'w').write(html)
        name = next((s['art'] for s in sc if s.get('art') and s['kind'] not in ('ranks', 'awards')), None)
        cfg = dict(mood='mem' if p['kind'] == 'Anma' else p['kind'])
        if name: cfg['frames'] = dict(dir=os.path.join(sway, name), n=61)
        if p['kind'] == 'Sual': cfg['answer'] = p['q']['answer'][0]
        jobs.append(dict(html=f, out=os.path.join(OUT, p['folder'] + '.mp4'), meta=os.path.join(OUT, p['folder'] + '.json'), cfg=cfg))
    jf = os.path.join(R.HTML, f'video-{"-".join(only) or "all"}.json'); json.dump(jobs, open(jf, 'w'))
    if not stills:
        jobs = [j for j in jobs if not (os.path.exists(j['out']) and os.path.exists(j['meta']))]  # finished ones stay
    if '--pages' in sys.argv:
        return
    n = min(4, len(jobs))
    ps = [subprocess.Popen(['node', os.path.join(HERE, 'video.cjs'), jf, str(i), str(n)] + ([stills] if stills else [])) for i in range(n)]
    sys.exit(max(x.wait() for x in ps))


if __name__ == '__main__':
    main()
