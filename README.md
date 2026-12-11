# Bastion Marketing — niche landing pages

One landing page per industry, each on its own subdomain, all built from the same template.

| Page | Live address (after deploy) | Local preview |
|---|---|---|
| Universal | bastionmarketing.com | http://localhost:5178 |
| Dental | dental.bastionmarketing.com | http://dental.localhost:5178 |
| Roofing | roofing.bastionmarketing.com | http://roofing.localhost:5178 |
| Pest control | pest-control.bastionmarketing.com | http://pest-control.localhost:5178 |
| Solar | solar.bastionmarketing.com | http://solar.localhost:5178 |
| Med spa | medspa.bastionmarketing.com | http://medspa.localhost:5178 |

Every page has the same sections: **slider (3 niche photos) → VSL → testimonials → pricing → booking form**.
The universal page also has an "Pick your industry" grid linking to each subdomain.

## Files

```
site.json            brand, domain, email, phone, form endpoint, list of pages
niches/<name>.json   all text, photos, video, testimonials and prices for one page
shared/              styles, scripts and logo used by every page
build.py             turns the JSON files into the finished pages
serve.py             local preview with real subdomains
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
**Option A — one Netlify site (easiest):** deploy the whole `dist/` folder as one Netlify site, add your domain and each subdomain (`dental.yourdomain.com`, ...) under Domain management. The generated `dist/_redirects` file sends each subdomain to its own folder.

**Option B — one site per subdomain:** on Netlify, Vercel or Cloudflare Pages, create one project per folder (`dist/dental`, `dist/roofing`, ...) and attach the matching subdomain. Each folder is self-contained.

Links between pages adjust to whatever domain they're served from, so the same build works locally and live.
