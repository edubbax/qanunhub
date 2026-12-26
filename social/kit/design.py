"""Slide markup shared by the images (1080x1350) and the vertical videos (1080x1920)."""
import html, os

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, 'fonts')
INS = os.path.join(HERE, '..', '..', 'apps', 'web', 'src', 'assets', 'insignia')
E = html.escape
LETTERS = 'ABCDE'

CSS = """
@font-face{font-family:PF;font-weight:700;src:url(FONTS/playfair-display-latin-700-normal.woff2);unicode-range:U+0000-00FF,U+2000-206F}
@font-face{font-family:PF;font-weight:700;src:url(FONTS/playfair-display-latin-ext-700-normal.woff2);unicode-range:U+0100-02AF}
@font-face{font-family:PF;font-weight:800;src:url(FONTS/playfair-display-latin-800-normal.woff2);unicode-range:U+0000-00FF,U+2000-206F}
@font-face{font-family:PF;font-weight:800;src:url(FONTS/playfair-display-latin-ext-800-normal.woff2);unicode-range:U+0100-02AF}
:root{--m:#800020;--md:#4a0e17;--g:#e0b95c;--gl:#f1d89a;--c:#fffdfc;--c2:#f5ecd8;--t:#2a1a1e;--mu:#6e5d61}
*{box-sizing:border-box;margin:0;padding:0}
html,body{overflow:hidden;background:#4a0e17}
.slide{--k:1;position:absolute;left:0;top:0;width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;color:var(--t);-webkit-font-smoothing:antialiased}
.slide.tall{height:1920px}
.dark{background:radial-gradient(95% 70% at 82% 6%,#b0203f 0%,#8c0b2a 34%,#650a1e 66%,#3f0a13 100%);color:var(--c)}
.light{background:radial-gradient(120% 80% at 50% 0%,#fffefd 0%,#fbf5e9 55%,#f1e4c9 100%)}
.mem{background:radial-gradient(90% 60% at 50% 38%,#3a2c26 0%,#1b1513 55%,#0c0908 100%);color:#efe8e4}
.bg{position:absolute;width:1240px;height:1240px;right:-420px;top:-430px;opacity:.2}
.light .bg{opacity:.1;right:-480px;top:auto;bottom:-520px}
.bg img{width:100%;height:100%;display:block}
.mem .bg{display:none}
.frame{position:absolute;inset:0;padding:64px 76px 54px;display:flex;flex-direction:column}
.tall .frame{padding:196px 116px 372px 76px}
.hd{display:flex;align-items:center;justify-content:space-between;height:70px;flex:none}
.brand{display:flex;align-items:center;gap:16px;font:700 38px PF,serif;letter-spacing:.2px;white-space:nowrap}
.brand img{width:60px;height:60px;border-radius:15px;box-shadow:0 0 0 2px rgba(224,185,92,.55)}
.pill{font:700 21px Inter;letter-spacing:2.4px;text-transform:uppercase;padding:12px 22px;border-radius:999px;border:2px solid var(--g);color:var(--gl);white-space:nowrap}
.light .pill{border-color:rgba(128,0,32,.55);color:var(--m)}
.main{flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center;padding:26px 0 18px;position:relative}
.ft{height:46px;flex:none;display:flex;align-items:center;justify-content:space-between;font:600 25px Inter;color:var(--mu)}
.dark .ft{color:rgba(255,253,252,.72)}
.swipe{color:var(--gl);font-weight:700}.light .swipe{color:var(--m)}
.dots{display:flex;gap:10px}.dots i{width:13px;height:13px;border-radius:50%;background:currentColor;opacity:.28}.dots i.on{opacity:1;width:38px;border-radius:8px}
h1{font:800 calc(92px*var(--k))/1.05 PF,serif;letter-spacing:-.6px;text-wrap:balance}
h1.l{font-size:calc(76px*var(--k))}h1.xl{font-size:calc(66px*var(--k))}
h2{font:800 calc(64px*var(--k))/1.1 PF,serif;color:var(--m);letter-spacing:-.4px;text-wrap:balance}
.dark h2{color:var(--c)}
.sub{font:500 calc(34px*var(--k))/1.36 Inter;margin-top:calc(20px*var(--k));opacity:.94;text-wrap:balance}
.gold{color:var(--gl)}
.rule{width:112px;height:6px;border-radius:3px;background:linear-gradient(90deg,#c9973a,#f4dc9a,#c9973a);margin:calc(28px*var(--k)) 0;flex:none}
.ref{font:600 calc(23px*var(--k))/1.35 Inter;color:var(--mu);margin-top:calc(28px*var(--k));letter-spacing:.2px}
.dark .ref{color:var(--gl);opacity:.9}
.art{position:relative;flex:none;display:grid;place-items:center}
.art::before{content:'';position:absolute;inset:4%;border-radius:50%;background:radial-gradient(circle,rgba(255,214,140,.42) 0%,rgba(255,190,110,.13) 45%,transparent 68%)}
.art::after{content:'';position:absolute;left:20%;right:20%;bottom:0;height:9%;border-radius:50%;background:radial-gradient(closest-side,rgba(20,0,6,.55),transparent)}
.art img{position:relative;z-index:1;width:100%;height:100%;object-fit:contain;filter:drop-shadow(0 22px 26px rgba(20,0,6,.34))}
.hero{display:flex;align-items:center;gap:34px}.hero>div:first-child{flex:1;min-width:0}
.hero .art{width:calc(368px*var(--k));height:calc(368px*var(--k));margin:-10px -40px -10px 0}
.top{display:flex;flex-direction:column;align-items:center;text-align:center}
.top .art{width:calc(370px*var(--k));height:calc(370px*var(--k));margin:calc(-14px*var(--k)) 0 calc(14px*var(--k))}
.tall .top .art{width:calc(440px*var(--k));height:calc(440px*var(--k))}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:calc(20px*var(--k));margin-top:calc(36px*var(--k))}
.card{border-radius:26px;padding:calc(25px*var(--k)) calc(28px*var(--k));background:linear-gradient(160deg,rgba(255,240,214,.15),rgba(255,240,214,.055));border:1.5px solid rgba(240,207,131,.38);box-shadow:inset 0 1px 0 rgba(255,236,200,.22);display:flex;flex-direction:column;gap:calc(9px*var(--k))}
.card .v{font:800 calc(56px*var(--k))/1.06 PF,serif;color:var(--gl)}
.card .v.s{font-size:calc(40px*var(--k))}.card .v.xs{font-size:calc(34px*var(--k))}
.card .l{font:500 calc(27px*var(--k))/1.32 Inter;color:var(--c);text-wrap:pretty}
.card .r{font:600 calc(20px*var(--k)) Inter;color:var(--gl);opacity:.85;letter-spacing:.4px;margin-top:auto;padding-top:4px}
.light .card .r{color:#8f6a2a;opacity:1}
.light .card{background:#fff;border-color:rgba(128,0,32,.14);box-shadow:0 14px 34px rgba(74,14,23,.08)}
.light .card .v{color:var(--m)}.light .card .l{color:var(--t)}
.light .card .v{font-size:calc(74px*var(--k))}.light .card .v.s{font-size:calc(52px*var(--k))}.light .card .v.xs{font-size:calc(42px*var(--k))}.tall.light .card .v{font-size:calc(66px*var(--k))}.tall.light .card .v.s{font-size:calc(50px*var(--k))}.tall.light .card .v.xs{font-size:calc(41px*var(--k))}.light .card .l{font-size:calc(30px*var(--k))}
.items{display:flex;flex-direction:column;gap:calc(18px*var(--k));margin-top:calc(40px*var(--k))}
.it{display:flex;gap:calc(24px*var(--k));align-items:center;background:#fff;border-radius:24px;padding:calc(25px*var(--k)) calc(28px*var(--k));box-shadow:0 12px 30px rgba(74,14,23,.075);border:1.5px solid rgba(128,0,32,.1)}
.it .h{flex:none;min-width:calc(68px*var(--k));padding:calc(10px*var(--k)) calc(16px*var(--k));border-radius:15px;background:linear-gradient(160deg,#9a1735,#6d0019);color:var(--gl);font:800 calc(29px*var(--k))/1.2 Inter;text-align:center;box-shadow:inset 0 1px 0 rgba(255,220,170,.35)}
.it .h.dot{min-width:0;width:calc(22px*var(--k));height:calc(22px*var(--k));padding:0;border-radius:6px;transform:rotate(45deg);background:linear-gradient(135deg,#f4dc9a,#c9973a);box-shadow:none}
.it .x{font:500 calc(35px*var(--k))/1.33 Inter;color:var(--t);text-wrap:pretty}
.steps{position:relative;margin-top:calc(42px*var(--k));display:flex;flex-direction:column;gap:calc(24px*var(--k))}
.steps .ln{position:absolute;left:calc(41px*var(--k));top:calc(44px*var(--k));bottom:calc(60px*var(--k));width:5px;margin-left:-2.5px;border-radius:3px;background:linear-gradient(180deg,#e0b95c,#c9973a);transform-origin:top}
.st{display:flex;gap:calc(28px*var(--k));align-items:flex-start;position:relative}
.st .n{flex:none;width:calc(82px*var(--k));height:calc(82px*var(--k));border-radius:50%;display:grid;place-items:center;background:linear-gradient(160deg,#a51b3b,#6d0019);color:var(--gl);font:800 calc(40px*var(--k)) PF,serif;border:4px solid #f0cf83;box-shadow:0 8px 20px rgba(74,14,23,.25)}
.st .bd{flex:1;padding:calc(3px*var(--k)) 0 0}
.st .hh{font:800 calc(39px*var(--k))/1.2 Inter;color:var(--m);letter-spacing:-.3px}
.st .xx{font:500 calc(32px*var(--k))/1.32 Inter;color:var(--t);margin-top:calc(5px*var(--k));text-wrap:pretty}
.vs{display:grid;grid-template-columns:1fr 1fr;gap:calc(20px*var(--k));margin-top:calc(42px*var(--k));align-items:stretch;position:relative}
.col{border-radius:28px;padding:calc(30px*var(--k)) calc(28px*var(--k)) calc(34px*var(--k));display:flex;flex-direction:column;gap:calc(18px*var(--k));min-height:calc(330px*var(--k))}
.col.a{background:linear-gradient(165deg,#9a1735,#5f0a1d);color:var(--c);box-shadow:0 18px 40px rgba(74,14,23,.28)}
.col.b{background:#fff;border:2px solid #e3c47c;box-shadow:0 14px 34px rgba(74,14,23,.08)}
.col .ch{font:800 calc(42px*var(--k))/1.12 PF,serif;padding-bottom:calc(18px*var(--k));border-bottom:2px solid rgba(224,185,92,.5);text-wrap:balance}
.col.a .ch{color:var(--gl)}.col.b .ch{color:var(--m)}
.col .li{font:500 calc(31px*var(--k))/1.32 Inter;display:flex;gap:calc(14px*var(--k));text-wrap:pretty}
.col .li::before{content:'';flex:none;width:calc(12px*var(--k));height:calc(12px*var(--k));margin-top:calc(14px*var(--k));background:var(--g);transform:rotate(45deg);border-radius:2px}
.vb{position:absolute;left:50%;top:calc(24px*var(--k));transform:translateX(-50%);display:none}
.tb{margin-top:calc(40px*var(--k));border-radius:28px;overflow:hidden;background:#fff;box-shadow:0 16px 40px rgba(74,14,23,.1);border:1.5px solid rgba(128,0,32,.1)}
.tr{display:grid;grid-template-columns:calc(330px*var(--k)) 1fr;align-items:center}
.tr+.tr{border-top:1.5px solid rgba(128,0,32,.1)}
.tr .tv{align-self:stretch;display:flex;align-items:center;padding:calc(28px*var(--k)) calc(30px*var(--k));background:linear-gradient(160deg,#94142f,#6d0019);color:var(--gl);font:800 calc(66px*var(--k))/1.04 PF,serif}
.tr .tv.s{font-size:calc(46px*var(--k))}.tr .tv.xs{font-size:calc(38px*var(--k))}
.tr .tl{padding:calc(26px*var(--k)) calc(30px*var(--k));font:500 calc(34px*var(--k))/1.3 Inter;text-wrap:pretty}
.big{display:flex;flex-direction:column}
.bignum{font:800 calc(270px*var(--k))/1 PF,serif;letter-spacing:-5px;background:linear-gradient(175deg,#b3203f 10%,#6d0019 80%);-webkit-background-clip:text;color:transparent;padding:0 6px 12px 0}
.bignum.m{font-size:calc(168px*var(--k));letter-spacing:-3px}.bignum.s{font-size:calc(112px*var(--k));letter-spacing:-1px}
.bigtxt{font:600 calc(45px*var(--k))/1.34 Inter;color:var(--t);text-wrap:pretty}
.trap{display:flex;flex-direction:column;gap:calc(30px*var(--k));margin-top:calc(40px*var(--k))}
.pair{display:flex;flex-direction:column;border-radius:26px;overflow:hidden;background:#fff;box-shadow:0 14px 36px rgba(74,14,23,.09)}
.pr{display:flex;align-items:center;gap:calc(24px*var(--k));padding:calc(25px*var(--k)) calc(28px*var(--k))}
.pr b{flex:none;width:calc(58px*var(--k));height:calc(58px*var(--k));border-radius:50%;display:grid;place-items:center}
.pr b svg{width:56%;height:56%}
.pr .x{font:600 calc(34px*var(--k))/1.32 Inter;text-wrap:pretty}
.pr.no{background:#fbeaec}.pr.no b{background:#b3122e;color:#fff}.pr.no .x{color:#7a1a2b}
.pr.ok b{background:#1f7a4d;color:#fff}.pr.ok .x{color:#173e2a}
.quote{padding:0 0 0 calc(44px*var(--k));border-left:8px solid var(--g)}
.quote .qt{font:800 calc(74px*var(--k))/1.18 PF,serif;color:var(--m);letter-spacing:-.5px;text-wrap:balance}
.quote .qn{font:500 calc(36px*var(--k))/1.4 Inter;margin-top:calc(34px*var(--k))}
.bars{margin-top:calc(50px*var(--k));display:flex;flex-direction:column;gap:calc(34px*var(--k))}
.br .bt{display:flex;align-items:baseline;gap:22px;margin-bottom:calc(12px*var(--k))}
.br .bv{font:800 calc(84px*var(--k))/1 PF,serif;color:var(--m)}.br .bl{font:600 calc(33px*var(--k))/1.25 Inter}
.br .tk{height:calc(34px*var(--k));border-radius:20px;background:rgba(128,0,32,.1);overflow:hidden}
.br .tk i{display:block;height:100%;border-radius:20px;background:linear-gradient(90deg,#6d0019,#b3203f 70%,#e0b95c);transform-origin:left}
.qtop{display:flex;gap:16px;align-items:center}
.chip{font:700 calc(25px*var(--k)) Inter;padding:11px 22px;border-radius:13px;background:linear-gradient(160deg,#9a1735,#6d0019);color:var(--gl)}
.lab{font:800 calc(24px*var(--k)) Inter;letter-spacing:3px;text-transform:uppercase;color:var(--m)}
.stem{font:700 calc(48px*var(--k))/1.27 Inter;color:var(--t);margin-top:calc(26px*var(--k));letter-spacing:-.4px;text-wrap:pretty}
.opts{display:flex;flex-direction:column;gap:calc(16px*var(--k));margin-top:calc(34px*var(--k))}
.op{display:flex;gap:calc(22px*var(--k));align-items:center;background:#fff;border:2px solid rgba(128,0,32,.14);border-radius:24px;padding:calc(19px*var(--k)) calc(26px*var(--k));box-shadow:0 8px 22px rgba(74,14,23,.06)}
.op b{flex:none;width:calc(58px*var(--k));height:calc(58px*var(--k));border-radius:50%;display:grid;place-items:center;background:var(--c2);color:var(--m);font:800 calc(28px*var(--k)) Inter}
.op span{font:500 calc(33px*var(--k))/1.28 Inter;text-wrap:pretty}
.op.ok{border-color:#1f7a4d;background:#ebf7ef}.op.ok b{background:#1f7a4d;color:#fff}
.expl{font:500 calc(36px*var(--k))/1.42 Inter;margin-top:calc(14px*var(--k));text-wrap:pretty}
.box{background:#fff;border-radius:26px;padding:calc(32px*var(--k));border-left:10px solid var(--g);margin-top:calc(26px*var(--k));box-shadow:0 14px 36px rgba(74,14,23,.09)}
.ctab{font:800 calc(86px*var(--k))/1.04 PF,serif;white-space:nowrap}
.ask{margin-top:calc(34px*var(--k));border-radius:28px;padding:calc(30px*var(--k)) calc(34px*var(--k)) calc(34px*var(--k));background:linear-gradient(160deg,#fff8ea,#f3e2bd);color:var(--t);box-shadow:0 24px 50px rgba(20,0,6,.35)}
.ask .q{font:700 calc(42px*var(--k))/1.27 Inter;margin-top:calc(12px*var(--k));text-wrap:pretty}
.ask .w{font:600 calc(28px*var(--k)) Inter;color:var(--m);margin-top:calc(16px*var(--k))}
.cl{margin-top:calc(36px*var(--k));display:flex;flex-direction:column;gap:calc(18px*var(--k))}
.cl div{font:600 calc(33px*var(--k))/1.3 Inter;display:flex;gap:20px;align-items:center}
.cl span{text-wrap:balance}.cl i{flex:none;width:50px;height:50px;border-radius:50%;background:linear-gradient(160deg,#f7e3a8,#d09c3c);color:var(--md);display:grid;place-items:center;font:800 26px Inter}
.cv{position:relative;flex:1;display:flex;flex-direction:column}
.cv .art{width:calc(620px*var(--k));height:calc(620px*var(--k))}
.cv.l0{justify-content:flex-end}.cv.l0 .art{align-self:flex-end;margin:0 -70px auto 0}
.cv.l1{justify-content:flex-end;align-items:center;text-align:center}.cv.l1 .rule{margin-left:auto;margin-right:auto}.cv.l1 .art{margin:0 0 auto}
.cv.l2{justify-content:flex-start}.cv.l2 .art{align-self:flex-end;margin:auto -76px -34px 0;order:9}
.tall .cv .art{width:calc(700px*var(--k));height:calc(700px*var(--k))}
.tall .cv.l1 .art{margin-top:auto}.tall .cv.l0 .art{margin-top:auto}
.rkg{display:flex;flex-wrap:wrap;justify-content:center;gap:calc(14px*var(--k)) calc(10px*var(--k));margin-top:calc(26px*var(--k))}
.rk{width:calc(172px*var(--k));display:flex;flex-direction:column;align-items:center;text-align:center}
.rk img{height:calc(190px*var(--k));filter:drop-shadow(0 12px 14px rgba(20,0,6,.4))}
.rk .nm{font:700 calc(20px*var(--k))/1.18 Inter;margin-top:calc(8px*var(--k));color:var(--c)}
.rk .xp{font:700 calc(21px*var(--k)) Inter;color:var(--gl);margin-top:3px}
.tall .rk img{height:calc(262px*var(--k))}.tall .rk .nm{font-size:calc(22px*var(--k))}.tall .rk .xp{font-size:calc(23px*var(--k))}.tall .rkg{gap:calc(22px*var(--k)) calc(6px*var(--k))}
.tall .aw img{height:calc(222px*var(--k))}.tall .awg{gap:calc(28px*var(--k)) calc(6px*var(--k))}
.awg{display:grid;grid-template-columns:repeat(4,1fr);gap:calc(16px*var(--k)) calc(10px*var(--k));margin-top:calc(26px*var(--k))}
.aw{display:flex;flex-direction:column;align-items:center;justify-content:flex-end;text-align:center}
.aw img{height:calc(196px*var(--k));filter:drop-shadow(0 12px 14px rgba(20,0,6,.4))}
.aw .nm{font:700 calc(23px*var(--k))/1.18 Inter;margin-top:calc(8px*var(--k));min-height:2.36em}
.mini{position:absolute;right:58px;top:38px;width:196px;height:196px}
.mini .art{width:100%;height:100%}.light .art::before{background:radial-gradient(circle,rgba(224,185,92,.5) 0%,rgba(224,185,92,.16) 45%,transparent 68%)}
.light .art::after{background:radial-gradient(closest-side,rgba(74,14,23,.3),transparent)}.light .art img{filter:drop-shadow(0 16px 18px rgba(74,14,23,.26))}
.tall .mini{right:112px;top:140px;width:220px;height:220px}
.low{align-self:flex-end;margin:calc(-6px*var(--k)) -14px -20px 0;flex:none}.low .art{width:calc(400px*var(--k));height:calc(400px*var(--k))}
.tall .low .art{width:calc(520px*var(--k));height:calc(520px*var(--k))}
.ctah{display:flex;align-items:center;justify-content:space-between}.ctah .art{width:calc(270px*var(--k));height:calc(270px*var(--k));margin:calc(-40px*var(--k)) -24px calc(-24px*var(--k)) 0}
.cv.hk{justify-content:center;align-items:center;text-align:center}.cv.hk .art{margin:0}.cv.hk .rule{margin-left:auto;margin-right:auto}
.tall .cv.hk .art{width:calc(660px*var(--k));height:calc(660px*var(--k))}
.en .lg{width:210px;height:210px;border-radius:52px;box-shadow:0 0 0 4px rgba(224,185,92,.6),0 30px 60px rgba(20,0,6,.45);margin-bottom:44px}.en h1{font-size:126px}.en .sub{font-size:44px;max-width:780px}
.go{margin-top:54px;padding:26px 52px;border-radius:999px;background:linear-gradient(160deg,#f7e3a8,#d09c3c);color:var(--md);font:800 38px Inter}
.cover916 .frame{padding:300px 84px 290px 76px}.cover916 .pill{font-size:23px}
.ring{position:absolute;left:0;right:36px;bottom:250px;margin:auto;width:150px;height:150px}.ring svg{width:100%;height:100%;transform:rotate(-90deg)}
.ring b{position:absolute;inset:0;display:grid;place-items:center;font:800 66px PF,serif;color:var(--m)}
#hero{position:absolute;left:0;top:0;width:700px;height:700px;transform-origin:0 0}
.w{display:inline-block;overflow:hidden;vertical-align:bottom;padding:.06em .05em .2em;margin:-.06em -.05em -.2em}.w>span{display:inline-block}
.live .art img{visibility:hidden}.live .bg,#hero{will-change:transform}
.center{display:flex;flex-direction:column;align-items:center;text-align:center}
.fx{position:relative;flex:1;display:flex;flex-direction:column;min-height:0}
.seg{display:flex;gap:12px;flex:none}.seg i{flex:1;height:9px;border-radius:6px;overflow:hidden;background:rgba(128,0,32,.14)}.dark .seg i{background:rgba(255,236,200,.2)}
.seg b{display:block;height:100%;border-radius:6px;transform-origin:left;background:linear-gradient(90deg,#8c0b2a,#c4122f)}.dark .seg b{background:linear-gradient(90deg,#d09c3c,#f7e3a8)}
.ctx{font:700 34px/1.25 Inter;color:var(--mu);margin-top:26px;display:flex;gap:20px;align-items:baseline;flex:none}.ctx em{font:800 34px PF,serif;color:var(--m)}.dark .ctx{color:rgba(255,253,252,.8)}.dark .ctx em{color:var(--gl)}
.ghost{position:absolute;font:800 1040px/.8 PF,serif;color:var(--m);opacity:.05;right:-30px;bottom:150px;pointer-events:none}.dark .ghost{color:#ffe2a0;opacity:.07}
.fv{font:800 calc(300px*var(--k))/1 PF,serif;letter-spacing:-5px;padding:.06em 10px .2em 0;margin:-.06em 0 -.13em;background:linear-gradient(175deg,#b3203f 10%,#6d0019 80%);-webkit-background-clip:text;color:transparent;text-wrap:balance}
.fv.m{font-size:calc(200px*var(--k));letter-spacing:-3px}.fv.s{font-size:calc(140px*var(--k));letter-spacing:-1.5px;line-height:1.04}.fv.xs{font-size:calc(104px*var(--k));letter-spacing:-1px;line-height:1.08}
.dark .fv{background-image:linear-gradient(175deg,#fdf0c4 10%,#e0b95c 55%,#bd8629 95%)}
.fx .tx{font:600 calc(52px*var(--k))/1.3 Inter;text-wrap:pretty}.fx .ref{font-size:30px;margin-top:26px}
.fx .art{width:calc(560px*var(--k));height:calc(560px*var(--k));flex:none}
.f0 .bd0{margin:auto 0}.f0 .art{align-self:flex-end;margin:0 -60px -40px 0}
.f1 .art{margin:auto 0 0 -60px}.f1 .bd0{margin:10px 0 auto}
.f2{text-align:center}.f2 .ctx{justify-content:center}.f2 .bd0{margin:auto 0;display:flex;flex-direction:column;align-items:center}.f2 .art{margin:-10px 0 0;width:calc(500px*var(--k));height:calc(500px*var(--k))}.f2 .fv{padding-right:0}
.f3 .art{align-self:flex-end;margin:auto -60px -50px 0}.f3 .plate{margin:0 0 auto;border-radius:40px;padding:calc(44px*var(--k)) calc(46px*var(--k)) calc(48px*var(--k));background:linear-gradient(155deg,#fff4d6 0%,#f0cf83 52%,#d9a545 100%);box-shadow:0 34px 70px rgba(20,0,6,.42),inset 0 2px 0 rgba(255,255,255,.7);color:#3f0a13}
.plate .fv{margin-bottom:-.05em}.dark .plate .fv{background-image:linear-gradient(175deg,#a51b3b 10%,#5f0a1d 80%)}.dark .plate .ref{color:#6d0019;opacity:.9}
.stripe{position:absolute;left:0;right:0;bottom:0;height:22px;display:flex}.stripe i{flex:1}
.sp .art{width:calc(600px*var(--k));height:calc(600px*var(--k))}
.mem .art{width:560px;height:560px}.mem .art::before{opacity:var(--fl,1);inset:-34%;background:radial-gradient(closest-side at 50% 40%,rgba(255,190,100,.36) 0%,rgba(255,160,80,.15) 38%,rgba(255,150,70,.04) 70%,transparent 100%)}
.mem h1{font-size:104px}.mem .lab{color:#d8c6bd;letter-spacing:6px;font-size:28px}
"""

NO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round"><path d="M5 5l14 14M19 5L5 19"/></svg>'
YES = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12.5l5.5 5.5L20 6.5"/></svg>'

RANKS = [('gizir', 'Gizir', '0'), ('bg', 'Baş gizir', '50'), ('kl', 'Kiçik leytenant', '120'), ('l', 'Leytenant', '200'), ('bl', 'Baş leytenant', '400'),
         ('kapitan', 'Kapitan', '1 000'), ('mayor', 'Mayor', '2 000'), ('pl', 'Polkovnik-leytenant', '3 500'), ('polkovnik', 'Polkovnik', '5 500'),
         ('gm', 'General-mayor', '8 000'), ('gl', 'General-leytenant', '11 500'), ('gp', 'General-polkovnik', '16 000'), ('og', 'Ordu generalı', '22 000')]
AWARDS = [('lesson', 3, 'Təlim nişanı'), ('perfect', 3, 'Dəqiq atıcı'), ('section', 3, 'Bölmə nişanı'), ('final', 3, 'Mövzu medalı'),
          ('final100', 2, 'Əla qiymət ordeni'), ('mock', 3, 'Sınaq qəhrəmanı'), ('mock90', 2, 'Qızıl sınaq'), ('streak', 3, 'Dəmir iradə'),
          ('correct', 3, 'Bilik xəzinəsi'), ('podium', 2, 'Yarış mükafatçısı'), ('champion', 2, 'Yarış qalibi'), ('report', 2, 'Diqqətli göz')]


def size(v, a=7, b=12):
    n = len(v)
    return '' if n <= a else ('s' if n <= b else 'xs')


def art(name, src):
    return f'<div class="art" data-a="art"><img data-art="{name}" src="{src}/{name}.webp"></div>'


def cards(items):
    out = []
    for f in items:
        v, l, r = f[0], f[1], (f[2] if len(f) > 2 else '')
        out.append(f'<div class="card" data-a="up"><div class="v {size(v, 7, 13)}">{E(v)}</div><div class="l">{E(l)}</div>' + (f'<div class="r">{E(r)}</div>' if r else '') + '</div>')
    return '<div class="grid">' + ''.join(out) + '</div>'


def h1(t):
    c = '' if len(t) <= 22 else ('l' if len(t) <= 34 else 'xl')
    return f'<h1 class="{c}" data-a="title">{E(t)}</h1>'


ref = lambda s: f'<div class="ref" data-a="fade">{E(s["ref"])}</div>' if s.get('ref') else ''
h2 = lambda s: f'<h2 data-a="title">{E(s["title"])}</h2>'


def inner(s, src, layout=0):
    """Returns (theme, kicker, html) for a slide."""
    k = s['kind']
    low = f'<div class="low">{art(s["art"], src)}</div>' if s.get('art') else ''
    if k == 'inst':
        return 'dark', s['kicker'], (f'<div class="hero"><div>{h1(s["title"])}<div class="sub gold" data-a="fade">{E(s["sub"])}</div></div>{art(s["art"], src)}</div>' + cards(s['facts']))
    if k == 'feature':
        return 'dark', s['kicker'], (f'<div class="top">{art(s["art"], src)}{h1(s["title"])}<div class="sub" data-a="fade">{E(s["sub"])}</div></div>' + cards(s['stats']))
    if k == 'ranks':
        rows = ''.join(f'<div class="rk" data-a="pop"><img src="{INS}/rank-{c}.webp"><div class="nm">{E(n)}</div><div class="xp">{x} xal</div></div>' for c, n, x in RANKS)
        return 'dark', s['kicker'], f'<div class="center">{h1(s["title"])}<div class="sub" data-a="fade">{E(s["sub"])}</div></div><div class="rkg">{rows}</div><div class="ref" data-a="fade" style="text-align:center">General rütbələri üçün 14, 21, 30 və 45 gün ardıcıl məşq də lazımdır</div>'
    if k == 'awards':
        rows = ''.join(f'<div class="aw" data-a="pop"><img src="{INS}/award-{c}-{t}.webp"><div class="nm">{E(n)}</div></div>' for c, t, n in AWARDS)
        return 'dark', s['kicker'], f'<div class="center">{h1(s["title"])}<div class="sub" data-a="fade">{E(s["sub"])}</div></div><div class="awg">{rows}</div>'
    if k == 'cover':
        return 'dark', s['kicker'], (f'<div class="cv l{layout}">{art(s["art"], src)}<div class="rule" data-a="rule"></div>{h1(s["title"])}<div class="sub gold" data-a="fade">{E(s["sub"])}</div>{ref(s)}</div>')
    if k == 'list':
        its = ''.join(f'<div class="it" data-a="left">' + (f'<div class="h">{E(h)}</div>' if h else '<div class="h dot"></div>') + f'<div class="x">{E(x)}</div></div>' for h, x in s['items'])
        return 'light', None, f'{h2(s)}<div class="items">{its}</div>{ref(s)}'
    if k == 'steps':
        its = ''.join(f'<div class="st" data-a="step"><div class="n">{i}</div><div class="bd"><div class="hh">{E(h)}</div><div class="xx">{E(x)}</div></div></div>' for i, (h, x) in enumerate(s['items'], 1))
        return 'light', None, f'{h2(s)}<div class="steps"><div class="ln" data-a="line"></div>{its}</div>{ref(s)}'
    if k == 'vs':
        col = lambda c, x: f'<div class="col {c}" data-a="{"left" if c == "a" else "right"}"><div class="ch">{E(x[0])}</div>' + ''.join(f'<div class="li" data-a="fade">{E(t)}</div>' for t in x[1]) + '</div>'
        return 'light', None, f'{h2(s)}<div class="vs">{col("a", s["a"])}{col("b", s["b"])}</div>{ref(s)}'
    if k == 'table':
        rows = ''.join(f'<div class="tr" data-a="row"><div class="tv {size(v, 6, 9)}">{E(v)}</div><div class="tl">{E(l)}</div></div>' for v, l in s['rows'])
        return 'light', None, f'{h2(s)}<div class="tb">{rows}</div>{ref(s)}'
    if k == 'tiles':
        return 'light', None, f'{h2(s)}{cards(s["items"])}{ref(s)}'
    if k == 'big':
        n = s['number']; c = '' if len(n) <= 4 else ('m' if len(n) <= 7 else 's')
        return 'light', None, f'<div class="big"><div class="bignum {c}" data-a="num">{E(n)}</div><div class="rule" data-a="rule"></div><div class="bigtxt" data-a="up">{E(s["text"])}</div>{ref(s)}{low}</div>'
    if k == 'trap':
        prs = ''.join(f'<div class="pair" data-a="up"><div class="pr no"><b>{NO}</b><div class="x"><span>{E(a)}</span></div></div><div class="pr ok" data-a="fade"><b>{YES}</b><div class="x">{E(b)}</div></div></div>' for a, b in s['pairs'])
        return 'light', None, f'{h2(s)}<div class="trap">{prs}</div>{ref(s)}'
    if k == 'quote':
        return 'light', None, f'<div class="quote"><div class="qt" data-a="title">{E(s["text"])}</div><div class="qn" data-a="up">{E(s["note"])}</div>{ref(s)}</div>{low}'
    if k == 'bars':
        rows = ''.join(f'<div class="br" data-a="up"><div class="bt"><div class="bv">{v}%</div><div class="bl">{E(l)}</div></div><div class="tk"><i data-a="bar" style="width:{v}%"></i></div></div>' for v, l in s['rows'])
        return 'light', None, f'{h2(s)}<div class="bars">{rows}</div>{ref(s)}'
    if k == 'q':
        opts = ''.join(f'<div class="op" data-a="left"><b>{LETTERS[i]}</b><span>{E(o)}</span></div>' for i, o in enumerate(s['options']))
        return 'light', None, f'<div class="qtop" data-a="fade"><span class="chip">{E(s["topic"])}</span>{'<span class="lab">İzahlı sual</span>' if len(s["topic"]) < 17 else ''}</div><div class="stem" data-a="title">{E(s["stem"])}</div><div class="opts">{opts}</div>'
    if k == 'a':
        i = s['answer']
        return 'light', None, (f'<div class="lab" data-a="fade">Düzgün cavab</div><div class="opts" style="margin-top:20px"><div class="op ok" data-a="pop"><b>{LETTERS[i]}</b><span>{E(s["options"][i])}</span></div></div>'
            f'<div class="box" data-a="up"><div class="lab">İzah</div><div class="expl">{E(s["explanation"])}</div></div>{ref(s)}')
    if k == 'hook':
        return 'dark', s['kicker'], f'<div class="cv hk">{art(s["art"], src)}<div class="rule" data-a="rule"></div><h1 data-a="title">{E(s["text"])}</h1><div class="sub gold" data-a="fade">{E(s.get("sub") or "Cavabı videonun sonundadır")}</div></div>'
    if k == 'fact':  # one fact of a Reel; `at` picks the composition, so that no two neighbours look alike
        i, n = s['at'], s['of']
        v = s['value']; w = max(map(len, v.split())); c = '' if len(v) <= 4 else ('m' if len(v) <= 7 else ('s' if w <= 12 and len(v) <= 24 else 'xs'))
        seg = '<div class="seg">' + ''.join('<i>' + ('<b></b>' if j < i else '<b data-a="fill"></b>' if j == i else '') + '</i>' for j in range(n)) + f'</div><div class="ctx" data-a="fade"><em>{i + 1}/{n}</em>{E(s["title"])}</div>'
        val, txt = f'<div class="fv {c}" data-a="num">{E(v)}</div>', f'<div class="tx" data-a="up">{E(s["text"])}</div>{ref(s)}'
        rule, pic, g = '<div class="rule" data-a="rule"></div>', art(s['art'], src), f'<div class="ghost">{i + 1}</div>'
        lay = i % 4
        body = [f'<div class="bd0">{val}{rule}{txt}</div>{pic}', f'{pic}<div class="bd0">{val}{rule}{txt}</div>', f'<div class="bd0">{pic}{val}{rule}{txt}</div>', f'{pic}<div class="plate" data-a="pop">{val}{txt}</div>'][lay]
        return ('light', 'dark')[i % 2], None, f'<div class="fx f{lay}">{g}{seg}{body}</div>'
    if k == 'end':
        return 'dark', None, (f'<div class="center en"><img class="lg" data-a="pop" src="{FONTS}/logo.png"><h1 data-a="title">QanunHub</h1><div class="rule" data-a="rule"></div>'
            f'<div class="sub" data-a="up" style="margin-top:0">{E(s["text"])}</div><div class="go" data-a="pop">Profilə keç, izlə</div></div>')
    if k == 'cta':
        return 'dark', None, (f'<div class="ctah"><div class="ctab" data-a="title">Yadda saxla.<br><span class="gold">Paylaş.</span></div>{art(s["art"], src)}</div>'
            f'<div class="ask" data-a="pop"><div class="lab">Özünü yoxla</div><div class="q">{E(s["ask"])}</div><div class="w">Cavabını şərhdə yaz</div></div>'
            '<div class="cl"><div data-a="left"><i>1</i><span>Postu saxla, imtahandan əvvəl bir də bax</span></div><div data-a="left"><i>2</i><span>Birlikdə hazırlaşdığın dosta göndər</span></div>'
            '<div data-a="left"><i>3</i><span>Hər gün yeni paylaşım: izləməyi unutma</span></div></div>'
            '<div class="ref" data-a="fade" data-link>Daha çox dərs və izahlı sual QanunHub-da. Link bioda.</div>')
    if k == 'special':
        return 'dark sp', None, (f'<div class="center">{art(s["art"], src)}<div class="pill" data-a="fade" style="margin:10px 0 34px">{E(s["kicker"])}</div>{h1(s["title"])}'
            f'<div class="sub gold" data-a="fade" style="font-size:44px">{E(s["sub"])}</div><div class="rule" data-a="rule"></div><div class="sub" data-a="fade" style="margin-top:0">{E(s["note"])}</div></div>')
    if k == 'memorial':
        return 'mem', None, (f'<div class="center">{art(s["art"], src)}<div class="lab" data-a="fade" style="margin-top:36px">{E(s["kicker"])}</div><h1 data-a="fade" style="margin-top:24px">{E(s["title"])}</h1>'
            f'<div class="rule" style="background:#b3122e" data-a="rule"></div><div class="sub" data-a="fade" style="margin-top:0;font-size:42px">{E(s["sub"])}</div></div>')
    raise ValueError(k)


def slide(s, src, idx=0, total=1, tall=False, layout=0, extra='', cls=''):
    theme, kicker, body = inner(s, src, layout)
    if tall:
        body = body.replace('Link bioda.', 'Profilə keç.')
    dots = '<div class="dots">' + ''.join(f'<i class="{"on" if i == idx else ""}"></i>' for i in range(total)) + '</div>' if total > 1 else '<span></span>'
    right = '' if tall or total == 1 else ('<span class="swipe">Sürüşdür →</span>' if idx == 0 else f'<span>{idx + 1} / {total}</span>')
    mem = theme == 'mem'
    hd = f'<div class="hd"><div class="brand"><img src="{FONTS}/logo.png">QanunHub</div>' + (f'<div class="pill">{E(kicker)}</div>' if kicker else '') + '</div>'
    stripe = '<div class="stripe"><i style="background:#00b5e2"></i><i style="background:#ef3340"></i><i style="background:#509e2f"></i></div>' if s['kind'] == 'special' else ''
    g = 'm' if theme == 'light' else 'g'
    if theme == 'light' and s.get('art') and not cls and s['kind'] not in ('big', 'quote', 'fact'):
        extra += f'<div class="mini">{art(s["art"], src)}</div>'
    return (f'<section class="slide {theme}{" tall" if tall else ""}{cls}" data-kind="{s["kind"]}"><div class="bg"><img src="{FONTS}/guilloche-{g}.svg"></div>'
            f'<div class="frame">{hd}<div class="main">{body}</div><div class="ft">{"" if mem else dots + right}</div></div>{stripe}{extra}</section>')


FIT_JS = """
async function fitAll(){await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})));
for(const s of document.querySelectorAll('.slide')){const m=s.querySelector('.main');const tall=s.classList.contains('tall');
const d=s.dataset.kind;let k=(d=='inst'||d=='feature')?(tall?1.4:1.26):d=='ranks'||d=='awards'?(tall?1.35:1.1):d=='hook'||d=='end'||d=='memorial'?1:d=='fact'?1.12:d=='special'?(tall?1.15:1.06):d=='cover'?(tall?1.1:1.06):(tall?1.34:1.2);const set=()=>s.style.setProperty('--k',k);set();
const over=()=>{const b=m.getBoundingClientRect();let h=0,w=0;for(const e of m.querySelectorAll('*:not(.fx):not(.ghost)')){const r=e.getBoundingClientRect();if(e.closest('.art')){if(e.className=='art')h=Math.max(h,r.bottom-(e.parentNode.className=='low'?14:60));continue}h=Math.max(h,r.bottom);if(e.className!='low')w=Math.max(w,r.right)}
if([...m.querySelectorAll('.tb,.tr,.tl,.pair,.col')].some(e=>e.scrollHeight>e.clientHeight+2))return true;
const mi=s.querySelector('.mini');if(mi){const q=mi.getBoundingClientRect(),g=document.createRange();for(const e of m.querySelectorAll('h2')){g.selectNodeContents(e);if([...g.getClientRects()].some(r=>r.right>q.left+14&&r.top+r.height*.2<q.bottom-26))return true}}
let top=1e9;for(const e of m.querySelectorAll(':scope>*,.cv>*,.fx>:not(.ghost)')){const a=e.className=='art'?46:0;top=Math.min(top,e.getBoundingClientRect().top+a)}return h>b.bottom-4||w>b.right+1||top<b.top-1||[...m.querySelectorAll('h1,h2,.ctab,.stem')].some(e=>e.scrollWidth>e.clientWidth+(e.closest('.hero')?5:16))};
while(over()&&k>.5){k-=.02;set()}for(const e of s.querySelectorAll('.fv')){let f=parseFloat(getComputedStyle(e).fontSize);while(e.scrollWidth>e.clientWidth&&f>40){f-=2;e.style.fontSize=f+'px'}}s.dataset.k=k.toFixed(2)}document.body.dataset.ready=1}
"""


def page(sections, tall=False, script=''):
    h = 1920 if tall else 1350
    return (f'<!doctype html><html lang="az"><head><meta charset="utf-8"><style>{CSS.replace("FONTS", FONTS)}html,body{{width:1080px;height:{h}px}}</style></head>'
            f'<body>{"".join(sections)}<script>{FIT_JS}{script or "fitAll()"}</script></body></html>')
