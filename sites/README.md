# Bastion Marketing — niche landing pages

One landing page per industry, each at its own path (`/dental/`, `/roofing/`, ...), all built from the same template.

| Page | Live address (after deploy) | Local preview |
|---|---|---|
| Main page | www.bastionmarketing.co/ | http://localhost:5178/ |
| Dental | www.bastionmarketing.co/dental/ | http://localhost:5178/dental/ |
| Roofing | www.bastionmarketing.co/roofing/ | http://localhost:5178/roofing/ |
| Pest control | www.bastionmarketing.co/pest-control/ | http://localhost:5178/pest-control/ |
| Solar | www.bastionmarketing.co/solar/ | http://localhost:5178/solar/ |
| Med spa | www.bastionmarketing.co/medspa/ | http://localhost:5178/medspa/ |

Every page has the same sections: **slider (3 niche photos) → VSL → testimonials → pricing → booking form**.
The main page (`niches/root.json`, `"layout": "agency"`) is rendered by `agency.py`: hero → industries marquee → stats → problems → services → who we help → case studies → how it works → reviews → pricing → about → free audit (Calendly) → FAQ → final CTA. Stats, case studies and reviews items marked `"placeholder": true` are never shown; a section with no real items is hidden and dropped from the menu.

## Files

```
site.json            brand, domain, email, phone, form endpoint, list of pages
niches/<name>.json   all text, photos, video, testimonials and prices for one page
shared/              styles, scripts and logo used by every page
build.py             turns the JSON files into the finished pages
serve.py             local preview server for dist/
dist/                the finished sites (generated, don't edit by hand)
```

## Edit a page
1. Change the text in `niches/<name>.json` (or `site.json` for the domain and contact details).
2. Run `python3 build.py`.
3. Preview with `python3 serve.py` and open the addresses above.

## Before going live
- **Domain:** set `"domain"` in `site.json` to your real domain.
- **Videos:** put each VSL's embed link in `"vsl" → "embed"`, e.g. `https://www.youtube.com/embed/VIDEO_ID` or `https://player.vimeo.com/video/VIDEO_ID`. Until then the player shows "Video coming soon".
- **Testimonials:** the current ones are examples with an "Example" tag. Replace them with real client reviews and set `"example": false`. Don't publish made-up reviews as real.
- **Prices:** all prices are placeholders.
- **Form:** create a free form at formspree.io and put its URL in `"form_endpoint"` in `site.json`. Every submission includes which niche page it came from.
- **Photos:** loaded from Unsplash (free to use). To swap one, change the `"image"` URL in the niche file.

## Add a new niche
1. Copy `niches/roofing.json` to e.g. `niches/hvac.json`, change `"slug": "hvac"` and the content.
2. Add `"hvac"` to `"pages"` in `site.json`.
3. Run `python3 build.py`. It appears on `hvac.<domain>`, in the footers and in the industry grid.

## Deploy
`dist/` is a plain static site: the main page is `dist/index.html` and each landing page is `dist/<slug>/index.html`. All links are relative, so it works on any static host (Netlify, Cloudflare Pages, GitHub Pages, Vercel) at the domain root or in a sub-folder.

On Netlify or Cloudflare Pages, connect the GitHub repo with base directory `sites`, build command `python3 build.py` and publish directory `sites/dist`. Every push then redeploys automatically.

Links between pages adjust to whatever domain they're served from, so the same build works locally and live.
