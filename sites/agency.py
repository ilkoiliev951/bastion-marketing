"""Main-page ("agency") layout for Bastion Marketing.

Used when a page's JSON has "layout": "agency". Renders a complete page with its
own stylesheet (shared/css/agency.css) and script (shared/js/agency.js); the
niche pages keep the older template in build.py.

Section order:
header -> hero -> industries marquee -> stats -> problems -> services -> who we
help -> case studies -> how it works -> reviews -> pricing -> about -> free audit
(Calendly) -> FAQ -> final CTA -> footer.

Stats, case studies and reviews are layout only: items marked
"placeholder": true are never rendered, and a section with nothing real in it
is left out (and dropped from the menu).
"""
from html import escape


def e(text):
    return escape(str(text), quote=True)


def img(src, w):
    if "images.unsplash.com" in src:
        return f"{src}?auto=format&fit=crop&w={w}&q=72"
    return src


SHIELD = ('<svg class="logo__mark" viewBox="0 0 64 64" aria-hidden="true">'
          '<path d="M6,6 H29.5 V58 C17,52.5 6,43 6,28 Z" fill="#0e1a2b"/>'
          '<path d="M34.5,6 H58 V28 C58,43 47,52.5 34.5,58 Z" fill="#c6f432" stroke="#0e1a2b" stroke-width="3"/></svg>')
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
           "%3Crect width='64' height='64' rx='14' fill='%230e1a2b'/%3E"
           "%3Cg transform='translate(32 32.5) scale(.74) translate(-32 -32)'%3E"
           "%3Cpath d='M6,6 H29.5 V58 C17,52.5 6,43 6,28 Z' fill='%23fff'/%3E"
           "%3Cpath d='M34.5,6 H58 V28 C58,43 47,52.5 34.5,58 Z' fill='%23c6f432'/%3E%3C/g%3E%3C/svg%3E")


def real(items):
    return [i for i in items or [] if not i.get("placeholder")]


def hidden_anchors(n):
    """Menu anchors whose sections are empty and therefore not rendered."""
    return {k for k in ("reviews",) if not real(n.get(k, {}).get("items"))}


def calendly_url(n):
    url = n.get("calendly_url", "").strip()
    if not url.startswith("https://calendly.com/") or "YOUR-LINK" in url:
        return ""
    return url


def head(c, dark=False, split=True):
    side = f'<p class="sec-head__side">{e(c["text"])}</p>' if c.get("text") else ""
    return f"""
      <div class="sec-head{'' if split else ' sec-head--stack'} reveal">
        <div>
          <span class="eyebrow">{e(c["eyebrow"])}</span>
          <h2>{c["title"]}</h2>
        </div>
        {side}
      </div>"""


# ------------------------------------------------------------------ header

def header(n):
    hidden = hidden_anchors(n)
    svc_links = "".join(f"""
            <a href="#services"><i>{s["emoji"]}</i><span><b>{e(s["title"])}</b><small>{e(s["menu"])}</small></span></a>"""
                        for s in n["services"]["items"])
    links = []
    for anchor, label in n["nav"]:
        if anchor in hidden:
            continue
        if anchor == "services":
            links.append(f"""
        <div class="dd">
          <a href="#services" class="dd-t">{e(label)} <span class="car" aria-hidden="true">▾</span></a>
          <div class="dd-menu">
            <div class="dd-grid">{svc_links}
            </div>
            <a href="#pricing" class="dd-all">See plans and pricing →</a>
          </div>
        </div>""")
        else:
            links.append(f'<a href="#{anchor}">{e(label)}</a>')
    return f"""
  <header class="hdr" id="top">
    <div class="wrap">
      <a href="#top" class="logo" aria-label="Bastion Marketing home">{SHIELD}<span>bastion</span> <b>marketing</b></a>
      <nav class="nav" id="nav" aria-label="Main">{"".join(links)}
        <a href="#book" class="btn btn-lime btn-book nav__cta"><span class="btn-book__ico" aria-hidden="true">📅</span>{e(n["cta"])}</a>
      </nav>
      <a href="#book" class="btn btn-lime btn-book hdr__cta"><span class="btn-book__ico" aria-hidden="true">📅</span>{e(n["cta_short"])}</a>
      <button class="burger" id="burger" aria-label="Open menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
    </div>
  </header>"""


# ------------------------------------------------------------------ sections

def hero(n):
    h = n["hero"]
    trust = "".join(f"<li>✓ {e(t)}</li>" for t in h["trust"])
    rows = "".join(f'<li><span>{e(r)}</span><i></i></li>' for r in h["report_rows"])
    chips = h["chips"]
    return f"""
    <section class="hero">
      <div class="wrap hero-grid">
        <div class="hero-copy">
          <span class="eyebrow">{e(h["eyebrow"])}</span>
          <h1>{h["title"]}</h1>
          <p class="lead">{e(h["text"])}</p>
          <div class="ctas">
            <a href="#book" class="btn btn-lime btn-lg btn-book"><span class="btn-book__ico" aria-hidden="true">📅</span>{e(n["cta"])} →</a>
            <a href="{e(h["cta2_href"])}" class="btn btn-ghost btn-lg">{e(h["cta2"])}</a>
          </div>
          <p class="hand">{e(h["micro"])}</p>
          <ul class="trust">{trust}</ul>
        </div>
        <div class="hero-visual" aria-hidden="true">
          <div class="mock">
            <div class="mock__bar"><span></span><span></span><span></span><em>{e(h["report_title"])}</em></div>
            <div class="mock__chart">{"".join(f'<i style="height:{v}%"></i>' for v in h["chart"])}</div>
            <ul class="mock__rows">{rows}</ul>
            <p class="mock__note">{e(h["report_note"])}</p>
          </div>
          <div class="float float--a"><b>{chips[0]["emoji"]}</b><span>{e(chips[0]["text"])}</span></div>
          <div class="float float--b"><b>{chips[1]["emoji"]}</b><span>{e(chips[1]["text"])}</span></div>
          <div class="float float--c"><b>{chips[2]["emoji"]}</b><span>{e(chips[2]["text"])}</span></div>
        </div>
      </div>
    </section>
    <!-- Partner badges slot: add only real certifications (e.g. Google Partner, Meta Business Partner) once Bastion has them.
    <div class="partners"><div class="wrap"><span class="partners__label">Certified partners</span> ... </div></div>
    -->"""


def marquee(n):
    m = n["industries_marquee"]
    row = "".join(f"<span>{e(x)}</span><em>✦</em>" for x in m["items"])
    return f"""
    <div class="mq" role="region" aria-label="{e(m["label"])}">
      <div class="mq-track" aria-hidden="true">{row}{row}</div>
      <p class="sr-only">{e(m["label"])}: {e(", ".join(m["items"]))}</p>
    </div>"""


def stats(n):
    items = real(n.get("stats", {}).get("items"))
    if not items:
        return ""
    cells = "".join(f'<div class="stat"><b>{e(s["value"])}</b><span>{e(s["label"])}</span></div>' for s in items)
    return f"""
    <section class="dark stats"><div class="wrap stats-grid">{cells}</div></section>"""


def problems(n):
    p = n["problems"]
    cards = "".join(f"""
        <div class="card reveal">
          <div class="emo">{i["emoji"]}</div>
          <h3>{e(i["title"])}</h3>
          <p>{e(i["text"])}</p>
        </div>""" for i in p["items"])
    return f"""
    <section id="problems">
      <div class="wrap">{head(p)}
        <div class="grid g4">{cards}</div>
        <p class="after reveal">{e(p["after"])} <span>↓</span></p>
      </div>
    </section>"""


def services(n):
    s = n["services"]
    cards = []
    for i in s["items"]:
        bullets = "".join(f"<li>{e(b)}</li>" for b in i["bullets"])
        cards.append(f"""
        <a href="#book" class="card svc reveal">
          <div class="ico">{i["emoji"]}</div>
          <h3>{e(i["title"])}</h3>
          <p>{e(i["text"])}</p>
          <ul class="ticks">{bullets}</ul>
          <span class="tag">{e(i["tag"])}</span>
          <span class="more">{e(i["more"])} →</span>
        </a>""")
    return f"""
    <section id="services" class="white">
      <div class="wrap">{head(s)}
        <div class="grid g4">{"".join(cards)}</div>
        <p class="center reveal"><a href="#pricing" class="btn btn-ghost">{e(s["all"])} →</a></p>
      </div>
    </section>"""


def who(n):
    w = n["who"]
    points = "".join(f"<li><b>{k + 1}</b><span>{e(p)}</span></li>" for k, p in enumerate(w["points"]))
    trades = "".join(f"<span>{e(t)}</span>" for t in w["trades"])
    return f"""
    <section id="who">
      <div class="wrap">
        <div class="sec-head sec-head--stack reveal">
          <div><span class="eyebrow">{e(w["eyebrow"])}</span><h2>{w["title"]}</h2></div>
        </div>
        <div class="who reveal">
          <div class="who__main">
            <div class="tabs" aria-hidden="true"><span class="on">🏠 {e(w["tab"])}</span></div>
            <h3>{e(w["subtitle"])}</h3>
            <p>{e(w["text"])}</p>
            <ol class="nums">{points}</ol>
            <a href="#book" class="btn btn-lime">{e(w["cta"])} →</a>
          </div>
          <div class="who__side">
            <h3>{e(w["trades_title"])}</h3>
            <div class="pills">{trades}</div>
            <p>{e(w["trades_note"])}</p>
          </div>
        </div>
      </div>
    </section>"""


def results(n):
    """Client results. Real cards come from results.items with "placeholder": false.
    The section always renders (the menu links to it): with no real results it shows
    what we report and the founding-client offer."""
    r = n.get("results", {})
    items = real(r.get("items"))
    cards = ""
    for c in items:
        plats = c.get("platform", [])
        plats = [plats] if isinstance(plats, str) else plats
        tags = "".join(f'<span class="tag tag--{e(t.lower())}">{e(t)}</span>' for t in plats)
        stats_ = "".join(f'<div><b>{e(x["value"])}</b><span>{e(x["label"])}</span></div>' for x in c.get("stats", [])[:3])
        shot = ""
        if c.get("screenshot"):
            shot = f'<figure class="res-shot"><img src="{e(c["screenshot"])}" alt="{e(c.get("screenshot_alt", "Ads Manager screenshot"))}" loading="lazy"></figure>'
        quote = ""
        if c.get("quote"):
            who_ = f'<cite>{e(c["quote_name"])}</cite>' if c.get("quote_name") else ""
            quote = f'<blockquote class="res-quote"><p>“{e(c["quote"])}”</p>{who_}</blockquote>'
        cards += f"""
        <article class="card res-card reveal">
          <div class="res-top">{tags}<span class="res-time">{e(c.get("timeframe", ""))}</span></div>
          <p class="res-client">{e(c["client"])}</p>
          <h3 class="res-head">{e(c["headline"])}</h3>
          <div class="res-stats">{stats_}</div>{shot}{quote}
        </article>"""
    grid = f'<div class="grid g3 res-grid">{cards}</div>' if cards else ""
    rep = r.get("report", {})
    rep_items = "".join(f'<li><i aria-hidden="true">{x["emoji"]}</i><b>{e(x["label"])}</b><span>{e(x["text"])}</span></li>' for x in rep.get("items", []))
    rep_html = f"""
        <div class="res-report reveal">
          <h3>{e(rep["title"])}</h3>
          <ul>{rep_items}</ul>
        </div>""" if rep_items else ""
    fo = r.get("founding", {})
    fo_html = ""
    if fo.get("show", True) and fo:
        fo_html = f"""
        <div class="res-founding reveal">
          <span class="res-founding__badge">{e(fo["badge"])}</span>
          <div>
            <h3>{fo["title"]}</h3>
            <p>{e(fo["text"])}</p>
          </div>
          <a href="#book" class="btn btn-ink btn-lg">{e(fo["button"])} →</a>
        </div>"""
    return f"""
    <section id="results">
      <div class="wrap">{head(r)}{grid}{rep_html}{fo_html}
      </div>
    </section>"""


def how(n):
    h = n["how"]
    steps = "".join(f"""
        <div class="tl-step reveal">
          <h3>{e(s["title"])}</h3>
          <p>{e(s["text"])}</p>
          <small>{e(s["when"])}</small>
        </div>""" for s in h["steps"])
    return f"""
    <section id="how" class="dark">
      <div class="wrap">{head(h)}
        <div class="tl">{steps}</div>
      </div>
    </section>"""


def reviews(n):
    r = n.get("reviews", {})
    items = real(r.get("items"))
    if not items:
        return ""
    cards = "".join(f"""
        <figure class="card rev reveal">
          <div class="stars" aria-label="5 out of 5 stars">★★★★★</div>
          <blockquote>“{e(t["quote"])}”</blockquote>
          <figcaption><b>{e(t["name"])}</b> · {e(t["role"])}</figcaption>
        </figure>""" for t in items)
    return f"""
    <section id="reviews" class="white">
      <div class="wrap">{head(r)}
        <div class="grid g3">{cards}</div>
      </div>
    </section>"""


def pricing(n):
    p = n["pricing"]
    plans = []
    for pl in p["plans"]:
        feats = "".join(f"<li>{e(f)}</li>" for f in pl["features"])
        featured = pl.get("featured")
        price_from = f'<small class="from">{e(pl["from"])}</small>' if pl.get("from") else ""
        period = f'<small>{e(pl["per"])}</small>' if pl.get("per") else (f'<small>/{e(pl["period"])}</small>' if pl.get("period") else "")
        terms = "".join(f"<li>{e(t)}</li>" for t in pl.get("terms", []))
        terms = f'<ul class="plan__terms">{terms}</ul>' if terms else ""
        plans.append(f"""
        <div class="plan{' plan--hot' if featured else ''} reveal">
          {f'<span class="plan__badge">{e(pl["badge"])}</span>' if pl.get("badge") else ''}
          <div class="plan__top"><span class="plan__ico">{pl["code"]}</span><span class="plan__kind">{e(pl["kind"])}</span></div>
          <h3>{e(pl["name"])}</h3>
          <p class="plan__desc">{e(pl["desc"])}</p>
          <div class="plan__price">{price_from}<b>{e(pl["price"])}</b>{period}</div>{terms}
          <p class="plan__budget">{e(pl["budget"])}</p>
          <ul class="ticks">{feats}</ul>
          <a href="#book" class="btn {'btn-lime' if featured else 'btn-ghost'} btn-block">{e(pl["cta"])}</a>
        </div>""")
    facts = "".join(f"<li>✓ {e(f)}</li>" for f in p["facts"])
    billing = "".join(f'<div class="bill reveal"><b>{k + 1}</b><h3>{e(b["title"])}</h3><p>{e(b["text"])}</p></div>' for k, b in enumerate(p["billing"]))
    return f"""
    <section id="pricing" class="white">
      <div class="wrap">{head(p)}
        <ul class="facts reveal">{facts}</ul>
        <div class="grid {'g2 plans--two' if len(p["plans"]) == 2 else 'g3'} plans">{"".join(plans)}</div>
        <p class="fine reveal">{e(p["note"])}</p>
        <div class="billing">
          <div class="billing__head reveal"><span class="eyebrow">{e(p["billing_eyebrow"])}</span><h3>{e(p["billing_title"])}</h3></div>
          <div class="grid g3">{billing}</div>
        </div>
      </div>
    </section>"""


def about(n):
    a = n["about"]
    paras = "".join(f"<p>{e(x)}</p>" for x in a["paragraphs"])
    values = "".join(f'<div class="val"><b>{v["emoji"]} {e(v["title"])}</b><span>{e(v["text"])}</span></div>' for v in a["values"])
    return f"""
    <section id="about">
      <div class="wrap about">
        <div class="about__card reveal" aria-hidden="true">
          <div class="about__badge">{SHIELD}</div>
          <p class="about__name">bastion <b>marketing</b></p>
          <ul>{"".join(f"<li>{e(t)}</li>" for t in a["card_lines"])}</ul>
        </div>
        <div class="reveal">
          <span class="eyebrow">{e(a["eyebrow"])}</span>
          <h2>{a["title"]}</h2>
          {paras}
          <div class="vals">{values}</div>
        </div>
      </div>
    </section>"""


def book(n, site):
    b = n["book"]
    cal = calendly_url(n)
    points = "".join(f"<li><span>✓</span>{e(p)}</li>" for p in b["points"])
    options = "".join(f"<option>{e(o)}</option>" for o in b["type_options"])
    form = f"""
          <form class="form" id="lead-form" data-endpoint="{e(site.get("form_endpoint", ""))}" novalidate>
            <input type="hidden" name="niche" value="{e(n["slug"])}">
            <div class="row2">
              <label>Your name<input type="text" name="name" autocomplete="name" required></label>
              <label>{e(b["business_label"])}<input type="text" name="business" autocomplete="organization" required></label>
            </div>
            <div class="row2">
              <label>Email<input type="email" name="email" autocomplete="email" required></label>
              <label>Phone<input type="tel" name="phone" autocomplete="tel" required></label>
            </div>
            <div class="row2">
              <label>{e(b["type_label"])}<select name="type" required><option value="">Choose one</option>{options}</select></label>
              <label>City / service area<input type="text" name="city" required></label>
            </div>
            <button type="submit" class="btn btn-ink btn-block">{e(b["button"])} →</button>
            <p class="form__fine">We'll only use your details to contact you about your call.</p>
            <div class="form__ok" id="form-success" hidden><b>🎉</b><h3>Thanks, we got it!</h3><p>We'll be in touch to book your call.</p></div>
          </form>"""
    right = (f"""
        <div class="audit-box reveal">
          <p class="audit-box__top">{e(b["box_label"])}</p>
          <div class="cal" id="calendly-inline" data-url="{e(cal)}"><p class="cal__loading">Loading available times…</p></div>
          <details class="alt"><summary>{e(b["alt_label"])}</summary>{form}</details>
        </div>""" if cal else f"""
        <div class="audit-box reveal">
          <p class="audit-box__top">{e(b["box_label_form"])}</p>{form}
        </div>""")
    return f"""
    <section id="book" class="dark">
      <div class="wrap audit">
        <div class="reveal">
          <span class="eyebrow">{e(b["eyebrow"])}</span>
          <h2>{b["title"]}</h2>
          <p class="lead">{e(b["text"])}</p>
          <ul class="checks">{points}</ul>
          <p class="hand hand--lime">{e(b["hand"])}</p>
        </div>{right}
      </div>
    </section>"""


def faq(n):
    f = n["faq"]
    qs = "".join(f"""
        <details class="fq reveal">
          <summary>{e(q["q"])}<span aria-hidden="true">+</span></summary>
          <p>{e(q["a"])}</p>
        </details>""" for q in f["items"])
    return f"""
    <section id="faq">
      <div class="wrap faq">
        <div class="faq__head reveal">
          <span class="eyebrow">{e(f["eyebrow"])}</span>
          <h2>{f["title"]}</h2>
          <p>{e(f["text"])}</p>
        </div>
        <div>{qs}</div>
      </div>
    </section>"""


def final(n, site):
    f = n["final"]
    phone = "" if site["phone"].startswith("(000)") else f'<a href="tel:{e(site["phone_link"])}">☎ {e(site["phone"])}</a>'
    steps = "".join(f"<li><b>{k + 1}</b>{e(s)}</li>" for k, s in enumerate(f["steps"]))
    return f"""
    <section id="contact">
      <div class="wrap">
        <div class="cta-box reveal">
          <div>
            <h2>{f["title"]}</h2>
            <p>{e(f["text"])}</p>
            <a href="#book" class="btn btn-ink btn-lg">{e(f["button"])} →</a>
            <p class="cta-box__contact"><a href="mailto:{e(site["email"])}">✉ {e(site["email"])}</a>{phone}</p>
          </div>
          <div class="cta-box__card">
            <h3>{e(f["card_title"])}</h3>
            <ol>{steps}</ol>
          </div>
        </div>
      </div>
    </section>"""


def footer(n, site):
    f = n["footer"]
    cols = "".join(f"""
      <div>
        <h4>{e(c["title"])}</h4>
        {"".join(f'<a href="{e(href)}">{e(label)}</a>' for label, href in c["links"])}
      </div>""" for c in f["columns"])
    phone = "" if site["phone"].startswith("(000)") else f'<a href="tel:{e(site["phone_link"])}">{e(site["phone"])}</a>'
    return f"""
  <footer class="ft">
    <div class="wrap ft-grid">
      <div>
        <a href="#top" class="logo logo--light" aria-label="Bastion Marketing home">{SHIELD}<span>bastion</span> <b>marketing</b></a>
        <p class="ft-about">{e(f["about"])}</p>
        <!-- Partner badges slot: add real certifications here once Bastion has them. -->
      </div>{cols}
      <div>
        <h4>Contact</h4>
        <a href="mailto:{e(site["email"])}">{e(site["email"])}</a>
        {phone}
        <a href="#book">{e(n["cta"])}</a>
      </div>
    </div>
    <div class="wrap ft-bottom">
      <p>© <span id="year"></span> {e(site["brand"])}. All rights reserved.<br><a href="#">Privacy</a> · <a href="#">Terms</a></p>
      <p>{e(f["tagline"])}</p>
    </div>
  </footer>
  <a href="#top" class="totop" aria-label="Back to top">↑</a>
  <div class="stickycta" id="stickycta" aria-hidden="true">
    <a href="#book" class="btn btn-lime btn-block btn-book" tabindex="-1"><span class="btn-book__ico" aria-hidden="true">📅</span>{e(n["cta"])} →</a>
    <span>{e(n["sticky_cta"]["note"])}</span>
  </div>"""


# ------------------------------------------------------------------ page

def render_page(n, site, canonical):
    cal = calendly_url(n)
    og = img(n["og_image"], 1200)
    body = "\n".join([
        hero(n), marquee(n), stats(n), problems(n), services(n), results(n),
        how(n), reviews(n), pricing(n), about(n), book(n, site), faq(n), final(n, site),
    ])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(n["title"])}</title>
  <meta name="description" content="{e(n["description"])}">
  <link rel="canonical" href="{canonical}">
  <meta property="og:title" content="{e(n["title"])}">
  <meta property="og:description" content="{e(n["description"])}">
  <meta property="og:image" content="{og}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Bastion Marketing">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#f7f5f0">
  <link rel="icon" href="{FAVICON}" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700;12..96,800&family=Inter:wght@400;500;600&family=Caveat:wght@600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/agency.css">
</head>
<body{f' data-calendly="{e(cal)}"' if cal else ""}>
{header(n)}
  <main>
{body}
  </main>
{footer(n, site)}
  <script src="assets/js/agency.js"></script>
</body>
</html>
"""
