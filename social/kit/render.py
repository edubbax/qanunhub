#!/usr/bin/env python3
"""Builds the images of a month: Reels covers and carousel slides (1080x1350 for Instagram, 1080x1920 for a TikTok photo post).
The grid has three columns: Reel (QanunHub or an institution) → carousel → Reel (explained question), so two Reels for every carousel.

    node social/kit/art/render.mjs social/kit/art/out 900 1   # 3D objects, once
    python3 social/kit/render.py mart [--no-shots] [NN ...]   # html/, posts.json, posts/, covers/, tiktok/<folder>/
"""
import json, os, re, shutil, subprocess, sys, unicodedata

import month as M
import design as D
from base import TAGS_BASE

C, HTML, ART, QUESTIONS = M.C, M.HTML, M.ART, M.QUESTIONS
AZ = str.maketrans('əƏıİşŞçÇğĞöÖüÜ', 'eeiissccggoouu')

LAW = {
    'Konstitusiya': 'Konstitusiya', 'Dövlət qulluğu': 'Dövlət qulluğu haqqında Qanun', 'Etik davranış': 'Etik davranış qaydaları haqqında Qanun',
    'Korrupsiya': 'Korrupsiyaya qarşı mübarizə haqqında Qanun', 'Müraciətlər': 'Vətəndaşların müraciətləri haqqında Qanun',
    'İnformasiya əldə etmək': 'İnformasiya əldə etmək haqqında Qanun', 'Dövlət sirri': 'Dövlət sirri haqqında Qanun',
    'Normativ hüquqi aktlar': 'Normativ hüquqi aktlar haqqında Konstitusiya Qanunu', 'Dövlət dili': 'Dövlət dili haqqında Qanun',
    'İnzibati icraat': 'İnzibati icraat haqqında Qanun', 'Ombudsman': 'Ombudsman haqqında Konstitusiya Qanunu', 'Məhkəmələr və hakimlər': 'Məhkəmələr və hakimlər haqqında Qanun',
    'Elektron imza': 'Elektron imza və elektron sənəd haqqında Qanun', 'Mülki Məcəllə': 'Mülki Məcəllə', 'Əmək Məcəlləsi': 'Əmək Məcəlləsi',
    'Kargüzarlıq': 'Kargüzarlığa dair Təlimat', 'Dövlət rəmzləri': 'Dövlət himni haqqında Qanun',
}


def slug(s, n=36):
    s = unicodedata.normalize('NFKD', s.translate(AZ)).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')[:n].strip('-')


def fmt_ref(topic, ref):
    ref = re.sub(r'^(Himn )?m\. ', 'Maddə ', ref)
    return LAW[topic] if ref.startswith('Konstitusiyanın') else f'{LAW[topic]}, {ref}'


def question(q):
    lines = '\n'.join(f'{D.LETTERS[i]}) {o}' for i, o in enumerate(q['options']))
    cap = (f'📚 {q["topic"]}\n\n❓ {q["stem"]}\n\n{lines}\n\nCavabını şərhdə yaz 👇\nDüzgün cavab və izah videonun sonunda ⏳\n\n'
           f'Belə izahlı suallarla hər gün məşq et, QanunHub-da.\n\n🔗 Link bioda')
    return dict(kind='Sual', slides=[], q=q | {'fullref': fmt_ref(q['topic'], q['ref'])}, cap=cap, tags='#izahlısual #reels #test ' + TAGS_BASE, title=f'Sual: {q["topic"]}')


def build():
    assert len(C.HOOKS) == len(C.COL1)
    posts, one, two, three = [], iter(zip(C.COL1, C.HOOKS)), iter(C.COL2), iter(QUESTIONS)
    for s, (d, t) in enumerate(C.SCHEDULE):
        col = s % 3 + 1
        if s in C.SPECIAL_SLOTS:
            assert C.SPECIAL_SLOTS[s] == f'{d} {t}'
            p = dict(C.SPECIALS[C.SPECIAL_SLOTS[s]]); p['title'] = p['slides'][0]['title']
        elif col == 1:
            p, hook = next(one); p = dict(p, hook=hook, kind='QanunHub' if p['slides'][0]['kicker'] != 'Qurum' else 'Qurum', title=p['slides'][0]['title'])
        elif col == 2:
            c = next(two); p = dict(kind='Karusel', slides=[c['cover']] + c['slides'] + [c['cta']], cap=c['cap'], tags=c['tags'], title=c['cover']['title'])
        else:
            p = question(next(three))
        p.update(n=s + 1, date=d, time=t, col=col, folder=f'{s + 1:02d}_{slug(p["title"])}')
        posts.append(p)
    assert not list(one) and not list(two) and not list(three)
    assert [(p['date'], p['time']) for p in posts] == sorted({(p['date'], p['time']) for p in posts})
    return posts


def layout(p):
    return (p['n'] // 3) % 3


def cover(p):
    """The Reels cover: everything stays inside the 3:4 part that the profile grid shows."""
    if p['kind'] == 'Sual':
        return dict(kind='hook', art=p['q']['art'], kicker=p['q']['topic'], text=p['q']['hook'])
    s = p['slides'][0]
    return dict(kind='hook', art=s['art'], kicker=s['kicker'], text=p['hook'], sub=s['title']) if p.get('hook') else s


def main():
    posts = build()
    only = [a for a in sys.argv[1:] if not a.startswith('--')]
    for d in os.listdir(HTML) if os.path.isdir(HTML) else []:
        if os.path.isdir(os.path.join(HTML, d)):  # the video pages next to them may be in use
            shutil.rmtree(os.path.join(HTML, d))
    jobs = []

    def add(p, name, page, out, height):
        f = os.path.join(HTML, p['folder'], name + '.html'); os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w').write(page)
        if not only or f'{p["n"]:02d}' in only: jobs.append([f, out, height])

    for p in posts:
        if p['kind'] == 'Karusel':
            for i, s in enumerate(p['slides']):
                for tall in (False, True):
                    add(p, f'{i + 1}{"t" if tall else ""}', D.page([D.slide(s, ART, i, len(p['slides']), tall=tall, layout=layout(p))], tall=tall),
                        os.path.join(M.TIKTOK if tall else M.POSTS, p['folder'], f'{i + 1}.jpg'), 1920 if tall else 1350)
        else:
            add(p, 'cover', D.page([D.slide(cover(p), ART, tall=True, cls=' cover916')], tall=True), os.path.join(M.COVERS, p['folder'] + '.jpg'), 1920)
    json.dump(jobs, open(os.path.join(HTML, 'jobs.json'), 'w'))
    keep = ('n', 'date', 'time', 'col', 'kind', 'title', 'folder', 'cap', 'tags')
    json.dump([{k: p[k] for k in keep} | {'slides': len(p['slides']) if p['kind'] == 'Karusel' else 0} for p in posts], open(os.path.join(M.DIR, 'posts.json'), 'w'), ensure_ascii=False, indent=1)
    reels = sum(p['kind'] != 'Karusel' for p in posts)
    print(f'{len(posts)} posts: {reels} reels, {len(posts) - reels} carousels; {len(jobs)} images')
    if '--no-shots' not in sys.argv:
        if not only:
            for d in (M.POSTS, M.COVERS): shutil.rmtree(d, ignore_errors=True)
        subprocess.run(['node', os.path.join(M.KIT, 'shots.cjs'), os.path.join(HTML, 'jobs.json')], check=True)


if __name__ == '__main__':
    main()
