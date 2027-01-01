"""Build the deployable site folder from the generated pages, optimised for speed.

usage: python3 optimize.py <source_dir> <out_dir>
source_dir holds the generated *.html, site.css, app.js, img/*.jpg, brand/*.png, fonts/*.woff2
"""
import glob, hashlib, os, re, shutil, sys
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools import subset

src, out = sys.argv[1], sys.argv[2]
PAGES = ['index', 'about', 'occasions', 'approach', 'work', 'words', 'enquire']
if os.path.exists(out):
    shutil.rmtree(out)
os.makedirs(f'{out}/img/m'); os.makedirs(f'{out}/brand'); os.makedirs(f'{out}/fonts')

# photos: WebP, a full set and a lighter set for phones
for f in sorted(glob.glob(f'{src}/img/*.jpg')):
    n = os.path.basename(f)[:-4]
    im = Image.open(f).convert('RGB')
    a = im.copy(); a.thumbnail((1600, 1600)); a.save(f'{out}/img/{n}.webp', 'WEBP', quality=78, method=6)
    b = im.copy(); b.thumbnail((900, 900)); b.save(f'{out}/img/m/{n}.webp', 'WEBP', quality=72, method=6)

# logos at the size they are shown, doubled for sharp screens
for name, w in [('wordmark-ivory', 480), ('wordmark-burgundy', 480), ('monogram-gold', 240), ('monogram-rose', 240)]:
    im = Image.open(f'{src}/brand/{name}.png').convert('RGBA')
    im.thumbnail((w, w)); im.save(f'{out}/brand/{name}.webp', 'WEBP', quality=90, method=6)

# fonts: Latin only; the serif is fixed at its display optical size
LATIN = 'U+0020-007E,U+00A0-00FF,U+0131,U+0152-0153,U+02C6,U+02DA,U+02DC,U+2013-2014,U+2018-201A,U+201C-201E,U+2022,U+2026,U+2032-2033,U+20B9,U+2122'
def slim(path, dest, pin=None):
    ft = TTFont(path)
    if pin:
        ft = instancer.instantiateVariableFont(ft, pin)
    opts = subset.Options(); opts.flavor = 'woff2'; opts.layout_features = ['kern', 'liga', 'calt', 'onum', 'lnum', 'pnum', 'tnum']
    s = subset.Subsetter(opts); s.populate(unicodes=subset.parse_unicodes(LATIN)); s.subset(ft)
    ft.flavor = 'woff2'; ft.save(dest)
slim(f'{src}/fonts/newsreader.woff2', f'{out}/fonts/newsreader.woff2', {'opsz': 72})
slim(f'{src}/fonts/inter-tight.woff2', f'{out}/fonts/inter-tight.woff2')

# stylesheet and script get content-hashed names so browsers can keep them for a year
css = open(f'{src}/site.css').read()
css = re.sub(r'@font-face\{font-family:(Mingolia|Manrope);[^}]*\}\n?', '', css)
css = re.sub(r'url\(img/(\d+)\.jpg\)', r'url(img/m/\1.webp)', css)
css = css.replace('format("woff2-variations"),url(fonts/newsreader.woff2) format("woff2")', 'format("woff2")').replace('format("woff2-variations"),url(fonts/inter-tight.woff2) format("woff2")', 'format("woff2")')
h = lambda b: hashlib.sha1(b).hexdigest()[:8]
css_name = f'site.{h(css.encode())}.css'
open(f'{out}/{css_name}', 'w').write(css)
js = open(f'{src}/app.js', 'rb').read()
js_name = f'app.{h(js)}.js'
open(f'{out}/{js_name}', 'wb').write(js)

def img_tag(m):
    n = m.group(1)
    return f'src="img/{n}.webp" srcset="img/m/{n}.webp 900w, img/{n}.webp 1600w" sizes="(max-width: 900px) 100vw, 60vw" decoding="async"'

for p in PAGES:
    t = open(f'{src}/{p}.html').read()
    t = re.sub(r'<img class="fb"( loading="lazy")? src="img/(\d+)\.jpg"', r'<img class="fb" loading="lazy" data-src="img/m/\2.webp"', t)
    t = re.sub(r'src="img/(\d+)\.jpg"', img_tag, t)
    t = re.sub(r'url\(img/(\d+)\.jpg\)', r'url(img/m/\1.webp)', t)
    t = re.sub(r'brand/([a-z-]+)\.png', r'brand/\1.webp', t)
    t = t.replace('href="site.css"', f'href="{css_name}"')
    t = t.replace('<script type="module" src="app.js"></script>', f'<script type="module" src="{js_name}"></script>')
    t = t.replace('<link rel="preload" href="fonts/newsreader.woff2"', f'<link rel="modulepreload" href="{js_name}">\n<link rel="preload" href="fonts/newsreader.woff2"', 1)
    if 'name="robots"' not in t:
        t = t.replace('<meta name="viewport"', '<meta name="robots" content="noindex, nofollow">\n<meta name="viewport"', 1)
    open(f'{out}/{p}.html', 'w').write(t)

open(f'{out}/robots.txt', 'w').write('User-agent: *\nDisallow: /\n')
open(f'{out}/_redirects', 'w').write('/velvet   /?hero=velvet   302\n/monogram /?hero=monogram 302\n/film     /?hero=film     302\n')
open(f'{out}/_headers', 'w').write('''/app.*.js
  Cache-Control: public, max-age=31536000, immutable
/site.*.css
  Cache-Control: public, max-age=31536000, immutable
/fonts/*
  Cache-Control: public, max-age=31536000, immutable
/img/*
  Cache-Control: public, max-age=2592000
/brand/*
  Cache-Control: public, max-age=2592000
/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
''')
print(css_name, js_name)
