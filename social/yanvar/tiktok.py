#!/usr/bin/env python3
"""TikTok versions of the pack + a schedule for both platforms.

Each post becomes a 1080x1920 silent slideshow video (posts/<folder>/*.jpg centred on the brand background),
and schedule.csv / PAYLASIM-PLANI.md list date, time, file and caption for Instagram and TikTok.
Run after render.py:  python3 social/yanvar/tiktok.py
"""
import csv, glob, json, os, re, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
POSTS = json.load(open(os.path.join(HERE, 'posts.json')))
OUT = os.path.join(HERE, 'tiktok')
TT_TAGS = '#qanunhub #dövlətqulluğu #dqmimtahan #imtahanahazırlıq #hüquq'


def tiktok_caption(p):
    cap = p['cap'].replace('🔗 Link bioda', '👤 Daha çoxu profildə').replace('Link bioda', 'profildə')
    if p['kind'] == 'Anma':
        return cap + '\n\n' + p['tags']
    if p['col'] == 3:
        cap = cap.replace('Düzgün cavab və izah 2-ci slaydda 👉', 'Düzgün cavab və izah videonun sonunda ⏳')
    return cap + '\n\n' + TT_TAGS


def video(p):
    imgs = sorted(glob.glob(os.path.join(HERE, 'posts', p['folder'], '*.jpg')), key=lambda f: int(re.sub(r'\D', '', os.path.basename(f))))
    n = len(imgs)
    if p['col'] == 3:
        durs = [8, 9]                      # time to think, then the answer
    elif n == 1:
        durs = [8]
    else:
        durs = [3.5] + [5] * (n - 2) + [3]  # cover, content slides, closing slide
    out = os.path.join(OUT, p['folder'] + '.mp4')
    with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False) as f:
        for img, d in zip(imgs, durs):
            f.write(f"file '{img}'\nduration {d}\n")
        f.write(f"file '{imgs[-1]}'\n")
        lst = f.name
    vf = ('scale=1080:1350,pad=1080:1920:0:285:color=0x4a0e17,format=yuv420p')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst,
                    '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest',
                    '-vf', vf, '-r', '30', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
                    '-c:a', 'aac', '-b:a', '64k', '-movflags', '+faststart', out], check=True)
    os.unlink(lst)
    return os.path.basename(out), sum(durs)


def main():
    os.makedirs(OUT, exist_ok=True)
    rows, md = [], []
    for k, p in enumerate(POSTS, 1):
        vid, secs = video(p)
        d = f'{p["date"][8:10]}.{p["date"][5:7]}.{p["date"][:4]}'
        ig_cap = p['cap'] + '\n\n' + p['tags']
        tt_cap = tiktok_caption(p)
        rows.append(dict(no=k, date=p['date'], time=p['time'], column=p['col'], type=p['kind'],
                         instagram_files=f'posts/{p["folder"]}/ ({p["slides"]} şəkil)', tiktok_file=f'tiktok/{vid}',
                         instagram_caption=ig_cap, tiktok_caption=tt_cap))
        md += [f'## {k}. {d} · {p["time"]} — {p["title"]}',
               f'- **Instagram:** `posts/{p["folder"]}/` — {p["slides"]} şəkil' + (' (karusel, 1→sonuncu sıra ilə)' if p['slides'] > 1 else ''),
               f'- **TikTok:** `tiktok/{vid}` — {secs:g} san. video', '',
               '**TikTok açıqlaması:**', '```', tt_cap, '```', '']
        print(k, vid, secs)
    with open(os.path.join(HERE, 'schedule.csv'), 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    head = open(os.path.join(HERE, 'PLAN-HEAD.md')).read()
    open(os.path.join(HERE, 'PAYLASIM-PLANI.md'), 'w').write(head + '\n'.join(md))


if __name__ == '__main__':
    main()
