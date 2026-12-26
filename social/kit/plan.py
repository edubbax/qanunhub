#!/usr/bin/env python3
"""Adds sound to the videos, then writes the plans, captions and schedule of a month.

    python3 social/kit/plan.py mart            # reels/ (video + cover) and all plan files
    python3 social/kit/plan.py mart --text     # plan files only
"""
import csv, json, os, shutil, sys
from concurrent.futures import ProcessPoolExecutor
from datetime import date, timedelta

import month as M

C = M.C
TT_TAGS = '#qanunhub #dövlətqulluğu #dqmimtahan #imtahanahazırlıq #hüquq'
AWAY = ('Bayram', 'Anma')
dmy = lambda d: '.'.join(reversed(d.split('-')))
carousel = lambda p: p['kind'] == 'Karusel'


def ig(p):
    return p['cap'] + '\n\n' + p['tags']


def tt(p):
    c = p['cap'].replace('🔗 Link bioda', '👤 Daha çoxu profildə').replace('Link bioda', 'profildə')
    return c + '\n\n' + (p['tags'] if p['kind'] in AWAY else TT_TAGS)


def sound(p):
    import audio
    f = p['folder']; src = os.path.join(M.VIDEO, f)
    audio.mux(src + '.mp4', src + '.json', p['n'], os.path.join(M.REELS, f + '.mp4'))
    shutil.copy(os.path.join(M.COVERS, f + '.jpg'), os.path.join(M.REELS, f + '_ortuk.jpg'))


def media(p, net):
    f = p['folder']
    if carousel(p):
        folder = 'posts' if net == 'ig' else 'tiktok'
        return f'🖼 **Karusel:** `{folder}/{f}/` · {p["slides"]} şəkil, 1-dən {p["slides"]}-ə sıra ilə'
    return f'🎬 **{"Reels" if net == "ig" else "Video"}:** `reels/{f}.mp4` · örtük: `reels/{f}_ortuk.jpg`'


def plan(posts, net):
    main = [p for p in posts if p['kind'] not in AWAY]
    parts = C.IG_PARTS if net == 'ig' else C.TT_PARTS
    groups = [[p for p in main if a <= p['date'] < b] for a, b in zip(parts, parts[1:])]
    assert sum(map(len, groups)) == len(main)
    v = 'Reels' if net == 'ig' else 'video'; n = sum(map(carousel, main)); first, last = posts[0]['date'], posts[-1]['date']
    L = [f'# {"Instagram" if net == "ig" else "TikTok"} planı · {dmy(first)} – {dmy(last)} ({len(main)} paylaşım: {len(main) - n} {v} + {n} karusel)', '',
         'Saatlar Bakı vaxtı ilə (UTC+4). Hesabın saat qurşağını yoxla.',
         f'Sıra: **{v} → karusel → {v}**. Yəni hər 3 paylaşımdan 2-si {v}, 1-i karuseldir. Gündə 2 paylaşım: 12:00 və 18:00.', C.AWAY_NOTE, '']
    if net == 'ig':
        L += ['**Karusel** (`posts/`, 1080×1350): Meta Business Suite → Planner → Create post → Instagram → şəkilləri sıra ilə əlavə et → açıqlamanı yapışdır → Schedule.',
              '**Reels** (`reels/`, 1080×1920, səsli): Planner → Create reel → videonu seç → örtük (cover) üçün eyni adlı `_ortuk.jpg` şəklini yüklə → açıqlama → Schedule.', '',
              f'Meta paylaşımı təxminən 29–30 gün əvvəldən planlamağa icazə verir. Ona görə plan {len(groups)} hissəyə bölünüb:']
    else:
        L += ['**Video** (`reels/`, 1080×1920, səsli): TikTok Studio → Upload → videonu seç → açıqlamanı yapışdır → örtüyü seç → When to post: Schedule → tarix və saat. Musiqi və effektlər orijinaldır.',
              '**Karusel** (`tiktok/`, 1080×1920 şəkillər): TikTok Studio → Upload → şəkilləri sıra ilə seç → açıqlama → Schedule. Hesabında şəkil yükləmək seçimi görünmürsə, həmin gün telefondakı TikTok tətbiqindən paylaş: + → qalereyadan şəkilləri seç.',
              'Karusel üçün TikTok-un öz kitabxanasından sakit, sözsüz musiqi seçə bilərsən.', '',
              f'TikTok təxminən 10 gün əvvəldən planlamağa icazə verir. Ona görə plan {len(groups)} hissəyə bölünüb:']
    L.append('')
    for i, (a, g) in enumerate(zip(parts, groups), 1):
        k = sum(map(carousel, g))
        L.append(f'- **Hissə {i}:** {dmy(g[0]["date"])} – {dmy(g[-1]["date"])}, {len(g)} paylaşım ({len(g) - k} {v} + {k} karusel). Planlama günü: {(date.fromisoformat(a) - timedelta(1)).strftime("%d.%m.%Y")}')
    L += ['', '---', '']
    for i, g in enumerate(groups, 1):
        L += [f'# Hissə {i} · {dmy(g[0]["date"])} – {dmy(g[-1]["date"])}', '']
        for p in g:
            L += [f'## {p["n"]}. {dmy(p["date"])} · {p["time"]} · {p["title"]}', media(p, net), '', '```', ig(p) if net == 'ig' else tt(p), '```', '']
    return '\n'.join(L)


def away(posts):
    posts = [p for p in posts if p['kind'] in AWAY]
    L = ['# Bayram və anma günləri: həmin gün ayrıca paylaşılır', '', f'Bu {len(posts)} paylaşım həm Instagram, həm TikTok üçündür və ümumi plana daxil deyil. Hamısı Reels kimi paylaşılır.', '']
    for p in posts:
        L += [f'## {dmy(p["date"])} · {p["time"]} · {p["title"]}', media(p, 'ig'), '']
        L += ['```', ig(p), '```', ''] if ig(p) == tt(p) else ['**Instagram açıqlaması:**', '```', ig(p), '```', '', '**TikTok açıqlaması:**', '```', tt(p), '```', '']
    return '\n'.join(L)


def main():
    posts = json.load(open(os.path.join(M.DIR, 'posts.json')))
    if '--text' not in sys.argv:
        shutil.rmtree(M.REELS, ignore_errors=True); os.makedirs(M.REELS)
        with ProcessPoolExecutor(4) as ex:
            list(ex.map(sound, [p for p in posts if not carousel(p)]))
    for name, text in (('INSTAGRAM-PLAN.md', plan(posts, 'ig')), ('TIKTOK-PLAN.md', plan(posts, 'tt')), ('BAYRAM-GUNLERI.md', away(posts))):
        open(os.path.join(M.DIR, name), 'w').write(text.rstrip() + '\n')
    with open(os.path.join(M.DIR, 'schedule.csv'), 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f)
        w.writerow('no,format,title,date,time,instagram_files,tiktok_files,cover,instagram_caption,tiktok_caption'.split(','))
        for p in posts:
            reel = f'reels/{p["folder"]}.mp4'
            files = [' '.join(f'{d}/{p["folder"]}/{i + 1}.jpg' for i in range(p['slides'])) for d in ('posts', 'tiktok')] if carousel(p) else [reel, reel]
            w.writerow([p['n'], 'Karusel' if carousel(p) else 'Reels', p['title'], p['date'], p['time'], *files, '' if carousel(p) else reel[:-4] + '_ortuk.jpg', ig(p), tt(p)])
    print(f'{M.NAME}: {len(posts)} posts planned')


if __name__ == '__main__':
    main()
