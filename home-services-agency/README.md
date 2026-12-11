# Bastion Marketing — home services agency site

Plain HTML, CSS and JS. No build step. Colours match the Bastion store theme.

```
index.html      all sections (hero, services, process, ROI calculator, pricing, FAQ, contact)
css/styles.css  design tokens at the top (:root), then each section
js/main.js      menu, scroll animations, ROI calculator, form
assets/logo.svg logo + favicon
```

## Before going live
1. **Logo:** `assets/logo.svg` (Bastion split shield, mint half) and `assets/favicon.svg`.
2. **Contact details:** replace `hello@example.com` and the phone number in the footer.
3. **Prices:** the pricing plans ($1,500 / $2,800 / Custom) are placeholders.
4. **Form:** the form only shows a thank-you message for now. To receive leads, create a free form at formspree.io (or use Netlify Forms) and fill in the `fetch(...)` line marked `TODO` in `js/main.js`.
5. **Proof:** add real client results and testimonials once you have them. The dashboard in the hero is labelled "Example".
6. **Privacy / Terms:** link real pages in the footer.

## Run locally
```
python3 -m http.server 5178
```
then open http://localhost:5178

## Host
Upload the folder to Netlify, Vercel, Cloudflare Pages or GitHub Pages. All of them are free for a static site.

Libraries: Google Fonts (Rubik + Inter) and Lucide icons (loaded from unpkg).
