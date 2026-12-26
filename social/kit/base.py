"""Helpers for the month content files: one call per slide or post.
Slide kinds: feature, inst, ranks, awards, cover, steps, list, vs, table, tiles, big, trap, quote, q, a, cta, special, memorial; videos also use hook, fact, end."""

TAGS_BASE = '#qanunhub #dövlətqulluğu #dqmimtahan #imtahanahazırlıq #azərbaycan #hüquq'
END = '\n\n🔗 Link bioda'

F = lambda art, kicker, title, sub, stats: dict(kind='feature', art=art, kicker=kicker, title=title, sub=sub, stats=stats)
I = lambda art, title, sub, facts: dict(kind='inst', art=art, kicker='Qurum', title=title, sub=sub, facts=facts)


def one(slide, cap, tags):
    """Column 1, a Reel. Its opening line is in the month's HOOKS list."""
    return dict(slides=[slide], cap=cap + END, tags=tags + ' ' + TAGS_BASE)


def car(art, kicker, title, sub, ref, slides, ask, cap, tags):
    """Column 2, a carousel: cover, the given slides, closing slide."""
    for s in slides:
        s['art'] = art
    return dict(cover=dict(kind='cover', art=art, kicker=kicker, title=title, sub=sub, ref=ref), slides=slides, cta=dict(kind='cta', ask=ask, art=art),
                cap=cap + '\n\nKarusel sürüşdür 👉 Yadda saxla 📌' + END, tags=tags + ' ' + TAGS_BASE)


S = lambda title, items, ref=None: dict(kind='steps', title=title, items=items, ref=ref)
L = lambda title, items, ref=None: dict(kind='list', title=title, items=items, ref=ref)
V = lambda title, a, b, ref=None: dict(kind='vs', title=title, a=a, b=b, ref=ref)
T = lambda title, rows, ref=None: dict(kind='table', title=title, rows=rows, ref=ref)
N = lambda title, items, ref=None: dict(kind='tiles', title=title, items=items, ref=ref)
B = lambda number, text, ref=None: dict(kind='big', number=number, text=text, ref=ref)
X = lambda pairs, ref=None, title='İmtahanda tələ': dict(kind='trap', title=title, pairs=pairs, ref=ref)
Q = lambda text, note, ref: dict(kind='quote', text=text, note=note, ref=ref)
