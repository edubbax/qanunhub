#!/usr/bin/env python3
"""Builds the February images: 21.01 – 28.02.2027, two posts a day, in the January order (single → carousel → explained question).

    node social/fevral/art/render.mjs social/fevral/art/out 900 1   # 3D objects, once
    python3 social/fevral/render.py                                 # html/, posts.json, posts/<folder>/N.jpg
"""
import json, os, re, shutil, subprocess, sys, unicodedata
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import content as C  # noqa: E402
import design as D  # noqa: E402

ART = os.path.join(HERE, 'art', 'out')
HTML, POSTS, COVERS = (os.path.join(HERE, d) for d in ('html', 'posts', 'covers'))
QUESTIONS = json.load(open(os.path.join(HERE, 'questions.json')))
START, SLOTS = date(2027, 1, 21), 78
SPECIAL_SLOTS = {24: '2027-02-02 12:00', 72: '2027-02-26 12:00'}
# 26 February belongs to the memorial post alone: the evening carousel moves to the next day, which gets three posts.
MOVED = {73: ('2027-02-27', '12:00'), 74: ('2027-02-27', '18:00'), 75: ('2027-02-27', '21:00')}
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
    ref = re.sub(r'^(Himn )?m\. ', 'Maddə ', ref).replace('bənd ', 'bənd ')
    return LAW[topic] if ref.startswith('Konstitusiyanın') else f'{LAW[topic]}, {ref}'


def question(q):
    lines = '\n'.join(f'{D.LETTERS[i]}) {o}' for i, o in enumerate(q['options']))
    cap = (f'📚 {q["topic"]}\n\n❓ {q["stem"]}\n\n{lines}\n\nCavabını şərhdə yaz 👇\nDüzgün cavab və izah videonun sonunda ⏳\n\n'
           f'Belə izahlı suallarla hər gün məşq et, QanunHub-da.\n\n🔗 Link bioda')
    return dict(kind='Sual', slides=[], q=q | {'fullref': fmt_ref(q['topic'], q['ref'])}, cap=cap, tags='#izahlısual #reels #test ' + C.TAGS_BASE, title=f'Sual: {q["topic"]}')


def build():
    posts, one, two, three = [], iter(C.COL1), iter(C.COL2), iter(QUESTIONS)
    for s in range(SLOTS):
        d, t = (START + timedelta(s // 2)).isoformat(), '18:00' if s % 2 else '12:00'
        d, t = MOVED.get(s, (d, t))
        col = s % 3 + 1
        if s in SPECIAL_SLOTS:
            p = dict(C.SPECIALS[SPECIAL_SLOTS[s]]); p['title'] = p['slides'][0]['title']
        elif col == 1:
            p = dict(next(one)); p.update(kind='QanunHub' if p['slides'][0]['kicker'] != 'Qurum' else 'Qurum', title=p['slides'][0]['title'])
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


def main():
    posts = build()
    only = [a for a in sys.argv[1:] if not a.startswith('--')]
    for d in os.listdir(HTML) if os.path.isdir(HTML) else []:
        if os.path.isdir(os.path.join(HTML, d)):  # the video pages next to them may be in use
            shutil.rmtree(os.path.join(HTML, d))
    jobs = []
    for p in posts:
        for i, s in enumerate(p['slides']):
            f = os.path.join(HTML, p['folder'], f'{i + 1}.html')
            os.makedirs(os.path.dirname(f), exist_ok=True)
            open(f, 'w').write(D.page([D.slide(s, ART, i, len(p['slides']), layout=layout(p))]))
            if not only or f'{p["n"]:02d}' in only:
                jobs.append([f, os.path.join(POSTS, p['folder'], f'{i + 1}.jpg')])
        if p['kind'] == 'Sual':  # Reels cover: everything stays inside the 3:4 part that the profile grid shows
            f = os.path.join(HTML, p['folder'], 'cover.html')
            os.makedirs(os.path.dirname(f), exist_ok=True)
            s = dict(kind='hook', art=p['q']['art'], kicker=p['q']['topic'], text=p['q']['hook'])
            open(f, 'w').write(D.page([D.slide(s, ART, tall=True, cls=' cover916')], tall=True))
            if not only or f'{p["n"]:02d}' in only:
                jobs.append([f, os.path.join(COVERS, p['folder'] + '.jpg'), 1920])
    json.dump(jobs, open(os.path.join(HTML, 'jobs.json'), 'w'))
    keep = ('n', 'date', 'time', 'col', 'kind', 'title', 'folder', 'cap', 'tags')
    json.dump([{k: p[k] for k in keep} | {'slides': len(p['slides'])} for p in posts], open(os.path.join(HERE, 'posts.json'), 'w'), ensure_ascii=False, indent=1)
    print(f'{len(posts)} posts, {len(jobs)} images, {len(QUESTIONS)} questions')
    if '--no-shots' not in sys.argv:
        if not only:
            shutil.rmtree(POSTS, ignore_errors=True)
        subprocess.run(['node', os.path.join(HERE, 'shots.cjs'), os.path.join(HTML, 'jobs.json')], check=True)


if __name__ == '__main__':
    main()
