"""Main-page ("agency") layout for Bastion Marketing.

Used when a page's JSON has "layout": "agency". Section order:
hero -> (partner slot) -> industries marquee -> stats -> problems -> services
-> who we help -> case studies -> how it works -> reviews -> pricing -> about
-> free audit (Calendly / form) -> FAQ -> final CTA -> footer.

Stats, case studies and reviews are layout only: items marked
"placeholder": true are never rendered, and a section with nothing real in it
is left out (and dropped from the menu).
"""
from build import e, icon, img, srcset, STAR, render_book


def real(items):
    return [i for i in items or [] if not i.get("placeholder")]


def hidden_anchors(n):
    """Menu anchors whose sections are empty and therefore not rendered."""
    out = set()
    for key in ("results", "reviews"):
        if not real(n.get(key, {}).get("items")):
            out.add(key)
    return out


def head(c, icon_name="sparkles", center=True):
    return f"""
        <div class="section__head reveal"{'' if center else ' style="text-align:left;margin-left:0"'}>
          <span class="eyebrow">{icon(icon_name)} {e(c["eyebrow"])}</span>
          <h2>{c["title"]}</h2>
          {f'<p>{e(c["text"])}</p>' if c.get("text") else ""}
        </div>"""


def hero(n):
    h = n["hero"]
    trust = "".join(f"<li>{icon('check-circle-2')} {e(t)}</li>" for t in h["trust"])
    chips = "".join(f'<span class="hero__chip">{icon(c["icon"])} {e(c["text"])}</span>' for c in h["chips"])
    return f"""
    <section class="hero" aria-label="Introduction">
      <div class="container hero__grid">
        <div class="hero__copy">
          <span class="eyebrow">{icon("target")} {e(h["eyebrow"])}</span>
          <h1 class="hero__title">{h["title"]}</h1>
          <p class="hero__sub">{e(h["text"])}</p>
          <div class="hero__ctas">
            <a href="#book" class="btn btn--primary btn--lg btn--book">{e(n["cta"])} {icon("arrow-right")}</a>
            <a href="{e(h["cta2_href"])}" class="btn btn--ghost btn--lg btn--outline">{e(h["cta2"])}</a>
          </div>
          <p class="hero__micro">{icon("clock")} {e(h["micro"])}</p>
          <ul class="hero__trust">{trust}</ul>
        </div>
        <div class="hero__visual">
          <img src="{img(h["image"], 1200)}" srcset="{srcset(h["image"])}" sizes="(max-width: 900px) 100vw, 46vw" alt="{e(h["image_alt"])}" fetchpriority="high">
          <div class="hero__chips">{chips}</div>
        </div>
      </div>
    </section>
    <!-- Partner badges: add only real ones (e.g. Google Partner, Meta Business Partner) once Bastion has them.
    <div class="partners"><div class="container"><span>Certified partners</span> ... </div></div>
    -->"""


def marquee(n):
    m = n.get("industries_marquee")
    if not m:
        return ""
    row = "".join(f"<span>{e(x)}</span><i aria-hidden=\"true\">✦</i>" for x in m["items"])
    return f"""
    <div class="marquee" aria-label="{e(m["label"])}">
      <div class="marquee__track" aria-hidden="true">{row}{row}</div>
      <p class="sr-only">{e(m["label"])}: {e(", ".join(m["items"]))}</p>
    </div>"""


def stats(n):
    items = real(n.get("stats", {}).get("items"))
    if not items:
        return ""
    cells = "".join(f'<div class="stat"><b>{e(s["value"])}</b><span>{e(s["label"])}</span></div>' for s in items)
    return f"""
    <section class="stats-wrap"><div class="container"><div class="stats reveal">{cells}</div></div></section>"""


def problems(n):
    p = n["problems"]
    cards = "".join(f"""
          <article class="card reveal">
            <span class="problem__icon">{icon(i["icon"])}</span>
            <h3>{e(i["title"])}</h3>
            <p>{e(i["text"])}</p>
          </article>""" for i in p["items"])
    return f"""
    <section class="section" id="problems">
      <div class="container">{head(p, "alert-triangle")}
        <div class="cards">{cards}</div>
        <p class="section__after reveal">{e(p["after"])} {icon("arrow-down")}</p>
      </div>
    </section>"""


def services(n):
    s = n["services"]
    cards = []
    for i in s["items"]:
        bullets = "".join(f"<li>{icon('check')} {e(b)}</li>" for b in i["bullets"])
        cards.append(f"""
          <article class="svc reveal">
            <span class="problem__icon">{icon(i["icon"])}</span>
            <h3>{e(i["title"])}</h3>
            <p>{e(i["text"])}</p>
            <ul>{bullets}</ul>
            <span class="svc__tag">{e(i["tag"])}</span>
          </article>""")
    return f"""
    <section class="section section--alt" id="services">
      <div class="container">{head(s, "layers")}
        <div class="svcs">{"".join(cards)}</div>
      </div>
    </section>"""


def who(n):
    w = n["who"]
    points = "".join(f"<li><b>{k + 1}</b><span>{e(p)}</span></li>" for k, p in enumerate(w["points"]))
    trades = "".join(f"<span>{e(t)}</span>" for t in w["trades"])
    return f"""
    <section class="section" id="who">
      <div class="container who">
        <div class="who__copy reveal">
          <span class="eyebrow">{icon("users")} {e(w["eyebrow"])}</span>
          <h2>{w["title"]}</h2>
          <p>{e(w["text"])}</p>
          <ol class="who__points">{points}</ol>
          <a href="#book" class="btn btn--primary btn--lg btn--book">{e(w["cta"])} {icon("arrow-right")}</a>
        </div>
        <div class="who__card reveal">
          <h3>{e(w["trades_title"])}</h3>
          <div class="who__trades">{trades}</div>
          <p>{e(w["trades_note"])}</p>
        </div>
      </div>
    </section>"""


def results(n):
    r = n.get("results", {})
    items = real(r.get("items"))
    if not items:
        return ""
    cards = "".join(f"""
          <article class="case reveal">
            <span class="case__tag">{e(c["tag"])}</span>
            <h3>{e(c["client"])}</h3>
            <ul>{"".join(f"<li>{e(m)}</li>" for m in c["metrics"])}</ul>
          </article>""" for c in items)
    return f"""
    <section class="section section--alt" id="results">
      <div class="container">{head(r, "bar-chart-3")}
        <div class="cases">{cards}</div>
      </div>
    </section>"""


def how(n):
    h = n["how"]
    steps = "".join(f"""
          <li class="step reveal">
            <span class="step__num">{k + 1:02d}</span>
            <h3>{e(s["title"])}</h3>
            <p>{e(s["text"])}</p>
            <span class="step__when">{icon("calendar")} {e(s["when"])}</span>
          </li>""" for k, s in enumerate(h["steps"]))
    return f"""
    <section class="section section--alt" id="how">
      <div class="container">{head(h, "route")}
        <ol class="steps">{steps}</ol>
      </div>
    </section>"""


def reviews(n):
    r = n.get("reviews", {})
    items = real(r.get("items"))
    if not items:
        return ""
    cards = "".join(f"""
          <figure class="review reveal">
            <div class="review__stars" aria-label="5 out of 5 stars">{STAR * 5}</div>
            <blockquote>“{e(t["quote"])}”</blockquote>
            <figcaption class="review__who"><span><strong>{e(t["name"])}</strong><small>{e(t["role"])}</small></span></figcaption>
          </figure>""" for t in items)
    return f"""
    <section class="section" id="reviews">
      <div class="container">{head(r, "star")}
        <div class="reviews">{cards}</div>
      </div>
    </section>"""


def pricing(n):
    p = n["pricing"]
    plans = []
    for pl in p["plans"]:
        feats = "".join(f"<li>{icon('check')} {e(f)}</li>" for f in pl["features"])
        featured = pl.get("featured")
        plans.append(f"""
          <div class="plan{' plan--featured' if featured else ''} reveal">
            {f'<span class="plan__badge">{e(pl["badge"])}</span>' if pl.get("badge") else ''}
            <span class="plan__kind">{e(pl["kind"])}</span>
            <h3>{e(pl["name"])}</h3>
            <p class="plan__desc">{e(pl["desc"])}</p>
            <p class="plan__price">{f'<small>{e(pl["from"])}</small> ' if pl.get("from") else ''}<span>{e(pl["price"])}</span>{('/' + e(pl["period"])) if pl.get("period") else ''}</p>
            <p class="plan__budget">{e(pl["budget"])}</p>
            <ul>{feats}</ul>
            <a href="#book" class="btn {'btn--primary' if featured else 'btn--ghost'} btn--block">{e(pl["cta"])}</a>
          </div>""")
    billing = "".join(f"<li><b>{k + 1}</b><div><strong>{e(b['title'])}</strong><span>{e(b['text'])}</span></div></li>" for k, b in enumerate(p["billing"]))
    return f"""
    <section class="section" id="pricing">
      <div class="container">{head(p, "tag")}
        <ul class="pricing__facts reveal">{"".join(f"<li>{icon('check-circle-2')} {e(f)}</li>" for f in p["facts"])}</ul>
        <div class="plans plans--six">{"".join(plans)}</div>
        <p class="plans__note">{e(p["note"])}</p>
        <ol class="billing reveal">{billing}</ol>
      </div>
    </section>"""


def about(n):
    a = n["about"]
    paras = "".join(f"<p>{e(x)}</p>" for x in a["paragraphs"])
    values = "".join(f'<li><strong>{icon(v["icon"])} {e(v["title"])}</strong><span>{e(v["text"])}</span></li>' for v in a["values"])
    return f"""
    <section class="section section--alt" id="about">
      <div class="container about">
        <div class="about__copy reveal">
          <span class="eyebrow">{icon("building-2")} {e(a["eyebrow"])}</span>
          <h2>{a["title"]}</h2>
          {paras}
        </div>
        <ul class="about__values reveal">{values}</ul>
      </div>
    </section>"""


def faq(n):
    f = n["faq"]
    qs = "".join(f"""
            <details class="faq__item">
              <summary>{e(q["q"])}<span class="faq__toggle" aria-hidden="true">{icon("plus")}</span></summary>
              <div class="faq__answer"><p>{e(q["a"])}</p></div>
            </details>""" for q in f["items"])
    return f"""
    <section class="section" id="faq">
      <div class="container">{head(f, "message-circle-question")}
        <div class="faq faq--single"><div class="faq__group reveal">{qs}</div></div>
      </div>
    </section>"""


def final(n, site):
    f = n["final"]
    phone = "" if site["phone"].startswith("(000)") else f'<a href="tel:{e(site["phone_link"])}">{icon("phone")} {e(site["phone"])}</a>'
    return f"""
    <section class="band" aria-label="Book a call">
      <div class="container">
        <div class="band__card reveal">
          <div class="band__copy">
            <h2>{f["title"]}</h2>
            <p>{e(f["text"])}</p>
            <ul class="band__points band__contact"><li><a href="mailto:{e(site["email"])}">{icon("mail")} {e(site["email"])}</a></li>{f'<li>{phone}</li>' if phone else ''}</ul>
          </div>
          <a href="#book" class="btn btn--primary btn--lg btn--book band__btn">{icon("calendar-check")} {e(f["button"])}</a>
        </div>
      </div>
    </section>"""


def render_main(n, site):
    return "\n".join([
        hero(n), marquee(n), stats(n), problems(n), services(n), who(n), results(n),
        how(n), reviews(n), pricing(n), about(n), render_book(n, site), faq(n), final(n, site),
    ])


def render_footer(n, site):
    f = n["footer"]
    cols = "".join(f"""
      <div>
        <h4>{e(c["title"])}</h4>
        {"".join(f'<a href="{e(href)}">{e(label)}</a>' for label, href in c["links"])}
      </div>""" for c in f["columns"])
    phone = "" if site["phone"].startswith("(000)") else f'<a href="tel:{e(site["phone_link"])}">{e(site["phone"])}</a>'
    return f"""
  <footer class="footer">
    <div class="container footer__grid footer__grid--4">
      <div>
        <a href="#top" class="logo" aria-label="{e(site["brand"])} home"><img src="assets/img/logo.svg" alt="Bastion Marketing" width="214" height="26"></a>
        <p class="footer__about">{e(f["about"])}</p>
      </div>{cols}
      <div>
        <h4>Contact</h4>
        <a href="mailto:{e(site["email"])}">{e(site["email"])}</a>
        {phone}
        <a href="#book">{e(n["cta"])}</a>
      </div>
    </div>
    <!-- Partner badges slot: add real certifications here once Bastion has them. -->
    <div class="container footer__bottom">
      <p>© <span id="year"></span> {e(site["brand"])}. All rights reserved.</p>
      <p><a href="#">Privacy</a> · <a href="#">Terms</a></p>
    </div>
  </footer>"""
