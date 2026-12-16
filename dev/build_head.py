import re, json

NAV = [('story.html', 'Our story'), ('occasions.html', 'Occasions'), ('approach.html', 'Approach'), ('work.html', 'Work'), ('words.html', 'Client words')]

def header(cur):
    links = ''.join(f'<a href="{h}"{" aria-current=page" if h == cur else ""}>{t}</a>' for h, t in NAV)
    menu = ''.join(f'<a href="{h}"{" aria-current=page" if h == cur else ""}>{t}</a>' for h, t in [('index.html', 'Home')] + NAV + [('enquire.html', 'Begin a conversation')])
    return f'''<header class="top">
<a class="logo" href="index.html" aria-label="Astute by Darshit Parsana, home"><img class="lg-l" src="brand/wordmark-ivory.png" alt="Astute by Darshit Parsana"><img class="lg-d" src="brand/wordmark-burgundy.png" alt=""></a>
<nav aria-label="Main">{links}<a class="btn solid" href="enquire.html">Begin a conversation</a><button class="menu-btn" id="menuBtn" aria-expanded="false" aria-controls="menu">Menu</button></nav>
</header>
<nav id="menu" aria-label="Menu">{menu}<p>[WhatsApp] · [Email] · Rajkot</p></nav>
''' + ('<nav class="rail" id="rail" aria-label="Chapters on this page"></nav>' if cur == 'index.html' else '')

FOOTER = '''<footer>
<div class="g"><a class="logo" href="index.html"><img src="brand/wordmark-ivory.png" alt="Astute by Darshit Parsana"></a>
<nav aria-label="Footer"><a href="story.html">Our story</a><a href="occasions.html">Occasions</a><a href="approach.html">Approach</a><a href="work.html">Work</a><a href="words.html">Client words</a><a href="enquire.html">Enquire</a></nav>
<div class="c"><span>[WhatsApp]</span><span>[Email]</span><span>[Studio address, Rajkot]</span><span>[Instagram] · [LinkedIn]</span></div></div>
<div class="s"><span>Astute by Darshit Parsana · Imagination, exquisitely realised. · © 2026 Astute</span><span>Concept draft. Imagery is AI-generated for illustration and will be replaced with Astute's own photography.</span></div>
</footer>'''

def finale(line):
    return f'''<section class="sec finale" id="curtain" data-scene="stage" data-img="13" data-mode="finale" data-name="Your story" style="height:190vh">
<div class="stick"><img class="fb" src="img/13.jpg" alt="">
<p class="chap">The curtain falls</p>
<div class="end"><div>{line}
<p>Even if it is only a feeling.</p>
<div class="ctas"><a class="btn solid" href="enquire.html">Begin a conversation</a><a class="btn line" href="enquire.html">WhatsApp us</a></div>
</div></div></div></section>'''

def page(fn, pid, title, name, search, css, body, data=None, end=None):
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<link rel="preload" href="fonts/newsreader.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="fonts/inter-tight.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="site.css">
<style>{css}</style>
</head>
<body data-page="{pid}">
<div id="loader" role="status" aria-label="Loading {name}"><div class="in"><span class="mono"><img class="m0" src="brand/monogram-gold.png" alt=""><img class="m1" src="brand/monogram-gold.png" alt=""></span></div></div>
<canvas id="gl" aria-hidden="true"></canvas><div id="fade"></div>
{header(fn)}
<main>
{body}
{end if end is not None else ''}
</main>
{FOOTER}
<div class="hov" id="hov" aria-hidden="true"><img alt=""></div>
<div class="cur" id="cur" aria-hidden="true"><div class="ring"><span>Explore</span></div></div>
<script>window.PAGE={json.dumps(data or {}, ensure_ascii=False)}</script>
<script type="module" src="app.js"></script>
</body>
</html>
'''
    open(fn, 'w').write(html)
    print(fn, len(html))

HOME_FIX = '''
#hero h1{font-size:clamp(44px,6.2vw,108px)}
#hero .lede{font-size:16px}
#field h2{font-size:clamp(34px,4.4vw,76px)}
#promise h2{max-width:none}
#promise .chap{margin-bottom:clamp(14px,3vh,28px)}
#promise .foot{margin-top:clamp(20px,4vh,40px)}
#promise .n div{font-size:clamp(34px,3.2vw,52px)}
#occasions .o h3{font-size:clamp(30px,3.4vw,58px)}
#worlds .intro h2{font-size:clamp(36px,4.6vw,80px)}
#worlds .cap h3{font-size:clamp(28px,3vw,50px)}
#method h2{font-size:clamp(24px,2.4vw,38px)}
#method li h3{font-size:clamp(38px,4.4vw,76px)}
#founder blockquote{font-size:clamp(24px,2.3vw,38px)}
#hero .step h2{font-size:clamp(38px,5vw,84px)}
#hero h1{font-size:var(--t1);line-height:.95}
#hero h1 em{padding-left:0}
#hero .kick{font:400 13px var(--sans)!important;color:rgba(247,241,231,.8)}
#method li h3{color:rgba(247,241,231,.16);-webkit-text-stroke:0;transition:color .6s}
#method li.on h3{color:var(--ivory)}
#promise h2 .l{padding-left:0!important}
#promise .stick{justify-content:center;padding-top:clamp(70px,9vh,96px)}
#promise .chap{justify-content:flex-start;padding-bottom:14px;border-bottom:1px solid rgba(198,154,135,.25);margin-bottom:clamp(18px,3.5vh,34px)!important}
#promise h2{font-size:clamp(36px,min(6vw,10.5vh),128px);line-height:.92;letter-spacing:-.03em;width:100%;text-align:left}
#promise h2 .l:nth-child(even){text-align:right}
#promise .foot{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:20px;margin-top:clamp(22px,4.5vh,44px);padding-top:18px;border-top:1px solid rgba(198,154,135,.25)}
#promise .foot p{grid-column:1/span 5;margin:0;font-size:17px;color:var(--ivory)}
#promise .foot{align-items:start}
#promise .n{grid-column:8/span 5;justify-content:flex-end;text-align:right}
@media (min-width:901px){#promise h2 .l{white-space:nowrap}}
@media (min-width:1001px){#promise .stick{padding-right:max(var(--gut),120px)}}
@media (max-width:900px){#promise h2 .l:nth-child(even){text-align:left}#promise .foot{grid-template-columns:1fr}#promise .foot p,#promise .n{grid-column:1/-1}#promise .n{justify-content:flex-start;text-align:left}}
#occasions .o h3 small,#worlds .cap small{font:400 13px var(--sans)!important;color:rgba(247,241,231,.8)}
#hero .cue{font:400 13px var(--sans)!important}
'''
HOV = '.hov{position:fixed;left:0;top:0;z-index:15;pointer-events:none}.hov img{display:block;width:clamp(220px,22vw,340px);aspect-ratio:4/5;object-fit:cover;transform:translate(-50%,-50%) rotate(-3deg) scale(.6);opacity:0;transition:opacity .35s,transform .5s cubic-bezier(.2,.7,.1,1);box-shadow:0 30px 70px rgba(0,0,0,.5)}.hov.on img{opacity:1;transform:translate(-50%,-50%) rotate(-3deg) scale(1)}'
HERO = '.hero{position:absolute;left:var(--gut);right:var(--gut);bottom:clamp(56px,11vh,120px)}.hero .chap{margin-bottom:20px}.hero h1{font-size:clamp(50px,8.6vw,150px);line-height:.94;max-width:12ch}.hero h1 em{display:block;padding-left:.8em}.hero .lede{max-width:46ch;margin-top:28px;font-size:17px}@media (max-width:700px){.hero h1 em{padding-left:.3em}}'
CAP = '.cap{position:absolute;left:0;right:0;bottom:clamp(36px,8vh,84px);text-align:center;padding:0 24px;transition:opacity .5s,transform .8s cubic-bezier(.2,.7,.1,1)}.cap.out{opacity:0;transform:translateY(24px)}.cap small{display:block;font:italic clamp(17px,1.5vw,21px)/1.3 var(--serif);color:var(--lake);margin-bottom:10px}.cap h3{font-size:clamp(34px,4.4vw,78px);text-shadow:0 4px 40px rgba(20,7,9,.9)}.cap p{margin:14px auto 0;max-width:46ch;font-size:15px}.count{position:absolute;right:var(--gut);bottom:clamp(40px,8.4vh,88px);font:italic 18px var(--serif);color:var(--lake)}@media (max-width:640px){.count{display:none}}.tintro{position:absolute;inset:0;display:grid;place-items:center;text-align:center;padding:0 24px;background:radial-gradient(50% 45% at 50% 50%,rgba(20,7,9,.75),transparent);text-shadow:0 4px 50px rgba(20,7,9,.9);opacity:clamp(0,1 - var(--p,0)*14,1)}.tintro h1,.tintro h2{font-size:clamp(46px,7vw,124px);max-width:13ch}.tintro p{margin-top:20px;font:italic 19px var(--serif);color:var(--lake)}'
WORLDS = [
  {'img': '08', 'k': 'Wedding & sangeet · Udaipur', 't': 'The Garden of a Thousand Blooms', 'd': 'A palace garden, a mandap of white orchid and blush rose, and golden hour timed to the vows.'},
  {'img': '14', 'k': 'Sangeet night', 't': 'An aisle of velvet and jasmine', 'd': 'Burgundy drapes, strands of rose and jasmine, and brass lamps leading every guest to the stage.'},
  {'img': '09', 'k': 'Navratri · for CREDAI', 't': 'Rang Bhini Purnima', 'd': 'A marigold chandelier over the stage, and a full moon night that the city danced through.'},
  {'img': '07', 'k': 'Garba night', 't': 'A sky of lanterns', 'd': 'A ground lit from above by hundreds of lanterns, with room for every circle of dancers.'},
  {'img': '10', 'k': 'Civil marriage · Africa', 't': 'Vows by the Ocean', 'd': 'An arch of white flowers facing the sea, and an aisle that ends where the waves begin.'},
  {'img': '15', 'k': 'Reception lounge', 't': 'Under a dome of crystal', 'd': 'Ivory and burgundy lounges beneath a canopy of light, for the hours after the dancing.'},
  {'img': '16', 'k': 'Wedding reception', 't': 'A canopy of red', 'd': 'A ceiling of roses and warm light above a hall of long tables and a glowing stage.'},
  {'img': '19', 'k': 'Arrival', 't': 'The long walk in', 'd': 'Every evening begins with the first few steps. We design those too.'},
]

# ---------------- HOME ----------------
src = open('home_src.html').read()
styles = re.findall(r'<style>(.*?)</style>', src, re.S)
home_css = '\n'.join(st for st in styles if re.search(r'#(hero|field|promise|occasions|worlds|method|founder) ', st))
main = src[src.index('<main>') + 6:src.index('</main>')]
main = main[:main.index('<style>\n#enquire')]
main = re.sub(r'<style>.*?</style>\n?', '', main, flags=re.S)
main = main.replace('height:270vh', 'height:200vh')
main = main.replace('height:330vh', 'height:240vh')
main = main.replace('height:230vh', 'height:170vh')
main = main.replace('height:470vh', 'height:320vh')
main = main.replace('height:680vh', 'height:460vh')
main = main.replace('height:340vh', 'height:250vh')
main = main.replace('data-scene="stage" data-name="Prologue"', 'data-scene="stage" data-img="01" data-mode="hero" data-name="Prologue"')
main = main.replace('<span class="l">A remarkable one <span class="pill" style="background-image:url(img/07.jpg)"></span> stays with them</span><span class="l">for the rest of <em>their lives.</em></span>', '<span class="l">A remarkable one stays with them</span><span class="l"><span class="pill" style="background-image:url(img/07.jpg)"></span> for the rest of <em>their lives.</em></span>')
main = re.sub(r'<h2 class="split">.*?</h2>', '<h2 class="split"><span class="l">Guests forget the menu.</span><span class="l"><span class="pill" style="background-image:url(img/16.jpg)"></span> They forget the décor.</span><span class="l">They never forget</span><span class="l"><span class="pill" style="background-image:url(img/02.jpg)"></span> <em>how it felt.</em></span></h2>', main, count=1, flags=re.S)
main = re.sub(r'(<div class="foot">\s*<p>).*?(</p>)', r'\1We design that feeling first, then build everything around it.\2', main, count=1, flags=re.S)
main = main.replace('data-scene="reveal"', 'data-scene="reveal" data-imgs="11,12"')
main = main.replace('data-scene="carousel"', 'data-scene="carousel" data-imgs="03,04,05,06"')
main = main.replace('data-scene="tunnel"', 'data-scene="tunnel" data-list="worlds"')
main = main.replace('<div class="occ">', '<div class="occ" data-steps="k">').replace('<div class="bars">', '<div class="bars" data-bars>')
main = main.replace('<ol id="steps">', '<ol id="steps" data-steps="0.12,0.92">')
main = main.replace('<div class="cap out" id="cap" aria-live="polite">', '<div class="cap out" aria-live="polite">').replace('<div class="count" id="count">', '<div class="count">')
main = main.replace('href="#worlds">Enter the work', 'href="work.html">Enter the work').replace('class="btn line" href="#enquire">Begin a conversation', 'class="btn line" href="enquire.html">Begin a conversation')
for a, b in [('Plan your wedding', 'occasions.html'), ('Plan a celebration', 'occasions.html'), ('Plan a brand experience', 'occasions.html'), ('Enquire about talent', 'occasions.html')]:
    main = main.replace(f'<a href="#enquire">{a}</a>', f'<a href="{b}">{a}</a>')
main = main.replace('<figcaption>Built by hand, before the guests arrive</figcaption></figure>', '<figcaption>Built by hand, before the guests arrive</figcaption></figure>')
main = main.replace('<li class="on"><h3>Envision</h3>', '<li class="on"><h3>Envision</h3>')
main = main.replace('</ol>\n</div>', '</ol>\n<p style="margin-top:26px"><a class="ul" href="approach.html">See how an occasion comes together</a></p>\n</div>', 1)
main = main.replace('<p class="who"><b>Darshit Parsana</b>Founder</p>', '<p class="who"><b>Darshit Parsana</b>Founder</p>\n<p style="margin-top:26px"><a class="ul" href="story.html">Read the full story</a></p>')
main = main.replace('<p class="note">An open field and an idea. The same field, a few hours later.</p>', '<p class="note">An open field and an idea. The same field, a few hours later.</p>')
home_css = home_css.replace('#worlds .cap', '#worlds .cap')
page('index.html', 'home', 'Astute: the art of the extraordinary', 'Astute',
     'A cinematic, scroll-driven 3D homepage for a luxury events company. The visitor parts a velvet stage curtain, watches an empty field light up, glides through a curved gallery of occasions and flies through framed event worlds before the curtain closes on an enquiry. Deep burgundy, rose and ivory with an elegant serif, like an award-winning WebGL storytelling site.',
     home_css + HOME_FIX + '\n#worlds .tour{position:absolute;left:0;right:0;bottom:clamp(14px,3vh,28px);text-align:center;opacity:clamp(0,(var(--p,0) - .9)*10,1)}',
     main.replace('<div class="count">', '<p class="tour"><a class="ul" href="work.html">Walk through all our work</a></p>\n<div class="count">'),
     {'worlds': WORLDS}, finale('<h2>Tell us what <em>you imagine.</em></h2>'))

