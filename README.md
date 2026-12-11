# Bastion Marketing

Everything for the Bastion Marketing agency in one place.

| Folder | What it is |
| --- | --- |
| `sites/` | The niche landing pages: `/` plus `/dental/`, `/roofing/`, `/pest-control/`, `/solar/`, `/medspa/`. See `sites/README.md`. |
| `home-services-agency/` | The first single-page agency site (plain HTML/CSS/JS). |
| `logo/` | Logo concepts, favicon and previews. |
| `banners/` | Ad banners in five sizes, with the HTML and scripts that render them. |
| `slides/` | Hero slide artwork. |
| `vials/` | Product vial renders and the scripts that make them. |

Run the landing pages locally:

```bash
cd sites && python3 build.py && python3 serve.py 5178
```

Then open http://localhost:5178/ or http://localhost:5178/dental/ etc.
