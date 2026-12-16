# Astute: the art of the extraordinary

Concept website for **Astute by Darshit Parsana**, a luxury events company in Rajkot.
Seven pages, a 3D scroll story built with three.js, and a velvet-curtain page transition.

Live: https://broad-base-4ae3.zango.workers.dev/

## Folders

- `site/`: the finished static site. This is what gets deployed. No build step is needed to host it.
- `dev/`: the source. `dev/src/engine.js` is the 3D and scroll engine. The Python files generate the HTML pages (`build_head.py` builds Home from `home_src.html`, then `build_pages.py` builds the inner pages).

## Deploy

The repo includes `wrangler.jsonc`, which points Cloudflare at `site/`.

- Connect this repo to the `broad-base-4ae3` Worker in Cloudflare (Workers Builds), or
- run `npx wrangler deploy` from the repo root, or
- upload the contents of `site/` by hand.

## Change the site

The generated pages, script and full-size images are optimised into `site/` by `dev/optimize.py`:

- photos become WebP in two sizes (1600px, and 900px for phones and low-power devices);
- logos are resized and converted to WebP;
- fonts are cut to Latin characters, and the serif is fixed at its display size;
- the stylesheet and script get content-hashed names and are cached for a year;
- backup photos for browsers without 3D load only when they are needed.

```
npm install
npm run build:js   # bundles dev/src/engine.js
npm run optimize   # writes the optimised site/ (needs Pillow, fonttools and brotli)
npm run serve      # preview at http://localhost:8811
```

## Before launch

- Imagery is AI-generated concept art. Replace it with Astute's own photography.
- Text in [brackets] is placeholder content: testimonials, team, contact details and project figures.
- Every page carries `noindex` and `robots.txt` blocks crawlers. Remove both at launch.
- Fonts: Newsreader and Inter Tight (both SIL Open Font License) are included. Mingolia is not included because its licence does not allow web use.
