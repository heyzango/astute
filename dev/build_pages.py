exec(open('build_head.py').read())

def band(h, p='Tell us what you imagine, even if it is only a feeling.'):
    return f'''<section class="sec band rule" id="next"><div><h2>{h}</h2><p>{p}</p></div>
<div class="ctas"><a class="btn solid" href="enquire.html">Begin a conversation</a><a class="btn line" href="enquire.html">WhatsApp us</a></div></section>'''

# ---------------- OUR STORY ----------------
story_css = HOV + '''
#begin{min-height:100vh;min-height:100svh;display:grid;grid-template-columns:minmax(0,6fr) minmax(0,5fr);gap:clamp(28px,5vw,90px);align-items:center;padding:clamp(110px,15vh,150px) var(--gut) clamp(50px,8vh,90px)}
#begin h1 em{display:block}
#begin .lead{margin-top:26px;max-width:44ch}
#begin .meta{margin-top:34px;display:flex;gap:28px;font:italic 18px var(--serif);color:var(--lake)}
#arch{position:relative;height:min(76vh,700px);width:100%;max-width:520px;justify-self:end}
#arch svg{position:absolute;inset:-1px;width:calc(100% + 2px);height:calc(100% + 2px);pointer-events:none}
#arch .cap{position:absolute;left:0;right:0;bottom:-34px;text-align:center;font:italic 15px var(--serif);color:var(--lake)}
@media (max-width:900px){#begin{grid-template-columns:1fr}#arch{justify-self:center;height:62vh;max-width:420px}}
#read{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,9fr);gap:clamp(24px,5vw,80px)}
#read .side{position:sticky;top:120px;align-self:start}
#read .cols{columns:2 320px;column-gap:clamp(28px,4vw,56px);font-size:17px;line-height:1.75}
#read .cols p+p{margin-top:1.1em}
#read .cols>p:first-child::first-letter{float:left;font:400 5.6em/.8 var(--serif);color:var(--lake);margin:.06em .1em 0 0}
#read blockquote{column-span:all;margin:clamp(36px,6vh,60px) 0;padding:clamp(26px,4vh,40px) 0;border-top:1px solid rgba(198,154,135,.3);border-bottom:1px solid rgba(198,154,135,.3);display:grid;grid-template-columns:minmax(0,1fr) auto;gap:28px;align-items:center}
#read blockquote p{font:350 clamp(24px,2.4vw,36px)/1.25 var(--serif);color:var(--ivory);max-width:36ch}
#read blockquote cite{display:block;margin-top:14px;font:normal 15px var(--sans);color:var(--lake)}
#read blockquote .ph{width:clamp(110px,12vw,170px);aspect-ratio:4/5}
@media (max-width:900px){#read{grid-template-columns:1fr}#read .side{position:static}#read blockquote{grid-template-columns:1fr}}
#word{text-align:center;display:grid;justify-items:center;gap:14px}
#word .w1{font:400 var(--t1)/1 var(--serif);color:var(--ivory)}
#word .w2{font:italic 20px var(--serif);color:var(--lake)}
#word p{max-width:52ch;margin-top:8px}
#values .h{display:flex;flex-wrap:wrap;justify-content:space-between;gap:20px;align-items:flex-end;margin-bottom:clamp(40px,7vh,70px)}
#values .v{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,7fr);gap:clamp(24px,5vw,80px);align-items:center;padding:clamp(28px,5vh,48px) 0;border-top:1px solid rgba(198,154,135,.25)}
#values .v:nth-child(even){grid-template-columns:minmax(0,7fr) minmax(0,4fr)}
#values .v:nth-child(even) figure{order:2}
#values figure{margin:0;aspect-ratio:5/4;overflow:hidden}
#values figure img{width:100%;height:100%;object-fit:cover}
#values .v small{display:block;font:italic 18px var(--serif);color:var(--lake);margin-bottom:10px}
#values .v p{margin-top:14px;max-width:46ch}
@media (max-width:800px){#values .v,#values .v:nth-child(even){grid-template-columns:1fr}#values .v:nth-child(even) figure{order:0}}
#team .h{display:flex;flex-wrap:wrap;justify-content:space-between;gap:20px;align-items:flex-end;margin-bottom:clamp(36px,6vh,60px)}
#team .h p{max-width:40ch}
#team .grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(12px,2vw,24px)}
#team .ph{aspect-ratio:3/4}
#team .n{display:flex;flex-wrap:wrap;gap:clamp(28px,6vw,90px);margin-top:clamp(40px,7vh,70px);padding-top:26px;border-top:1px solid rgba(198,154,135,.25)}
#team .n div{font:400 clamp(36px,3.6vw,58px)/1 var(--serif);color:var(--ivory)}
#team .n small{display:block;margin-top:8px;font:14px/1.3 var(--sans);color:var(--lake);max-width:18ch}
@media (max-width:800px){#team .grid{grid-template-columns:repeat(2,minmax(0,1fr))}}'''
ARCH = '<svg viewBox="0 0 400 500" preserveAspectRatio="none" aria-hidden="true"><path fill="#140709" fill-rule="evenodd" d="M-2 -2H402V502H-2Z M24 500V214C24 118 96 52 200 16C304 52 376 118 376 214V500Z"/><path fill="none" stroke="#C9A15A" stroke-width="1.2" vector-effect="non-scaling-stroke" d="M24 500V214C24 118 96 52 200 16C304 52 376 118 376 214V500"/><path fill="none" stroke="#C9A15A" stroke-opacity=".45" stroke-width="1" vector-effect="non-scaling-stroke" d="M10 500V210C10 108 88 36 200 0C312 36 390 108 390 210V500"/></svg>'
VALS = [('02', 'We listen first', 'Every occasion starts as a conversation', 'Before a single sketch, we want to know your people, your traditions and the feeling you hope to leave behind.'),
        ('09', 'Detail is devotion', 'A thousand small things, done with care', 'The marigold count, the walk from car to stage, the song for the last dance. Nothing is too small to matter.'),
        ('17', 'One team, start to finish', 'The same hands, from idea to last light', 'Design, production and hospitality under one roof, so nothing gets lost between people.'),
        ('13', 'Calm on the day', "We worry, so you don't have to", 'By the time guests arrive we are several steps ahead. You get to be a guest at your own occasion.')]
vals = ''.join(f'<div class="v"><figure data-rv="clip"><img src="img/{im}.jpg" alt="" loading="lazy"></figure><div data-rv><h3 class="t2">{k}.</h3><p>{t}. {d}</p></div></div>' for im, k, t, d in VALS)
story_body = f'''<section class="sec" id="begin" data-scene="lanterns" data-window="#arch" data-name="Beginning">
<div><p class="eyebrow">Our story</p><h1 class="t1">It began with <em>one Navratri.</em></h1>
<p class="lead">A ground in Rajkot, hundreds of lights, and a founder of twenty watching people walk into something that had existed only as an idea weeks before.</p>
<div class="meta"><span>Rajkot</span><span>Since 2014</span></div></div>
<div id="arch"><img class="fb" src="img/07.jpg" alt="">{ARCH}<p class="cap">Lanterns over the first Navratri</p></div>
</section>
<section class="sec pad" id="read">
<div class="side"><p class="eyebrow">How it started</p><h2 class="t2">From one ground <em>to whole worlds.</em></h2></div>
<div class="cols" data-rv>
<p>Astute began the way most good occasions do: with someone who cared a little too much about how a night would feel. Darshit Parsana was twenty when he organised his first Navratri in Rajkot, and he spent most of it watching the faces of people walking in.</p>
<p>That feeling, of a space transformed and a crowd that knows it, became the work. Astute was founded in Rajkot in 2014, and the same instinct still shapes every brief: start with the people, then build the world around them.</p>
<blockquote><div><p>“I still remember watching people walk into something that had existed only as an idea weeks before. That moment never left me.”</p><cite>Darshit Parsana, founder</cite></div><div class="ph"><img src="brand/monogram-rose.png" alt=""><span>Portrait</span></div></blockquote>
<p>Twelve years on, one team designs and produces weddings, private celebrations, brand experiences and live entertainment, from Gujarat to wherever the story takes us.</p>
<p>The scale has changed. The question we ask first has not: how should this feel for the people who are there?</p>
</div></section>
<section class="sec pad rule" id="word"><p class="w1" data-rv>Astute</p><p class="w2">adjective · quick to see what others miss</p>
<p data-rv>It is the name we chose, and the way we like to work: noticing the small things that make an occasion feel like it was made for exactly these people.</p></section>
<section class="sec pad" id="values"><p class="ghost" aria-hidden="true">What we believe.</p><div class="h"><h2 class="t2">What we <em>believe.</em></h2><p>Four promises we keep, at every scale.</p></div>{vals}</section>
<section class="sec pad rule" id="team"><div class="h"><h2 class="t2">The people behind <em>the curtain.</em></h2><p>Designers, producers, hosts and makers. One team that stays with you from the first conversation to the last guest.</p></div>
<div class="grid">{''.join('<div class="ph" data-rv><img src="brand/monogram-rose.png" alt=""><span>Portrait: [Name], [Role]</span></div>' for _ in range(4))}</div>
<div class="n"><div>2014<small>Founded in Rajkot</small></div><div>12<small>Years of occasions</small></div><div>1<small>Team, first brief to last guest</small></div></div></section>'''
page('story.html', 'story', 'Our story · Astute', 'Our story',
     'The story page of a luxury events company, laid out as an editorial long-read. A 3D scene of rising paper lanterns sits inside an arch-shaped window beside the title, followed by the founding story with a drop cap and pull quote, a dictionary-style definition of the name, four values with images and the team.',
     story_css, story_body, {}, band('Your story could be <em>the next one.</em>'))

# ---------------- OCCASIONS ----------------
RING = [{'img': x} for x in ['03', '08', '14', '04', '02', '15', '05', '16', '13', '06', '07', '12']]
occ_css = HOV + '''
#ring .shade{position:absolute;inset:auto 0 0 0;height:60%;background:linear-gradient(transparent,rgba(20,7,9,.92) 70%);pointer-events:none;opacity:clamp(0,var(--p,0)*12,1)}
#ring .intro{position:absolute;inset:0;display:grid;place-items:center;text-align:center;padding:0 24px;background:radial-gradient(55% 50% at 50% 50%,rgba(20,7,9,.7),transparent);opacity:clamp(0,1 - var(--p,0)*16,1)}
#ring .intro p{margin-top:18px;font:italic 19px var(--serif);color:var(--lake)}
#ring .occ{position:absolute;left:var(--gut);right:var(--gut);bottom:clamp(34px,7vh,72px);display:grid;opacity:clamp(0,(var(--p,0) - .03)*14,1)}
#ring .o{grid-area:1/1;display:grid;grid-template-columns:minmax(0,6fr) minmax(0,5fr);gap:18px clamp(24px,5vw,80px);align-items:end;opacity:0;transform:translateY(30px);transition:opacity .7s,transform .9s cubic-bezier(.2,.7,.1,1);pointer-events:none}
#ring .o.on{opacity:1;transform:none;pointer-events:auto}
#ring .o h2 small{display:block;font:italic 19px/1.3 var(--serif);color:var(--lake);margin-bottom:8px}
#ring .o p{max-width:44ch}
#ring .o ul{list-style:none;margin:16px 0 18px;padding:0;display:flex;flex-wrap:wrap;gap:8px}
#ring .o li{font-size:13px;padding:6px 12px;border:1px solid rgba(198,154,135,.4);border-radius:999px}
#ring .bars{position:absolute;top:clamp(100px,13.5vh,134px);right:var(--gut);display:flex;gap:6px;width:min(240px,40vw)}
#ring .bars i{flex:1;height:2px;background:rgba(198,154,135,.25);overflow:hidden}
#ring .bars i b{display:block;height:100%;background:var(--ivory);transform-origin:left;transform:scaleX(var(--f,0))}
@media (max-width:800px){#ring .o{grid-template-columns:1fr}#ring .o ul{display:none}#ring .bars{top:auto;bottom:14px;left:var(--gut);width:auto}}
#roof .h{display:flex;flex-wrap:wrap;justify-content:space-between;gap:24px;align-items:flex-end;margin-bottom:clamp(36px,6vh,60px)}
#roof .h p{max-width:40ch}
#roof .row{display:grid;grid-template-columns:minmax(0,6fr) minmax(0,5fr);gap:12px 40px;align-items:baseline;padding:24px 0;border-top:1px solid rgba(198,154,135,.25)}
#roof .row:last-child{border-bottom:1px solid rgba(198,154,135,.25)}
#roof .row h3{transition:color .4s,transform .6s cubic-bezier(.2,.7,.1,1)}
#roof .row:hover h3{color:var(--lake);transform:translateX(20px);font-style:italic}
@media (max-width:800px){#roof .row{grid-template-columns:1fr}}
#route{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:clamp(28px,5vw,80px);align-items:center}
#route .t p{margin-top:16px;max-width:36ch}
#route svg{width:100%;height:auto;overflow:visible}
#route .path{fill:none;stroke:#C9A15A;stroke-width:1.5;stroke-dasharray:1400;stroke-dashoffset:calc(1400 - min(1,max(0,(var(--q,0) - .15)*2.2))*1400)}
#route .ghost{fill:none;stroke:rgba(198,154,135,.25);stroke-width:1;stroke-dasharray:4 8}
#route .pt{opacity:min(1,max(0,(var(--q,0) - var(--at))*8));transition:opacity .3s}
#route text{font:400 24px Newsreader,Times,serif;fill:#F7F1E7}
#route text.s{font:13px "Inter Tight",sans-serif;fill:rgba(247,241,231,.75)}
@media (max-width:800px){#route{grid-template-columns:1fr}}'''
OCC = [('Weddings', 'Two families. <em>One story.</em>', 'A hundred rituals, a thousand guests, one unforgettable celebration, shaped around your people and the way you want to remember them.', ['Mehendi, haldi and sangeet', 'Pheras and reception', 'Destination weddings', 'Guest travel and stays', 'Décor, light and sound'], 'Plan your wedding'),
       ('Private celebrations', 'The people <em>you love.</em>', 'Milestone birthdays, anniversaries, long-overdue reunions. Intimate evenings designed with feeling, down to the last candle.', ['Milestone birthdays', 'Anniversaries', 'Engagements', 'Reunions and house parties', 'Themed evenings'], 'Plan a celebration'),
       ('Corporate experiences', 'Your brand, <em>in the room.</em>', 'Launches, openings, galas and conferences with presence and polish, where every detail says exactly who you are.', ['Launches and openings', 'Dealer and partner meets', 'Award nights and galas', 'Conferences', 'Brand activations'], 'Plan a brand experience'),
       ('Talent &amp; entertainment', 'The spotlight <em>is theirs.</em>', 'The right artist can change the energy of an entire night. We find them, book them, and handle everything before the first note.', ['Singers and live bands', 'DJs and live acts', 'Anchors and hosts', 'Choreography', 'Celebrity appearances'], 'Enquire about talent')]
occ_items = ''.join(f'''<div class="o{' on' if i == 0 else ''}"><h2 class="t2"><small>{n}</small>{h}</h2><div><p>{d}</p><ul>{''.join(f'<li>{x}</li>' for x in L)}</ul><a class="ul" href="enquire.html">{c}</a></div></div>''' for i, (n, h, d, L, c) in enumerate(OCC))
ROOF = [('Concept &amp; design', 'Mood, story, colour and flow, drawn and agreed before anything is built.', '01'), ('Décor &amp; florals', 'Mandaps, stages, tablescapes and installations, made by our own makers.', '08'), ('Production &amp; technical', 'Light, sound, LED, rigging and show-calling, run to the second.', '05'), ('Hospitality &amp; guest care', 'Arrivals, stays, travel and the small kindnesses guests remember.', '15'), ('Talent &amp; entertainment', 'Artists, anchors, choreographers and celebrity appearances.', '06')]
roof_rows = ''.join(f'<div class="row" data-hover-img="{im}"><h3 class="t3">{t}</h3><p>{d}</p></div>' for t, d, im in ROOF)
PTS = [(90, 380, 'Rajkot', 'Where it began', 0.12), (470, 170, 'Udaipur', 'Palace gardens and lakes', 0.32), (860, 390, 'Africa', 'Vows by the ocean', 0.52)]
pts = ''.join(f'<g class="pt" style="--at:{a}"><circle cx="{x}" cy="{y}" r="7" fill="#F7F1E7"/><circle cx="{x}" cy="{y}" r="16" fill="none" stroke="#C9A15A" stroke-opacity=".5"/><text x="{x}" y="{y - 30}" text-anchor="middle">{n}</text><text class="s" x="{x}" y="{y + 40}" text-anchor="middle">{d}</text></g>' for x, y, n, d, a in PTS)
occ_body = f'''<section class="sec" id="ring" data-scene="ring" data-list="ring" data-name="Four occasions" style="height:400vh">
<div class="stick"><img class="fb" src="img/03.jpg" alt=""><div class="shade"></div>
<div class="bars" data-bars><i><b></b></i><i><b></b></i><i><b></b></i><i><b></b></i></div>
<div class="intro"><div><p class="eyebrow">Occasions</p><h1 class="t1">Four ways <em>to gather.</em></h1><p>Scroll, and the room turns around you.</p></div></div>
<div class="occ" data-steps="k">{occ_items}</div></div></section>
<section class="sec pad" id="roof"><p class="ghost" aria-hidden="true">Under one roof.</p><div class="h"><h2 class="t2">Everything, <em>under one roof.</em></h2><p>Whatever the occasion, the same five crafts come together, led by one producer who knows every detail.</p></div>{roof_rows}</section>
<section class="sec pad rule" id="route"><div class="t"><p class="eyebrow">Where we work</p><h2 class="t2">From Rajkot, to <em>wherever your story takes us.</em></h2><p>Our team travels with the occasion: the makers, the producers and the people who already know how you like things done.</p></div>
<svg viewBox="0 0 1000 480" role="img" aria-label="A route from Rajkot to Udaipur to Africa, and on to your destination"><path class="ghost" d="M90 380 Q 240 120 470 170 Q 720 220 860 390 Q 930 470 980 300"/><path class="path" d="M90 380 Q 240 120 470 170 Q 720 220 860 390"/>{pts}<text class="s" x="975" y="285" text-anchor="end">[Your destination]</text></svg></section>'''
page('occasions.html', 'occasions', 'Occasions · Astute', 'Occasions',
     'The occasions page of a luxury events company. The visitor stands inside a 3D ring of event photographs that turns as they scroll through weddings, private celebrations, corporate experiences and talent, then browses five crafts with pictures that follow the pointer and watches a gold route draw from Rajkot to Udaipur to Africa.',
     occ_css, occ_body, {'ring': RING}, band('Which one <em>is yours?</em>'))

# ---------------- APPROACH ----------------
appr_css = '''
#build .intro{position:absolute;left:var(--gut);right:var(--gut);bottom:clamp(56px,11vh,120px);opacity:clamp(0,1 - var(--p,0)*16,1)}
#build .intro h1 em{display:block}
#build .intro .lead{max-width:44ch;margin-top:22px}
#build .real{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;--r:min(1,max(0,(var(--p,0) - .8)*6.5));clip-path:circle(calc(var(--r)*90%) at 66% 46%);transform:scale(calc(1.08 - var(--r)*.08))}
#build .realshade{position:absolute;inset:0;background:linear-gradient(90deg,rgba(20,7,9,.9),rgba(20,7,9,.35) 50%,transparent 75%);opacity:min(1,max(0,(var(--p,0) - .84)*8));pointer-events:none}
@media (max-width:800px){#build .real{clip-path:circle(calc(var(--r)*120%) at 50% 36%)}#build .realshade{background:linear-gradient(transparent 30%,rgba(20,7,9,.9) 70%)}}
#build .panel{position:absolute;left:var(--gut);top:50%;transform:translateY(-50%);width:min(420px,38vw);opacity:clamp(0,(var(--p,0) - .09)*10,1)}
#build .st{display:grid}
#build .st>div{grid-area:1/1;opacity:0;transform:translateY(24px);transition:opacity .7s,transform .9s cubic-bezier(.2,.7,.1,1)}
#build .st>div.on{opacity:1;transform:none}
#build .st small{display:block;font:italic 19px var(--serif);color:var(--lake);margin-bottom:8px}
#build .st p{margin-top:14px}
#build .st .get{margin-top:16px;padding-top:12px;border-top:1px solid rgba(198,154,135,.3);font:italic 17px var(--serif);color:var(--ivory)}
#build .prog{position:absolute;left:var(--gut);bottom:clamp(30px,6vh,56px);display:flex;gap:22px;font:italic 15px var(--serif);color:rgba(198,154,135,.55);opacity:clamp(0,(var(--p,0) - .05)*10,1)}
#build .prog span{position:relative;padding-top:10px}
#build .prog span::before{content:"";position:absolute;top:0;left:0;right:0;height:1px;background:currentColor}
#build .prog span.on{color:var(--ivory)}
@media (max-width:800px){#build .panel{top:auto;bottom:clamp(70px,12vh,110px);transform:none;width:auto;right:var(--gut);background:linear-gradient(transparent,rgba(20,7,9,.85) 25%);padding-top:30px}}
#day .h{text-align:center;max-width:640px;margin:0 auto clamp(50px,8vh,90px)}
#day .h p{margin-top:14px}
#day .tl{position:relative;max-width:1100px;margin:0 auto}
#day .tl::before{content:"";position:absolute;left:50%;top:0;bottom:0;width:1px;background:rgba(198,154,135,.2)}
#day .tl::after{content:"";position:absolute;left:50%;top:0;width:1px;height:100%;background:#C9A15A;transform-origin:top;transform:scaleY(min(1,max(0,(var(--q,0) - .18)*1.7)))}
#day .e{position:relative;display:grid;grid-template-columns:1fr 1fr;gap:clamp(40px,8vw,120px);align-items:center;padding:clamp(24px,4vh,40px) 0}
#day .e::before{content:"";position:absolute;left:50%;top:50%;width:11px;height:11px;margin:-5px 0 0 -5px;border-radius:50%;background:var(--ink);border:1px solid #C9A15A;z-index:1}
#day .e:nth-child(even) .tx{order:2}
#day .e:nth-child(odd) .tx{text-align:right;justify-self:end}
#day .tx{max-width:36ch}
#day .tx small{display:block;font:italic 18px var(--serif);color:var(--lake);margin-bottom:6px}
#day .tx p{margin-top:10px}
#day figure{margin:0;aspect-ratio:3/2;overflow:hidden}
#day figure img{width:100%;height:100%;object-fit:cover}
@media (max-width:800px){#day .tl::before,#day .tl::after{left:6px}#day .e::before{left:6px}#day .e{grid-template-columns:1fr;gap:16px;padding-left:34px}#day .e:nth-child(even) .tx{order:0}#day .e:nth-child(odd) .tx{text-align:left;justify-self:start}}
#promises h2{margin-bottom:clamp(36px,6vh,60px);max-width:14ch}
#promises .g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(24px,4vw,60px)}
#promises .g div{padding-top:20px;border-top:1px solid rgba(198,154,135,.35)}
#promises h3{margin-bottom:12px}
@media (max-width:800px){#promises .g{grid-template-columns:1fr}}'''
STEPS = [('Envision', 'First, we listen.', 'Your people, your traditions, the mood and the moments that matter. Ideas gather, like light before a show.', 'You leave with a mood, a story and a first idea.'),
         ('Refine', 'Then, we draw.', 'Layout, light, décor, guest journey and budget. Every choice has a reason, and all of it is on paper before anything is built.', 'You leave with drawings, a plan and a clear budget.'),
         ('Sculpt', 'Then, we build.', 'Artists, makers, technicians and vendors come together around one plan, rehearsed and ready.', 'Every vendor and every cue, in one plan.'),
         ('Actualise', 'And then, the lights.', 'On the day, we are already several steps ahead, so you can be where you belong: in the celebration.', 'An evening you only have to enjoy.')]
st_items = ''.join(f'<div{" class=on" if i == 0 else ""}><small>{a}</small><h2 class="t2">{b}</h2><p>{c}</p><p class="get">{d}</p></div>' for i, (a, b, c, d) in enumerate(STEPS))
DAY = [('11', 'Weeks before', 'Every minute, planned', 'Site visits, rehearsals and run sheets. Every vendor knows their minute.'),
       ('17', 'The day before', 'Built through the night', 'Structures, florals and light go up. We test everything twice.'),
       ('01', 'The morning', 'Calm, before anyone wakes', 'The team in place early, with a checklist and a plan B for the weather.'),
       ('08', 'Golden hour', 'Something that was not there yesterday', 'Guests arrive to a world built for them, and the first gasp tells us we got it right.'),
       ('19', 'The last guest', 'We stay to the end', 'We see the last car off, then take the world down quietly behind us.')]
day = ''.join(f'<div class="e"><div class="tx" data-rv><small>{a}</small><h3 class="t3">{b}</h3><p>{c}</p></div><figure data-rv="clip"><img src="img/{im}.jpg" alt="" loading="lazy"></figure></div>' for im, a, b, c in DAY)
appr_body = f'''<section class="sec" id="build" data-scene="blueprint" data-name="From idea to light" style="height:440vh">
<div class="stick"><img class="fb" src="img/01.jpg" alt="">
<img class="real" src="img/01.jpg" alt="The finished stage, lit for the evening" loading="lazy"><div class="realshade"></div>
<div class="intro"><p class="eyebrow">Our approach</p><h1 class="t1">Every miracle <em>has a method.</em></h1><p class="lead">Scroll, and watch an occasion come together, from the first idea to the last light.</p></div>
<div class="panel"><div class="st" data-steps="0.02,0.98">{st_items}</div></div>
<div class="prog" data-steps="0.02,0.98"><span class="on">Envision</span><span>Refine</span><span>Sculpt</span><span>Actualise</span></div>
</div></section>
<section class="sec pad" id="day"><div class="h"><p class="eyebrow">The day itself</p><h2 class="t2">What you see is the evening. <em>We see everything around it.</em></h2></div><div class="tl">{day}</div></section>
<section class="sec pad rule" id="promises"><p class="ghost" aria-hidden="true">Count on us.</p><h2 class="t2">What you can <em>count on.</em></h2>
<div class="g"><div data-rv><h3 class="t3">One person to call</h3><p>A single producer who knows every detail, from the first meeting to the final cue.</p></div>
<div data-rv><h3 class="t3">Nothing hidden</h3><p>A clear budget, agreed before we begin, with every line explained in plain words.</p></div>
<div data-rv><h3 class="t3">A plan B for everything</h3><p>Weather, delays, last-minute changes. We have thought about them before you have to.</p></div></div></section>'''
page('approach.html', 'approach', 'Our approach · Astute', 'Our approach',
     'The process page of a luxury events company. A 3D stage set gathers from points of light, is drawn in gold lines, built and finally lit as the visitor scrolls through Envision, Refine, Sculpt and Actualise, followed by a vertical timeline of the day that draws itself and three promises.',
     appr_css, appr_body, {}, band('Shall we begin <em>with a conversation?</em>'))

# ---------------- WORK ----------------
CATS = {'08': 'wedding', '14': 'wedding', '09': 'festival', '07': 'festival', '10': 'wedding', '15': 'celebration', '16': 'wedding', '19': 'celebration'}
work_css = '''
#gallery{padding-top:clamp(120px,17vh,170px)}
#gallery .h{display:flex;flex-wrap:wrap;justify-content:space-between;gap:24px;align-items:flex-end;margin-bottom:clamp(30px,5vh,50px)}
#gallery .h p{margin-top:16px;max-width:42ch}
#filters{display:flex;flex-wrap:wrap;gap:8px}
#filters button{min-height:44px;padding:0 18px;border-radius:999px;border:1px solid rgba(198,154,135,.4);background:transparent;color:var(--rose);font:14px var(--sans);cursor:pointer}
#filters button[aria-pressed=true]{background:var(--ivory);color:var(--bur);border-color:var(--ivory)}
#grid{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(14px,2vw,28px);align-items:start}
.wc{grid-column:span 4;display:block;text-align:left;background:none;border:0;padding:0;color:inherit;font:inherit;cursor:pointer}
.wc:nth-child(6n+1){grid-column:span 7}.wc:nth-child(6n+2){grid-column:span 5;margin-top:12vh}.wc:nth-child(6n+6){grid-column:3/span 8}
.wc .im{overflow:hidden;aspect-ratio:4/5}
.wc:nth-child(6n+1) .im,.wc:nth-child(6n+6) .im{aspect-ratio:16/10}
.wc img{width:100%;height:100%;object-fit:cover;transition:transform 1.2s cubic-bezier(.2,.7,.1,1),filter .6s;filter:saturate(.85)}
.wc:hover img,.wc:focus-visible img{transform:scale(1.05);filter:none}
.wc small{display:block;margin-top:14px;font:italic 16px var(--serif);color:var(--lake)}
.wc b{display:block;margin-top:4px;font:400 var(--t3)/1.15 var(--serif);color:var(--ivory)}
@media (max-width:800px){.wc,.wc:nth-child(n){grid-column:1/-1;margin-top:0}}
#sheet{position:fixed;inset:0;z-index:35;background:rgba(20,7,9,.7);backdrop-filter:blur(6px);display:flex;justify-content:flex-end;opacity:0;visibility:hidden;transition:opacity .5s,visibility 0s .5s}
.sheet-open #sheet{opacity:1;visibility:visible;transition:opacity .5s}
#sheet .in{width:min(620px,100%);height:100%;overflow:auto;background:var(--deep);transform:translateX(100%);transition:transform .8s cubic-bezier(.72,0,.18,1);display:flex;flex-direction:column}
.sheet-open #sheet .in{transform:none}
#sheet img{width:100%;aspect-ratio:4/3;object-fit:cover}
#sheet .tx{padding:clamp(24px,4vw,44px);display:grid;gap:14px}
#sheet .tx small{font:italic 18px var(--serif);color:var(--lake)}
#sheet .tx .ctas{margin-top:12px}
#sheetClose{position:absolute;top:16px;right:16px;z-index:2}
#feat{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:clamp(28px,5vw,80px);align-items:start}
#feat figure{margin:0;position:sticky;top:110px;aspect-ratio:4/5;overflow:hidden}
#feat figure img{width:100%;height:100%;object-fit:cover}
#feat .meta{display:flex;flex-wrap:wrap;gap:12px 34px;margin:24px 0 34px;font-size:14px;color:var(--lake)}
#feat .meta b{display:block;font:400 24px var(--serif);color:var(--ivory)}
#feat .act{padding:22px 0;border-top:1px solid rgba(198,154,135,.25)}
#feat .act small{display:block;font:italic 17px var(--serif);color:var(--lake);margin-bottom:6px}
#feat .act p{margin-top:8px}
#feat .note{margin-top:18px;font-size:13px;color:rgba(233,218,210,.55)}
@media (max-width:800px){#feat{grid-template-columns:1fr}#feat figure{position:static}}'''
cards = ''.join(f'<button class="wc" data-cat="{CATS[w["img"]]}" data-k="{w["k"]}" data-t="{w["t"]}" data-d="{w["d"]}" data-rv><div class="im"><img src="img/{w["img"]}.jpg" alt="" loading="lazy"></div><small>{w["k"]}</small><b>{w["t"]}</b></button>' for w in WORLDS)
work_body = f'''<section class="sec pad" id="gallery"><p class="ghost" aria-hidden="true">Every occasion, a story.</p>
<div class="h"><div><p class="eyebrow">Work</p><h1 class="t1">Occasions that became <em>stories.</em></h1><p>Choose a story to step inside it.</p></div>
<div id="filters" role="group" aria-label="Filter stories"><button data-f="all" aria-pressed="true">All</button><button data-f="wedding" aria-pressed="false">Weddings</button><button data-f="festival" aria-pressed="false">Festivals</button><button data-f="celebration" aria-pressed="false">Celebrations</button></div></div>
<div id="grid">{cards}</div></section>
<section class="sec pad rule" id="feat">
<figure data-rv="clip"><img src="img/08.jpg" alt="A floral mandap in a palace garden at golden hour"></figure>
<div><p class="eyebrow">Featured story · Udaipur</p><h2 class="t2">The Garden of a <em>Thousand Blooms.</em></h2>
<div class="meta"><div><b>[000]</b>Guests</div><div><b>[0]</b>Days</div><div><b>[Venue]</b>Udaipur</div></div>
<div class="act" data-rv><small>The brief</small><h3 class="t3">A wish to walk into bloom</h3><p>Two families, one palace garden, and a hope that every ritual would feel like stepping into a garden at its most beautiful.</p></div>
<div class="act" data-rv><small>The idea</small><h3 class="t3">A garden that grows</h3><p>Buds at the mehendi, full bloom at the pheras, petals underfoot by the reception. The décor changed with the wedding, so each day felt new.</p></div>
<div class="act" data-rv><small>The night</small><h3 class="t3">Vows at golden hour</h3><p>A mandap of white orchid and blush rose, with the ceremony timed so the vows met the last of the evening light.</p></div>
<p class="note">Draft story for Astute to confirm. Figures in brackets to be filled in.</p></div></section>
<div id="sheet" aria-hidden="true"><div class="in" role="dialog" aria-modal="true" aria-labelledby="st"><button class="btn line" id="sheetClose">Close</button><img alt=""><div class="tx"><small id="sk"></small><h2 class="t2" id="st"></h2><p id="sd"></p><div class="ctas"><a class="btn solid" href="enquire.html">Plan something like this</a></div></div></div></div>'''
page('work.html', 'work', 'Work · Astute', 'Work',
     'The portfolio page of a luxury events company: an editorial, asymmetric gallery of event stories with filters for weddings, festivals and celebrations. Choosing a story slides open a side panel with its picture and description, followed by a featured wedding story with a sticky image.',
     work_css, work_body, {}, band('Let us make <em>the next one.</em>'))

# ---------------- CLIENT WORDS ----------------
words_css = '''
#heard{min-height:100vh;min-height:100svh;display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:clamp(28px,5vw,90px);align-items:center;padding:clamp(110px,15vh,150px) var(--gut) clamp(50px,8vh,90px)}
#heard .lead{margin-top:22px;max-width:40ch}
#heard .nav{display:flex;align-items:center;gap:14px;margin-top:34px;font:italic 18px var(--serif);color:var(--lake)}
#letters{position:relative;height:min(64vh,560px);outline:none;touch-action:pan-y}
.letter{position:absolute;inset:0;background:#F3EADF;color:#3a2025;padding:clamp(26px,4vw,52px);display:flex;flex-direction:column;justify-content:space-between;box-shadow:0 30px 70px rgba(0,0,0,.45);transform:translate(calc(var(--d)*14px),calc(var(--d)*-12px)) rotate(calc(var(--d)*2.2deg - 1deg));z-index:calc(10 - var(--d));transition:transform .7s cubic-bezier(.2,.7,.1,1),opacity .5s;background-image:repeating-linear-gradient(transparent 0 33px,rgba(90,31,43,.08) 33px 34px)}
.letter.out{transform:translate(120%,-10%) rotate(14deg)!important;opacity:0}
.letter.outb{transform:translate(-120%,-10%) rotate(-14deg)!important;opacity:0}
.letter blockquote{margin:0;font:italic 400 clamp(22px,2.2vw,34px)/1.35 var(--serif);color:#2A1015}
.letter .by{display:flex;align-items:center;justify-content:space-between;gap:20px;font:italic 18px var(--serif);color:#8C5A5F}
.letter .seal{width:58px;height:58px;border-radius:50%;background:#7a2232;display:grid;place-items:center;box-shadow:inset 0 0 0 4px #8e2c3d,0 4px 10px rgba(0,0,0,.25)}
.letter .seal img{width:30px;filter:brightness(1.6)}
@media (max-width:900px){#heard{grid-template-columns:1fr}#letters{height:62vh}}
#trust h2{margin-bottom:clamp(30px,5vh,50px)}
#trust .g{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:1px;background:rgba(198,154,135,.25);border:1px solid rgba(198,154,135,.25)}
#trust .g div{background:var(--ink);min-height:110px;display:grid;place-items:center;font:italic 19px var(--serif);color:var(--lake);text-align:center;padding:12px}
#trust .g div:first-child{color:var(--ivory);font:600 20px var(--sans);letter-spacing:.06em}'''
LET = ['Wedding', 'Private celebration', 'Corporate experience', 'Navratri']
letters = ''.join(f'<article class="letter"><blockquote>“[An approved testimonial, in the client’s own words, about how the {o.lower()} felt.]”</blockquote><div class="by"><span>[Name] · {o} · [City]</span><span class="seal"><img src="brand/monogram-rose.png" alt=""></span></div></article>' for o in LET)
words_body = f'''<section class="sec" id="heard">
<div><p class="eyebrow">Client words</p><h1 class="t1">In their <em>own words.</em></h1>
<p class="lead">The truest review of an occasion is how people still talk about it, years later. A few letters from the people we have celebrated with.</p>
<div class="nav"><button class="btn line" id="lprev" aria-label="Previous letter">Back</button><button class="btn solid" id="lnext">Next letter</button><span id="lcount" aria-live="polite"></span></div>
<p style="margin-top:22px;font-size:13px;color:rgba(233,218,210,.55)">Letters will be added with each client’s approval. Drag or swipe the top letter, or use the arrow keys.</p></div>
<div id="letters" tabindex="0" aria-label="Letters from clients">{letters}</div></section>
<section class="sec pad rule" id="trust"><h2 class="t2">Trusted <em>by.</em></h2>
<div class="g"><div>CREDAI</div>{''.join('<div>[Client logo]</div>' for _ in range(5))}</div></section>'''
page('words.html', 'words', 'Client words · Astute', 'Client words',
     'The testimonials page of a luxury events company, shown as a stack of handwritten-style letters with wax seals that the visitor flips through by button, swipe or arrow keys, followed by a trusted-by grid.',
     words_css, words_body, {}, band('Your words could be <em>here next.</em>'))

exec(open('build_enquire.py').read())

import re, glob
def fix_font(m):
    size=m.group(2); lh=m.group(3) or ''
    mx=float(re.findall(r'([\d.]+)px', size)[-1])
    if mx <= 24: return 'font:500 13px/1.35 var(--sans)'
    return f'font:{m.group(1) or ""}{size}{lh} var(--serif)'.replace('font: ','font:')
for f in glob.glob('*.html'):
    if f == 'home_src.html': continue
    h=open(f).read()
    h=re.sub(r'font:italic (400 )?(clamp\([^)]*\)|\d+px)(/[\d.]+)? var\(--serif\)', fix_font, h)
    h=h.replace('font-style:italic','font-style:normal').replace('<img class="fb" src','<img class="fb" loading="lazy" src').replace('rgba(233,218,210,.55)','rgba(233,218,210,.72)')
    open(f,'w').write(h)
c=open('site.css').read()
c=re.sub(r'font:italic (400 )?(clamp\([^)]*\)|\d+px)(/[\d.]+)? var\(--serif\)', fix_font, c)
open('site.css','w').write(c)
print('post-processed')

# ---- fewer labels, one ghost line ----
CUT = {
 'index.html': ['<p class="chap"><b>II</b> Our promise</p>', '<p class="chap"><b>IV</b> Signature worlds</p>', '<p class="chap"><b>III</b> Four kinds of occasion</p>', '<p class="chap"><b>V</b> Our approach</p>', '<p class="chap"><b>VI</b> A note from Darshit</p>', '<p class="chap">The curtain falls</p>'],
 'story.html': ['<p class="eyebrow">Our story</p>', '<p class="ghost" aria-hidden="true">What we believe.</p>'],
 'occasions.html': ['<p class="eyebrow">Occasions</p>'],
 'approach.html': ['<p class="eyebrow">The day itself</p>', '<p class="ghost" aria-hidden="true">Count on us.</p>'],
 'work.html': ['<p class="eyebrow">Work</p>', '<p class="ghost" aria-hidden="true">Every occasion, a story.</p>'],
 'enquire.html': ['<p class="chap">Begin a conversation</p>'],
}
for f, cuts in CUT.items():
    h = open(f).read()
    for c in cuts:
        assert c in h, (f, c)
        h = h.replace(c, '')
    open(f, 'w').write(h)
print('labels trimmed')
