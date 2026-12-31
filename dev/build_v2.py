"""Rebuild all seven pages with the approved copy (Astute - Website Content Copy)."""
import re, glob, os
exec(open('build_pages.py').read())  # brings in page(), header(), CSS blocks, HOME_FIX, fix_font ...

NAV = [('about.html', 'About'), ('occasions.html', 'Occasions'), ('approach.html', 'Our approach'), ('work.html', 'Work'), ('words.html', 'Client words')]
FOOTER = '''<footer>
<div class="g"><a class="logo" href="index.html"><img src="brand/wordmark-ivory.png" alt="Astute by Darshit Parsana"></a>
<nav aria-label="Footer"><a href="about.html">About</a><a href="occasions.html">Occasions</a><a href="approach.html">Our approach</a><a href="work.html">Work</a><a href="words.html">Client words</a><a href="enquire.html">Begin a Conversation</a></nav>
<div class="c"><span>[WhatsApp]</span><span>[Email]</span><span>[Address]</span><span>[Instagram] · [LinkedIn]</span></div></div>
<div class="s"><span>Astute by Darshit Parsana · Imagination, exquisitely realised.</span></div>
</footer>'''

def band(h, cta='Begin a Conversation', href='enquire.html', p=''):
    return f'''<section class="sec band rule" id="next"><div><h2>{h}</h2>{f"<p>{p}</p>" if p else ""}</div>
<div class="ctas"><a class="btn solid" href="{href}">{cta}</a></div></section>'''

PROJECTS = [
  {'img': '08', 'k': 'Wedding & sangeet · Udaipur', 't': 'The Garden of a Thousand Blooms', 'd': ''},
  {'img': '09', 'k': 'Navratri, for CREDAI · [City]', 't': 'Rang Bhini Purnima', 'd': ''},
  {'img': '10', 'k': 'Civil marriage · Africa', 't': 'Vows by the Ocean', 'd': ''},
]

# =============================== HOME ===============================
home_extra = '''
#worlds .tour{position:absolute;left:0;right:0;bottom:clamp(14px,3vh,28px);text-align:center;opacity:clamp(0,(var(--p,0) - .85)*10,1)}
#hero .step h2{font-size:clamp(34px,4.4vw,72px)}
#field .note{font-size:15px;color:var(--ivory)}
#promise .foot .r{grid-column:8/span 5;display:grid;gap:16px;align-content:start}
#promise .foot .r p{font-size:15px;color:rgba(247,241,231,.8)}
#promise .foot p{font-size:16px!important;line-height:1.5}
@media (max-width:900px){#promise .foot .r{grid-column:1/-1}}
#occasions .head{position:absolute;top:clamp(92px,12vh,120px);left:var(--gut);right:var(--gut);font-size:clamp(22px,2vw,32px);white-space:nowrap}
#occasions .head em{color:inherit!important}
@media (max-width:700px){#occasions .head{white-space:normal;font-size:22px}}
#occasions .o h3{font-size:clamp(28px,3vw,50px);max-width:16ch}
#method .intro{margin:-8px 0 clamp(20px,4vh,40px);max-width:46ch}
#method li h3 small{display:block}
#method li p b{color:var(--ivory);font-weight:500}
#place{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:clamp(28px,6vw,110px);align-items:center;padding:clamp(100px,16vh,170px) var(--gut)}
#place figure{margin:0;aspect-ratio:4/5;overflow:hidden}
#place figure img{width:100%;height:100%;object-fit:cover}
#place h2{font-size:var(--t2);max-width:13ch}
#place p{margin-top:22px;max-width:44ch;font-size:17px}
@media (max-width:900px){#place{grid-template-columns:1fr}}
#said{padding:clamp(110px,16vh,180px) var(--gut);text-align:center;display:grid;justify-items:center;gap:clamp(26px,5vh,48px)}
#said h2{font-size:var(--t2);max-width:18ch}
#said blockquote{margin:0;max-width:30ch;font:350 clamp(26px,2.8vw,44px)/1.25 var(--serif);color:rgba(247,241,231,.55)}
#said .by{font-size:14px;color:var(--lake)}
#founder h2{font-size:var(--t3);font-family:var(--sans);font-weight:500;letter-spacing:-.01em;color:var(--lake)}
'''
STEPS4 = [('Envision', 'First, we listen.'), ('Refine', 'Give the idea its shape.'), ('Sculpt', 'Bring every piece together.'), ('Actualise', 'Be there for the moment.')]
home_body = f'''<section class="sec" id="hero" data-scene="stage" data-img="20" data-mode="hero" data-name="Welcome" style="height:200vh">
<div class="stick"><img class="fb" src="img/20.jpg" alt="">
<div class="hx" aria-hidden="true"><div class="hx-media"><img src="img/22.jpg" alt=""><video class="hx-vid" muted loop playsinline preload="none" data-src="vid/hero-film.mp4" data-src-m="vid/hero-film-m.mp4"></video></div><div class="hx-mask"><img src="img/20.jpg" alt=""></div><img class="hx-mono ghost" src="brand/monogram-gold.png" alt=""><img class="hx-mono fill" src="brand/monogram-gold.png" alt=""><p class="hx-k">Astute · Est. 2014<i></i></p></div>
<div class="t"><p class="kick">Astute · Est. 2014</p>
<h1>The Art Of <em>Extraordinary Events.</em></h1>
<div class="row"><p class="lede">A considered approach to extraordinary celebrations, where every detail is an expression of impeccable taste. From weddings and private celebrations to corporate events and artist management, one team brings it all together, from the first brief to the last guest.</p>
<div class="ctas"><a class="btn solid" href="work.html">Explore Our Work</a><a class="btn line" href="enquire.html">Begin a Conversation</a></div></div></div>

<div class="cue">Scroll to part the curtain <i></i></div>
</div></section>

<section class="sec" id="field" data-scene="reveal" data-imgs="11,12" data-name="Twelve years" style="height:240vh">
<div class="stick"><img class="fb" src="img/12.jpg" alt="">
<h2 class="a">Twelve years of creating occasions worth remembering.</h2>
<h2 class="b">[Verified project count] celebrations. <em>[Verified cities] destinations.</em></h2>
<p class="note">And relationships that last well beyond the final goodbye.</p>
</div></section>

<section class="sec" id="promise" data-scene="dust" data-name="Introduction" style="height:170vh">
<div class="stick">
<h2 class="split"><span class="l">A good occasion</span><span class="l"><span class="pill" style="background-image:url(img/02.jpg)"></span> brings people together.</span><span class="l">A remarkable one</span><span class="l"><span class="pill" style="background-image:url(img/16.jpg)"></span> <em>stays with them.</em></span></h2>
<div class="foot">
<p>It begins with a conversation. A family tradition, a feeling, a room full of people, an idea that is still finding its shape. At Astute, we listen closely, imagine boldly and take care of the thousand details that turn it into something real.</p>
<div class="r"><p>Founded by Darshit Parsana in Rajkot, Astute brings design, production and hospitality together under one considered vision.</p><p><a class="ul" href="about.html">Get to Know Us</a></p></div>
</div></div></section>

<section class="sec" id="occasions" data-scene="carousel" data-imgs="03,04,05,06" data-name="Occasions" style="height:320vh">
<div class="stick"><img class="fb" src="img/03.jpg" alt="">
<h2 class="head">Every event deserves <em>its own story.</em></h2>
<div class="bars" data-bars><i><b></b></i><i><b></b></i><i><b></b></i><i><b></b></i></div>
<div class="occ" data-steps="k">
<div class="o on"><h3><small>Weddings</small>A hundred little moments, one unforgettable celebration.</h3><div class="d"><p>Weddings shaped around your people, your rituals and the way you want to remember them.</p></div></div>
<div class="o"><h3><small>Private celebrations</small>The people you love, gathered beautifully.</h3><div class="d"><p>Birthdays, anniversaries and milestones designed with feeling, down to the smallest detail.</p></div></div>
<div class="o"><h3><small>Corporate experiences</small>When a brand steps into the room, every detail speaks.</h3><div class="d"><p>Launches, galas and gatherings with purpose, presence and polish.</p></div></div>
<div class="o"><h3><small>Talent &amp; entertainment</small>The right performance can change the energy of an entire evening.</h3><div class="d"><p>We find the right people and manage everything behind their arrival.</p></div></div>
</div></div></section>

<section class="sec" id="method" data-scene="dust" data-name="Our approach" style="height:250vh">
<div class="stick">
<figure><img src="img/17.jpg" alt="Crew hanging white drapes and string lights during setup"></figure>
<div><h2>A little magic. <em>A great deal of method.</em></h2>
<p class="intro">The effortless feeling you remember is the result of a very deliberate process. Our event designers, planners and producers carry the creative vision from the first sketch to the final cue, together.</p>
<ol id="steps" data-steps="0.12,0.92">{''.join(f'<li{" class=on" if i == 0 else ""}><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(STEPS4))}</ol>
<p style="margin-top:26px"><a class="ul" href="approach.html">Discover Our Approach</a></p>
</div></div></section>

<section class="sec" id="place" data-scene="dust" data-name="Rajkot">
<figure data-rv="clip"><img src="img/14.jpg" alt="A welcome entrance in red and gold, lit for the evening" loading="lazy"></figure>
<div data-rv><h2>From Rajkot, <em>with an instinct for hospitality.</em></h2>
<p>We grew up around celebrations where everyone is welcomed, everyone is fed and no one leaves without a story. That generosity still informs how we work, wherever an occasion takes us.</p></div>
</section>

<section class="sec" id="worlds" data-scene="tunnel" data-list="projects" data-name="Work" style="height:280vh">
<div class="stick"><img class="fb" src="img/08.jpg" alt="">
<div class="intro"><h2>A few occasions that <em>became stories.</em></h2></div>
<div class="cap out" aria-live="polite"><small></small><h3></h3><p></p></div>
<p class="tour"><a class="ul" href="work.html">View Our Work</a></p>
<div class="count"></div>
</div></section>

<section class="sec" id="said" data-scene="dust" data-name="Client words">
<h2 data-rv>The loveliest part? <em>What people remember.</em></h2>
<blockquote data-rv>“[Approved testimonial, in the client’s own words.]”</blockquote>
<p class="by">[Name] · [Occasion] · [City]</p>
</section>

<section class="sec" id="founder" data-scene="dust" data-name="A note from Darshit">
<div class="ph"><img src="brand/monogram-rose.png" alt=""><span>Portrait: Darshit Parsana</span></div>
<div><h2>A note from Darshit</h2>
<blockquote>“I was twenty when I organised my first Navratri in Rajkot. I still remember watching people walk into something that had existed only as an idea weeks before. That moment never really left me. It is why I do this, and why we care as much about how an occasion feels as how beautifully it comes together.”</blockquote>
<p class="who"><b>Darshit Parsana</b>Founder</p>
<p style="margin-top:26px"><a class="ul" href="about.html">Read Our Story</a></p>
</div></section>'''
home_end = '''<section class="sec finale" id="curtain" data-scene="stage" data-img="13" data-mode="finale" data-name="Your story" style="height:190vh">
<div class="stick"><img class="fb" src="img/13.jpg" alt="">
<div class="fx" aria-hidden="true"><div class="fx-media"><img src="img/21.jpg" alt=""></div><div class="fx-mask"><img src="img/21.jpg" alt=""></div><img class="fx-mono" src="brand/monogram-gold.png" alt=""></div>
<nav class="hxsw" aria-label="Hero options for review"><span>Hero</span><a href="index.html?hero=velvet" data-h="velvet">1 · Velvet</a><a href="index.html?hero=monogram" data-h="monogram">2 · Monogram</a><a href="index.html?hero=film" data-h="film">3 · Film</a></nav>
<div class="end"><div><h2>Tell us what you have in mind. <em>Even if it is only a feeling.</em></h2>
<p>The best ideas often begin that way. We would love to hear yours.</p>
<div class="ctas"><a class="btn solid" href="enquire.html">Begin a Conversation</a></div>
</div></div></div></section>'''
page('index.html', 'home', 'Astute: the art of extraordinary events', 'Astute',
     'A cinematic, scroll-driven 3D homepage for a luxury events company in Rajkot. The visitor parts a velvet stage curtain, watches an empty field light up, glides through occasions and the approach, and flies past framed projects before the curtain closes on an enquiry. Burgundy, rose and ivory with an elegant serif.',
     home_css + HOME_FIX + home_extra + '\n.finale h2{font-size:clamp(36px,4.6vw,80px);max-width:18ch;margin:0 auto}.finale h2 em{display:block}', home_body, {'projects': PROJECTS}, home_end)

# =============================== ABOUT ===============================
about_css = story_css + '''
#begin .lead{max-width:38ch}
@media (min-width:901px){#read{grid-template-columns:minmax(0,3fr) minmax(0,9fr)}}
#read .side .ph{aspect-ratio:4/5;max-width:260px}
#read .side .sig{margin-top:18px;font:400 26px/1.2 var(--serif);color:var(--ivory)}
#read .side .sig small{display:block;margin-top:6px;font-size:14px;color:var(--lake)}
#read .cols .big{column-span:all;margin:clamp(30px,5vh,50px) 0;font:350 clamp(30px,3.6vw,58px)/1.05 var(--serif);color:var(--ivory)}
#read .cols .sign{margin-top:1.4em;font:400 22px var(--serif);color:var(--ivory)}
#read .cols .sign small{display:block;font-size:14px;color:var(--lake)}
#pov{text-align:center;display:grid;justify-items:center;gap:22px}
#pov h2{font-size:var(--t2);max-width:16ch}
#pov p{max-width:60ch;font-size:17px}
#values .v p{font-size:17px}
#team .ph span{font-size:13px}'''
STD = [('02', 'Personal', 'We take the time to understand the people behind the brief.'),
       ('09', 'Imaginative', 'We look beyond the obvious, without losing sight of what matters.'),
       ('17', 'Meticulous', 'We pay attention to the things guests notice and the things they never have to.'),
       ('13', 'Considerate', 'We make the process feel as good as the occasion itself.')]
std = ''.join(f'<div class="v"><figure data-rv="clip"><img src="img/{im}.jpg" alt="" loading="lazy"></figure><div data-rv><h3 class="t2">{k}.</h3><p>{d}</p></div></div>' for im, k, d in STD)
about_body = f'''<section class="sec" id="begin" data-scene="lanterns" data-window="#arch" data-name="Beginning">
<div><h1 class="t1">It Started <em>With a Feeling.</em></h1>
<p class="lead">Before Astute had a name, there was a dreamer, an idea and a Navratri celebration in Rajkot.</p></div>
<div id="arch"><img class="fb" src="img/07.jpg" alt="">{ARCH}</div>
</section>
<section class="sec pad" id="read">
<div class="side"><div class="ph"><img src="brand/monogram-rose.png" alt=""><span>Portrait</span></div><p class="sig">Darshit Parsana<small>Founder</small></p></div>
<div class="cols" data-rv>
<p>In 2014, I was twenty, studying Mechanical Engineering at Marwadi University and heading towards a perfectly sensible career. Then I organised my first Navratri.</p>
<p>What I remember most is not the planning. It is the moment people arrive. Something I had pictured in my mind was suddenly all around us, full of music, movement and people making memories of their own.</p>
<p class="big">I wanted to feel that again.</p>
<p>For a while, I organised events alongside my studies. Eventually, I realised that if I believed in the life I was building, I had to be brave enough to choose it. With my family’s blessing, I left college and gave Astute my full attention.</p>
<p>One celebration led to another. People returned, and brought their friends and families. Weddings became larger, briefs became more ambitious and our team grew. The scale changed. The reason behind it never did.</p>
<p>I still believe the best occasions feel deeply personal. They reflect the people at their centre, and they allow those people to enjoy every moment without worrying about what happens next.</p>
<p>That is the Astute I set out to build. And it is the Astute we keep building, one occasion at a time.</p>
<p class="sign">Darshit Parsana<small>Founder</small></p>
</div></section>
<section class="sec pad rule" id="pov"><h2 data-rv>Beautiful is a beginning. <em>Thoughtful is the difference.</em></h2>
<p data-rv>We believe in ideas with meaning, details with purpose and hospitality that makes every guest feel considered. We believe creativity should be ambitious and execution should be dependable. Above all, we believe no two people celebrate quite the same way, so no two occasions should feel the same.</p></section>
<section class="sec pad" id="values"><div class="h"><h2 class="t2">The Astute <em>standard.</em></h2></div>{std}</section>
<section class="sec pad rule" id="team"><div class="h"><h2 class="t2">Good ideas need <em>good people.</em></h2><p>Meet the designers, planners and producers who bring each Astute occasion to life.</p></div>
<div class="grid">{''.join('<div class="ph" data-rv><img src="brand/monogram-rose.png" alt=""><span>[Senior team portrait, name and role]</span></div>' for _ in range(4))}</div></section>'''
page('about.html', 'about', 'About · Astute', 'About',
     'The about page of a luxury events company, laid out as an editorial long-read. Rising paper lanterns sit in an arch-shaped 3D window beside the title, followed by the founder story in his own words, a point of view, four standards with images and the team.',
     about_css, about_body, {}, band('The next story <em>could be yours.</em>'))

# =============================== OCCASIONS ===============================
OCC2 = [
  ('Weddings', 'For the stories two families <em>will tell for years.</em>', 'A wedding is never just one day. It is a collection of rituals, personalities, reunions and once-in-a-lifetime moments. We bring them together with a thoughtful creative vision, giving each function a character of its own while keeping the celebration beautifully connected.',
   'Creative direction; venue and layout planning; décor, florals and scenography; ceremonies and function flow; music and entertainment; guest hospitality, transfers and accommodation; vendor coordination; production and on-site direction', 'Plan Your Wedding'),
  ('Private celebrations', 'For all the reasons that <em>deserve a gathering.</em>', 'A milestone birthday. An anniversary. A long-overdue reunion. Sometimes the most meaningful celebrations happen among the people who know us best. We create settings that feel intimate, thoughtful and unmistakably yours.',
   'Concept and theme; table and menu design; lighting and sound; special moments and reveals; hosting, production and show flow', 'Plan a Celebration'),
  ('Corporate experiences', 'Make an impression <em>worth keeping.</em>', 'When your brand brings people together, the experience becomes part of its story. From a product reveal to a gala evening, we shape the setting, the message and the movement of the event so everything feels unmistakably on brand.',
   'Creative direction; staging, scenography and AV; show flow and content sequencing; speakers, anchors and performers; delegate and VIP hospitality; travel and accommodation; site and vendor management; on-site production', 'Plan a Brand Experience'),
  ('Talent &amp; entertainment', 'The spotlight belongs on the talent. <em>The details belong with us.</em>', 'From the first conversation to the final encore, we manage the people and planning behind a seamless performance. The right artist, the right setting and a team that knows what needs to happen before anyone steps on stage.',
   'Talent discovery and shortlisting; negotiation, contracts and riders; travel, accommodation and hospitality; technical checks and rehearsals; schedules and on-site artist liaison', 'Enquire About Talent'),
]
occ2_items = ''.join(f'''<div class="o{' on' if i == 0 else ''}"><h2 class="t2"><small>{n}</small>{h}</h2><div><p>{d}</p><p class="wh">What we handle</p><ul>{''.join(f'<li>{x.strip()[0].upper() + x.strip()[1:]}</li>' for x in L.split(';'))}</ul><a class="ul" href="enquire.html">{c}</a></div></div>''' for i, (n, h, d, L, c) in enumerate(OCC2))
occ2_css = occ_css + '''
#ring .o p{font-size:15px;line-height:1.5}
#ring .o .wh{margin-top:14px;font-size:13px;color:var(--lake)}
#ring .o ul{margin:8px 0 16px}
#ring .o li{font-size:12px;padding:5px 10px}
@media (max-width:800px){#ring .o .wh{display:none}}
#ring .o h2{font-size:clamp(30px,3.2vw,52px)}
#ring .intro p{max-width:46ch;margin:18px auto 0;font-size:17px;color:var(--ivory)}
#ring .shade{height:72%}'''
occ2_body = f'''<section class="sec" id="ring" data-scene="ring" data-list="ring" data-name="Four occasions" style="height:420vh">
<div class="stick"><img class="fb" src="img/03.jpg" alt=""><div class="shade"></div>
<div class="bars" data-bars><i><b></b></i><i><b></b></i><i><b></b></i><i><b></b></i></div>
<div class="intro"><div><h1 class="t1">No Two Events. <em>No One-Size-Fits-All.</em></h1><p>A wedding has its own heartbeat. A milestone calls for its own kind of joy. A brand event has a different story to tell. We begin by understanding yours.</p></div></div>
<div class="occ" data-steps="k">{occ2_items}</div></div></section>'''
page('occasions.html', 'occasions', 'Occasions · Astute', 'Occasions',
     'The occasions page of a luxury events company. The visitor stands inside a 3D ring of event photographs that turns as they scroll through weddings, private celebrations, corporate experiences and talent and entertainment, each with what the team handles.',
     occ2_css, occ2_body, {'ring': RING}, band('Something else in mind? <em>We like an interesting brief.</em>', 'Tell Us About It'))

# =============================== OUR APPROACH ===============================
STEPS2 = [('Envision', 'First, we listen.', 'Tell us about your people, your traditions, the mood you want and the moments that matter. We ask questions, explore possibilities and find the idea worth building around.', 'A clear creative brief, concept direction and moodboards.'),
          ('Refine', 'Give the idea its shape.', 'This is where imagination meets the room. We work through the layout, the light, the design, the guest journey and the budget. Every decision should have a reason to be there.', 'Floor plans, 3D views where applicable, décor and lighting directions, an initial event flow and a cost budget.'),
          ('Sculpt', 'Bring every piece together.', 'Artists, makers, technicians and vendors come together around one plan. We manage the moving parts, solve problems early and rehearse what needs rehearsing.', 'A production schedule, a dedicated point of contact, coordinated site visits and relevant technical rehearsals.'),
          ('Actualise', 'Be there for the moment.', 'When the day arrives, our team is already several steps ahead. We manage the cues, the transitions and the unexpected, so you can be where you belong: in the celebration, not behind the scenes.', 'A final run of show and our on-site production team through the event.')]
st2 = ''.join(f'<div{" class=on" if i == 0 else ""}><small>{a}</small><h2 class="t2">{b}</h2><p>{c}</p><p class="get"><b>What you see</b>{d}</p></div>' for i, (a, b, c, d) in enumerate(STEPS2))
appr2_css = appr_css + '''
#build .st .get b{display:block;font:500 13px var(--sans);color:var(--lake);margin-bottom:4px}
#build .st .get{font:15px/1.45 var(--sans)!important;color:var(--ivory)}
#build .st p{font-size:15px}
#build .panel{width:min(460px,40vw)}
#both{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(30px,6vw,110px)}
#both div{padding-top:22px;border-top:1px solid rgba(198,154,135,.35)}
#both h2{font-size:var(--t2);max-width:13ch;margin-bottom:20px}
#both p{max-width:44ch;font-size:17px}
@media (max-width:800px){#both{grid-template-columns:1fr}}'''
appr2_body = f'''<section class="sec" id="build" data-scene="blueprint" data-name="Four stages" style="height:440vh">
<div class="stick"><img class="fb" src="img/01.jpg" alt="">
<img class="real" src="img/01.jpg" alt="The finished stage, lit for the evening" loading="lazy"><div class="realshade"></div>
<div class="intro"><p class="eyebrow">Our approach</p><h1 class="t1">The Beauty Is in the Details. <em>So Is the Work.</em></h1><p class="lead">The best events feel effortless to experience. Behind them are imagination, considered decisions and a team that knows when to lead, listen and act.</p></div>
<div class="panel"><div class="st" data-steps="0.02,0.98">{st2}</div></div>
<div class="prog" data-steps="0.02,0.98"><span class="on">Envision</span><span>Refine</span><span>Sculpt</span><span>Actualise</span></div>
</div></section>
<section class="sec pad" id="both">
<div data-rv><h2>A good partnership <em>goes both ways.</em></h2><p>We value honest feedback, open conversations and a little time together at the beginning. Tell us what matters, introduce us to the people whose opinions matter, and we will take it from there.</p></div>
<div data-rv><h2>Planning from <em>somewhere else?</em></h2><p>Many of our clients plan from another city or country. We make distance feel manageable with one point of contact, documented site visits, convenient calls and clear communication throughout.</p></div>
</section>'''
page('approach.html', 'approach', 'Our approach · Astute', 'Our approach',
     'The process page of a luxury events company. A 3D stage set gathers from points of light, is drawn in gold lines, built and finally lit as the visitor scrolls through Envision, Refine, Sculpt and Actualise, each with what the client receives, followed by notes on partnership and planning from afar.',
     appr2_css, appr2_body, {}, band('Shall we begin <em>with a conversation?</em>'))

# =============================== WORK ===============================
CARDS = [('08', 'wedding', 'Wedding & sangeet · Udaipur', 'The Garden of a Thousand Blooms', 'Read the full story below.'),
         ('09', 'corporate', 'Navratri, for CREDAI · [City]', 'Rang Bhini Purnima', '[Full story to come: the brief, the idea, the details and the memory.]'),
         ('10', 'wedding', 'Civil marriage · Africa', 'Vows by the Ocean', '[Full story to come: the brief, the idea, the details and the memory.]'),
         ('15', 'celebration', 'Private celebration · [City]', '[Distinctive occasion name]', '[Full story to come: the brief, the idea, the details and the memory.]'),
         ('05', 'corporate', 'Corporate experience · [City]', '[Distinctive occasion name]', '[Full story to come: the brief, the idea, the details and the memory.]'),
         ('06', 'talent', 'Talent & entertainment · [City]', '[Distinctive occasion name]', '[Full story to come: the brief, the idea, the details and the memory.]')]
cards = ''.join(f'<button class="wc" data-cat="{cat}" data-k="{k}" data-t="{t}" data-d="{d}" data-rv><div class="im"><img src="img/{im}.jpg" alt="" loading="lazy"></div><small>{k}</small><b>{t}</b></button>' for im, cat, k, t, d in CARDS)
MONT = ['08', '16', '09', '14', '10', '15']
work2_css = work_css + '''
#gallery .h p{max-width:46ch}
.montage{position:relative;aspect-ratio:21/9;overflow:hidden;margin-bottom:clamp(30px,5vh,50px)}
.montage img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;animation:mont 30s infinite}
''' + ''.join(f'.montage img:nth-child({i + 1}){{animation-delay:{i * 5}s}}' for i in range(len(MONT))) + '''
@keyframes mont{0%{opacity:0;transform:scale(1.08)}3%{opacity:1}17%{opacity:1}21%{opacity:0;transform:scale(1)}100%{opacity:0}}
@media (max-width:700px){.montage{aspect-ratio:4/3}}
#gallery .bar{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:16px;margin-bottom:clamp(26px,4vh,40px)}
#feat .act p{font-size:16px}
#feat .act .ph-t{color:rgba(247,241,231,.6)}
#feat .ctas{margin-top:28px}'''
mont = ''.join(f'<img src="img/{im}.jpg" alt=""{"" if i == 0 else " loading=lazy"}>' for i, im in enumerate(MONT))
work2_body = f'''<section class="sec pad" id="gallery">
<div class="h"><div><h1 class="t1 two">Made for the Moment.<br><em>Remembered Long After.</em></h1><p>Every occasion has a story behind it. Here are a few we have had the pleasure of bringing to life.</p></div></div>
<div class="montage" aria-hidden="true">{mont}</div>
<div class="bar"><div id="filters" role="group" aria-label="Filter stories"><button data-f="all" aria-pressed="true">All</button><button data-f="wedding" aria-pressed="false">Weddings</button><button data-f="celebration" aria-pressed="false">Celebrations</button><button data-f="corporate" aria-pressed="false">Corporate</button><button data-f="talent" aria-pressed="false">Talent</button></div></div>
<div id="grid">{cards}</div></section>
<section class="sec pad rule" id="feat">
<figure data-rv="clip"><img src="img/08.jpg" alt="A floral mandap in a palace garden at golden hour"></figure>
<div><h2 class="t2">The Garden of a <em>Thousand Blooms.</em></h2>
<div class="meta"><div><b>Wedding &amp; sangeet</b>Type</div><div><b>Udaipur</b>City</div><div><b>[Year]</b>Year</div><div><b>[Guests / Days]</b>Scale</div></div>
<div class="act" data-rv><small>The brief</small><p class="ph-t">[What the host wanted people to feel, in one honest sentence.]</p></div>
<div class="act" data-rv><small>The idea</small><p class="ph-t">[The creative thought that made this occasion different.]</p></div>
<div class="act" data-rv><small>The details</small><p class="ph-t">[Three specific decisions that brought the idea to life: a design choice, a guest experience and a production challenge solved.]</p></div>
<div class="act" data-rv><small>The memory</small><p class="ph-t">[A real moment, a real reaction or an approved client quote.]</p></div>
<p class="note">Photography: [Photographer credit]</p>
<div class="ctas"><a class="btn solid" href="enquire.html">Imagine Something Together</a></div></div></section>
<div id="sheet" aria-hidden="true"><div class="in" role="dialog" aria-modal="true" aria-labelledby="st"><button class="btn line" id="sheetClose">Close</button><img alt=""><div class="tx"><small id="sk"></small><h2 class="t2" id="st"></h2><p id="sd"></p><div class="ctas"><a class="btn solid" href="enquire.html">Imagine Something Together</a></div></div></div></div>'''
page('work.html', 'work', 'Work · Astute', 'Work',
     'The portfolio page of a luxury events company: a slow montage of event photographs, filters for weddings, celebrations, corporate and talent, an asymmetric gallery of stories that open in a side panel, and a case-study template for a featured wedding.',
     work2_css, work2_body, {}, '')

# =============================== CLIENT WORDS ===============================
words2_body = f'''<section class="sec" id="heard">
<div><p class="eyebrow">Client words</p><h1 class="t1">Some Things Are Better Said by <em>the People Who Were There.</em></h1>
<p class="lead">The photographs tell one part of the story. Our clients tell the rest.</p>
<div class="nav"><button class="btn line" id="lprev" aria-label="Previous letter">Back</button><button class="btn solid" id="lnext">Next letter</button><span id="lcount" aria-live="polite"></span></div>
<p style="margin-top:22px;font-size:13px;color:rgba(233,218,210,.72)">Letters will be added with each client’s approval. Swipe the top letter, or use the arrow keys.</p></div>
<div id="letters" tabindex="0" aria-label="Letters from clients">{letters}</div></section>'''
page('words.html', 'words', 'Client words · Astute', 'Client words',
     'The testimonials page of a luxury events company, shown as a stack of letter-style cards with wax seals that the visitor flips through by button, swipe or arrow keys.',
     words_css, words2_body, {}, '')

# =============================== ENQUIRE ===============================
OPTS = ['Wedding', 'Private celebration', 'Corporate experience', 'Talent & entertainment', 'Something else']
BUDGET = ['Under ₹50 lakh', '₹50 lakh–₹1 crore', '₹1–3 crore', '₹3 crore+', 'Prefer to discuss']
opts = ''.join(f'<label><input type="radio" name="occasion" value="{o}"{" required" if i == 0 else ""}>{o.replace("&", "&amp;")}</label>' for i, o in enumerate(OPTS))
bud = ''.join(f'<label><input type="radio" name="budget" value="{b}">{b}</label>' for b in BUDGET)
enq2_css = enq_css + '''
#ask .lede{font:17px/1.5 var(--sans)!important;color:var(--ivory);max-width:44ch}
#ask h1{font-size:min(var(--t1),3.6vw);white-space:nowrap}
@media (max-width:900px){#ask h1{font-size:min(var(--t1),calc((100vw - 2*var(--gut))/10.5))}}
.fl+.fl{margin-top:6px}
.dd,.dp{position:relative}
.ddb{width:100%;display:flex;align-items:center;justify-content:space-between;gap:12px;font:16px var(--sans);color:rgba(247,241,231,.5);text-align:left;background:rgba(20,7,9,.6);border:1px solid rgba(198,154,135,.35);padding:12px 14px;min-height:48px;cursor:pointer;border-radius:0}
.ddb::after{content:"";width:8px;height:8px;border-right:1.5px solid var(--lake);border-bottom:1.5px solid var(--lake);transform:translateY(-3px) rotate(45deg);transition:transform .3s}
.dp .ddb::after{width:14px;height:12px;border:1.5px solid var(--lake);border-top-width:4px;border-radius:2px;transform:none}
.open .ddb{border-color:var(--lake)}.dd.open .ddb::after{transform:translateY(2px) rotate(-135deg)}
.set .ddb{color:var(--ivory)}
.ddb:focus-visible,.ddl li:focus-visible,.dpp button:focus-visible{outline:2px solid var(--lake);outline-offset:1px}
.ddl,.dpp{position:absolute;z-index:20;top:calc(100% + 6px);left:0;background:#1c0a0e;border:1px solid rgba(198,154,135,.35);box-shadow:0 24px 60px rgba(0,0,0,.55);animation:ddIn .25s cubic-bezier(.2,.7,.2,1)}
@keyframes ddIn{from{opacity:0;transform:translateY(-6px)}}
.ddl{right:0;list-style:none;margin:0;padding:6px 0;max-height:260px;overflow:auto;overscroll-behavior:contain}
.ddl li{padding:11px 16px;font-size:15px;color:var(--ivory);cursor:pointer}
.ddl li:hover,.ddl li:focus{background:rgba(198,154,135,.14);outline:0}
.ddl li[aria-selected=true]{color:var(--lake)}
.ddl li[data-v="Outside India"]{border-top:1px solid rgba(198,154,135,.18);margin-top:6px;padding-top:15px}
.dpp{width:min(320px,100%);padding:16px}
.up .ddl,.up .dpp{top:auto;bottom:calc(100% + 6px)}
.dph{display:flex;align-items:center;justify-content:space-between;margin-bottom:12px}
.dph b{font:350 20px var(--serif);color:var(--ivory)}
.dph button{width:34px;height:34px;border:1px solid rgba(198,154,135,.3);background:none;cursor:pointer;position:relative;border-radius:6px}
.dph button::after{content:"";position:absolute;left:50%;top:50%;width:7px;height:7px;border-left:1.5px solid var(--ivory);border-bottom:1.5px solid var(--ivory);transform:translate(-30%,-50%) rotate(45deg)}
.dph .nx::after{transform:translate(-70%,-50%) rotate(-135deg)}
.dph button:disabled{opacity:.25;cursor:default}
.dpw,.dpg{display:grid;grid-template-columns:repeat(7,1fr);gap:2px;text-align:center}
.dpw span{font-size:11px;color:var(--lake);padding-bottom:6px}
.dpg button{aspect-ratio:1;border:0;background:none;color:var(--ivory);font:14px var(--sans);cursor:pointer;border-radius:6px}
.dpg button:hover:not(:disabled){background:rgba(198,154,135,.16)}
.dpg button:disabled{opacity:.22;cursor:default}
.dpg button.td{box-shadow:inset 0 0 0 1px rgba(198,154,135,.5)}
.dpg button[aria-pressed=true]{background:var(--lake);color:#1c0a0e}
.dpf{display:flex;justify-content:space-between;gap:10px;margin-top:12px;padding-top:12px;border-top:1px solid rgba(198,154,135,.18)}
.dpf button{background:none;border:0;padding:6px 0;color:var(--lake);font:13px var(--sans);cursor:pointer;text-decoration:underline;text-underline-offset:3px}
.dpf button:hover{color:var(--ivory)}
.sub{font-size:13px;color:var(--lake);margin:18px 0 8px}
#direct .g{grid-template-columns:repeat(auto-fit,minmax(180px,1fr))}
#direct .lead{max-width:48ch;margin:-10px 0 clamp(28px,5vh,44px)}'''
enq2_body = f'''<section class="sec" id="ask" data-scene="stage" data-img="01" data-mode="form" data-name="Begin">
<div><h1 class="shadow">Every Remarkable Event <em>Begins Somewhere.</em></h1>
<p class="lede">Sometimes with a date and a venue. Sometimes with nothing more than an idea. Tell us a little about what you are imagining, and we will take the conversation from there.</p></div>
<div class="card">
<form id="enq" novalidate>
<div class="fp"><span id="fstep">1 of 5</span><i><b id="fbar"></b></i></div>
<fieldset><legend class="sr">Your details</legend>
<label class="fl">Your name*<input id="fname" type="text" name="name" required autocomplete="name"></label>
<label class="fl">Email*<input type="email" name="email" required autocomplete="email"></label>
<label class="fl">WhatsApp or phone<input type="tel" name="phone" autocomplete="tel"></label></fieldset>
<fieldset hidden><legend>What are we celebrating?</legend><div class="opts">{opts}</div></fieldset>
<fieldset hidden><legend>City or venue</legend>
<div class="fl"><span class="sr" id="whereL">City</span><div class="dd"><button type="button" class="ddb" aria-haspopup="listbox" aria-expanded="false" aria-labelledby="whereL"><span class="v">Select a city</span></button><ul class="ddl" role="listbox" aria-labelledby="whereL" hidden><li role="option" aria-selected="false" data-v="Rajkot">Rajkot</li><li role="option" aria-selected="false" data-v="Ahmedabad">Ahmedabad</li><li role="option" aria-selected="false" data-v="Surat">Surat</li><li role="option" aria-selected="false" data-v="Vadodara">Vadodara</li><li role="option" aria-selected="false" data-v="Mumbai">Mumbai</li><li role="option" aria-selected="false" data-v="Delhi NCR">Delhi NCR</li><li role="option" aria-selected="false" data-v="Jaipur">Jaipur</li><li role="option" aria-selected="false" data-v="Udaipur">Udaipur</li><li role="option" aria-selected="false" data-v="Goa">Goa</li><li role="option" aria-selected="false" data-v="Outside India" data-other>Outside India</li><li role="option" aria-selected="false" data-v="Somewhere else" data-other>Somewhere else</li><li role="option" aria-selected="false" data-v="Not decided yet">Not decided yet</li></ul><input type="hidden" name="where"></div></div>
<label class="fl ddo" hidden>City or venue<input type="text" name="where_detail" autocomplete="address-level2"></label>
<div class="fl"><span id="whenL">Approximate date</span><div class="dp"><button type="button" class="ddb" aria-haspopup="dialog" aria-expanded="false" aria-labelledby="whenL"><span class="v">Select a date</span></button><div class="dpp" role="dialog" aria-label="Choose a date" hidden><div class="dph"><button type="button" class="pv" aria-label="Previous month"></button><b class="mt" aria-live="polite"></b><button type="button" class="nx" aria-label="Next month"></button></div><div class="dpw"><span>Mo</span><span>Tu</span><span>We</span><span>Th</span><span>Fr</span><span>Sa</span><span>Su</span></div><div class="dpg"></div><div class="dpf"><button type="button" class="om"></button><button type="button" class="ns">Not decided yet</button></div></div><input type="hidden" name="when"></div></div></fieldset>
<fieldset hidden><legend>Guest count</legend>
<div class="range"><output id="gval" for="guests">200</output><input type="range" id="guests" name="guests" min="20" max="1500" step="10" value="200" aria-label="Guest count"></div>
<p class="sub">Budget range (optional)</p><div class="opts" role="radiogroup" aria-label="Budget range (optional)">{bud}</div></fieldset>
<fieldset hidden><legend>Tell us what you are imagining</legend>
<label class="fl"><textarea name="imagining" aria-label="Tell us what you are imagining"></textarea></label></fieldset>

<div class="fnav"><button type="button" class="btn line" id="fback">Back</button><button type="submit" class="btn solid" id="fnext" data-last="Send Your Enquiry">Continue</button></div>
<p class="priv">Your details stay with Astute and are used to respond to your enquiry.</p>
</form>
<div id="thanks" role="status"><h2>Thank you for reaching out.</h2>
<p>We look forward to hearing your story.</p><p>Someone from our team will be in touch personally.</p>
<small>Design prototype: this form does not send anything yet.</small></div>
</div></section>
<section class="sec" id="direct">
<div><h2>Prefer a <em>conversation?</em></h2>
<p class="lead">Message us on WhatsApp, email us or arrange a visit to our Rajkot office.</p>
<div class="g"><div><small>WhatsApp</small><b>[WhatsApp]</b></div><div><small>Email</small><b>[Email]</b></div><div><small>Visit</small><b>[Address]</b></div><div><small>Instagram</small><b>[Instagram]</b></div><div><small>LinkedIn</small><b>[LinkedIn]</b></div></div></div>
</section>'''
page('enquire.html', 'enquire', 'Begin a conversation · Astute', 'Begin a conversation',
     'The enquiry page of a luxury events company. A five-step form asks what is being celebrated, city and date, guests and budget, what the client imagines and contact details, while a 3D velvet stage curtain behind it opens a little more with every answer. Contact options follow.',
     enq2_css, enq2_body, {})

# drop the old page name and tidy fonts as the other builds do
if os.path.exists('story.html'):
    os.remove('story.html')
for f in ['index.html', 'about.html', 'occasions.html', 'approach.html', 'work.html', 'words.html', 'enquire.html']:
    h = open(f).read()
    h = re.sub(r'font:italic (400 )?(clamp\([^)]*\)|\d+px)(/[\d.]+)? var\(--serif\)', fix_font, h)
    h = h.replace('font-style:italic', 'font-style:normal').replace('rgba(233,218,210,.55)', 'rgba(233,218,210,.72)')
    HS = "<script>(function(){var h=new URLSearchParams(location.search).get('hero');try{if(h)sessionStorage.setItem('astuteHero',h);else h=sessionStorage.getItem('astuteHero')}catch(e){}document.documentElement.dataset.hero=['velvet','monogram','film'].indexOf(h)>-1?h:'velvet'})()</script>"
    if 'astuteHero' not in h.split('<main')[0]:
        h = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + HS, h, count=1)
    open(f, 'w').write(h)
print('v2 pages written')
