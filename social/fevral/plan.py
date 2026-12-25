#!/usr/bin/env python3
"""Adds sound to the videos, then writes the plans, captions and schedule.

    python3 social/fevral/plan.py            # tiktok/, reels/ and all plan files
    python3 social/fevral/plan.py --text     # plan files only
"""
import csv, json, os, re, shutil, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
VIDEO, TIKTOK, REELS = (os.path.join(HERE, d) for d in ('video', 'tiktok', 'reels'))
TT_TAGS = '#qanunhub #dövlətqulluğu #dqmimtahan #imtahanahazırlıq #hüquq'
# How far ahead each app lets you schedule: Instagram at least 29 days, TikTok 10 days. Each part fits in one sitting.
IG_PARTS = ['2027-01-21', '2027-02-10']
TT_PARTS = ['2027-01-21', '2027-01-31', '2027-02-10', '2027-02-20']
AWAY = ('Bayram', 'Anma')
dmy = lambda d: '.'.join(reversed(d.split('-')))


def ig(p):
    return p['cap'] + '\n\n' + p['tags']


def tt(p):
    c = p['cap'].replace('🔗 Link bioda', '👤 Daha çoxu profildə').replace('Link bioda', 'profildə').replace('Karusel sürüşdür 👉 ', '')
    return c + '\n\n' + (p['tags'] if p['kind'] == 'Anma' else TT_TAGS)


def sound(p):
    import audio
    f = p['folder']; src = os.path.join(VIDEO, f)
    out = os.path.join(TIKTOK, f + '.mp4')
    audio.mux(src + '.mp4', src + '.json', p['n'], out)
    if p['kind'] == 'Sual':
        shutil.copy(out, os.path.join(REELS, f + '.mp4'))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '1.8', '-i', out, '-frames:v', '1', '-q:v', '2', os.path.join(REELS, f + '_ortuk.jpg')], check=True)


def media(p, net):
    if net == 'tt':
        return f'Video: `tiktok/{p["folder"]}.mp4`'
    if p['kind'] == 'Sual':
        return f'🎬 **Reels:** `reels/{p["folder"]}.mp4` · örtük: `reels/{p["folder"]}_ortuk.jpg`'
    return f'Şəkillər: `posts/{p["folder"]}/` — {p["slides"]} ədəd' + (' (karusel: 1→sonuncu sıra ilə)' if p['slides'] > 1 else '')


def plan(posts, net):
    main = [p for p in posts if p['kind'] not in AWAY]
    parts = IG_PARTS if net == 'ig' else TT_PARTS
    ends = parts[1:] + ['2027-03-01']
    groups = [[p for p in main if a <= p['date'] < b] for a, b in zip(parts, ends)]
    q = sum(p['kind'] == 'Sual' for p in main)
    L = [f'# {"Instagram" if net == "ig" else "TikTok"} planı · 21.01.2027 – 28.02.2027 (39 gün, {len(main)} paylaşım)', '',
         'Saatlar Bakı vaxtı ilə (UTC+4). Hesabın saat qurşağını yoxla.',
         'Gündə 2 paylaşım: 12:00 və 18:00. Sıra yanvar paketindəki kimidir: tək şəkil → karusel → izahlı sual.',
         'İki tarix bu plana daxil deyil və həmin gün ayrıca paylaşılır (BAYRAM-GUNLERI.md): 02.02 saat 12:00 və 26.02 saat 12:00. 26 fevralda başqa paylaşım yoxdur, ona görə 27 fevralda üç paylaşım var (12:00, 18:00, 21:00).', '']
    if net == 'ig':
        L += [f'Format: {q} izahlı sual **Reels** kimi (`reels/`, 9:16 video, səsli), qalanları şəkil və karusel (`posts/`, 1080×1350).', '',
              '**Şəkil və karusel:** Meta Business Suite → Planner → Create post → Instagram → şəkilləri sıra ilə əlavə et → açıqlamanı yapışdır → Schedule.',
              '**Reels:** Planner → Create reel → videonu seç → örtük (cover) üçün eyni adlı `_ortuk.jpg` şəklini yüklə → açıqlama → Schedule.', '',
              'Meta paylaşımı təxminən 29–30 gün əvvəldən planlamağa icazə verir. Ona görə plan iki hissəyə bölünüb:']
    else:
        L += ['Hər paylaşım 9:16 səsli videodur (`tiktok/`). Musiqi və effektlər orijinaldır, müəllif hüququ problemi yoxdur.', '',
              '**Planlama:** TikTok Studio (kompüterdə) → Upload → videonu seç → açıqlamanı yapışdır → örtük üçün 2-ci saniyəni seç → When to post: Schedule → tarix və saat.', '',
              'TikTok yalnız təxminən 10 gün əvvəldən planlamağa icazə verir. Ona görə plan dörd hissəyə bölünüb:']
    L.append('')
    for i, (a, g) in enumerate(zip(parts, groups), 1):
        L.append(f'- **Hissə {i}:** {dmy(g[0]["date"])} – {dmy(g[-1]["date"])}, {len(g)} paylaşım' + f'. Planlama günü: {(date.fromisoformat(a) - timedelta(1)).strftime("%d.%m.%Y")}')
    L += ['', '---', '']
    for i, g in enumerate(groups, 1):
        L += [f'# Hissə {i} · {dmy(g[0]["date"])} – {dmy(g[-1]["date"])}', '']
        for p in g:
            L += [f'## {p["n"]}. {dmy(p["date"])} · {p["time"]} — {p["title"]}', media(p, net), '', '```', ig(p) if net == 'ig' else tt(p), '```', '']
    return '\n'.join(L)


def away(posts):
    L = ['# Bayram və anma günləri: həmin gün ayrıca paylaşılır', '', 'Bu iki paylaşım həm Instagram, həm TikTok üçündür və ümumi plana daxil deyil.', '']
    for p in posts:
        if p['kind'] in AWAY:
            L += [f'## {dmy(p["date"])} · {p["time"]} — {p["title"]}', f'Instagram: `posts/{p["folder"]}/` · TikTok: `tiktok/{p["folder"]}.mp4`', '',
                  '**Instagram açıqlaması:**', '```', ig(p), '```', '', '**TikTok açıqlaması:**', '```', tt(p), '```', '']
    return '\n'.join(L)


def main():
    posts = json.load(open(os.path.join(HERE, 'posts.json')))
    if '--text' not in sys.argv:
        for d in (TIKTOK, REELS):
            shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
        with ProcessPoolExecutor(4) as ex:
            list(ex.map(sound, posts))
    for name, text in (('INSTAGRAM-PLAN.md', plan(posts, 'ig')), ('TIKTOK-PLAN.md', plan(posts, 'tt')), ('BAYRAM-GUNLERI.md', away(posts))):
        open(os.path.join(HERE, name), 'w').write(text.rstrip() + '\n')
    with open(os.path.join(HERE, 'schedule.csv'), 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f)
        w.writerow('no,title,instagram_date,instagram_time,tiktok_date,tiktok_time,instagram_files,tiktok_file,instagram_caption,tiktok_caption'.split(','))
        for p in posts:
            files = f'reels/{p["folder"]}.mp4' if p['kind'] == 'Sual' else ' '.join(f'posts/{p["folder"]}/{i + 1}.jpg' for i in range(p['slides']))
            w.writerow([p['n'], p['title'], p['date'], p['time'], p['date'], p['time'], files, f'tiktok/{p["folder"]}.mp4', ig(p), tt(p)])
    print(len(posts), 'posts planned')


if __name__ == '__main__':
    main()
