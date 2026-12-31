import { AdditiveBlending, AmbientLight, BackSide, BoxGeometry, BufferAttribute, BufferGeometry, CircleGeometry, Color, CylinderGeometry, DataTexture, DirectionalLight, DoubleSide, EdgesGeometry, FrontSide, GridHelper, Group, IcosahedronGeometry, InstancedBufferAttribute, InstancedMesh, Line, LineBasicMaterial, LineSegments, MathUtils, Mesh, MeshBasicMaterial, MeshStandardMaterial, Object3D, PerspectiveCamera, PlaneGeometry, PointLight, Points, Raycaster, Scene, ShaderMaterial, SphereGeometry, SpotLight, TextureLoader, TorusGeometry, Vector2, Vector3, WebGLRenderer } from 'three';
const THREE = { AdditiveBlending, AmbientLight, BackSide, BoxGeometry, BufferAttribute, BufferGeometry, CircleGeometry, Color, CylinderGeometry, DataTexture, DirectionalLight, DoubleSide, EdgesGeometry, FrontSide, GridHelper, Group, IcosahedronGeometry, InstancedBufferAttribute, InstancedMesh, Line, LineBasicMaterial, LineSegments, MathUtils, Mesh, MeshBasicMaterial, MeshStandardMaterial, Object3D, PerspectiveCamera, PlaneGeometry, PointLight, Points, Raycaster, Scene, ShaderMaterial, SphereGeometry, SpotLight, TextureLoader, TorusGeometry, Vector2, Vector3, WebGLRenderer };

{
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const root = document.documentElement;
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const fine = matchMedia('(pointer: fine)').matches;
if (fine) root.classList.add('fine');
root.classList.add('js');
const HERO = (() => { let h = new URLSearchParams(location.search).get('hero'); try { if (h) sessionStorage.setItem('astuteHero', h); else h = sessionStorage.getItem('astuteHero'); } catch (e) {} return ['velvet', 'monogram', 'film'].includes(h) ? h : 'velvet'; })();
root.dataset.hero = HERO;
if (HERO === 'film') {
  const v = document.querySelector('#hero .hx-vid'), nc = navigator.connection || {};
  if (v && !reduce && !nc.saveData) {
    v.src = (innerWidth < 760 ? v.dataset.srcM : v.dataset.src);
    v.addEventListener('playing', () => v.classList.add('on'), { once: true });
    const go = () => v.play().catch(() => {});
    if (document.readyState === 'complete') go(); else addEventListener('load', go, { once: true });
  }
}
if (HERO !== 'velvet') for (const id of ['hero', 'curtain', 'ask']) { const hs = document.getElementById(id); if (hs) { delete hs.dataset.scene; delete hs.dataset.img; } }
const lowPower = !fine || innerWidth < 700 || (navigator.hardwareConcurrency || 8) <= 4;
const Q = lowPower ? .55 : 1;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, t) => a + (b - a) * t;
const sstep = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const PAGE = window.PAGE || {};
const PAGES = { 'index.html': 'Home', 'about.html': 'About', 'story.html': 'About', 'occasions.html': 'Occasions', 'approach.html': 'Our approach', 'work.html': 'Work', 'words.html': 'Client words', 'enquire.html': 'Begin a conversation' };

/* ---------- page transitions: the curtain falls, then rises on the next page ---------- */
const lname = $('#lname');
document.addEventListener('click', e => {
  const a = e.target.closest('a');
  if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || a.target) return;
  const h = a.getAttribute('href') || '';
  if (!h || h.startsWith('#') || /^[a-z]+:/i.test(h)) return;
  e.preventDefault();
  const file = h.split('#')[0] || 'index.html';
  if (lname) lname.textContent = PAGES[file] || a.textContent.trim();
  root.style.setProperty('--lp', '0');
  root.classList.remove('ready', 'menu-open');
  root.classList.add('leaving');
  setTimeout(() => { location.href = h; }, reduce ? 0 : 780);
});
addEventListener('pageshow', e => { if (e.persisted) { root.classList.remove('leaving'); root.classList.add('ready'); } });

/* ---------- menu ---------- */
const mb = $('#menuBtn');
if (mb) {
  const set = o => { root.classList.toggle('menu-open', o); mb.setAttribute('aria-expanded', String(o)); mb.textContent = o ? 'Close' : 'Menu'; };
  mb.addEventListener('click', () => set(!root.classList.contains('menu-open')));
  addEventListener('keydown', e => { if (e.key === 'Escape') set(false); });
}

/* ---------- rows that show a picture under the pointer ---------- */
const hov = $('#hov');
if (hov && fine) {
  const hi = $('img', hov);
  $$('[data-hover-img]').forEach(r => {
    r.addEventListener('pointerenter', () => { hi.src = `img/m/${r.dataset.hoverImg}.webp`; hov.classList.add('on'); });
    r.addEventListener('pointerleave', () => hov.classList.remove('on'));
  });
  addEventListener('pointermove', e => { hov.style.transform = `translate(${e.clientX}px,${e.clientY}px)`; }, { passive: true });
}

/* ---------- things that rise into view ---------- */
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -12% 0px' });
$$('[data-rv]').forEach(el => io.observe(el));

/* ---------- work: filters and the story panel ---------- */
const grid = $('#grid');
if (grid) {
  const cards = $$('.wc', grid);
  $$('#filters button').forEach(b => b.addEventListener('click', () => {
    $$('#filters button').forEach(x => x.setAttribute('aria-pressed', String(x === b)));
    const f = b.dataset.f;
    cards.forEach(c => c.hidden = !(f === 'all' || c.dataset.cat === f));
    requestAnimationFrame(measure);
  }));
  const sheet = $('#sheet');
  let opener = null;
  const close = () => { root.classList.remove('sheet-open'); sheet.setAttribute('aria-hidden', 'true'); if (opener) opener.focus(); };
  cards.forEach(c => c.addEventListener('click', () => {
    opener = c;
    $('img', sheet).src = $('img', c).src; $('img', sheet).alt = c.dataset.t;
    $('#sk', sheet).textContent = c.dataset.k; $('#st', sheet).textContent = c.dataset.t; $('#sd', sheet).textContent = c.dataset.d;
    root.classList.add('sheet-open'); sheet.setAttribute('aria-hidden', 'false'); $('#sheetClose').focus();
  }));
  $('#sheetClose').addEventListener('click', close);
  sheet.addEventListener('click', e => { if (e.target === sheet) close(); });
  addEventListener('keydown', e => { if (e.key === 'Escape' && root.classList.contains('sheet-open')) close(); });
}

/* ---------- client words: a stack of letters ---------- */
const stack = $('#letters');
if (stack) {
  const L = $$('.letter', stack); let i = 0;
  const num = $('#lcount');
  const lay = () => { L.forEach((el, j) => { const d = (j - i + L.length) % L.length; el.style.setProperty('--d', d); el.classList.toggle('top', d === 0); el.setAttribute('aria-hidden', String(d !== 0)); }); num.textContent = `${i + 1} of ${L.length}`; };
  const go = dir => { const el = L[i]; el.classList.add(dir > 0 ? 'out' : 'outb'); setTimeout(() => el.classList.remove('out', 'outb'), 650); i = (i + dir + L.length) % L.length; lay(); };
  $('#lnext').addEventListener('click', () => go(1));
  $('#lprev').addEventListener('click', () => go(-1));
  stack.addEventListener('keydown', e => { if (e.key === 'ArrowRight') go(1); if (e.key === 'ArrowLeft') go(-1); });
  let x0 = null;
  stack.addEventListener('pointerdown', e => { x0 = e.clientX; });
  addEventListener('pointerup', e => { if (x0 !== null && Math.abs(e.clientX - x0) > 70) go(e.clientX < x0 ? 1 : -1); x0 = null; });
  lay();
}

/* ---------- words lit by scroll ---------- */
for (const h of $$('.split')) {
  const walk = n => {
    for (const c of [...n.childNodes]) {
      if (c.nodeType === 3) {
        const f = document.createDocumentFragment();
        c.textContent.split(/(\s+)/).forEach(w => {
          if (!w) return;
          if (/^\s+$/.test(w)) { f.append(w); return; }
          const s = document.createElement('span'); s.className = 'w'; s.textContent = w; f.append(s);
        });
        c.replaceWith(f);
      } else if (c.nodeType === 1 && !c.classList.contains('pill')) walk(c);
    }
  };
  walk(h);
  const items = $$('.w,.pill', h);
  items.forEach((w, i) => w.style.setProperty('--i', (i / items.length).toFixed(3)));
}

/* ---------- sections ---------- */
const secs = $$('.sec').map((el, i) => {
  const d = el.dataset;
  return {
    el, i, scene: d.scene || 'none', name: d.name || '', top: 0, h: 0, p: 0, q: 0, v: 0, lp: -1, lq: -1,
    win: d.window ? $(d.window) : null, la: 0,
    light: el.classList.contains('tone-light') || el.classList.contains('tone-rose'),
    key: [d.scene || 'air', d.img || '', d.imgs || '', d.list || '', d.mode || ''].join(':'),
    steps: $$('[data-steps]', el).map(x => ({ el: x, mode: x.dataset.steps, items: [...x.children], on: -1 })),
    bars: $$('[data-bars] b', el),
    tracks: $$('[data-track]', el),
    cap: $('.cap', el), count: $('.count', el), capOn: -2,
  };
});
const rail = $('#rail');
let railLinks = [];
if (rail) {
  const named = secs.filter(s => s.name);
  rail.innerHTML = named.map(s => `<a href="#${s.el.id}"><span></span><i></i></a>`).join('');
  railLinks = $$('a', rail);
  railLinks.forEach((a, i) => { a.firstChild.textContent = named[i].name; a.dataset.sec = named[i].i; });
}
const footer = $('footer');
let vh = innerHeight, vw = innerWidth;
const measure = () => { vh = innerHeight; vw = innerWidth; for (const s of secs) { s.top = s.el.offsetTop; s.h = s.el.offsetHeight; } };
measure();
addEventListener('load', measure);

function occK(p) {
  const k = clamp((p - .06) / .86) * 3;
  const f = Math.floor(k), r = k - f;
  return Math.min(3, f + sstep(.2, .8, r));
}
function setCap(s, i) {
  if (!s.cap || i === s.capOn) return;
  s.capOn = i;
  s.cap.classList.add('out');
  clearTimeout(s.capT);
  if (i < 0) { if (s.count) s.count.textContent = ''; return; }
  const L = PAGE[s.el.dataset.list] || [];
  s.capT = setTimeout(() => {
    const w = L[i]; if (!w) return;
    s.cap.children[0].textContent = w.k; s.cap.children[1].textContent = w.t; s.cap.children[2].textContent = w.d || '';
    if (s.count) s.count.textContent = `${i + 1} of ${L.length}`;
    s.cap.classList.remove('out');
  }, 260);
}
let railOn = -1;
let hdrOn = null;
function domUpdate(sy) {
  let best = 0, bi = 0, hdrLight = false;
  for (const s of secs) {
    const span = Math.max(1, s.h - vh);
    s.p = clamp((sy - s.top) / span);
    s.v = clamp(Math.min(s.top + s.h, sy + vh) - Math.max(s.top, sy), 0, vh) / vh;
    s.q = clamp((sy + vh - s.top) / (s.h + vh));
    if (Math.abs(s.q - s.lq) > 0.0008) { s.el.style.setProperty('--q', s.q.toFixed(4)); s.lq = s.q; }
    const o = clamp((sy + vh - s.top - s.h) / (vh * .35)); if (Math.abs(o - (s.lo ?? -1)) > 0.002) { s.el.style.setProperty('--o', o.toFixed(3)); s.lo = o; }
    if (s.top <= sy + 40 && s.top + s.h > sy + 40) hdrLight = s.light;
    if (Math.abs(s.p - s.lp) > 0.0004) {
      s.el.style.setProperty('--p', s.p.toFixed(4)); s.lp = s.p;
      for (const st of s.steps) {
        let idx;
        const n = st.items.length;
        if (st.mode === 'k') idx = Math.round(occK(s.p));
        else { const [a, b] = st.mode.split(',').map(Number); idx = Math.min(n - 1, Math.floor(clamp((s.p - a) / (b - a)) * n)); }
        if (idx !== st.on) { st.items.forEach((it, j) => it.classList.toggle('on', j === idx)); st.on = idx; }
      }
      if (s.bars.length) { const k = occK(s.p); s.bars.forEach((b, j) => b.style.setProperty('--f', clamp(k + 1 - j).toFixed(3))); }
      for (const t of s.tracks) {
        const [a, b] = (t.dataset.track || '0,1').split(',').map(Number);
        const q = sstep(a, b, s.p);
        t.style.transform = `translate3d(${(-q * Math.max(0, t.scrollWidth - t.parentElement.clientWidth)).toFixed(1)}px,0,0)`;
      }
    }
    if (s.v > best) { best = s.v; bi = s.i; }
  }
  if (footer && footer.offsetTop <= sy + 40) hdrLight = false;
  if (best === 0) bi = -1;
  if (rail) rail.classList.toggle('gone', !!footer && footer.offsetTop < sy + vh * .55);
  if (hdrLight !== hdrOn) { root.classList.toggle('hdr-l', hdrLight); hdrOn = hdrLight; }
  if (bi !== railOn) { railLinks.forEach(a => a.classList.toggle('on', +a.dataset.sec === bi)); railOn = bi; }
}

/* ---------- the enquiry: every answer opens the curtain a little more ---------- */
const form = $('#enq');
const FORM = { p: 0, done: false };
if (form) {
  const steps = $$('fieldset', form);
  const bar = $('#fbar'), lab = $('#fstep');
  let at = 0;
  const show = i => {
    at = i;
    steps.forEach((f, j) => { f.hidden = j !== i; });
    FORM.p = i / steps.length;
    bar.style.transform = `scaleX(${(i + 1) / steps.length})`;
    lab.textContent = `${i + 1} of ${steps.length}`;
    $('#fback').hidden = i === 0;
    $('#fnext').textContent = i === steps.length - 1 ? ($('#fnext').dataset.last || 'Send') : 'Continue';
    closeAll();
    const f = steps[i].querySelector('.ddb,input:not([type=hidden]),textarea,select'); if (f && fine) f.focus({ preventScroll: true });
  };
  /* custom city dropdown + date picker */
  const closeAll = () => $$('.dd.open,.dp.open', form).forEach(d => { d.classList.remove('open'); $('.ddb', d).setAttribute('aria-expanded', 'false'); $('.ddl,.dpp', d).hidden = true; });
  const toggle = d => { const o = !d.classList.contains('open'); closeAll(); if (o) { d.classList.add('open'); $('.ddb', d).setAttribute('aria-expanded', 'true'); const pnl = $('.ddl,.dpp', d); d.classList.remove('up'); pnl.hidden = false; const r = pnl.getBoundingClientRect(), br = d.getBoundingClientRect(); if (r.bottom > innerHeight - 8 && br.top - r.height - 6 > 70) d.classList.add('up'); } return o; };
  document.addEventListener('click', e => { if (!e.target.closest('.dd,.dp')) closeAll(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && $('.dd.open,.dp.open', form)) { const d = $('.dd.open,.dp.open', form); closeAll(); $('.ddb', d).focus(); } });
  $$('.dd', form).forEach(d => {
    const b = $('.ddb', d), l = $('.ddl', d), h = $('input', d), other = $('.ddo', d.closest('fieldset'));
    b.addEventListener('click', () => { if (toggle(d)) { const s = $('[aria-selected=true]', l) || $('li', l); s.focus(); } });
    b.addEventListener('keydown', e => { if ((e.key === 'ArrowDown' || e.key === 'ArrowUp') && !d.classList.contains('open')) { e.preventDefault(); b.click(); } });
    $$('li', l).forEach(li => {
      li.tabIndex = -1;
      const pick = () => {
        $$('li', l).forEach(x => x.setAttribute('aria-selected', 'false')); li.setAttribute('aria-selected', 'true');
        h.value = li.dataset.v; $('.v', b).textContent = li.textContent; d.classList.add('set'); closeAll(); b.focus();
        if (other) { other.hidden = !li.hasAttribute('data-other'); if (!other.hidden) $('input', other).focus(); }
      };
      li.addEventListener('click', pick);
      li.addEventListener('keydown', e => {
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(); }
        else if (e.key === 'ArrowDown') { e.preventDefault(); (li.nextElementSibling || li).focus(); }
        else if (e.key === 'ArrowUp') { e.preventDefault(); (li.previousElementSibling || li).focus(); }
        else if (e.key === 'Tab') closeAll();
      });
    });
  });
  $$('.dp', form).forEach(d => {
    const b = $('.ddb', d), h = $('input', d), g = $('.dpg', d), pv = $('.pv', d), MN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
    const n0 = new Date(), today = new Date(n0.getFullYear(), n0.getMonth(), n0.getDate());
    let vy = today.getFullYear(), vm = today.getMonth(), sel = null;
    const pad = n => String(n).padStart(2, '0');
    const set = (val, label) => { h.value = val; $('.v', b).textContent = label; d.classList.add('set'); closeAll(); b.focus(); };
    const draw = () => {
      $('.mt', d).textContent = `${MN[vm]} ${vy}`;
      pv.disabled = vy === today.getFullYear() && vm === today.getMonth();
      const first = (new Date(vy, vm, 1).getDay() + 6) % 7, n = new Date(vy, vm + 1, 0).getDate();
      let html = '<span></span>'.repeat(first);
      for (let k = 1; k <= n; k++) {
        const dt = new Date(vy, vm, k);
        html += `<button type="button" data-d="${k}" aria-label="${k} ${MN[vm]} ${vy}"${dt < today ? ' disabled' : ''}${sel && +sel === +dt ? ' aria-pressed="true"' : ''}${+dt === +today ? ' class="td"' : ''}>${k}</button>`;
      }
      g.innerHTML = html;
      $('.om', d).textContent = `Sometime in ${MN[vm]}`;
    };
    g.addEventListener('click', e => {
      const t = e.target.closest('button[data-d]'); if (!t || t.disabled) return;
      sel = new Date(vy, vm, +t.dataset.d);
      set(`${vy}-${pad(vm + 1)}-${pad(t.dataset.d)}`, sel.toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric' }));
    });
    pv.addEventListener('click', () => { if (--vm < 0) { vm = 11; vy--; } draw(); });
    $('.nx', d).addEventListener('click', () => { if (++vm > 11) { vm = 0; vy++; } draw(); });
    $('.om', d).addEventListener('click', () => { sel = null; set(`${vy}-${pad(vm + 1)}`, `Sometime in ${MN[vm]} ${vy}`); });
    $('.ns', d).addEventListener('click', () => { sel = null; set('undecided', 'Not decided yet'); });
    b.addEventListener('click', () => { draw(); if (toggle(d)) (g.querySelector('[aria-pressed=true]') || g.querySelector('button:not(:disabled)')).focus({ preventScroll: true }); });
    draw();
  });
  const g = $('#guests'), gv = $('#gval');
  if (g) { const upd = () => { gv.textContent = +g.value >= 1500 ? '1,500 or more' : (+g.value).toLocaleString('en-IN'); }; g.addEventListener('input', upd); upd(); }
  $$('.chips button', form).forEach(b => b.addEventListener('click', () => b.setAttribute('aria-pressed', String(b.getAttribute('aria-pressed') !== 'true'))));
  $('#fback').addEventListener('click', () => show(Math.max(0, at - 1)));
  form.addEventListener('submit', e => {
    e.preventDefault();
    const req = $$('[required]', steps[at]).find(x => !x.checkValidity());
    if (req) { req.reportValidity(); return; }
    if (at < steps.length - 1) { show(at + 1); return; }
    FORM.p = 1; FORM.done = true;
    root.classList.add('sent');
  });
  show(0);
}

/* ---------- WebGL ---------- */
const canvas = $('#gl');
let renderer = null;
if (!reduce && canvas) {
  try { renderer = new THREE.WebGLRenderer({ canvas, antialias: !lowPower, alpha: true, powerPreference: 'high-performance' }); renderer.autoClear = false; } catch (e) { renderer = null; }
}
const finish = () => { root.style.setProperty('--lp', '1'); setTimeout(() => root.classList.add('ready'), 450); };
if (!renderer) {
  root.classList.add('static');
  $$('img[data-src]').forEach(i => { i.src = i.dataset.src; });
  if (canvas) canvas.style.display = 'none';
  requestAnimationFrame(finish);
  const tick = () => {
    domUpdate(scrollY);
    for (const s of secs) if (s.cap) { const L = PAGE[s.el.dataset.list] || []; setCap(s, s.v > .5 ? Math.min(L.length - 1, Math.floor(s.p * L.length)) : -1); }
    requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
} else {
const lbar = $('#lbar'), lnum = $('#lnum');
renderer.setPixelRatio(Math.min(devicePixelRatio, lowPower ? 1.35 : 1.6));
renderer.setClearColor(0x000000, 0);
renderer.setSize(vw, vh, false);
const mob = () => vw / vh < .8;

/* textures: the first screen's now, the rest as you approach them */
const texOf = s => { const d = s.el.dataset, L = []; if (d.img) L.push(d.img); if (d.imgs) L.push(...d.imgs.split(',')); if (d.list) (PAGE[d.list] || []).forEach(w => w.img && L.push(w.img)); return L; };
for (const s of secs) s.tex = texOf(s);
const tex = {}, tp = {};
const tl = new THREE.TextureLoader();
const loadTex = f => tp[f] || (tp[f] = new Promise(res => {
  tl.load(`img/${lowPower ? 'm/' : ''}${f}.webp`, t => { t.anisotropy = Math.min(8, renderer.capabilities.getMaxAnisotropy()); t.userData.a = t.image.width / t.image.height; tex[f] = t; res(); }, undefined, () => res());
}));
const first = [...new Set(secs.filter(s => s.scene !== 'none' && s.top < vh * 1.6).flatMap(s => s.tex))];
let loaded = 0;
const prog = () => { const f = first.length ? loaded / first.length : 1; root.style.setProperty('--lp', f.toFixed(3)); };
prog();
const ready = Promise.race([Promise.all(first.map(f => loadTex(f).then(() => { loaded++; prog(); }))), new Promise(r => setTimeout(r, 6000))]);

const NOISE = `
float hash(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float noise(vec2 p){vec2 i=floor(p),f=fract(p);vec2 u=f*f*(3.-2.*f);
return mix(mix(hash(i),hash(i+vec2(1.,0.)),u.x),mix(hash(i+vec2(0.,1.)),hash(i+vec2(1.,1.)),u.x),u.y);}
float fbm(vec2 p){float v=0.,a=.5;for(int i=0;i<5;i++){v+=a*noise(p);p*=2.03;a*=.5;}return v;}`;
const blank = new THREE.DataTexture(new Uint8Array([42, 16, 21, 255]), 1, 1); blank.needsUpdate = true; blank.userData.a = 1.5;
const T = k => tex[k] || blank;

function imgMat(t, o = {}) {
  const t2 = o.t2 || t;
  return new THREE.ShaderMaterial({
    uniforms: {
      uMap: { value: t }, uMap2: { value: t2 }, uMix: { value: 0 },
      uPlane: { value: o.aspect || 1.6 }, uA1: { value: t.userData.a || 1.6 }, uA2: { value: t2.userData.a || 1.6 },
      uTime: { value: 0 }, uVel: { value: 0 }, uOp: { value: 1 }, uBright: { value: 1 }, uHover: { value: 0 },
      uBend: { value: o.bend || 0 }, uVig: { value: o.vig ?? .55 }, uZoom: { value: 0 }, uFlip: { value: o.flip ? 1 : 0 },
    },
    transparent: true, depthWrite: o.depthWrite ?? true, side: o.side ?? THREE.FrontSide,
    vertexShader: `uniform float uBend,uVel,uHover;varying vec2 vUv;
void main(){vUv=uv;vec4 w=modelMatrix*vec4(position,1.);
w.z-=uBend*w.x*w.x;
w.z+=sin(uv.y*3.14159)*uVel*.35+sin(uv.x*3.14159)*sin(uv.y*3.14159)*uHover*.18;
gl_Position=projectionMatrix*viewMatrix*w;}`,
    fragmentShader: `uniform sampler2D uMap,uMap2;uniform float uMix,uPlane,uA1,uA2,uTime,uVel,uOp,uBright,uHover,uVig,uZoom,uFlip;varying vec2 vUv;${NOISE}
vec2 cover(vec2 uv,float pa,float ia){vec2 s=pa>ia?vec2(1.,ia/pa):vec2(pa/ia,1.);return (uv-.5)*s*(1.-uZoom*.12-uHover*.05)+.5;}
void main(){vec2 uv=vUv;if(uFlip>.5)uv.x=1.-uv.x;float sh=clamp(uVel,-1.,1.)*.006;
vec2 c1=cover(uv,uPlane,uA1);
vec3 col=vec3(texture2D(uMap,c1+vec2(sh,0.)).r,texture2D(uMap,c1).g,texture2D(uMap,c1-vec2(sh,0.)).b);
if(uMix>.001){vec2 c2=cover(uv,uPlane,uA2);vec3 b=texture2D(uMap2,c2).rgb;
float n=fbm(uv*vec2(3.2,2.2)+vec2(0.,uTime*.04));
float m=smoothstep(n-.04,n+.04,uMix*1.3-.15);
col=mix(col*(1.-uMix*.35),b,m);
float e=smoothstep(0.,.5,m)*smoothstep(1.,.5,m);
col+=vec3(1.,.66,.34)*e*1.6;}
float v=smoothstep(1.25,.25,length((uv-.5)*vec2(1.2,1.4)));
col*=mix(1.,v,uVig);
gl_FragColor=vec4(col*uBright,uOp);}`,
  });
}
const viewSize = (cam, d) => { const h = 2 * d * Math.tan(THREE.MathUtils.degToRad(cam.fov / 2)); return { w: h * cam.aspect, h }; };
const fitCam = (cam, wide, narrow, a = vw / vh) => { cam.aspect = a; cam.fov = a < .8 ? narrow : wide; cam.updateProjectionMatrix(); };

function makePetals(n, box) {
  n = Math.round(n * Q);
  const g = new THREE.PlaneGeometry(.075, .11);
  const m = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { uOp: { value: 1 } },
    vertexShader: `varying vec2 vUv;varying vec3 vC;
void main(){vUv=uv;vC=vec3(1.);
#ifdef USE_INSTANCING_COLOR
vC=instanceColor;
#endif
gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}`,
    fragmentShader: `uniform float uOp;varying vec2 vUv;varying vec3 vC;
void main(){float y=vUv.y;float w=pow(sin(y*3.14159),.75)*.48*(1.-.25*y)+.02;
float a=smoothstep(w,w-.06,abs(vUv.x-.5));if(a<.01)discard;
vec3 c=vC*(.62+.45*y);gl_FragColor=vec4(c,a*uOp*.95);}`,
  });
  const mesh = new THREE.InstancedMesh(g, m, n);
  const pal = ['#F7F1E7', '#EBCFC6', '#C69A87', '#9A3446', '#E9DAD2', '#D9A55B'].map(c => new THREE.Color(c));
  const P = [];
  for (let i = 0; i < n; i++) {
    P.push({ x: (Math.random() - .5) * box.w, y: (Math.random() - .5) * box.h, z: lerp(box.z0, box.z1, Math.random()), s: .6 + Math.random() * .9, sp: .12 + Math.random() * .22, ph: Math.random() * 6.28, rx: Math.random() * 6.28, ry: Math.random() * 6.28, vr: .4 + Math.random() * 1.2, ox: 0, oy: 0 });
    mesh.setColorAt(i, pal[(Math.random() * (i % 9 === 0 ? 6 : 5)) | 0]);
  }
  const d = new THREE.Object3D();
  mesh.frustumCulled = false;
  const cy = box.y || 0;
  mesh.userData.tick = (dt, t, mouse, cam) => {
    for (let i = 0; i < n; i++) {
      const q = P[i];
      q.y -= q.sp * dt; q.x += Math.sin(t * .4 + q.ph) * .08 * dt;
      if (q.y < -box.h / 2) { q.y = box.h / 2; q.x = (Math.random() - .5) * box.w; }
      const vs = viewSize(cam, Math.max(.3, cam.position.z - q.z));
      const mx = mouse.x * vs.w / 2 + cam.position.x, my = mouse.y * vs.h / 2 + cam.position.y - cy;
      const dx = q.x + q.ox - mx, dy = q.y + q.oy - my, dd = dx * dx + dy * dy;
      if (dd < .5 && mouse.active) { const f = (.5 - dd) * 1.8 * dt; q.ox += dx * f; q.oy += dy * f; }
      q.ox *= .985; q.oy *= .985;
      d.position.set(q.x + q.ox, q.y + q.oy + cy, q.z);
      d.rotation.set(q.rx + t * q.vr, q.ry + t * q.vr * .7, t * .3 + q.ph);
      d.scale.setScalar(q.s); d.updateMatrix(); mesh.setMatrixAt(i, d.matrix);
    }
    mesh.instanceMatrix.needsUpdate = true;
  };
  return mesh;
}
function dustMat(size) {
  return new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    uniforms: { uTime: { value: 0 }, uOp: { value: 1 }, uSize: { value: size * renderer.getPixelRatio() } },
    vertexShader: `attribute float rnd;attribute vec3 color;uniform float uTime,uSize;varying vec3 vC;varying float vA;
void main(){vec3 p=position;p.y+=sin(uTime*.3+rnd*40.)*.25;p.x+=cos(uTime*.2+rnd*30.)*.2;
vec4 mv=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*mv;
gl_PointSize=uSize*(.35+rnd)/-mv.z;vC=color;vA=.35+.65*(.5+.5*sin(uTime*(.6+rnd*1.5)+rnd*20.));}`,
    fragmentShader: `uniform float uOp;varying vec3 vC;varying float vA;
void main(){float d=length(gl_PointCoord-.5);float a=smoothstep(.5,0.,d);a*=a;gl_FragColor=vec4(vC,a*vA*uOp);}`,
  });
}
function makeDust(n, box, size = 26, colors = ['#F2C98B', '#E9DAD2', '#C69A87']) {
  n = Math.round(n * Q);
  const g = new THREE.BufferGeometry();
  const pos = new Float32Array(n * 3), col = new Float32Array(n * 3), rnd = new Float32Array(n);
  const pal = colors.map(c => new THREE.Color(c));
  for (let i = 0; i < n; i++) {
    pos[i * 3] = (Math.random() - .5) * box.w; pos[i * 3 + 1] = (Math.random() - .5) * box.h + (box.y || 0); pos[i * 3 + 2] = lerp(box.z0, box.z1, Math.random());
    const c = pal[(Math.random() * pal.length) | 0]; col[i * 3] = c.r; col[i * 3 + 1] = c.g; col[i * 3 + 2] = c.b; rnd[i] = Math.random();
  }
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  g.setAttribute('color', new THREE.BufferAttribute(col, 3));
  g.setAttribute('rnd', new THREE.BufferAttribute(rnd, 1));
  const pts = new THREE.Points(g, dustMat(size));
  pts.frustumCulled = false;
  return pts;
}
function makeSmoke(a = [.078, .027, .035], b = [.30, .09, .13]) {
  return new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.ShaderMaterial({
    depthWrite: false, uniforms: { uTime: { value: 0 }, uP: { value: 0 }, uM: { value: new THREE.Vector2() } },
    vertexShader: `varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
    fragmentShader: `uniform float uTime,uP;uniform vec2 uM;varying vec2 vUv;${NOISE}
void main(){vec2 uv=vUv*vec2(2.6,1.6);float t=uTime*.03;
float n=fbm(uv+vec2(fbm(uv+t+uP),fbm(uv-t*1.3))*1.4+uM*.25);
vec3 col=mix(vec3(${a.join(',')}),vec3(${b.join(',')}),smoothstep(.35,.95,n));
col+=vec3(.78,.55,.45)*pow(smoothstep(.62,1.,n),3.)*.3;
col*=smoothstep(1.2,.2,length((vUv-.5)*vec2(1.3,1.7)));gl_FragColor=vec4(col,1.);}`,
  }));
}

/* ---------- stage: velvet curtains, valance, beam, backdrop, petals ---------- */
const CURTAIN_V = `uniform float uOpen,uTime,uSide,uW,uH;varying float vS;varying vec2 vUv;varying float vF;
float zf(float u,float v,float o){float amp=.045+.11*o;return sin(u*6.2831*10.)*amp*(1.-.25*v)+sin(uTime*.6+v*2.5+u*1.5)*.03*(1.-v)*(1.-o*.6);}
float xf(float u,float v,float o){float tie=1.-o*(.80+.13*exp(-pow((v-.36)*3.2,2.)));return u*tie;}
void main(){vUv=uv;float u=uSide>0.?1.-uv.x:uv.x;float v=uv.y;float o=uOpen;
float x=xf(u,v,o);float X=uSide*(uW*.5-x*uW*.52);float Y=(v-.5)*uH;float z=zf(u,v,o);
float e=.002;float dz=(zf(u+e,v,o)-z)/e;float dx=-uSide*(xf(u+e,v,o)-x)/e*uW*.52;
vec3 n=normalize(vec3(-dz/max(abs(dx),.001)*sign(dx),0.,1.));
vec3 L=normalize(vec3(-X*.25,.7,1.));vS=dot(n,L);vF=sin(u*6.2831*10.);
gl_Position=projectionMatrix*modelViewMatrix*vec4(X,Y,z,1.);}`;
const CURTAIN_F = `uniform vec2 uRes;uniform float uGlow;varying float vS;varying vec2 vUv;varying float vF;
void main(){vec3 base=vec3(.23,.05,.075),deep=vec3(.025,.006,.01),sheen=vec3(.78,.58,.44);
float s=clamp(vS,0.,1.);vec3 col=mix(deep,base,pow(s,1.8))+sheen*pow(1.-s,4.)*.2*(.6+.4*vF);
vec2 f=gl_FragCoord.xy/uRes;float spot=smoothstep(1.05,.0,length(vec2((f.x-.5)*1.5,(f.y-.78)*1.1)));
col*=.32+1.05*spot;col*=mix(.45,1.,smoothstep(0.,.4,vUv.y));
col+=vec3(.9,.55,.3)*uGlow*smoothstep(.35,0.,abs(f.x-.5))*.25;
float hem=step(vUv.y,.022);col=mix(col,vec3(.72,.53,.28)*(.55+.7*s),hem);
gl_FragColor=vec4(col,1.);}`;
const VALANCE_V = `uniform float uW,uH;varying vec2 vUv;varying float vS;
void main(){vUv=uv;float X=(uv.x-.5)*uW*1.04;float Y=uH*.5-(1.-uv.y)*uH*.16;
float sw=abs(sin(uv.x*3.14159*5.));float z=.12+sin(uv.x*6.2831*42.)*.015+(1.-uv.y)*.12*sw;
float d=cos(uv.x*6.2831*42.);vS=.55+.45*d;gl_Position=projectionMatrix*modelViewMatrix*vec4(X,Y,z,1.);}`;
const VALANCE_F = `varying vec2 vUv;varying float vS;
void main(){float sw=abs(sin(vUv.x*3.14159*5.));float edge=.62+.38*sw;float y=1.-vUv.y;if(y>edge)discard;
vec3 col=mix(vec3(.025,.006,.01),vec3(.2,.045,.07),vS)*mix(1.,.55,y/edge);
float fr=smoothstep(edge-.06,edge-.035,y);col=mix(col,vec3(.72,.53,.28)*(.6+.5*vS),fr);
gl_FragColor=vec4(col,1.);}`;

function makeStage(d) {
  const mode = d.mode || 'hero';
  const scene = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(36, 1, .1, 60);
  cam.position.set(0, 0, 6);
  const back = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), imgMat(T(d.img), { vig: .75 }));
  back.position.z = -3; scene.add(back);
  const beam = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uOp: { value: 0 }, uTime: { value: 0 } },
    vertexShader: `varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
    fragmentShader: `uniform float uOp,uTime;varying vec2 vUv;${NOISE}
void main(){float y=vUv.y;float w=mix(.5,.06,y);float a=smoothstep(w,0.,abs(vUv.x-.5))*smoothstep(0.,.5,y);
a*=.6+.4*fbm(vec2(vUv.x*6.,y*2.-uTime*.08));gl_FragColor=vec4(vec3(1.,.78,.55)*a*.28*uOp,1.);}`,
  }));
  beam.position.z = -1; scene.add(beam);
  const mk = side => new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { uOpen: { value: 0 }, uTime: { value: 0 }, uSide: { value: side }, uW: { value: 1 }, uH: { value: 1 }, uRes: { value: new THREE.Vector2(1, 1) }, uGlow: { value: 0 } }, vertexShader: CURTAIN_V, fragmentShader: CURTAIN_F });
  const cg = new THREE.PlaneGeometry(1, 1, mob() ? 160 : 260, 40);
  const L = new THREE.Mesh(cg, mk(-1)), R = new THREE.Mesh(cg, mk(1));
  L.frustumCulled = R.frustumCulled = false; L.position.z = R.position.z = .6;
  scene.add(L, R);
  const val = new THREE.Mesh(new THREE.PlaneGeometry(1, 1, 300, 8), new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { uW: { value: 1 }, uH: { value: 1 } }, vertexShader: VALANCE_V, fragmentShader: VALANCE_F }));
  val.frustumCulled = false; val.position.z = .62; scene.add(val);
  const petals = makePetals(mob() ? 50 : 90, { w: 9, h: 7, z0: -2.4, z1: 3.6 });
  petals.visible = mode === 'finale';
  scene.add(petals);
  const dust = makeDust(mob() ? 120 : 220, { w: 6, h: 5, z0: -2.6, z1: .2 }, 34);
  scene.add(dust);
  let intro = 0, fp = 0;
  const st = { scene, cam };
  st.resize = () => {
    fitCam(cam, 36, 50);
    const vb = viewSize(cam, 9); back.scale.set(vb.w * 1.08, vb.h * 1.08, 1); back.material.uniforms.uPlane.value = vb.w / vb.h;
    const vc = viewSize(cam, 5.4);
    for (const c of [L, R, val]) { c.material.uniforms.uW.value = vc.w * 1.04; c.material.uniforms.uH.value = vc.h * 1.04; }
    for (const c of [L, R]) c.material.uniforms.uRes.value.set(vw * renderer.getPixelRatio(), vh * renderer.getPixelRatio());
    const vbe = viewSize(cam, 7); beam.scale.set(vbe.w * .7, vbe.h * 1.1, 1);
  };
  st.update = (s, c) => {
    const p = s.p;
    let open, camZ;
    if (mode === 'finale') { open = 1 - sstep(.08, .58, p); camZ = lerp(3.4, 6, sstep(0, .6, p)); }
    else if (mode === 'form') { fp = lerp(fp, FORM.p, 1 - Math.exp(-c.dt * 2.5)); intro = Math.min(1, intro + c.dt * .6); open = .07 * intro + .93 * sstep(0, 1, fp); camZ = lerp(6, 4.4, sstep(.5, 1, fp)); }
    else { intro = Math.min(1, intro + c.dt * .6); open = .06 * sstep(0, 1, intro) + .94 * sstep(.04, .62, p); camZ = lerp(6, 3.3, sstep(.3, 1, p)); }
    for (const m of [L, R]) { m.material.uniforms.uOpen.value = open; m.material.uniforms.uTime.value = c.t; m.material.uniforms.uGlow.value = 1 - open; }
    beam.material.uniforms.uOp.value = .35 + open * .9; beam.material.uniforms.uTime.value = c.t;
    const bu = back.material.uniforms; bu.uBright.value = .55 + open * .55; bu.uTime.value = c.t; bu.uZoom.value = open;
    dust.material.uniforms.uTime.value = c.t; dust.material.uniforms.uOp.value = .3 + open * .7;
    val.position.y = open * .6;
    cam.position.x = lerp(cam.position.x, c.mouse.x * .22, .06);
    cam.position.y = lerp(cam.position.y, c.mouse.y * .14, .06);
    cam.position.z = camZ; cam.lookAt(0, 0, -3);
    petals.userData.tick(c.dt, c.t, c.mouse, cam);
  };
  return st;
}

/* ---------- a field at dusk, then lit ---------- */
function makeReveal(d) {
  const [a, b] = d.imgs.split(',');
  const scene = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(36, 1, .1, 60);
  const plane = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), imgMat(T(a), { t2: T(b), vig: .7 }));
  scene.add(plane);
  const flies = makeDust(mob() ? 160 : 320, { w: 7, h: 4, z0: -.2, z1: 3 }, 30, ['#FFD9A0', '#F2C98B', '#FFF1D6']);
  scene.add(flies);
  const st = { scene, cam };
  st.resize = () => { fitCam(cam, 36, 50); const v = viewSize(cam, 5.6); plane.scale.set(v.w * 1.1, v.h * 1.1, 1); plane.material.uniforms.uPlane.value = v.w / v.h; };
  st.update = (s, c) => {
    const u = plane.material.uniforms;
    u.uMix.value = sstep(.3, .74, s.p); u.uTime.value = c.t; u.uBright.value = .7 + .35 * u.uMix.value;
    flies.material.uniforms.uTime.value = c.t; flies.material.uniforms.uOp.value = sstep(.55, .9, s.p);
    cam.position.set(lerp(cam.position.x, c.mouse.x * .18, .05), lerp(cam.position.y, c.mouse.y * .1, .05), lerp(5.6, 4.7, s.p));
    cam.lookAt(0, 0, 0);
  };
  return st;
}

/* ---------- velvet smoke and gold dust ---------- */
function makeAir() {
  const scene = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(45, 1, .1, 80);
  cam.position.z = 8;
  const smoke = makeSmoke(); smoke.position.z = -12; scene.add(smoke);
  const dust = makeDust(mob() ? 700 : 1500, { w: 30, h: 18, z0: -10, z1: 6 }, 30);
  scene.add(dust);
  const st = { scene, cam };
  st.resize = () => { cam.aspect = vw / vh; cam.updateProjectionMatrix(); const v = viewSize(cam, 20); smoke.scale.set(v.w * 1.1, v.h * 1.1, 1); };
  st.update = (s, c) => {
    const u = smoke.material.uniforms; u.uTime.value = c.t; u.uP.value = c.sy * .0004; u.uM.value.set(c.mouse.x, c.mouse.y);
    dust.material.uniforms.uTime.value = c.t;
    dust.rotation.y = c.sy * .00012; dust.position.y = (c.sy * .0009) % 6;
    cam.position.x = lerp(cam.position.x, c.mouse.x * .6, .04); cam.position.y = lerp(cam.position.y, c.mouse.y * .4, .04);
    cam.lookAt(0, 0, -4);
  };
  return st;
}

/* ---------- a curved strip of screens ---------- */
const ray = new THREE.Raycaster(), ndc = new THREE.Vector2();
function makeCarousel(d) {
  const keys = d.imgs.split(',');
  const scene = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(36, 1, .1, 60);
  cam.position.z = 6.2;
  const cards = keys.map(k => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1, 48, 24), imgMat(T(k), { bend: .045, vig: .35 })); scene.add(m); return m; });
  const dust = makeDust(mob() ? 200 : 400, { w: 22, h: 8, z0: -6, z1: 2 }, 26);
  scene.add(dust);
  const st = { scene, cam, spacing: 1, vel: 0 };
  st.resize = () => {
    fitCam(cam, 36, 52);
    const v = viewSize(cam, 6.2);
    const w = mob() ? v.w * .84 : Math.min(v.w * .52, v.h * .5 * 1.62);
    const h = mob() ? v.h * .42 : w / 1.62;
    cards.forEach(c => { c.scale.set(w, h, 1); c.material.uniforms.uPlane.value = w / h; });
    st.spacing = w * 1.12;
  };
  st.update = (s, c) => {
    const k = occK(s.p);
    st.vel = lerp(st.vel, clamp(c.vel * .006, -1.2, 1.2), .12);
    let hover = -1;
    if (fine && c.mouse.active) { ndc.set(c.mouse.tx, c.mouse.ty); ray.setFromCamera(ndc, cam); const hit = ray.intersectObjects(cards)[0]; if (hit) hover = cards.indexOf(hit.object); }
    if (hover >= 0 && hover === Math.round(k)) c.big = true;
    cards.forEach((m, i) => {
      const x = (i - k) * st.spacing;
      m.position.set(x, mob() ? .5 : .42, 0); m.rotation.y = -x * .07;
      const a = 1 - clamp(Math.abs(i - k));
      const u = m.material.uniforms;
      u.uBright.value = .45 + .6 * a; u.uTime.value = c.t; u.uVel.value = st.vel;
      u.uHover.value = lerp(u.uHover.value, hover === i ? 1 : 0, .1);
    });
    dust.material.uniforms.uTime.value = c.t; dust.position.x = -k * .8;
    cam.position.x = lerp(cam.position.x, c.mouse.x * .2, .05); cam.position.y = lerp(cam.position.y, c.mouse.y * .12, .05);
    cam.lookAt(cam.position.x * .5, .2, -2);
  };
  return st;
}

/* ---------- a flight through framed scenes ---------- */
function makeTunnel(d) {
  const list = PAGE[d.list] || [];
  const scene = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(42, 1, .1, 90);
  const D = 8;
  const planes = list.map((w, i) => {
    const t = T(w.img);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1, 24, 24), imgMat(t, { vig: .45, depthWrite: false }));
    m.userData = { a: t.userData.a, z: -i * D, side: i % 2 ? 1 : -1 };
    scene.add(m); return m;
  });
  const frames = planes.map(() => { const f = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.PlaneGeometry(1, 1)), new THREE.LineBasicMaterial({ color: 0xC69A87, transparent: true, opacity: .5 })); scene.add(f); return f; });
  const dust = makeDust(mob() ? 500 : 1100, { w: 12, h: 8, z0: -list.length * D - 4, z1: 6 }, 30);
  scene.add(dust);
  const st = { scene, cam, zEnd: 0 };
  st.resize = () => {
    fitCam(cam, 42, 58);
    planes.forEach((p, i) => {
      const a = p.userData.a; const H = mob() ? 2.5 : 2.7; const w = a > 1 ? H * a * .92 : H * a; const h = a > 1 ? H * .92 : H;
      p.scale.set(w, h, 1); p.material.uniforms.uPlane.value = w / h;
      const x = p.userData.side * (mob() ? .4 : 2.3); const y = mob() ? .25 : (i % 2 ? -.12 : .18);
      p.position.set(x, y, p.userData.z);
      frames[i].scale.set(w * 1.06, h * 1.06, 1); frames[i].position.set(x, y, p.userData.z - .02);
    });
    st.zEnd = planes.length ? planes[planes.length - 1].userData.z + 3.6 : 0;
  };
  st.update = (s, c) => {
    const p = s.p;
    const z = lerp(12, st.zEnd, sstep(0, 1, p * 1.04 - .02));
    let near = -1, nd = 1e9;
    planes.forEach((pl, i) => {
      const dd = z - pl.userData.z;
      const u = pl.material.uniforms;
      const o = sstep(46, 18, dd) * sstep(.4, 2.6, dd);
      u.uOp.value = o; u.uBright.value = .3 + .75 * sstep(18, 5, dd); u.uTime.value = c.t;
      frames[i].material.opacity = o * .55;
      if (dd > 2.6 && dd < 11 && dd < nd) { nd = dd; near = i; }
    });
    const tx = near >= 0 ? planes[near].position.x * .42 : 0;
    cam.position.x = lerp(cam.position.x, tx + c.mouse.x * .3, .04);
    cam.position.y = lerp(cam.position.y, c.mouse.y * .2, .05);
    cam.position.z = z; cam.lookAt(cam.position.x * .6, 0, z - 10);
    dust.material.uniforms.uTime.value = c.t;
    setCap(s, p > .04 && p < .985 ? near : -1);
  };
  return st;
}

/* ---------- a night sky of rising lanterns ---------- */
function makeLanterns() {
  const scene = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(50, 1, .1, 120);
  cam.position.set(0, 0, 8);
  const sky = makeSmoke([.04, .02, .05], [.22, .07, .12]); sky.position.z = -40; scene.add(sky);
  const moon = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    vertexShader: `varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
    fragmentShader: `varying vec2 vUv;${NOISE}void main(){float d=length(vUv-.5);float disc=smoothstep(.16,.155,d);
float glow=pow(smoothstep(.5,.0,d),3.)*.5;vec3 c=vec3(1.,.93,.8)*(.85+.15*fbm(vUv*9.));gl_FragColor=vec4(c*disc+vec3(1.,.8,.6)*glow,1.);}`,
  }));
  moon.position.set(7, 15, -38); moon.scale.setScalar(16); scene.add(moon);
  const N = mob() ? 170 : 340;
  const geo = new THREE.CylinderGeometry(.11, .085, .2, 12, 1, true);
  const ph = new Float32Array(N);
  for (let i = 0; i < N; i++) ph[i] = Math.random();
  geo.setAttribute('aPh', new THREE.InstancedBufferAttribute(ph, 1));
  const lm = new THREE.ShaderMaterial({
    side: THREE.DoubleSide, uniforms: { uTime: { value: 0 } },
    vertexShader: `attribute float aPh;varying vec2 vUv;varying float vPh;void main(){vUv=uv;vPh=aPh;gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}`,
    fragmentShader: `uniform float uTime;varying vec2 vUv;varying float vPh;
void main(){float f=.8+.2*sin(uTime*6.+vPh*30.)*sin(uTime*3.7+vPh*11.);
vec3 c=mix(vec3(1.,.38,.1),vec3(1.,.84,.5),vUv.y*.8+.1);c*=.7+.55*f;float rib=.82+.18*sin(vUv.x*6.2831*8.);
gl_FragColor=vec4(c*rib,1.);}`,
  });
  const lan = new THREE.InstancedMesh(geo, lm, N);
  lan.frustumCulled = false; scene.add(lan);
  const hg = new THREE.BufferGeometry();
  const hp = new Float32Array(N * 3), hc = new Float32Array(N * 3), hr = new Float32Array(N);
  for (let i = 0; i < N; i++) { hc[i * 3] = 1; hc[i * 3 + 1] = .62; hc[i * 3 + 2] = .3; hr[i] = ph[i]; }
  hg.setAttribute('position', new THREE.BufferAttribute(hp, 3));
  hg.setAttribute('color', new THREE.BufferAttribute(hc, 3));
  hg.setAttribute('rnd', new THREE.BufferAttribute(hr, 1));
  const halo = new THREE.Points(hg, dustMat(260)); halo.frustumCulled = false; scene.add(halo);
  const P = [];
  for (let i = 0; i < N; i++) P.push({ x: (Math.random() - .5) * 26, y: -6 + Math.random() * 26, z: -26 + Math.random() * 30, sp: .18 + Math.random() * .3, ph: Math.random() * 6.28, s: .7 + Math.random() * .8 });
  const o = new THREE.Object3D();
  const st = { scene, cam };
  st.resize = (a) => { fitCam(cam, 50, 66, a); const v = viewSize(cam, 48); sky.scale.set(v.w * 1.6, v.h * 2.2, 1); };
  st.update = (s, c) => {
    for (let i = 0; i < N; i++) {
      const q = P[i];
      q.y += q.sp * c.dt; if (q.y > 22) { q.y = -6; q.x = (Math.random() - .5) * 26; }
      const x = q.x + Math.sin(c.t * .3 + q.ph) * .4;
      o.position.set(x, q.y, q.z); o.rotation.set(Math.sin(c.t + q.ph) * .08, c.t * .2 + q.ph, 0); o.scale.setScalar(q.s); o.updateMatrix();
      lan.setMatrixAt(i, o.matrix);
      hp[i * 3] = x; hp[i * 3 + 1] = q.y; hp[i * 3 + 2] = q.z;
    }
    lan.instanceMatrix.needsUpdate = true; hg.attributes.position.needsUpdate = true;
    lm.uniforms.uTime.value = c.t; halo.material.uniforms.uTime.value = c.t; halo.material.uniforms.uOp.value = .5;
    sky.material.uniforms.uTime.value = c.t;
    const y = lerp(-.5, 7, sstep(0, 1, s.p));
    cam.position.set(lerp(cam.position.x, c.mouse.x * .8, .04), y, 8);
    sky.position.y = y * .9;
    cam.lookAt(c.mouse.x * 1.5, y + 1.5 + s.p * 4, -10);
  };
  return st;
}

/* ---------- a ring of screens around you ---------- */
function makeRing(d) {
  const list = PAGE[d.list] || [];
  const scene = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(62, 1, .1, 60);
  const n = list.length, step = Math.PI * 2 / n, R = 6, H = 2.7;
  const panels = list.map((it, i) => {
    const c = -i * step;
    const g = new THREE.CylinderGeometry(R, R, H, 24, 1, true, c - step * .46, step * .92);
    const m = imgMat(T(it.img), { vig: .3, flip: true, side: THREE.BackSide });
    m.uniforms.uPlane.value = (R * step * .92) / H;
    const mesh = new THREE.Mesh(g, m); scene.add(mesh); return mesh;
  });
  for (const y of [-H / 2 - .18, H / 2 + .18]) {
    const pts = []; for (let i = 0; i <= 128; i++) { const a = i / 128 * Math.PI * 2; pts.push(new THREE.Vector3(Math.sin(a) * R * .995, y, Math.cos(a) * R * .995)); }
    scene.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineBasicMaterial({ color: 0xC69A87, transparent: true, opacity: .55 })));
  }
  const dust = makeDust(mob() ? 300 : 600, { w: 10, h: 5, z0: -5, z1: 5 }, 24);
  scene.add(dust);
  const st = { scene, cam, yaw: 0 };
  st.resize = () => fitCam(cam, 62, 78);
  st.update = (s, c) => {
    const k = occK(s.p);
    const target = -(k * 3 + 1) * step + c.mouse.x * -.12;
    st.yaw = lerp(st.yaw, target, .12);
    panels.forEach((m, i) => {
      const a = 1 - clamp(Math.abs(Math.floor(i / 3) - k));
      m.material.uniforms.uBright.value = .28 + .8 * a; m.material.uniforms.uTime.value = c.t;
    });
    dust.material.uniforms.uTime.value = c.t;
    cam.position.set(0, mob() ? .35 : .15, 0);
    cam.lookAt(Math.sin(st.yaw) * R, cam.position.y + c.mouse.y * .5 + .1, Math.cos(st.yaw) * R);
  };
  return st;
}

/* ---------- a stage set: idea, drawing, build, light ---------- */
function makeBlueprint() {
  const scene = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(40, 1, .1, 90);
  const set = new THREE.Group(); scene.add(set);
  const std = (color, metal = .2, rough = .6) => new THREE.MeshStandardMaterial({ color, metalness: metal, roughness: rough, transparent: true, opacity: 0 });
  const M = { gold: std(0xC9A15A, .85, .3), wood: std(0x3a1820, .2, .45), ivory: std(0xEBDDD3, 0, .85), rose: std(0x9A3446, 0, .7), blush: std(0xEBCFC6, 0, .8), back: std(0x4a1823, .1, .7) };
  const glowM = new THREE.MeshBasicMaterial({ color: 0xFFC77A, transparent: true, opacity: 0 });
  const parts = [];
  const add = (geo, mat, x, y, z, rx = 0, ry = 0, rz = 0) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.rotation.set(rx, ry, rz); set.add(m); parts.push(m); return m; };
  add(new THREE.BoxGeometry(15, .12, 10), M.wood, 0, -1.56, 0);
  add(new THREE.BoxGeometry(7.4, .5, 3.2), M.wood, 0, -1.25, -1.9);
  [[-1.12, -.02, 4.2], [-1.28, .44, 4.7], [-1.42, .9, 5.2]].forEach(([top, z, w]) => add(new THREE.BoxGeometry(w, top + 1.5, .46), M.ivory, 0, (top - 1.5) / 2, z));
  for (const x of [-2.9, 2.9]) {
    add(new THREE.CylinderGeometry(.22, .27, 4.3, 28), M.gold, x, 1.15, -2.2);
    add(new THREE.BoxGeometry(.72, .2, .72), M.gold, x, 3.35, -2.2);
    add(new THREE.BoxGeometry(.8, .3, .8), M.gold, x, -.85, -2.2);
    for (let j = 0; j < 26; j++) { const a = Math.random() * 6.28, r = Math.random() * .62; add(new THREE.IcosahedronGeometry(.07 + Math.random() * .09, 1), j % 3 ? M.blush : M.rose, x + Math.cos(a) * r, -.62 + Math.random() * .55 + (.62 - r) * .5, -1.75 + Math.sin(a) * r * .7); }
    for (let j = 0; j < 16; j++) { const th = j / 15 * .95; add(new THREE.IcosahedronGeometry(.07 + Math.random() * .07, 1), j % 2 ? M.blush : M.ivory, Math.sign(x) * 2.9 * Math.cos(th) + (Math.random() - .5) * .12, 3.35 + 2.9 * Math.sin(th) + (Math.random() - .5) * .12, -2.0); }
    add(new THREE.CylinderGeometry(.04, .05, 1.1, 10), M.gold, x * .83, -.9, .95);
    add(new THREE.SphereGeometry(.13, 16, 12), glowM, x * .83, -.28, .95);
  }
  add(new THREE.TorusGeometry(2.9, .16, 16, 72, Math.PI), M.gold, 0, 3.35, -2.2);
  add(new THREE.BoxGeometry(6.4, 4.4, .12), M.back, 0, 1.2, -3.35);
  add(new THREE.TorusGeometry(1.55, .07, 16, 120), M.gold, 0, 1.45, -3.2);
  const disc = add(new THREE.CircleGeometry(1.48, 64), glowM.clone(), 0, 1.45, -3.25);
  for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2; add(new THREE.SphereGeometry(.08, 12, 10), glowM, Math.cos(a) * .75, 4.3, -.9 + Math.sin(a) * .75); }
  add(new THREE.TorusGeometry(.75, .025, 8, 64), M.gold, 0, 4.3, -.9, Math.PI / 2);
  add(new THREE.SphereGeometry(.22, 20, 16), glowM, 0, 4.15, -.9);
  set.updateMatrixWorld(true);
  // drawings: edges revealed from the floor up
  const lineM = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, uniforms: { uDraw: { value: 0 }, uOp: { value: 0 } },
    vertexShader: `varying float vY;void main(){vec4 w=modelMatrix*vec4(position,1.);vY=w.y;gl_Position=projectionMatrix*viewMatrix*w;}`,
    fragmentShader: `uniform float uDraw,uOp;varying float vY;void main(){float lim=mix(-1.8,6.4,uDraw);if(vY>lim)discard;
float lead=smoothstep(lim-.35,lim,vY);gl_FragColor=vec4(mix(vec3(.78,.6,.53),vec3(1.,.92,.75),lead),uOp*(.6+.4*lead));}`,
  });
  for (const p of parts) { const e = new THREE.LineSegments(new THREE.EdgesGeometry(p.geometry, 24), lineM); e.position.copy(p.position); e.rotation.copy(p.rotation); set.add(e); }
  const grid = new THREE.GridHelper(15, 30, 0xC69A87, 0x7a4a3e); grid.position.y = -1.49; grid.material.transparent = true; grid.material.opacity = 0; set.add(grid);
  // an idea gathering into shape
  const NP = mob() ? 1600 : 3000;
  const tgt = new Float32Array(NP * 3), src = new Float32Array(NP * 3), col = new Float32Array(NP * 3), rnd = new Float32Array(NP);
  const v = new THREE.Vector3();
  for (let i = 0; i < NP; i++) {
    const p = parts[(Math.random() * parts.length) | 0];
    const pa = p.geometry.attributes.position; v.fromBufferAttribute(pa, (Math.random() * pa.count) | 0).applyMatrix4(p.matrixWorld);
    tgt.set([v.x, v.y, v.z], i * 3);
    const r = 6 + Math.random() * 7, th = Math.random() * 6.283, ph = Math.acos(2 * Math.random() - 1);
    src.set([r * Math.sin(ph) * Math.cos(th), 1 + r * Math.cos(ph) * .6, r * Math.sin(ph) * Math.sin(th)], i * 3);
    col.set(Math.random() < .5 ? [.95, .79, .55] : [.91, .85, .82], i * 3); rnd[i] = Math.random();
  }
  const pg = new THREE.BufferGeometry();
  pg.setAttribute('position', new THREE.BufferAttribute(src, 3));
  pg.setAttribute('tgt', new THREE.BufferAttribute(tgt, 3));
  pg.setAttribute('color', new THREE.BufferAttribute(col, 3));
  pg.setAttribute('rnd', new THREE.BufferAttribute(rnd, 1));
  const pm = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    uniforms: { uG: { value: 0 }, uTime: { value: 0 }, uOp: { value: 1 }, uSize: { value: 64 * renderer.getPixelRatio() } },
    vertexShader: `attribute vec3 tgt,color;attribute float rnd;uniform float uG,uTime,uSize;varying vec3 vC;varying float vA;
void main(){float g=clamp(uG*1.5-rnd*.5,0.,1.);g=g*g*(3.-2.*g);vec3 p=mix(position,tgt,g);
p+=vec3(sin(uTime*.5+rnd*30.),cos(uTime*.4+rnd*20.),sin(uTime*.3+rnd*10.))*.25*(1.-g);
vec4 mv=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*mv;gl_PointSize=uSize*(.4+rnd)/-mv.z;vC=color;vA=.5+.5*sin(uTime*2.+rnd*40.);}`,
    fragmentShader: `uniform float uOp;varying vec3 vC;varying float vA;void main(){float d=length(gl_PointCoord-.5);float a=smoothstep(.5,0.,d);gl_FragColor=vec4(vC,a*a*uOp*(.5+.5*vA));}`,
  });
  const cloud = new THREE.Points(pg, pm); cloud.frustumCulled = false; scene.add(cloud);
  const amb = new THREE.AmbientLight(0xffe2d6, .25); scene.add(amb);
  const key = new THREE.SpotLight(0xffd2a0, 0, 30, .6, .6, 1.2); key.position.set(0, 9, 5); key.target.position.set(0, 0, -1.5); scene.add(key, key.target);
  const ringL = new THREE.PointLight(0xffb36b, 0, 10, 1.6); ringL.position.set(0, 1.5, -2.4); scene.add(ringL);
  const chL = new THREE.PointLight(0xffc98a, 0, 9, 1.6); chL.position.set(0, 3.8, -.6); scene.add(chL);
  const fill = new THREE.DirectionalLight(0xc69a87, 0); fill.position.set(-5, 4, 6); scene.add(fill);
  const petals = makePetals(mob() ? 90 : 180, { w: 10, h: 7, z0: -3, z1: 3, y: 1.5 }); scene.add(petals);
  const st = { scene, cam, ang: -.75 };
  st.resize = () => { fitCam(cam, 40, 58); if (mob()) cam.clearViewOffset(); else cam.setViewOffset(vw, vh, -vw * .17, 0, vw, vh); };
  st.update = (s, c) => {
    const p = s.p;
    const g = sstep(0, .2, p), draw = sstep(.24, .48, p), solid = sstep(.5, .72, p), lit = sstep(.74, .94, p);
    pm.uniforms.uG.value = g; pm.uniforms.uTime.value = c.t; pm.uniforms.uOp.value = .95 * (1 - sstep(.3, .52, p)) + .3 * lit;
    lineM.uniforms.uDraw.value = draw; lineM.uniforms.uOp.value = sstep(.2, .3, p) * (1 - .7 * solid) * (1 - .6 * lit);
    grid.material.opacity = .35 * sstep(.22, .34, p) * (1 - solid);
    for (const k in M) M[k].opacity = solid;
    glowM.opacity = .15 * solid + .85 * lit; disc.material.opacity = .25 * lit;
    amb.intensity = .25 + .35 * solid; key.intensity = 40 * (.35 * solid + .9 * lit); ringL.intensity = 14 * lit; chL.intensity = 10 * lit; fill.intensity = .6 * solid;
    petals.material.uniforms.uOp.value = lit; if (lit > .01) petals.userData.tick(c.dt, c.t, { x: 0, y: 0, active: false }, cam);
    const ang = lerp(-.8, .38, sstep(0, 1, p)) + c.mouse.x * .08;
    st.ang = lerp(st.ang, ang, .08);
    const r = lerp(15, mob() ? 14 : 12.8, sstep(0, 1, p)), y = lerp(5, 1.6, sstep(0, 1, p)) + c.mouse.y * .3;
    cam.position.set(Math.sin(st.ang) * r, y, Math.cos(st.ang) * r - 1);
    cam.lookAt(0, 1.1, -1.6);
  };
  return st;
}

const FACT = { stage: makeStage, reveal: makeReveal, air: makeAir, carousel: makeCarousel, tunnel: makeTunnel, lanterns: makeLanterns, ring: makeRing, blueprint: makeBlueprint };

/* ---------- director ---------- */
const mouse = { x: 0, y: 0, tx: 0, ty: 0, active: false, cx: vw / 2, cy: vh / 2 };
addEventListener('pointermove', e => { mouse.tx = e.clientX / vw * 2 - 1; mouse.ty = -(e.clientY / vh * 2 - 1); mouse.active = true; mouse.cx = e.clientX; mouse.cy = e.clientY; }, { passive: true });
document.addEventListener('pointerleave', () => { mouse.active = false; });
const cur = $('#cur');
document.addEventListener('pointerover', e => { if (cur) cur.classList.toggle('link', !!e.target.closest('a,button,label,[data-cur]')); });
let cx = vw / 2, cy = vh / 2;

ready.then(() => {
  const S = {}, pending = {};
  const build = s => { const sc = (FACT[s.scene] || makeAir)(s.el.dataset); sc.resize(); renderer.compile(sc.scene, sc.cam); S[s.key] = sc; };
  const ensure = s => {
    if (S[s.key] || pending[s.key]) return;
    pending[s.key] = Promise.all(s.tex.map(loadTex)).then(() => build(s));
  };
  for (const s of secs) if (s.scene !== 'none' && s.top < vh * 1.6) ensure(s);
  const resize = () => {
    measure();
    renderer.setPixelRatio(Math.min(devicePixelRatio, lowPower ? 1.35 : 1.6));
    renderer.setSize(vw, vh, false);
    for (const s of secs) s.la = 0;
    Object.values(S).forEach(x => x.resize());
  };
  resize();
  addEventListener('resize', resize);
  new ResizeObserver(measure).observe(document.body);
  let sy = scrollY, last = performance.now(), first = true;
  const ctx = { t: 0, dt: 0, mouse, vel: 0, sy: 0, big: false };
  const frame = now => {
    requestAnimationFrame(frame);
    const dt = Math.min(.05, (now - last) / 1000); last = now;
    const ty = scrollY, vel = ty - sy;
    sy += vel * (1 - Math.exp(-dt * 8));
    if (Math.abs(ty - sy) < .05) sy = ty;
    mouse.x = lerp(mouse.x, mouse.tx, .08); mouse.y = lerp(mouse.y, mouse.ty, .08);
    domUpdate(sy);
    ctx.t = now / 1000; ctx.dt = dt; ctx.vel = vel; ctx.sy = sy; ctx.big = false;
    renderer.setScissorTest(false); renderer.setClearColor(0x000000, 0); renderer.clear();
    const done = new Set();
    for (const s of secs) {
      if (s.scene === 'none') continue;
      if (s.top < ty + vh * 2.5 && s.top + s.h > ty - vh) ensure(s);
      if (!S[s.key]) continue;
      let x = 0, y = 0, w = vw, h = vh;
      if (s.win) {
        const r = s.win.getBoundingClientRect();
        if (r.bottom <= 0 || r.top >= vh || r.width < 2) continue;
        x = r.left; y = r.top; w = r.width; h = r.height;
      } else {
        const top = s.top - ty, t0 = Math.max(0, top), b0 = Math.min(vh, top + s.h);
        if (b0 - t0 <= 0) continue;
        y = t0; h = b0 - t0;
      }
      const sc = S[s.key];
      if (s.win && Math.abs(s.la - w / h) > .005) { s.la = w / h; sc.resize(w / h); }
      if (!done.has(s.key)) { done.add(s.key); sc.update(s.win ? Object.assign(Object.create(s), { p: s.q }) : s, ctx); }
      const by = vh - (y + h);
      if (s.win) renderer.setViewport(x, by, w, h); else renderer.setViewport(0, 0, vw, vh);
      renderer.setScissor(x, by, w, h); renderer.setScissorTest(true);
      renderer.setClearColor(0x140709, 1); renderer.clear();
      renderer.render(sc.scene, sc.cam);
    }
    for (const s of secs) if (s.cap && !done.has(s.key)) setCap(s, -1);
    if (cur && fine) {
      cx = lerp(cx, mouse.cx, .2); cy = lerp(cy, mouse.cy, .2);
      cur.style.transform = `translate(${cx}px,${cy}px)`;
      cur.classList.toggle('big', ctx.big);
    }
    if (first) { first = false; setTimeout(finish, 300); }
  };
  requestAnimationFrame(frame);
});
}
}
