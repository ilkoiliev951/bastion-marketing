"""Bastion sale banners: writes banners/html/*.html (render with ./render.sh).

Vials are transparent cut-outs of the real product photos (made by ./cutout.sh <product ids>).
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "html")
os.makedirs(OUT, exist_ok=True)
VW, VH = 370, 800  # cut-out size

LOGO = ('<svg class="logo" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 266 64">'
        '<path d="M6,6 H29.5 V58 C17,52.5 6,43 6,28 Z" fill="#f3f6f7"/>'
        '<path d="M34.5,6 H58 V28 C58,43 47,52.5 34.5,58 Z" fill="#f3f6f7" opacity=".38"/>'
        '<path d="M78,41 V23 H87 A4.5 4.5 0 0 1 87,32 H78 M78,32 H88 A4.5 4.5 0 0 1 88,41 H78 M106.2,41 L114.7,25 L123.2,41 '
        'M152.4,23 H141.4 A4.5 4.5 0 0 0 141.4,32 H147.9 A4.5 4.5 0 0 1 147.9,41 H136.9 M166.4,23 H182.4 M174.4,23 V41 '
        'M196.4,23 V41 M242.4,41 V23 L256.4,41 V23" fill="none" stroke="#f3f6f7" stroke-width="4" stroke-linecap="square" '
        'stroke-linejoin="miter" stroke-miterlimit="2.1"/><circle cx="219.4" cy="32" r="9" fill="none" stroke="#f3f6f7" stroke-width="4"/></svg>')

SHIELD = ('<svg class="shield" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
          '<path d="M6,6 H29.5 V58 C17,52.5 6,43 6,28 Z" fill="#f3f6f7"/>'
          '<path d="M34.5,6 H58 V28 C58,43 47,52.5 34.5,58 Z" fill="#f3f6f7" opacity=".38"/></svg>')

CHECK = ('<svg class="ck" viewBox="0 0 24 24"><circle cx="12" cy="12" r="12" fill="#2bd99f"/>'
         '<path d="M6.5 12.5l3.6 3.6 7.4-8" fill="none" stroke="#0b1a15" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')

WATCH = ('<svg class="sw" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round">'
         '<circle cx="12" cy="13.5" r="8"/><path d="M12 13.5V9.2M9.5 2.6h5M18.6 6.9l1.6-1.6"/></svg>')

_fid = [0]


def flag(cls="flag", outline=False):
    """Full-colour US flag (1.9:1)."""
    _fid[0] += 1
    i = _fid[0]
    sh = 100 / 13
    stripes = "".join(f'<rect y="{k*sh:.3f}" width="190" height="{sh:.3f}" fill="#b22234"/>' for k in range(0, 13, 2))
    cw, chh = 76, 7 * sh
    stars = []
    for r in range(9):
        for c in range(6 if r % 2 == 0 else 5):
            x = cw / 12 * (2 * c + 1 + (r % 2)); y = chh / 10 * (r + 1)
            pts = []
            import math
            for p in range(10):
                rr = 3.1 if p % 2 == 0 else 1.25
                a = math.radians(-90 + p * 36)
                pts.append(f"{x+rr*math.cos(a):.2f},{y+rr*math.sin(a):.2f}")
            stars.append(f'<polygon points="{" ".join(pts)}"/>')
    ol = '<rect x=".75" y=".75" width="188.5" height="98.5" rx="7" fill="none" stroke="#0b1216" stroke-opacity=".35" stroke-width="1.5"/>' if outline else ""
    return (f'<svg class="{cls}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 190 100" preserveAspectRatio="xMidYMid meet">'
            f'<clipPath id="fl{i}"><rect width="190" height="100" rx="8"/></clipPath><g clip-path="url(#fl{i})">'
            f'<rect width="190" height="100" fill="#fff"/>{stripes}<rect width="{cw}" height="{chh:.3f}" fill="#3c3b6e"/>'
            f'<g fill="#fff">{"".join(stars)}</g></g>{ol}</svg>')


def seal(cls="seal"):
    """Round 'MADE IN THE USA · NOT CHINA' stamp."""
    return (f'<svg class="{cls}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240">'
            '<defs><path id="sTop" d="M 34,120 A 86,86 0 0 1 206,120"/><path id="sBot" d="M 18,120 A 102,102 0 0 0 222,120"/></defs>'
            '<circle cx="120" cy="120" r="119" fill="#2bd99f"/>'
            '<circle cx="120" cy="120" r="111" fill="none" stroke="#0b1a15" stroke-width="2"/>'
            '<text font-family="Rubik,Arial" font-weight="800" font-size="21" letter-spacing="2.6" fill="#0b1a15">'
            '<textPath href="#sTop" startOffset="50%" text-anchor="middle">MADE IN THE USA</textPath></text>'
            '<text font-family="Rubik,Arial" font-weight="800" font-size="21" letter-spacing="4" fill="#0b1a15">'
            '<textPath href="#sBot" startOffset="50%" text-anchor="middle">NOT CHINA</textPath></text>'
            '<text x="26" y="127" font-family="Arial" font-size="17" fill="#0b1a15" text-anchor="middle">★</text>'
            '<text x="214" y="127" font-family="Arial" font-size="17" fill="#0b1a15" text-anchor="middle">★</text>'
            '<circle cx="120" cy="120" r="76" fill="#0f171c"/>'
            '<text x="120" y="93" font-family="Rubik,Arial" font-weight="800" font-size="21" fill="#2bd99f" text-anchor="middle">100%</text>'
            f'<svg x="83" y="101" width="74" height="39" viewBox="0 0 190 100">{flag_inner()}</svg>'
            '<text x="120" y="163" font-family="Rubik,Arial" font-weight="700" font-size="14" letter-spacing="2.4" fill="#f3f6f7" text-anchor="middle">USA MADE</text>'
            '</svg>')


def flag_inner():
    s = flag()
    return s[s.index(">") + 1: s.rindex("</svg>")]


def timer(u, head=True, labels=True, head_txt=None):
    """Flip-clock countdown. u = digit card height in px."""
    d = lambda ch: f'<i class="dg">{ch}</i>'
    grp = lambda a, b, t: (f'<div class="g"><div class="p">{d(a)}{d(b)}</div>'
                           + (f'<span class="lb">{t}</span>' if labels else "") + '</div>')
    cl = '<div class="cl"><b></b><b></b></div>'
    h = ""
    if head:
        h = (f'<div class="th">{WATCH}<span>{head_txt or "<b>Only 24 hours left</b> · discount ends in"}</span></div>')
    return (f'<div class="tm" style="--u:{u}px">{h}<div class="td">'
            f'{grp("2","4","Hours")}{cl}{grp("0","0","Minutes")}{cl}{grp("0","0","Seconds")}</div></div>')


def vials(items, floor, reflect=True):
    """items: (product_id, center_x, height[, z]). Bottom of each vial sits on y=floor."""
    out = []
    for it in items:
        pid, cx, h = it[:3]
        z = it[3] if len(it) > 3 else int(h)
        w = h * VW / VH
        out.append(f'<div class="sh" style="left:{cx-w*0.62:.1f}px;top:{floor-h*0.035:.1f}px;width:{w*1.24:.1f}px;height:{h*0.07:.1f}px;z-index:{z}"></div>')
        out.append(f'<img class="v{" rf" if reflect else ""}" src="../vials/vial-{pid}.png" '
                   f'style="left:{cx-w/2:.1f}px;top:{floor-h:.1f}px;width:{w:.1f}px;height:{h:.1f}px;z-index:{z}">')
    return "".join(out)


BASE = '''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:%(W)dpx;height:%(H)dpx;overflow:hidden}
body{font-family:Rubik,Arial,sans-serif;color:#f3f6f7;position:relative;
 background:radial-gradient(ellipse 85%% 85%% at %(gx)s %(gy)s,#22343c 0%%,#121c22 55%%,#0b1216 100%%);
 -webkit-font-smoothing:antialiased}
.acc{color:#2bd99f}.muted{color:#9aa6ae}
.abs{position:absolute}
.glow{position:absolute;border-radius:50%%;background:radial-gradient(closest-side,rgba(43,217,159,.26),rgba(43,217,159,0))}
img.v{position:absolute;filter:drop-shadow(0 10px 18px rgba(0,0,0,.45))}
img.rf{-webkit-box-reflect:below -2px linear-gradient(transparent 78%%,rgba(255,255,255,.16))}
.sh{position:absolute;border-radius:50%%;background:radial-gradient(closest-side,rgba(0,0,0,.7),rgba(0,0,0,0))}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:12px;background:#2bd99f;color:#0b1a15;font-weight:700;
 border-radius:12px;box-shadow:0 10px 30px -8px rgba(43,217,159,.55)}
.ruo{color:#6f7c84;letter-spacing:.03em}
.seal{position:absolute;filter:drop-shadow(0 12px 22px rgba(0,0,0,.5))}
/* USA band */
.usa{position:absolute;left:0;right:0;bottom:0;display:flex;align-items:center;background:#f3f6f7;color:#0b1a15}
.usa .flag{flex:none;filter:drop-shadow(0 1px 2px rgba(0,0,0,.25))}
.usa b{font-weight:800;letter-spacing:.04em}
.usa .nc{color:#b3261e}
.usa .sub{color:#4a5a63;font-weight:500}
/* flip-clock timer */
.tm{display:inline-flex;flex-direction:column;gap:calc(var(--u)*.2)}
.th{display:flex;align-items:center;gap:calc(var(--u)*.14);font-size:calc(var(--u)*.27);color:#c9d2d7;font-weight:500;white-space:nowrap}
.th b{color:#2bd99f;font-weight:700}
.th .sw{width:calc(var(--u)*.36);height:calc(var(--u)*.36);color:#2bd99f;flex:none}
.td{display:flex;align-items:flex-start}
.g{display:flex;flex-direction:column;align-items:center}
.p{display:flex;gap:calc(var(--u)*.07)}
.dg{font-style:normal;width:calc(var(--u)*.74);height:var(--u);border-radius:calc(var(--u)*.13);position:relative;display:flex;
 align-items:center;justify-content:center;font-size:calc(var(--u)*.7);font-weight:700;color:#f3f6f7;line-height:1;
 background:linear-gradient(#2a3d45 0 50%%,#1e2d34 50%% 100%%);border:1px solid #31454f;
 box-shadow:0 calc(var(--u)*.08) calc(var(--u)*.2) rgba(0,0,0,.5),inset 0 1px 0 rgba(255,255,255,.07)}
.dg::after{content:"";position:absolute;left:0;right:0;top:50%%;height:max(1px,calc(var(--u)*.03));background:#0b1216;transform:translateY(-50%%)}
.dg::before{content:"";position:absolute;left:calc(var(--u)*-.03);right:calc(var(--u)*-.03);top:50%%;height:calc(var(--u)*.12);
 transform:translateY(-50%%);background:radial-gradient(circle at 0 50%%,#0b1216 calc(var(--u)*.05),transparent calc(var(--u)*.055)),
 radial-gradient(circle at 100%% 50%%,#0b1216 calc(var(--u)*.05),transparent calc(var(--u)*.055))}
.cl{height:var(--u);display:flex;flex-direction:column;justify-content:center;gap:calc(var(--u)*.2);padding:0 calc(var(--u)*.15)}
.cl b{display:block;width:calc(var(--u)*.11);height:calc(var(--u)*.11);border-radius:50%%;background:#2bd99f}
.lb{margin-top:calc(var(--u)*.16);font-size:calc(var(--u)*.17);letter-spacing:.18em;text-transform:uppercase;color:#9aa6ae;font-weight:500}
%(css)s
</style></head><body>%(body)s</body></html>'''


def page(name, W, H, body, css="", gx="72%", gy="45%"):
    with open(os.path.join(OUT, name + ".html"), "w") as f:
        f.write(BASE % dict(W=W, H=H, body=body, css=css, gx=gx, gy=gy))


# ── 1 · Landscape 1200×628 ────────────────────────────────────────────────
page("1-landscape-1200x628", 1200, 628,
     '<div class="glow" style="left:660px;top:20px;width:560px;height:560px"></div>' +
     vials([(586, 805, 350), (111, 1065, 350), (85, 935, 440)], 548) +
     f'<div style="position:absolute;left:1036px;top:28px;width:150px;height:150px;transform:rotate(10deg);z-index:900">{seal()}</div>' +
     f'''<div class="wrap">
  {LOGO}
  <div class="hl"><span class="big acc">20%</span><span class="off"><b>OFF</b><em>every research peptide</em></span></div>
  {timer(60)}
  <div class="cta"><a class="btn" style="font-size:19px;padding:17px 30px">Shop the sale <span>→</span></a><span class="ruo" style="font-size:12px;margin-left:20px">For research use only.<br>Not for human consumption.</span></div>
</div>
<div class="usa">{flag()}<b>MADE IN THE USA</b><b class="nc">— NOT CHINA</b>
  <span class="sub" style="margin-left:auto">No Chinese raw materials · No middlemen · No BS</span></div>
''',
     css='''
.wrap{position:absolute;left:60px;top:44px;width:640px;z-index:1000}
.logo{width:180px;display:block}
.hl{display:flex;align-items:center;gap:20px;margin:22px 0 22px}
.big{font-size:150px;font-weight:800;letter-spacing:-.04em;line-height:.9}
.off{display:flex;flex-direction:column}
.off b{font-size:70px;font-weight:800;line-height:.9}
.off em{font-style:normal;font-size:19px;color:#9aa6ae;margin-top:10px;max-width:170px;line-height:1.3}
.cta{margin-top:26px;display:flex;align-items:center}
.seal{width:150px;height:150px;position:static}
.usa{height:58px;padding:0 60px;gap:14px;font-size:20px;z-index:1000}
.usa .flag{width:46px;height:24px}
.usa .sub{font-size:15px}
''')

# ── 2 · Square 1080×1080 ─────────────────────────────────────────────────
page("2-square-1080x1080", 1080, 1080,
     '<div class="glow" style="left:190px;top:360px;width:700px;height:520px"></div>' +
     vials([(573, 300, 210), (183, 780, 210), (586, 415, 258), (111, 665, 258), (85, 540, 310)], 772) +
     f'''<div class="abs" style="left:60px;top:60px;z-index:900">{LOGO}</div>
<div style="position:absolute;right:42px;top:30px;width:178px;height:178px;transform:rotate(12deg);z-index:900">{seal()}</div>
<div class="head"><div class="hl"><span class="acc">20%</span> OFF</div><div class="sub muted">every research peptide</div></div>
<div class="tmw">{timer(74)}</div>
<div class="usa">{flag()}<div><div class="t"><b>MADE IN THE USA</b> <b class="nc">— NOT CHINA</b></div>
  <div class="sub">No Chinese raw materials. No BS. · For research use only.</div></div></div>''',
     gx="50%", gy="55%",
     css='''
.logo{width:190px;display:block}
.seal{width:178px;height:178px;position:static}
.head{position:absolute;left:0;right:0;top:206px;display:flex;flex-direction:column;align-items:center;z-index:900}
.hl{font-size:168px;font-weight:800;letter-spacing:-.035em;line-height:1}
.sub{font-size:26px;margin-top:8px}
.tmw{position:absolute;left:0;right:0;top:808px;display:flex;justify-content:center;z-index:900}
.usa{height:92px;padding:0 60px;gap:22px;z-index:1000}
.usa .flag{width:66px;height:35px}
.usa .t{font-size:30px}
.usa .sub{font-size:16px;margin-top:3px}
''')

# ── 3 · Story 1080×1920 ──────────────────────────────────────────────────
page("3-story-1080x1920", 1080, 1920,
     '<div class="glow" style="left:300px;top:900px;width:680px;height:560px"></div>' +
     vials([(194, 515, 300), (173, 845, 300), (85, 680, 390)], 1300, reflect=False) +
     f'''<div class="abs" style="left:0;right:0;top:118px;display:flex;justify-content:center">{LOGO}</div>
<div class="head">
  <div class="pill">{flag()}<b>100% American-made</b></div>
  <h1>Made in<br>the USA.<br><span class="acc">Not China.</span></h1>
  <ul>
    <li>{CHECK}Synthesized &amp; manufactured in the USA</li>
    <li>{CHECK}Zero Chinese raw materials</li>
    <li>{CHECK}No middlemen. No mystery powder. No BS.</li>
  </ul>
</div>
<div style="position:absolute;left:84px;top:985px;width:250px;height:250px;transform:rotate(-10deg);z-index:900">{seal()}</div>
<div class="offer">
  <div class="o1"><span class="big acc">20%</span><span class="off"><b>OFF</b><em>every research<br>peptide</em></span></div>
  {timer(100)}
  <a class="btn" style="font-size:30px;padding:26px 0;width:740px;margin-top:40px;border-radius:16px">Shop the sale <span>→</span></a>
  <div class="ruo" style="font-size:18px;margin-top:26px">For research use only. Not for human consumption.</div>
</div>''',
     gx="50%", gy="60%",
     css='''
.logo{width:250px}
.head{position:absolute;top:236px;left:90px;right:90px;display:flex;flex-direction:column;align-items:flex-start}
.pill{display:inline-flex;align-items:center;gap:14px;background:#f3f6f7;color:#0b1a15;border-radius:999px;padding:11px 24px 11px 14px;font-size:24px}
.pill b{font-weight:800;letter-spacing:.02em}
.pill .flag{width:52px;height:28px}
h1{font-size:122px;font-weight:800;line-height:.98;letter-spacing:-.03em;margin-top:30px}
ul{list-style:none;margin-top:36px;display:flex;flex-direction:column;gap:18px}
li{display:flex;align-items:center;gap:20px;font-size:31px;color:#dfe5e8;font-weight:500}
.ck{width:40px;height:40px;flex:none}
.seal{width:250px;height:250px;position:static}
.offer{position:absolute;top:1330px;left:0;right:0;display:flex;flex-direction:column;align-items:center;z-index:1000}
.o1{display:flex;align-items:center;gap:26px;margin-bottom:26px}
.big{font-size:150px;font-weight:800;letter-spacing:-.05em;line-height:.95}
.off{display:flex;flex-direction:column}
.off b{font-size:76px;font-weight:800;line-height:.9}
.off em{font-style:normal;font-size:24px;color:#9aa6ae;margin-top:10px;line-height:1.3}
''')

# ── 4 · Leaderboard 728×90 ───────────────────────────────────────────────
page("4-leaderboard-728x90", 728, 90,
     f'''<div class="ldb">
  {SHIELD}
  <img class="lv" src="../vials/vial-85.png">
  <div class="deal"><span class="acc">20%</span> OFF</div>
  {timer(30, labels=False, head_txt="<b>24h left</b> · ends in")}
  <div class="us">{flag()}<div><b>MADE IN USA</b><b class="nc">NOT CHINA</b></div></div>
  <a class="btn">Shop →</a>
</div>''',
     gx="30%", gy="50%",
     css='''
.ldb{position:absolute;inset:0;display:flex;align-items:center;padding:0 14px 0 16px;gap:13px;border:1px solid #253540}
.shield{width:30px;height:30px;flex:none}
.lv{height:82px;width:auto;margin:6px -4px 0 -6px;align-self:flex-end;filter:drop-shadow(0 4px 6px rgba(0,0,0,.5))}
.deal{font-size:34px;font-weight:800;letter-spacing:-.02em;white-space:nowrap}
.tm{gap:5px}.th{font-size:10.5px}
.us{display:flex;align-items:center;gap:7px;background:#f3f6f7;color:#0b1a15;border-radius:8px;padding:7px 9px;line-height:1.15}
.us .flag{width:30px;height:16px;flex:none}
.us b{display:block;font-size:11.5px;font-weight:800;letter-spacing:.03em;white-space:nowrap}
.us .nc{color:#b3261e}
.btn{font-size:15px;padding:12px 16px;border-radius:9px;white-space:nowrap;box-shadow:none;margin-left:auto}
''')

# ── 5 · Medium rectangle 300×250 ─────────────────────────────────────────
page("5-rectangle-300x250", 300, 250,
     '<div class="glow" style="left:170px;top:30px;width:150px;height:190px"></div>' +
     vials([(85, 246, 168)], 204, reflect=False) +
     f'''<div class="usa">{flag()}<b>MADE IN THE USA</b><b class="nc">— NOT CHINA</b></div>
<div class="mr">
  {LOGO}
  <div class="big acc">20%</div><div class="off">OFF</div>
  {timer(24, labels=False, head_txt="<b>24h left</b> · ends in")}
</div>
<a class="btn">Shop the sale →</a>''',
     gx="78%", gy="50%",
     css='''
body{border:1px solid #253540}
.usa{top:0;bottom:auto;height:28px;justify-content:center;gap:6px;font-size:12px}
.usa .flag{width:30px;height:16px}
.mr{position:absolute;left:16px;top:38px;z-index:5}
.logo{width:92px;display:block}
.big{font-size:52px;font-weight:800;letter-spacing:-.05em;line-height:1;margin-top:6px}
.off{font-size:22px;font-weight:800;letter-spacing:.14em;line-height:1;margin:-1px 0 8px}
.tm{gap:4px}.th{font-size:9.5px}
.btn{position:absolute;left:16px;right:16px;bottom:12px;font-size:14px;padding:10px 0;border-radius:9px;box-shadow:none;z-index:10}
''')
print("ok")
