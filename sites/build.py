#!/usr/bin/env python3
"""Build every Bastion Marketing landing page.

Reads   site.json            (brand, domain, contact details, form endpoint)
        niches/<slug>.json   (one file per landing page)
Writes  dist/index.html      (main page, served at /)
        dist/<slug>/         (one self-contained folder per landing page, served at /<slug>/)

Usage:  python3 build.py
"""
import json
import shutil
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
SHARED = ROOT / "shared"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def e(text):
    """Escape plain text."""
    return escape(str(text), quote=True)


def img(src, w):
    if "images.unsplash.com" in src:
        return f"{src}?auto=format&fit=crop&w={w}&q=72"
    return src


def srcset(src):
    if "images.unsplash.com" not in src:
        return ""
    return ", ".join(f"{img(src, w)} {w}w" for w in (640, 1080, 1600, 2200))


def icon(name):
    return f'<i data-lucide="{name}"></i>'


STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6L2.5 9.4l6.6-.8z"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5v15l13-7.5z"/></svg>'


def calendly_url(n):
    """The page's Calendly link, or "" while it is unset or still the placeholder."""
    url = n.get("calendly_url", "").strip()
    if not url.startswith("https://calendly.com/") or "YOUR-LINK" in url:
        return ""
    return url


def page_path(slug):
    """Where a page lives: the main page at /, every niche at /<slug>/."""
    return "" if slug == "root" else f"{slug}/"


def site_link(slug, current):
    """Relative link from page `current` to page `slug` (works on any host or sub-folder)."""
    up = "" if current == "root" else "../"
    return (up + page_path(slug)) or "./"


def canonical_url(slug, site):
    return f'https://{site["domain"]}/{page_path(slug)}'


# ---------------------------------------------------------------- sections

def render_topbar(n):
    t = n["topbar"]
    return f"""
  <div class="topbar">
    <div class="container topbar__inner">
      <span class="topbar__dot" aria-hidden="true"></span>
      <p>{t["text"]}</p>
      <a href="#book" class="topbar__link">{e(t["link"])} {icon("arrow-right")}</a>
    </div>
  </div>"""


def render_header(n, site):
    show = n["slug"] != "root" or n.get("show_label")
    niche = f'<span class="logo__niche">{e(n["label"])}</span>' if show else ""
    links = [
        ("industries", "Industries", n.get("industries")),
        ("problems", "Problems we solve", n.get("problems")),
        ("video", "Video", True),
        ("results", "Results", publishable_reviews(n)),
        ("pricing", "Pricing", True),
        ("faq", "FAQ", n.get("faq")),
    ]
    if n.get("nav"):  # a page can list its own menu: [["anchor", "Label"], ...]
        skip = set()
        if n.get("layout") == "agency":
            import agency
            skip = agency.hidden_anchors(n)
        links = [(a, label, a not in skip) for a, label in n["nav"]]
    nav = "\n        ".join(f'<a href="#{a}">{label}</a>' for a, label, on in links if on)
    return f"""
  <header class="header" id="top">
    <div class="container header__inner">
      <a href="#top" class="logo" aria-label="{e(site["brand"])} home">
        <img src="assets/img/logo.svg" alt="Bastion Marketing" width="214" height="26">
        {niche}
      </a>
      <nav class="nav" id="nav" aria-label="Main">
        {nav}
        <a href="#book" class="btn btn--primary btn--book nav__cta">{icon("calendar-check")} {e(n["cta"])}</a>
      </nav>
      <a href="#book" class="btn btn--primary btn--book header__cta">{icon("calendar-check")} {e(n["cta"])}</a>
      <button class="burger" id="burger" aria-label="Open menu" aria-expanded="false" aria-controls="nav">
        <span></span><span></span><span></span>
      </button>
    </div>
  </header>"""


def render_slider(n):
    slides, dots = [], []
    total = len(n["slides"])
    for i, s in enumerate(n["slides"]):
        tag = "h1" if i == 0 else "h2"
        loading = 'fetchpriority="high"' if i == 0 else 'loading="lazy"'
        slides.append(f"""
      <div class="slide{' is-active' if i == 0 else ''}" role="group" aria-roledescription="slide" aria-label="{i + 1} of {total}">
        <div class="slide__media"><img class="slide__img" src="{img(s["image"], 1600)}" srcset="{srcset(s["image"])}" sizes="(max-width: 640px) 100vw, 64vw" alt="{e(s["alt"])}" style="object-position:{s.get("position", "center")}" {loading}></div>
        <div class="container slide__content">
          <span class="eyebrow">{icon(s.get("icon", "sparkles"))} {e(s["eyebrow"])}</span>
          <{tag} class="slide__title">{s["title"]}</{tag}>
          <p class="slide__sub">{e(s["text"])}</p>
          <div class="slide__ctas">
            <a href="#book" class="btn btn--primary btn--lg btn--book">{e(s.get("cta", n["cta"]))} {icon("arrow-right")}</a>
            <a href="#video" class="btn btn--ghost btn--lg">{icon("play-circle")} Watch the video</a>
          </div>
        </div>
      </div>""")
        dots.append(f'<button class="slider__dot{" is-active" if i == 0 else ""}" aria-label="Go to slide {i + 1}"></button>')
    checks = "".join(f"<li>{icon('check-circle-2')} {e(c)}</li>" for c in n["checks"])
    return f"""
    <section class="slider" aria-roledescription="carousel" aria-label="{e(n["label"])} highlights" tabindex="-1">
      {"".join(slides)}
      <div class="slider__ui">
        <div class="container">
          <div class="slider__dots">{"".join(dots)}</div>
          <span class="slider__count"><b>01</b> / {total:02d}</span>
          <div class="slider__arrows">
            <button class="slider__arrow slider__prev" aria-label="Previous slide">{icon("arrow-left")}</button>
            <button class="slider__arrow slider__next" aria-label="Next slide">{icon("arrow-right")}</button>
          </div>
        </div>
      </div>
    </section>
    <div class="checks"><div class="container"><ul>{checks}</ul></div></div>"""


def render_industries(n, niches, site):
    if not n.get("industries"):
        return ""
    cards = []
    for other in niches:
        if other["slug"] == "root":
            continue
        s = other["slides"][0]
        cards.append(f"""
          <a class="industry reveal" data-niche="{other["slug"]}" href="{site_link(other["slug"], "root")}">
            <img src="{img(s["image"], 700)}" alt="{e(s["alt"])}" loading="lazy">
            <h3>{e(other["label"])}</h3>
            <span>See how we help {icon("arrow-up-right")}</span>
          </a>""")
    head = n["industries"]
    return f"""
    <section class="section" id="industries">
      <div class="container">
        <div class="section__head reveal">
          <span class="eyebrow">{e(head["eyebrow"])}</span>
          <h2>{e(head["title"])}</h2>
          <p>{e(head["text"])}</p>
        </div>
        <div class="industries">{"".join(cards)}</div>
      </div>
    </section>"""


def render_vsl(n):
    v = n["vsl"]
    poster = v.get("poster") or n["slides"][0]["image"]
    points = "".join(f"<li><b>{i + 1}</b><span>{e(p)}</span></li>" for i, p in enumerate(v["points"]))
    alt = "section--alt" if not n.get("industries") else "section--alt"
    return f"""
    <section class="section {alt}" id="video">
      <div class="container">
        <div class="section__head reveal">
          <span class="eyebrow">{icon("play-circle")} {e(v["eyebrow"])}</span>
          <h2>{e(v["title"])}</h2>
          <p>{e(v["text"])}</p>
        </div>
        <div class="vsl reveal">
          <div class="vsl__player" data-embed="{e(v.get("embed", ""))}">
            <button class="vsl__poster" aria-label="Play video: {e(v["video_title"])}">
              <img src="{img(poster, 1600)}" alt="" loading="lazy">
              <span class="vsl__play">{PLAY}</span>
              <span class="vsl__meta"><strong>{e(v["video_title"])}</strong><span class="vsl__chip">{icon("clock")} {e(v["duration"])}</span></span>
            </button>
            <span class="vsl__soon" role="status">Video coming soon</span>
          </div>
          <ul class="vsl__points">{points}</ul>
          <div class="vsl__cta"><a href="#book" class="btn btn--primary btn--lg">{e(n["cta"])} {icon("arrow-right")}</a></div>
        </div>
      </div>
    </section>"""


def initials(name):
    parts = [p for p in name.replace(",", " ").split() if p[:1].isalpha()]
    return "".join(p[0] for p in parts[:2]).upper() or "★"


def publishable_reviews(n):
    """Testimonials that may go live. Items marked "placeholder" are never rendered."""
    return [t for t in n.get("reviews", {}).get("items", []) if not t.get("placeholder")]


def render_reviews(n):
    r = n["reviews"]
    items = publishable_reviews(n)
    if not items:
        return ""
    cards = []
    for t in items:
        example = '<span class="review__example">Example</span>' if t.get("example") else ""
        cards.append(f"""
          <figure class="review reveal">
            {example}
            <div class="review__stars" aria-label="5 out of 5 stars">{STAR * 5}</div>
            <span class="review__result">{e(t["result"])}</span>
            <blockquote>“{e(t["quote"])}”</blockquote>
            <figcaption class="review__who">
              <span class="review__avatar" aria-hidden="true">{initials(t["name"])}</span>
              <span><strong>{e(t["name"])}</strong><small>{e(t["role"])}</small></span>
            </figcaption>
          </figure>""")
    return f"""
    <section class="section" id="results">
      <div class="container">
        <div class="section__head reveal">
          <span class="eyebrow">{icon("star")} {e(r["eyebrow"])}</span>
          <h2>{e(r["title"])}</h2>
          <p>{e(r["text"])}</p>
        </div>
        <div class="reviews">{"".join(cards)}</div>
      </div>
    </section>"""


def render_problems(n):
    p = n.get("problems")
    if not p:
        return ""
    cards = []
    for item in p["items"]:
        cards.append(f"""
          <article class="problem reveal">
            <span class="problem__icon">{icon(item.get("icon", "alert-triangle"))}</span>
            <h3>{e(item["title"])}</h3>
            <p class="problem__pain">{e(item["pain"])}</p>
            <p class="problem__fix"><b>What we do</b>{e(item["fix"])}</p>
          </article>""")
    return f"""
    <section class="section" id="problems">
      <div class="container">
        <div class="section__head reveal">
          <span class="eyebrow">{icon("wrench")} {e(p["eyebrow"])}</span>
          <h2>{p["title"]}</h2>
          <p>{e(p["text"])}</p>
        </div>
        <div class="problems">{"".join(cards)}</div>
        {"" if n.get("bands", {}).get("problems") else f'<div class="vsl__cta"><a href="#book" class="btn btn--primary btn--lg">{e(n["cta"])} {icon("arrow-right")}</a></div>'}
      </div>
    </section>{render_band(n, "problems")}"""


def render_cards(n, key, alt=False):
    """A titled grid of icon cards (used for "What we run" and "Why HVAC only")."""
    c = n.get(key)
    if not c:
        return ""
    cards = "".join(f"""
          <article class="card reveal">
            <span class="problem__icon">{icon(item.get("icon", "check"))}</span>
            <h3>{e(item["title"])}</h3>
            <p>{e(item["text"])}</p>
          </article>""" for item in c["items"])
    return f"""
    <section class="section{' section--alt' if alt else ''}" id="{key}">
      <div class="container">
        <div class="section__head reveal">
          <span class="eyebrow">{icon("sparkles")} {e(c["eyebrow"])}</span>
          <h2>{c["title"]}</h2>
          <p>{e(c["text"])}</p>
        </div>
        <div class="cards">{cards}</div>
      </div>
    </section>"""


def render_band(n, key):
    """A booking call-to-action band, placed after a section."""
    b = n.get("bands", {}).get(key)
    if not b:
        return ""
    points = "".join(f"<li>{icon('check')} {e(p)}</li>" for p in b.get("points", []))
    return f"""
    <section class="band" aria-label="Book a call">
      <div class="container">
        <div class="band__card reveal">
          <div class="band__copy">
            <h2>{b["title"]}</h2>
            <p>{e(b["text"])}</p>
            <ul class="band__points">{points}</ul>
          </div>
          <a href="#book" class="btn btn--primary btn--lg btn--book band__btn">{icon("calendar-check")} {e(b.get("button", n["cta"]))}</a>
        </div>
      </div>
    </section>"""


def render_sticky(n):
    s = n.get("sticky_cta")
    if not s:
        return ""
    return f"""
  <div class="stickycta" id="stickycta" aria-hidden="true">
    <a href="#book" class="btn btn--primary btn--lg btn--block btn--book" tabindex="-1">{icon("calendar-check")} {e(s.get("button", n["cta"]))}</a>
    <span>{e(s["note"])}</span>
  </div>"""


def render_faq(n):
    f = n.get("faq")
    if not f:
        return ""
    groups = []
    for g in f["groups"]:
        qs = "".join(f"""
            <details class="faq__item">
              <summary>{e(q["q"])}<span class="faq__toggle" aria-hidden="true">{icon("plus")}</span></summary>
              <div class="faq__answer"><p>{e(q["a"])}</p></div>
            </details>""" for q in g["items"])
        groups.append(f"""
          <div class="faq__group reveal">
            <h3 class="faq__title">{e(g["title"])}</h3>
            {qs}
          </div>""")
    return f"""
    <section class="section section--alt" id="faq">
      <div class="container">
        <div class="section__head reveal">
          <span class="eyebrow">{icon("message-circle-question")} {e(f["eyebrow"])}</span>
          <h2>{f["title"]}</h2>
          <p>{e(f["text"])}</p>
        </div>
        <div class="faq">{"".join(groups)}</div>
        {"" if n.get("bands", {}).get("faq") else f'<div class="vsl__cta"><a href="#book" class="btn btn--primary btn--lg">{e(n["cta"])} {icon("arrow-right")}</a></div>'}
      </div>
    </section>{render_band(n, "faq")}"""


def render_pricing(n):
    p = n["pricing"]
    plans = []
    for plan in p["plans"]:
        featured = plan.get("featured")
        feats = "".join(f"<li>{icon('check')} {e(f)}</li>" for f in plan["features"])
        period = f'/{e(plan["period"])}' if plan.get("period") else ""
        plans.append(f"""
          <div class="plan{' plan--featured' if featured else ''} reveal">
            {'<span class="plan__badge">Most popular</span>' if featured else ''}
            <h3>{e(plan["name"])}</h3>
            <p class="plan__desc">{e(plan["desc"])}</p>
            <p class="plan__price"><span>{e(plan["price"])}</span>{period}</p>
            <ul>{feats}</ul>
            <a href="#book" class="btn {'btn--primary' if featured else 'btn--ghost'} btn--block">{e(plan["cta"])}</a>
          </div>""")
    return f"""
    <section class="section section--alt" id="pricing">
      <div class="container">
        <div class="section__head reveal">
          <span class="eyebrow">{icon("tag")} Pricing</span>
          <h2>{e(p["title"])}</h2>
          <p>{e(p["text"])}</p>
        </div>
        <div class="plans">{"".join(plans)}</div>
        <p class="plans__note">{e(p["note"])}</p>
      </div>
    </section>"""


def render_book(n, site):
    b = n["book"]
    cal = calendly_url(n)
    points = "".join(f"<li>{icon('check-circle-2')} {e(p)}</li>" for p in b["points"])
    options = "".join(f"<option>{e(o)}</option>" for o in b["type_options"])
    return f"""
    <section class="section" id="book">
      <div class="container book">
        <div class="book__copy reveal">
          <span class="eyebrow">{icon("calendar-check")} {e(b["eyebrow"])}</span>
          <h2>{e(b["title"])}</h2>
          <p>{e(b["text"])}</p>
          <ul class="book__list">{points}</ul>
        </div>
        {f'<div class="book__right reveal"><div class="book__cal" id="calendly-inline" data-url="{e(cal)}"><p class="book__cal-loading">Loading available times…</p></div><details class="book__alt"><summary>{e(b.get("alt_label", "Prefer we call you? Leave your details"))}</summary>' if cal else ""}
        <form class="form{"" if cal else " reveal"}" id="lead-form" data-endpoint="{e(site.get("form_endpoint", ""))}" novalidate>
          <input type="hidden" name="niche" value="{e(n["slug"])}">
          <div class="form__row">
            <label>Your name<input type="text" name="name" autocomplete="name" required></label>
            <label>{e(b["business_label"])}<input type="text" name="business" autocomplete="organization" required></label>
          </div>
          <div class="form__row">
            <label>Email<input type="email" name="email" autocomplete="email" required></label>
            <label>Phone<input type="tel" name="phone" autocomplete="tel" required></label>
          </div>
          <div class="form__row">
            <label>{e(b["type_label"])}
              <select name="type" required><option value="">Choose one</option>{options}</select>
            </label>
            <label>City / service area<input type="text" name="city" required></label>
          </div>
          <button type="submit" class="btn btn--primary btn--lg btn--block">{e(b["button"])} {icon("arrow-right")}</button>
          <p class="form__fine">We'll only use your details to contact you about your growth plan.</p>
          <div class="form__success" id="form-success" hidden>
            {icon("party-popper")}
            <h3>Thanks, we got it!</h3>
            <p>We'll check availability in your area and get back to you within one business day.</p>
          </div>
        </form>
        {"</details></div>" if cal else ""}
      </div>
    </section>"""


def render_footer(n, niches, site):
    links = []
    for other in niches:
        label = other["label"]
        current = ' aria-current="page"' if other["slug"] == n["slug"] else ""
        links.append(f'<a href="{site_link(other["slug"], n["slug"])}"{current}>{e(label)}</a>')
    return f"""
  <footer class="footer">
    <div class="container footer__grid">
      <div>
        <a href="#top" class="logo" aria-label="{e(site["brand"])} home"><img src="assets/img/logo.svg" alt="Bastion Marketing" width="214" height="26"></a>
        <p class="footer__about">{e(n["footer_about"])}</p>
      </div>
      {"" if n.get("hide_industries") else f'<div><h4>Industries</h4>{"".join(links)}</div>'}
      <div>
        <h4>Contact</h4>
        <a href="mailto:{e(site["email"])}">{e(site["email"])}</a>
        <a href="tel:{e(site["phone_link"])}">{e(site["phone"])}</a>
        <a href="#book">{e(n["cta"])}</a>
      </div>
    </div>
    <div class="container footer__bottom">
      <p>© <span id="year"></span> {e(site["brand"])}. All rights reserved.</p>
      <p><a href="#">Privacy</a> · <a href="#">Terms</a></p>
    </div>
  </footer>"""


def render_page(n, niches, site):
    canonical = canonical_url(n["slug"], site)
    og = img(n["hero"]["image"] if n.get("hero") else n["slides"][0]["image"], 1200)
    return f"""<!DOCTYPE html>
<html lang="en" data-niche="{n["slug"]}">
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
  <meta name="theme-color" content="#ffffff">
  <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://images.unsplash.com">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Geist:wght@300;400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/site.css">
</head>
<body data-niche="{n["slug"]}"{' data-layout="agency"' if n.get("layout") == "agency" else ""}{f' data-calendly="{e(calendly_url(n))}"' if calendly_url(n) else ""}>
{render_header(n, site)}
  <main>
{render_agency(n, site) if n.get("layout") == "agency" else render_niche_main(n, niches, site)}
  </main>
{render_agency_footer(n, site) if n.get("layout") == "agency" else render_footer(n, niches, site)}
{render_sticky(n)}
  <script src="https://unpkg.com/lucide@0.469.0/dist/umd/lucide.min.js"></script>
  <script src="assets/js/site.js"></script>
</body>
</html>
"""


def render_agency(n, site):
    import agency
    return agency.render_main(n, site)


def render_agency_footer(n, site):
    import agency
    return agency.render_footer(n, site)


def render_niche_main(n, niches, site):
    return f"""
{render_slider(n)}
{render_industries(n, niches, site)}
{render_cards(n, "services")}
{render_problems(n)}
{render_cards(n, "why", alt=True)}
{render_vsl(n)}
{render_reviews(n)}
{render_pricing(n)}
{render_faq(n)}
{render_book(n, site)}"""


# Brand colours per page: (dark shade, main colour, second colour).
# Keep in step with the [data-niche] colours in shared/css/site.css.
COLOURS = {
    "root":         ("#4f46e5", "#6366f1", "#a855f7"),
    "dental":       ("#0369a1", "#0ea5e9", "#14b8a6"),
    "roofing":      ("#c2410c", "#f97316", "#ef4444"),
    "pest-control": ("#15803d", "#22c55e", "#84cc16"),
    "solar":        ("#b45309", "#f59e0b", "#f97316"),
    "medspa":       ("#be185d", "#ec4899", "#a855f7"),
}


def tint_logos(slug, img_dir):
    """Recolour the shield in the logo and favicon to the page's colours."""
    ink, main_c, second = COLOURS.get(slug, COLOURS["root"])
    grad = (f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="{main_c}"/><stop offset="1" stop-color="{second}"/></linearGradient></defs>')
    logo = (img_dir / "logo.svg").read_text(encoding="utf-8")
    logo = logo.replace('fill="#09090b"/>', f'fill="{ink}"/>', 1).replace('fill="#a1a1aa"', 'fill="url(#g)"', 1)
    logo = logo.replace("<!-- Split shield -->", grad, 1)
    (img_dir / "logo.svg").write_text(logo, encoding="utf-8")
    fav = (img_dir / "favicon.svg").read_text(encoding="utf-8")
    fav = fav.replace('fill="#a1a1aa"', 'fill="url(#g)"', 1)
    fav = fav.replace("<rect", grad + "\n  <rect", 1)
    (img_dir / "favicon.svg").write_text(fav, encoding="utf-8")


def main():
    site = load(ROOT / "site.json")
    niches = [load(ROOT / "niches" / f"{slug}.json") for slug in site["pages"]]

    if DIST.exists():
        shutil.rmtree(DIST)
    for n in niches:
        out = DIST / page_path(n["slug"])
        shutil.copytree(SHARED, out / "assets")
        tint_logos(n["slug"], out / "assets" / "img")
        (out / "index.html").write_text(render_page(n, niches, site), encoding="utf-8")
        print(f"  built dist/{page_path(n['slug'])}index.html")

    print(f"Done: {len(niches)} pages in {DIST.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
