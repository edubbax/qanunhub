#!/usr/bin/env python3
"""TikTok versions of the pack + a schedule for both platforms.

Each post becomes a 1080x1920 silent slideshow video (posts/<folder>/*.jpg centred on the brand background),
and schedule.csv / PAYLASIM-PLANI.md list date, time, file and caption for Instagram and TikTok.
Run after render.py:  python3 social/yanvar/tiktok.py
"""
import csv, glob, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
POSTS = json.load(open(os.path.join(HERE, 'posts.json')))
OUT = os.path.join(HERE, 'tiktok')
REELS = os.path.join(HERE, 'reels')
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
    if p['col'] == 3:  # the slide says "swipe"; in a video the answer simply follows
        vf += (",drawbox=x=690:y=1505:w=330:h=75:color=0xf6eedb:t=fill:enable='lt(t,8)'"
               ",drawtext=fontfile=/usr/share/fonts/opentype/inter/Inter-Bold.otf:text='Cavab videonun sonunda':"
               "fontsize=26:fontcolor=0x800020:x=1000-tw:y=1530:enable='lt(t,8)'")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst,
                    '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest',
                    '-vf', vf, '-r', '30', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
                    '-c:a', 'aac', '-b:a', '64k', '-movflags', '+faststart', out], check=True)
    os.unlink(lst)
    return os.path.basename(out), sum(durs)


from datetime import date, timedelta

START = date(2026, 12, 21)
IG_DAYS, TT_DAYS = 30, 10
IG_TIMES = {2: ['12:00', '18:00'], 3: ['12:00', '18:00', '21:00']}
TT_TIMES = {8: ['09:00', '10:30', '12:00', '14:00', '16:00', '18:00', '19:30', '21:00'],
            9: ['09:00', '10:30', '12:00', '13:30', '15:00', '16:30', '18:00', '19:30', '21:00']}
PINNED = {'Bayram': ('2026-12-31', '12:00'), 'Anma': ('2027-01-20', '12:00')}


def slots(days, total, times):
    out = []
    for d in range(days):
        n = round(total * (d + 1) / days) - round(total * d / days)
        out += [((START + timedelta(d)).isoformat(), t) for t in times[n]]
    return out


def assign(posts, days, times):
    """Regular posts fill the window in order; holiday posts are scheduled on their own day, outside this plan."""
    regular = [p for p in posts if p['kind'] not in PINNED]
    return dict(zip((p['folder'] for p in regular), slots(days, len(regular), times)))


def az(d):
    return f'{d[8:10]}.{d[5:7]}.{d[:4]}'


def main():
    os.makedirs(OUT, exist_ok=True)
    ig = assign(POSTS, IG_DAYS, IG_TIMES)
    tt = assign(POSTS, TT_DAYS, TT_TIMES)
    end_ig, end_tt = (START + timedelta(IG_DAYS - 1)).isoformat(), (START + timedelta(TT_DAYS - 1)).isoformat()
    rows, igmd, ttmd, hol = [], [], [], []
    for k, p in enumerate(POSTS, 1):
        if p['kind'] in PINNED:
            d, t = PINNED[p['kind']]
            vid = p['folder'] + '.mp4'
            hol += [f'## {az(d)} · {t} — ' + {'Bayram': 'Dünya Azərbaycanlılarının Həmrəyliyi Günü və Yeni il', 'Anma': 'Ümumxalq Hüzn Günü'}[p['kind']],
                    f'Instagram: `posts/{p["folder"]}/` · TikTok: `tiktok/{vid}`', '',
                    '**Instagram açıqlaması:**', '```', p['cap'] + '\n\n' + p['tags'], '```', '',
                    '**TikTok açıqlaması:**', '```', tiktok_caption(p), '```', '']
            continue
        vid, secs = video(p) if ('--no-video' not in sys.argv and ('--q-only' not in sys.argv or p['col'] == 3)) else (p['folder'] + '.mp4', 0)
        f = p['folder']
        ig_cap, tt_cap = p['cap'] + '\n\n' + p['tags'], tiktok_caption(p)
        reel = p['col'] == 3  # explained questions go to Instagram as Reels: the answer is revealed at the end
        if reel:
            ig_cap = ig_cap.replace('Düzgün cavab və izah 2-ci slaydda 👉', 'Düzgün cavab və izah videonun sonunda ⏳').replace('#izahlısual', '#izahlısual #reels')
            os.makedirs(REELS, exist_ok=True)
            shutil.copyfile(os.path.join(OUT, vid), os.path.join(REELS, vid))
        (di, ti), (dt, tm) = ig[f], tt[f]
        rows.append(dict(no=k, title=p['title'], instagram_date=di, instagram_time=ti, tiktok_date=dt, tiktok_time=tm,
                         instagram_files=f'posts/{f}/ ({p["slides"]} şəkil)', tiktok_file=f'tiktok/{vid}',
                         instagram_caption=ig_cap, tiktok_caption=tt_cap))
        later_ig = later_tt = ''
        igmd += [f'## {k}. {az(di)} · {ti} — {p["title"]}{later_ig}',
                 (f'🎬 **Reels:** `reels/{vid}`' if reel else f'Şəkillər: `posts/{f}/` — {p["slides"]} ədəd' + (' (karusel: 1→sonuncu sıra ilə)' if p['slides'] > 1 else '')), '',
                 '```', ig_cap, '```', '']
        ttmd += [f'## {k}. {az(dt)} · {tm} — {p["title"]}{later_tt}', f'Video: `tiktok/{vid}`' + (f' — {secs:g} san.' if secs else ''), '',
                 '```', tt_cap, '```', '']
    rows.sort(key=lambda r: r['no'])
    with open(os.path.join(HERE, 'schedule.csv'), 'w', newline='', encoding='utf-8-sig') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

    def daytable(when):
        from collections import Counter
        c = Counter(d for d, _ in when.values())
        return ', '.join(f'{az(d)[:5]}: {n}' for d, n in sorted(c.items()))
    common = ('Saatlar Bakı vaxtı ilə (UTC+4). Hesabın saat qurşağını yoxlayın.\n'
              'Bayram təbriki (31.12) və anma paylaşımı (20.01) bu plana daxil deyil — onlar həmin gün ayrıca paylaşılır (BAYRAM-GUNLERI.md).\n')
    open(os.path.join(HERE, 'INSTAGRAM-PLAN.md'), 'w').write(
        f'# Instagram planı · {az(START.isoformat())} – {az(end_ig)} (30 gün, 81 paylaşım)\n\n{common}'
        'Gündə 2–3 paylaşım: 12:00, 18:00 və (3 paylaşım olan günlərdə) 21:00.\n'
        f'Format: 26 izahlı sual — **Reels** (`reels/`, 9:16 video), qalanları şəkil və karusel (`posts/`).\n'
        'Reels planlama: Meta Business Suite → Planner → Create reel → videonu seç → açıqlama → Schedule. Örtük (cover) kimi ilk kadrı (sual) saxla.\n\n'
        'Planlama: Meta Business Suite → Planner → Create post → Instagram → şəkilləri sıra ilə əlavə et → açıqlamanı yapışdır → Schedule.\n\n'
        f'Günlər üzrə say: {daytable(ig)}\n\n---\n\n' + '\n'.join(igmd))
    open(os.path.join(HERE, 'TIKTOK-PLAN.md'), 'w').write(
        f'# TikTok planı · {az(START.isoformat())} – {az(end_tt)} (10 gün, 81 paylaşım)\n\n{common}'
        'Gündə 8–9 video: 09:00-dan 21:00-a qədər təxminən 1,5 saatdan bir.\n'
        '\n'
        'Planlama: TikTok Studio → Upload → videonu seç → açıqlamanı yapışdır → When to post: Schedule → tarix və saat.\n\n'
        f'Günlər üzrə say: {daytable(tt)}\n\n---\n\n' + '\n'.join(ttmd))
    open(os.path.join(HERE, 'BAYRAM-GUNLERI.md'), 'w').write(
        '# Bayram günləri — həmin gün ayrıca paylaşılır\n\nBu iki paylaşım həm Instagram, həm TikTok üçündür və ümumi plana daxil deyil.\n\n' + '\n'.join(hol))
    for old in ('PAYLASIM-PLANI.md', 'CEDVEL.md'):
        if os.path.exists(os.path.join(HERE, old)):
            os.remove(os.path.join(HERE, old))


if __name__ == '__main__':
    main()
