#!/usr/bin/env python3
"""Builds the Instagram pack for 21.12.2026 – 31.01.2027 from plan.json + content.py + questions.json.

    python3 social/yanvar/render.py           # writes html/ and CEDVEL.md, then shots.cjs renders posts/
"""
import html, json, os, re, shutil, subprocess, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import content as C  # noqa: E402

PLAN = json.load(open(os.path.join(HERE, '..', 'plan.json')))
QUESTIONS = json.load(open(os.path.join(HERE, 'questions.json')))
OUT_HTML = os.path.join(HERE, 'html')
OUT_POSTS = os.path.join(HERE, 'posts')
FONTS = os.path.join(HERE, 'fonts')
E = html.escape
LETTERS = 'ABCDE'

AZ_MAP = str.maketrans({'ə': 'e', 'Ə': 'e', 'ı': 'i', 'İ': 'i', 'ş': 's', 'Ş': 's', 'ç': 'c', 'Ç': 'c', 'ğ': 'g', 'Ğ': 'g', 'ö': 'o', 'Ö': 'o', 'ü': 'u', 'Ü': 'u'})


def slug(s, n=34):
    s = unicodedata.normalize('NFKD', s.translate(AZ_MAP)).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')[:n].strip('-')


CSS = """
@font-face{font-family:PF;font-weight:700;src:url(FONTS/playfair-display-latin-700-normal.woff2);unicode-range:U+0000-00FF,U+2000-206F}
@font-face{font-family:PF;font-weight:700;src:url(FONTS/playfair-display-latin-ext-700-normal.woff2);unicode-range:U+0100-02AF}
@font-face{font-family:PF;font-weight:800;src:url(FONTS/playfair-display-latin-800-normal.woff2);unicode-range:U+0000-00FF,U+2000-206F}
@font-face{font-family:PF;font-weight:800;src:url(FONTS/playfair-display-latin-ext-800-normal.woff2);unicode-range:U+0100-02AF}
:root{--m:#800020;--md:#4a0e17;--g:#e0b95c;--gl:#f1d89a;--c:#fffdfc;--c2:#f5ecd8;--t:#2a1a1e;--mu:#6e5d61;--k:1}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:Inter,sans-serif;color:var(--t);background:var(--c);position:relative;-webkit-font-smoothing:antialiased;font-variant-numeric:lining-nums}
h1,h2,.card .v,.bignum,.cta-big,.brand{font-variant-numeric:lining-nums;font-feature-settings:"lnum" 1}
.dark{background:radial-gradient(120% 90% at 85% 0%,#9a1a35 0%,var(--m) 38%,var(--md) 100%);color:var(--c)}
.light{background:linear-gradient(180deg,var(--c) 0%,var(--c2) 100%)}
.frame{position:absolute;inset:0;padding:72px 80px 64px;display:flex;flex-direction:column}
.hd{display:flex;align-items:center;justify-content:space-between;height:72px;flex:none}
.brand{display:flex;align-items:center;gap:18px;font:700 40px PF,serif;letter-spacing:.2px}
.brand img{width:64px;height:64px;border-radius:16px}
.dark .brand img{box-shadow:0 0 0 2px rgba(224,185,92,.55)}
.pill{font:700 22px Inter;letter-spacing:3px;text-transform:uppercase;padding:12px 22px;border-radius:999px;border:2px solid var(--g);color:var(--g)}
.light .pill{border-color:var(--m);color:var(--m)}
.main{flex:1;min-height:0;overflow:hidden;display:flex;flex-direction:column;justify-content:center;padding:28px 0}
.ft{height:56px;flex:none;display:flex;align-items:center;justify-content:space-between;font:600 26px Inter;color:var(--mu)}
.dark .ft{color:rgba(255,253,252,.7)}
.swipe{color:var(--g);font-weight:700}
.light .swipe{color:var(--m)}
.dots{display:flex;gap:10px}.dots i{width:14px;height:14px;border-radius:50%;background:currentColor;opacity:.25}.dots i.on{opacity:1;width:38px;border-radius:8px}
h1{font:800 calc(96px*var(--k))/1.06 PF,serif;letter-spacing:-.5px}
h2{font:800 calc(66px*var(--k))/1.1 PF,serif;color:var(--m);letter-spacing:-.3px}
.dark h2{color:var(--c)}
.sub{font:500 calc(36px*var(--k))/1.35 Inter;margin-top:calc(24px*var(--k));opacity:.88}
.gold{color:var(--g)}
.rule{width:120px;height:6px;border-radius:3px;background:var(--g);margin:calc(34px*var(--k)) 0}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:calc(26px*var(--k));margin-top:calc(46px*var(--k))}
.card{border-radius:28px;padding:calc(30px*var(--k)) calc(30px*var(--k));background:rgba(255,253,252,.08);border:2px solid rgba(224,185,92,.35);display:flex;flex-direction:column;gap:calc(10px*var(--k))}
.card .v{font:800 calc(60px*var(--k))/1.05 PF,serif;color:var(--g)}
.card .v.s{font-size:calc(42px*var(--k))}.card .v.xs{font-size:calc(34px*var(--k))}
.card .l{font:500 calc(27px*var(--k))/1.3 Inter;color:var(--c)}
.card .r{font:600 calc(21px*var(--k)) Inter;color:var(--gl);opacity:.85;letter-spacing:.5px;margin-top:auto;padding-top:6px}
.items{display:flex;flex-direction:column;gap:calc(22px*var(--k));margin-top:calc(46px*var(--k))}
.it{display:flex;gap:calc(26px*var(--k));align-items:flex-start;background:#fff;border-radius:24px;padding:calc(26px*var(--k)) calc(30px*var(--k));box-shadow:0 2px 0 rgba(128,0,32,.08),0 10px 30px rgba(74,14,23,.06);border:1.5px solid rgba(128,0,32,.12)}
.it .h{flex:none;min-width:calc(70px*var(--k));padding:calc(8px*var(--k)) calc(16px*var(--k));border-radius:14px;background:var(--m);color:var(--g);font:800 calc(28px*var(--k))/1.25 Inter;text-align:center}
.it .h.dot{min-width:0;width:calc(18px*var(--k));height:calc(18px*var(--k));padding:0;border-radius:50%;background:var(--g);margin-top:calc(14px*var(--k))}
.it .x{font:500 calc(34px*var(--k))/1.35 Inter;color:var(--t)}
.ref{font:600 calc(24px*var(--k)) Inter;color:var(--mu);margin-top:calc(30px*var(--k));letter-spacing:.3px}
.dark .ref{color:var(--gl)}
.bignum{font:800 calc(230px*var(--k))/1 PF,serif;color:var(--m);letter-spacing:-4px}
.bignum.m{font-size:calc(150px*var(--k));letter-spacing:-2px}.bignum.s{font-size:calc(104px*var(--k));letter-spacing:-1px}
.bigtxt{font:600 calc(46px*var(--k))/1.32 Inter;color:var(--t);margin-top:calc(30px*var(--k))}
.qtop{display:flex;gap:16px;align-items:center}
.chip{font:700 calc(24px*var(--k)) Inter;padding:10px 20px;border-radius:12px;background:var(--m);color:var(--c)}
.stem{font:700 calc(50px*var(--k))/1.28 Inter;color:var(--t);margin-top:calc(34px*var(--k));letter-spacing:-.3px}
.opts{display:flex;flex-direction:column;gap:calc(18px*var(--k));margin-top:calc(42px*var(--k))}
.op{display:flex;gap:calc(22px*var(--k));align-items:center;background:#fff;border:2px solid rgba(128,0,32,.16);border-radius:22px;padding:calc(20px*var(--k)) calc(26px*var(--k))}
.op b{flex:none;width:calc(58px*var(--k));height:calc(58px*var(--k));border-radius:50%;display:grid;place-items:center;background:var(--c2);color:var(--m);font:800 calc(28px*var(--k)) Inter}
.op span{font:500 calc(34px*var(--k))/1.3 Inter}
.op.ok{border-color:#1f7a4d;background:#eef8f1}.op.ok b{background:#1f7a4d;color:#fff}
.op.dim{opacity:.45}
.lab{font:800 calc(24px*var(--k)) Inter;letter-spacing:3px;text-transform:uppercase;color:var(--m)}
.expl{font:500 calc(36px*var(--k))/1.42 Inter;color:var(--t);margin-top:calc(18px*var(--k))}
.box{background:#fff;border-radius:26px;padding:calc(34px*var(--k));border-left:10px solid var(--g);margin-top:calc(34px*var(--k));box-shadow:0 10px 30px rgba(74,14,23,.06)}
.ranks{display:grid;grid-template-columns:1fr 1fr;gap:calc(14px*var(--k)) calc(22px*var(--k));margin-top:calc(40px*var(--k))}
.rk{display:flex;align-items:center;gap:18px;padding:calc(14px*var(--k)) calc(20px*var(--k));border-radius:18px;background:rgba(255,253,252,.07);border:1.5px solid rgba(224,185,92,.25)}
.rk .pq{flex:none;width:44px;height:84px;border-radius:8px 8px 4px 4px;background:linear-gradient(180deg,#5b6b3a,#3f4a27);border:2px solid var(--g);display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:2px;padding-bottom:8px;color:var(--g);font-size:15px;line-height:1}
.rk .pq.gen{background:linear-gradient(180deg,#7a5d17,#5a430f);color:#fff4d0}
.rk .pq.nco{background:linear-gradient(180deg,#5b6b3a,#3f4a27);border-color:#c0392b}
.rk .pq .bar{width:30px;height:5px;background:#e8c54a;border-radius:2px}
.rk .nm{font:600 calc(29px*var(--k))/1.2 Inter;color:var(--c)}
.rk .tr{font:500 calc(19px*var(--k)) Inter;color:var(--gl);opacity:.85}
.rk.top{grid-column:1/-1;justify-content:center;background:rgba(224,185,92,.16);border-color:var(--g)}
.flag{width:100%;aspect-ratio:2/1;border-radius:18px;overflow:hidden;display:flex;flex-direction:column;position:relative;margin-top:calc(40px*var(--k));box-shadow:0 14px 34px rgba(0,0,0,.15)}
.flag i{flex:1}.flag svg{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%)}
.cta-big{font:800 calc(90px*var(--k))/1.08 PF,serif}
.cta-list{margin-top:calc(46px*var(--k));display:flex;flex-direction:column;gap:calc(22px*var(--k))}
.cta-list div{font:600 calc(36px*var(--k))/1.3 Inter;display:flex;gap:20px;align-items:center}
.cta-list div i{flex:none;width:54px;height:54px;border-radius:50%;background:var(--g);color:var(--md);display:grid;place-items:center;font:800 28px Inter;font-style:normal}
.center{text-align:center;align-items:center}
.stripe{position:absolute;left:0;right:0;bottom:0;height:22px;display:flex}.stripe i{flex:1}
.mem{background:radial-gradient(100% 80% at 50% 30%,#2a2224 0%,#141012 100%);color:#efe8e4}
.mem h1{font-size:calc(88px*var(--k))}
.tulip{width:16px;height:220px;margin:0 auto 54px;background:linear-gradient(180deg,#b3122e 0 26%,#3a4a2a 26% 100%);border-radius:8px}
"""

FIT_JS = """
<script>
(async()=>{await document.fonts.ready;const m=document.querySelector('.main');if(!m)return;let k=1;
const r=document.documentElement;while(m.scrollHeight>m.clientHeight+1&&k>0.55){k-=0.025;r.style.setProperty('--k',k)}
document.body.dataset.k=k.toFixed(3);document.body.dataset.ready=1})();
</script>"""


def page(body_cls, kicker, inner, idx, total, swipe=False, footer=True, brand=True):
    dots = ''
    if total > 1:
        dots = '<div class="dots">' + ''.join(f'<i class="{"on" if i == idx else ""}"></i>' for i in range(total)) + '</div>'
    right = '<span class="swipe">Sürüşdür →</span>' if swipe else (f'<span>{idx + 1} / {total}</span>' if total > 1 else '')
    ft = f'<div class="ft">{dots or "<span></span>"}{right}</div>' if footer else '<div class="ft"></div>'
    hd = (f'<div class="hd"><div class="brand"><img src="{FONTS}/logo.png">QanunHub</div>'
          + (f'<div class="pill">{E(kicker)}</div>' if kicker else '') + '</div>') if brand else '<div class="hd"></div>'
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS.replace("FONTS", FONTS)}</style></head>'
            f'<body class="{body_cls}"><div class="frame">{hd}<div class="main">{inner}</div>{ft}</div>{FIT_JS}</body></html>')


def vclass(v):
    n = len(v)
    return '' if n <= 9 else ('s' if n <= 15 else 'xs')


def cards(facts):
    out = []
    for f in facts:
        v, l = f[0], f[1]
        r = f[2] if len(f) > 2 else ''
        out.append(f'<div class="card"><div class="v {vclass(v)}">{E(v)}</div><div class="l">{E(l)}</div>'
                   + (f'<div class="r">{E(r)}</div>' if r else '') + '</div>')
    return '<div class="grid">' + ''.join(out) + '</div>'


RANK_ROWS = [  # (title, tier label, stars, kind)
    ('Gizir', 'Gizirlər', 2, 'nco'), ('Baş gizir', 'Gizirlər', 3, 'nco'),
    ('Kiçik leytenant', 'Kiçik zabit', 1, ''), ('Leytenant', 'Kiçik zabit', 2, ''),
    ('Baş leytenant', 'Kiçik zabit', 3, ''), ('Kapitan', 'Kiçik zabit', 4, ''),
    ('Mayor', 'Böyük zabit', 1, ''), ('Polkovnik-leytenant', 'Böyük zabit', 2, ''),
    ('Polkovnik', 'Böyük zabit', 3, ''), ('General-mayor', 'General · 14 gün', 1, 'gen'),
    ('General-leytenant', 'General · 21 gün', 2, 'gen'), ('General-polkovnik', 'General · 30 gün', 3, 'gen'),
]


def pq(stars, kind):
    if kind == 'nco':
        return f'<div class="pq nco">' + '<div class="bar"></div>' * stars + '</div>'
    return f'<div class="pq {kind}">' + '★' * stars + '</div>'


def render_slide(s, idx, total):
    k = s['kind']
    multi = total > 1
    sw = multi and idx == 0
    if k == 'inst':
        inner = (f'<h1>{E(s["title"])}</h1><div class="sub gold">{E(s["sub"])}</div>' + cards(s['facts']))
        return page('dark', s['kicker'], inner, idx, total, sw)
    if k == 'feature':
        inner = (f'<h1>{E(s["title"])}</h1><div class="sub">{E(s["sub"])}</div>' + cards(s['stats']))
        return page('dark', s['kicker'], inner, idx, total, sw)
    if k == 'ranks':
        rows = ''.join(f'<div class="rk">{pq(st, kd)}<div><div class="nm">{E(t)}</div><div class="tr">{E(tr)}</div></div></div>'
                       for t, tr, st, kd in RANK_ROWS)
        rows += ('<div class="rk top"><div class="pq gen" style="font-size:30px">★</div><div><div class="nm">Ordu generalı</div>'
                 '<div class="tr">Ən yüksək rütbə · 45 gün ardıcıl</div></div></div>')
        inner = f'<h2>{E(s["title"])}</h2><div class="sub">{E(s["sub"])}</div><div class="ranks">{rows}</div>'
        return page('dark', s['kicker'], inner, idx, total, sw)
    if k == 'cover':
        inner = (f'<div class="rule"></div><h1>{E(s["title"])}</h1><div class="sub gold">{E(s["sub"])}</div>'
                 f'<div class="ref" style="margin-top:60px">{E(s["ref"])}</div>')
        return page('dark', s['kicker'], inner, idx, total, sw)
    if k == 'list':
        its = []
        for h, x in s['items']:
            hh = f'<div class="h">{E(h)}</div>' if h else '<div class="h dot"></div>'
            its.append(f'<div class="it">{hh}<div class="x">{E(x)}</div></div>')
        inner = f'<h2>{E(s["title"])}</h2><div class="items">{"".join(its)}</div>' + (f'<div class="ref">{E(s["ref"])}</div>' if s.get('ref') else '')
        return page('light', None, inner, idx, total, sw)
    if k == 'big':
        n = s['number']
        cls = '' if len(n) <= 4 else ('m' if len(n) <= 7 else 's')
        inner = (f'<div class="bignum {cls}">{E(n)}</div><div class="rule"></div><div class="bigtxt">{E(s["text"])}</div>'
                 + (f'<div class="ref">{E(s["ref"])}</div>' if s.get('ref') else ''))
        return page('light', None, inner, idx, total, sw)
    if k == 'flag':
        svg = ('<svg width="300" height="150" viewBox="0 0 300 150"><circle cx="128" cy="75" r="45" fill="#fff"/>'
               '<circle cx="140" cy="75" r="37" fill="#ef3340"/>'
               '<polygon fill="#fff" points="' + star8(188, 75, 22, 12) + '"/></svg>')
        inner = (f'<h2>{E(s["title"])}</h2><div class="flag"><i style="background:#00b5e2"></i><i style="background:#ef3340"></i>'
                 f'<i style="background:#509e2f"></i>{svg}</div><div class="bigtxt" style="font-size:calc(38px*var(--k))">{E(s["text"])}</div>'
                 f'<div class="ref">{E(s["ref"])}</div>')
        return page('light', None, inner, idx, total, sw)
    if k == 'q':
        opts = ''.join(f'<div class="op"><b>{LETTERS[i]}</b><span>{E(o)}</span></div>' for i, o in enumerate(s['options']))
        inner = (f'<div class="qtop"><span class="chip">{E(s["topic"])}</span><span class="lab">İzahlı sual</span></div>'
                 f'<div class="stem">{E(s["stem"])}</div><div class="opts">{opts}</div>')
        return page('light', 'Sual', inner, idx, total, sw)
    if k == 'a':
        ok = s['answer']
        opts = ''.join(f'<div class="op {"ok" if i == ok else "dim"}"><b>{LETTERS[i]}</b><span>{E(o)}</span></div>'
                       for i, o in enumerate(s['options']) if i == ok)
        inner = (f'<div class="lab">Düzgün cavab</div><div class="opts" style="margin-top:20px">{opts}</div>'
                 f'<div class="box"><div class="lab">İzah</div><div class="expl">{E(s["explanation"])}</div></div>'
                 + (f'<div class="ref">📖 {E(s["ref"])}</div>' if s.get('ref') else ''))
        return page('light', 'Cavab', inner, idx, total, sw)
    if k == 'cta':
        inner = ('<div class="rule"></div><div class="cta-big">Yadda saxla.<br><span class="gold">Paylaş.</span></div>'
                 '<div class="cta-list"><div><i>1</i>Postu saxla — imtahandan əvvəl bir də bax</div>'
                 '<div><i>2</i>Birlikdə hazırlaşdığın dosta göndər</div>'
                 '<div><i>3</i>Hər gün 12:00 və 18:00-da yeni paylaşım</div></div>'
                 '<div class="sub gold" style="margin-top:56px">Daha çox dərs və izahlı sual — QanunHub-da. Link bioda.</div>')
        return page('dark', None, inner, idx, total, sw)
    if k == 'special':
        inner = (f'<div class="center" style="display:flex;flex-direction:column"><div class="pill" style="margin-bottom:50px">{E(s["kicker"])}</div>'
                 f'<h1>{E(s["title"])}</h1><div class="sub gold" style="font-size:44px">{E(s["sub"])}</div>'
                 f'<div class="rule"></div><div class="sub">{E(s["note"])}</div></div>')
        p = page('dark', None, inner, idx, total, sw)
        return p.replace('</div>' + FIT_JS, '</div><div class="stripe"><i style="background:#00b5e2"></i><i style="background:#ef3340"></i><i style="background:#509e2f"></i></div>' + FIT_JS)
    if k == 'memorial':
        inner = (f'<div class="center" style="display:flex;flex-direction:column">'
                 f'<div class="lab" style="color:#c9b9b4;letter-spacing:6px;font-size:28px">{E(s["kicker"])}</div>'
                 f'<h1 style="margin-top:26px">{E(s["title"])}</h1><div class="rule" style="background:#b3122e"></div>'
                 f'<div class="sub">{E(s["sub"])}</div></div>')
        return page('mem', None, inner, idx, total, sw, footer=False)
    raise ValueError(k)


def star8(cx, cy, R, r):
    import math
    pts = []
    for i in range(16):
        a = math.pi / 8 * i - math.pi / 2
        rr = R if i % 2 == 0 else r
        pts.append(f'{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}')
    return ' '.join(pts)


LAW = {
    'Konstitusiya': 'Konstitusiya', 'Dövlət qulluğu': 'Dövlət qulluğu haqqında Qanun',
    'Etik davranış': 'Dövlət qulluqçularının etik davranış qaydaları haqqında Qanun', 'Korrupsiya': 'Korrupsiyaya qarşı mübarizə haqqında Qanun',
    'Məlumat azadlığı': 'Məlumat azadlığı haqqında Qanun', 'Müraciətlər': 'Vətəndaşların müraciətləri haqqında Qanun',
    'İnformasiya əldə etmək': 'İnformasiya əldə etmək haqqında Qanun', 'Dövlət sirri': 'Dövlət sirri haqqında Qanun',
    'Normativ hüquqi aktlar': 'Normativ hüquqi aktlar haqqında Konstitusiya Qanunu', 'Dövlət dili': 'Dövlət dili haqqında Qanun',
    'İnzibati icraat': 'İnzibati icraat haqqında Qanun', 'Ombudsman': 'Ombudsman haqqında Konstitusiya Qanunu',
    'Məhkəmələr və hakimlər': 'Məhkəmələr və hakimlər haqqında Qanun', 'Elektron imza': 'Elektron imza və elektron sənəd haqqında Qanun',
    'Mülki Məcəllə': 'Mülki Məcəllə', 'Əmək Məcəlləsi': 'Əmək Məcəlləsi', 'Kargüzarlıq': 'Kargüzarlığa dair Təlimat',
    'Dövlət rəmzləri': 'Dövlət rəmzləri haqqında qanunlar',
}


def fmt_ref(topic, ref):
    ref = re.sub(r'^m\. ', 'Maddə ', ref or '')
    if not ref or ref.startswith('Konstitusiyanın'):
        return LAW.get(topic, topic)
    return f'{LAW.get(topic, topic)}, {ref}'


def question_post(q):
    topic, stem, opts, ans = q['topic'], q['stem'], q['options'], q['answer'][0]
    ref = fmt_ref(topic, q.get('ref'))
    slides = [dict(kind='q', topic=topic, stem=stem, options=opts),
              dict(kind='a', options=opts, answer=ans, explanation=q['explanation'], ref=ref)]
    lines = '\n'.join(f'{LETTERS[i]}) {o}' for i, o in enumerate(opts))
    cap = (f'📚 {topic}\n\n❓ {stem}\n\n{lines}\n\nCavabını şərhdə yaz 👇\n'
           f'Düzgün cavab və izah 2-ci slaydda 👉\n\nBelə izahlı suallarla hər gün məşq et — QanunHub-da.\n\n🔗 Link bioda')
    tags = '#izahlısual #test ' + C.TAGS_BASE
    return dict(slides=slides, cap=cap, tags=tags, title=f'Sual: {topic}')


def build_posts():
    posts, i1, i2, i3 = [], 0, 0, 0
    for row in PLAN:
        key = f'{row["date"]} {row["time"]}'
        if row['col'] == 0:
            continue
        if key in C.SPECIALS:
            p = dict(C.SPECIALS[key]); p['title'] = row['kind']
        elif row['col'] == 1:
            p = dict(C.COL1[i1]); i1 += 1
            p['title'] = p['slides'][0]['title']
        elif row['col'] == 2:
            c = C.COL2[i2]; i2 += 1
            p = dict(slides=[c['cover']] + c['slides'] + [dict(kind='cta')], cap=c['cap'], tags=c['tags'], title=c['cover']['title'])
        else:
            p = question_post(QUESTIONS[i3]); i3 += 1
        p.update(n=row['n'], date=row['date'], time=row['time'], col=row['col'], kind=row['kind'])
        posts.append(p)
    assert i1 == len(C.COL1), (i1, len(C.COL1))
    assert i2 == len(C.COL2), (i2, len(C.COL2))
    return posts, i3


COLNAME = {1: '1-ci sütun · QanunHub / Qurumlar', 2: '2-ci sütun · Karusel', 3: '3-cü sütun · İzahlı sual'}


def main():
    posts, nq = build_posts()
    shutil.rmtree(OUT_HTML, ignore_errors=True); os.makedirs(OUT_HTML)
    jobs, md = [], ['# QanunHub Instagram cədvəli · 21 dekabr 2026 – 31 yanvar 2027', '',
                    'Hər gün 2 paylaşım: **12:00** və **18:00**. 20 yanvar 18:00-da paylaşım yoxdur (Ümumxalq Hüzn Günü).',
                    'Hər paylaşımın şəkilləri `posts/` qovluğunda öz alt qovluğundadır (1.jpg, 2.jpg, ... — karuseldə bu sıra ilə yüklə).', '',
                    '| № | Tarix | Saat | Sütun | Qovluq | Slayd |', '|---|---|---|---|---|---|']
    body = []
    for k, p in enumerate(posts, 1):
        d = p['date'][8:10] + '.' + p['date'][5:7]
        folder = f'{k:02d}_{p["date"]}_{p["time"].replace(":", "")}_{slug(p["title"])}'
        p['folder'] = folder
        os.makedirs(os.path.join(OUT_HTML, folder), exist_ok=True)
        for i, s in enumerate(p['slides']):
            f = os.path.join(OUT_HTML, folder, f'{i + 1}.html')
            open(f, 'w').write(render_slide(s, i, len(p['slides'])))
            jobs.append([f, os.path.join(OUT_POSTS, folder, f'{i + 1}.png')])
        md.append(f'| {k} | {d}.{p["date"][:4]} | {p["time"]} | {p["col"] if p["col"] else "—"} | `{folder}` | {len(p["slides"])} |')
        cap = p['cap'] + '\n\n' + p['tags']
        body += [f'## {k}. {d}.{p["date"][:4]} · {p["time"]} · {COLNAME.get(p["col"], p["kind"]) if p["kind"] not in ("Bayram", "Anma") else p["kind"]}',
                 f'Qovluq: `posts/{folder}/` · {len(p["slides"])} şəkil', '', '```', cap, '```', '']
    open(os.path.join(HERE, 'CEDVEL.md'), 'w').write('\n'.join(md + [''] + body))
    json.dump(jobs, open(os.path.join(OUT_HTML, 'jobs.json'), 'w'))
    json.dump([{k: p[k] for k in ('n', 'date', 'time', 'col', 'kind', 'title', 'folder', 'cap', 'tags')} | {'slides': len(p['slides'])} for p in posts],
              open(os.path.join(HERE, 'posts.json'), 'w'), ensure_ascii=False, indent=1)
    print(f'{len(posts)} posts, {len(jobs)} slides, {nq} questions')
    if '--no-shots' not in sys.argv:
        shutil.rmtree(OUT_POSTS, ignore_errors=True)
        subprocess.run(['node', os.path.join(HERE, 'shots.cjs'), os.path.join(OUT_HTML, 'jobs.json')], check=True)


if __name__ == '__main__':
    main()
