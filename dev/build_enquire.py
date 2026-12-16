# ---------------- ENQUIRE ----------------
enq_css = '''
#ask{min-height:100vh;min-height:100svh;display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:clamp(28px,5vw,90px);align-items:center;padding:clamp(110px,15vh,150px) var(--gut) clamp(40px,8vh,80px)}
#ask h1{font-size:var(--t1);line-height:1}
#ask h1 em{display:block}
#ask .lede{margin-top:24px;max-width:38ch;font:italic clamp(19px,1.7vw,23px)/1.4 var(--serif);color:var(--rose)}
.card{background:rgba(26,8,12,.72);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border:1px solid rgba(198,154,135,.25);padding:clamp(22px,3vw,40px);box-shadow:0 40px 100px rgba(0,0,0,.45)}
.fp{display:flex;align-items:center;gap:14px;margin-bottom:24px;font:italic 16px var(--serif);color:var(--lake)}
.fp i{flex:1;height:1px;background:rgba(198,154,135,.25);overflow:hidden}
.fp b{display:block;height:100%;background:var(--ivory);transform-origin:left;transition:transform .6s}
fieldset{border:0;margin:0;padding:0;display:grid;gap:18px}
legend{font:400 clamp(28px,2.8vw,44px)/1.1 var(--serif);color:var(--ivory);margin-bottom:16px;padding:0}
.opts{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}
.opts label{position:relative;display:flex;align-items:center;min-height:56px;padding:12px 16px;border:1px solid rgba(198,154,135,.35);cursor:pointer;font-size:15px;transition:background .3s,border-color .3s}
.opts input{position:absolute;opacity:0;pointer-events:none}
.opts label:has(input:checked){background:var(--ivory);color:var(--bur);border-color:var(--ivory)}
.opts label:has(input:focus-visible){outline:2px solid var(--lake);outline-offset:3px}
.fl{display:grid;gap:8px;font-size:14px;color:var(--lake)}
.fl input,.fl textarea,.fl select{font:16px var(--sans);color:var(--ivory);background:rgba(20,7,9,.6);border:1px solid rgba(198,154,135,.35);padding:12px 14px;min-height:48px;border-radius:0;color-scheme:dark}
.fl textarea{min-height:110px;resize:vertical}
.fl input:focus,.fl textarea:focus{outline:2px solid var(--lake);outline-offset:1px}
.range{display:grid;gap:10px}
.range output{font:400 clamp(40px,4vw,64px)/1 var(--serif);color:var(--ivory)}
.range input{width:100%;accent-color:#C69A87;min-height:44px}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips button{min-height:44px;padding:0 18px;border-radius:999px;border:1px solid rgba(198,154,135,.4);background:transparent;color:var(--rose);font:15px var(--sans);cursor:pointer}
.chips button[aria-pressed=true]{background:var(--lake);color:var(--ink);border-color:var(--lake)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.fnav{display:flex;justify-content:space-between;gap:12px;margin-top:28px}
.fnav .btn.line[hidden]{display:none}
.priv{margin-top:16px;font-size:13px;color:rgba(233,218,210,.55)}
#thanks{display:none}
.sent #enq{display:none}
.sent #thanks{display:block}
#thanks h2{font-size:clamp(40px,4.6vw,76px)}
#thanks p{margin-top:16px;font-size:17px;max-width:40ch}
#thanks small{display:block;margin-top:22px;font-size:13px;color:rgba(233,218,210,.55)}
@media (max-width:900px){#ask{grid-template-columns:1fr}.two{grid-template-columns:1fr}}
#direct{padding:clamp(100px,14vh,160px) var(--gut);display:grid;gap:clamp(56px,10vh,110px);background:linear-gradient(transparent,var(--ink) 18%)}
#direct h2{font-size:var(--t2);margin-bottom:clamp(28px,5vh,48px)}
#direct .g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(20px,4vw,60px)}
#direct .g div{padding-top:20px;border-top:1px solid rgba(198,154,135,.35)}
#direct .g small{font:italic 18px var(--serif);color:var(--lake)}
#direct .g b{display:block;margin-top:8px;font:400 clamp(24px,2.2vw,34px)/1.2 var(--serif);color:var(--ivory)}
#direct .g p{margin-top:10px;font-size:15px}
@media (max-width:800px){#direct .g{grid-template-columns:1fr}}'''
occ_opts = ''.join(f'<label><input type="radio" name="occasion" value="{o}"{" required" if i == 0 else ""}>{o}</label>' for i, o in enumerate(['Wedding', 'Private celebration', 'Corporate experience', 'Talent & entertainment', 'Something else']))
chips = ''.join(f'<button type="button" aria-pressed="false">{c}</button>' for c in ['Grand', 'Intimate', 'Traditional', 'Modern', 'Playful', 'Serene', 'Unforgettable'])
enq_body = f'''<section class="sec" id="ask" data-scene="stage" data-img="01" data-mode="form" data-name="Begin">
<div><p class="chap">Begin a conversation</p><h1 class="shadow">Tell us what <em>you imagine.</em></h1>
<p class="lede">Five small questions. With every answer, the curtain opens a little more.</p></div>
<div class="card">
<form id="enq" novalidate>
<div class="fp"><span id="fstep">1 of 5</span><i><b id="fbar"></b></i></div>
<fieldset><legend>What are we celebrating?</legend><div class="opts">{occ_opts}</div></fieldset>
<fieldset hidden><legend>When, and where?</legend>
<label class="fl">Around when?<input type="month" name="when"></label>
<label class="fl">Which city or destination?<input type="text" name="where" placeholder="Rajkot, Udaipur, abroad, not sure yet" autocomplete="address-level2"></label></fieldset>
<fieldset hidden><legend>How many guests?</legend>
<div class="range"><output id="gval" for="guests">200</output><input type="range" id="guests" name="guests" min="20" max="1500" step="10" value="200" aria-label="Number of guests"></div>
<p class="priv">A rough number is perfect. It helps us picture the space.</p></fieldset>
<fieldset hidden><legend>How should it feel?</legend>
<div class="chips" role="group" aria-label="Choose any">{chips}</div>
<label class="fl">Anything else? A colour, a memory, a song.<textarea name="feeling" placeholder="Even if it is only a feeling."></textarea></label></fieldset>
<fieldset hidden><legend>How do we reach you?</legend>
<label class="fl">Your name<input id="fname" type="text" name="name" required autocomplete="name"></label>
<div class="two"><label class="fl">Phone or WhatsApp<input type="tel" name="phone" required autocomplete="tel"></label>
<label class="fl">Email<input type="email" name="email" autocomplete="email"></label></div>
<div class="opts" role="radiogroup" aria-label="Best way to reach you"><label><input type="radio" name="via" value="Call" checked>Call me</label><label><input type="radio" name="via" value="WhatsApp">WhatsApp</label><label><input type="radio" name="via" value="Email">Email</label></div></fieldset>
<div class="fnav"><button type="button" class="btn line" id="fback">Back</button><button type="submit" class="btn solid" id="fnext">Continue</button></div>
<p class="priv">We only use these details to reply to you.</p>
</form>
<div id="thanks" role="status"><p class="chap">The curtain is open</p><h2 id="thanksName">Thank you.</h2>
<p>Someone from the Astute team will be in touch to begin the conversation. Until then, imagine freely.</p>
<small>Design prototype: this form does not send anything yet.</small>
<p style="margin-top:24px"><a class="ul" href="work.html">Walk through our work meanwhile</a></p></div>
</div></section>
<section class="sec" id="direct" data-scene="air" data-name="Talk to us">
<div><h2>Prefer to <em>talk?</em></h2>
<div class="g"><div><small>WhatsApp or call</small><b>[+91 00000 00000]</b><p>The quickest way to reach us.</p></div><div><small>Write to us</small><b>[hello@astute.example]</b><p>For briefs, references and longer thoughts.</p></div><div><small>Visit the studio</small><b>[Studio address, Rajkot]</b><p>Tea, mood boards and a long conversation.</p></div></div></div>
<div><h2>What happens <em>next.</em></h2>
<div class="g"><div><small>First</small><b>A call, to listen</b><p>No pitch. We ask about your people, your traditions and the feeling you want.</p></div><div><small>Then</small><b>A first idea, on paper</b><p>A mood, a story and a rough shape of the occasion, with an honest budget range.</p></div><div><small>And then</small><b>A plan you can hold</b><p>Drawings, timelines and one producer who will be with you to the last guest.</p></div></div></div>
</section>'''
page('enquire.html', 'enquire', 'Begin a conversation · Astute', 'Begin a conversation',
     'The enquiry page of a luxury events company. A five-step form asks about the occasion, date and place, guests, feeling and contact details, and a 3D velvet stage curtain behind it opens a little more with every answer until it reveals a lit stage. Contact options and next steps follow.',
     enq_css, enq_body, {})
