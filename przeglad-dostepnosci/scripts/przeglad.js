// Przegląd dostępności listy stron: axe (WCAG 2.2 A/AA), dopasowanie przy 320 px, cele dotyku, klawiatura, podstawy.
// Automat znajduje część barier; resztę sprawdza człowiek (lista w SKILL.md).
//
// Uruchomienie w kontenerze z Chrome (plik urls.txt: jeden adres w linii):
//   docker run --rm -v "$PWD/przeglad.js:/home/pptruser/przeglad.js:ro" -v "$PWD/urls.txt:/home/pptruser/urls.txt:ro" \
//     ghcr.io/puppeteer/puppeteer:latest node /home/pptruser/przeglad.js
// Zmienne: URLS (ścieżka listy), EXTRA_HEADER ("Nazwa: wartość", np. znacznik własnych testów), JSON=1 (wynik jako JSON),
//   AXE_URL (skąd wziąć axe-core, gdy nie ma pakietu axe-core obok; domyślnie cdnjs).
const puppeteer = require('puppeteer');
const fs = require('fs');

const URLS = process.env.URLS || '/home/pptruser/urls.txt';
const AXE_URL = process.env.AXE_URL || 'https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.10.2/axe.min.js';
const TAGS = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'];

function axeSource() {
  try { return fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8'); } catch { return null; }
}

// Runs in the page: what a script can see
async function inPage(tags) {
  const ax = await axe.run(document, { runOnly: tags });
  const q = (s) => document.querySelector(s);
  const els = [...document.querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[role=link],[tabindex]:not([tabindex="-1"])')];
  const rects = els.map((e) => e.getBoundingClientRect());
  const small = [];
  els.forEach((e, i) => {
    const r = rects[i]; const cs = getComputedStyle(e);
    if (!r.width || !r.height || cs.visibility === 'hidden') return;
    if (r.width >= 24 && r.height >= 24) return;
    // WCAG 2.5.8 exceptions a script can tell: a link in a sentence, a control inside a bigger label
    if (e.tagName === 'A' && cs.display === 'inline' && e.closest('p,li,td,dd,figcaption,blockquote')) return;
    const lab = e.closest('label'); const lr = lab && lab.getBoundingClientRect();
    if (lr && lr.width >= 24 && lr.height >= 24) return;
    // spacing exception: a 24 px circle on the target's centre meets no other target
    const cx = r.x + r.width / 2, cy = r.y + r.height / 2;
    let gap = Infinity;
    rects.forEach((o, j) => {
      if (j === i || !o.width || !o.height) return;
      const dx = Math.max(o.left - cx, 0, cx - o.right), dy = Math.max(o.top - cy, 0, cy - o.bottom);
      gap = Math.min(gap, Math.hypot(dx, dy));
    });
    if (gap >= 12) return;
    const name = (e.innerText || e.getAttribute('aria-label') || e.getAttribute('title') || e.name || '').trim().slice(0, 30);
    small.push(`${e.tagName.toLowerCase()} „${name}” ${Math.round(r.width)}×${Math.round(r.height)} px`);
  });
  return {
    axe: ax.violations.map((v) => ({ id: v.id, impact: v.impact, help: v.help, count: v.nodes.length,
      first: v.nodes[0] ? String(v.nodes[0].target) : '' })),
    review: ax.incomplete.map((v) => `${v.id}×${v.nodes.length}`),
    small,
    lang: document.documentElement.getAttribute('lang') || '',
    title: document.title.trim(),
    h1: document.querySelectorAll('h1').length,
    skip: (() => { const a = q('a[href^="#"]'); return a ? (a.innerText || '').trim().slice(0, 40) : ''; })(),
    autoplay: document.querySelectorAll('video[autoplay],audio[autoplay]').length,
    zoomBlocked: /user-scalable\s*=\s*(no|0)|maximum-scale\s*=\s*1(\.0)?\b/i.test((q('meta[name=viewport]') || {}).content || ''),
  };
}

(async () => {
  const urls = fs.readFileSync(URLS, 'utf8').split('\n').map((s) => s.trim()).filter((s) => s && !s.startsWith('#'));
  const browser = await puppeteer.launch({ args: ['--no-sandbox'] });
  const src = axeSource();
  const out = [];
  for (const url of urls) {
    const page = await browser.newPage();
    await page.setBypassCSP(true); // the injected axe would break the page's own policy
    if (process.env.EXTRA_HEADER) {
      const [k, ...v] = process.env.EXTRA_HEADER.split(':');
      await page.setExtraHTTPHeaders({ [k.trim()]: v.join(':').trim() });
    }
    const res = { url, flags: [] };
    const errs = [];
    page.on('pageerror', (e) => errs.push(String(e).slice(0, 120)));
    try {
      // 1. phone: axe, small targets, basics
      await page.setViewport({ width: 390, height: 844, isMobile: true, hasTouch: true });
      await page.goto(url, { waitUntil: 'load', timeout: 60000 });
      await new Promise((r) => setTimeout(r, 1500));
      if (src) await page.addScriptTag({ content: src }); else await page.addScriptTag({ url: AXE_URL });
      Object.assign(res, await page.evaluate(inPage, TAGS));
      // 2. reflow (1.4.10): 320 px wide, no sideways scroll
      await page.setViewport({ width: 320, height: 640, isMobile: true, hasTouch: true });
      await new Promise((r) => setTimeout(r, 300));
      res.overflow320 = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      // 3. keyboard on a desktop: the first Tab stops, and whether focus can be seen on them (2.4.1, 2.4.7)
      await page.setViewport({ width: 1280, height: 800 });
      await page.goto(url, { waitUntil: 'load', timeout: 60000 });
      res.tab = [];
      for (let i = 0; i < 12; i++) {
        await page.keyboard.press('Tab');
        await new Promise((r) => setTimeout(r, 250)); // let the page scroll to the focused element
        res.tab.push(await page.evaluate(() => {
          const e = document.activeElement;
          if (!e || e === document.body) return null;
          const cs = getComputedStyle(e);
          const seen = (cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) > 0) || cs.boxShadow !== 'none';
          const r = e.getBoundingClientRect();
          return { name: (e.innerText || e.getAttribute('aria-label') || e.tagName).trim().slice(0, 30), seen,
            onScreen: r.bottom > 0 && r.top < innerHeight && r.width > 0 };
        }));
      }
      // 4. reduced motion (2.3.3): no smooth scrolling, no running animations
      await page.emulateMediaFeatures([{ name: 'prefers-reduced-motion', value: 'reduce' }]);
      await page.reload({ waitUntil: 'load' });
      res.motion = await page.evaluate(() => ({
        smooth: getComputedStyle(document.documentElement).scrollBehavior === 'smooth',
        running: document.getAnimations().filter((a) => a.playState === 'running' && (a.effect?.getTiming().iterations === Infinity)).length,
      }));
    } catch (e) { res.error = String(e).slice(0, 120); }
    res.jsErrors = errs.length;
    const f = res.flags;
    if (res.error) f.push('NIE ZAŁADOWANO: ' + res.error);
    else {
      for (const v of res.axe) f.push(`axe ${v.id} (${v.impact}) ×${v.count}: ${v.help} [${v.first}]`);
      if (res.overflow320 > 0) f.push(`1.4.10: przy 320 px strona wystaje o ${res.overflow320} px`);
      if (res.small.length) f.push(`2.5.8: cele mniejsze niż 24 px bez odstępu ×${res.small.length}: ${res.small.slice(0, 3).join('; ')}`);
      if (!res.lang) f.push('3.1.1: brak atrybutu lang');
      if (!res.title) f.push('2.4.2: brak tytułu strony');
      if (res.h1 !== 1) f.push(`nagłówki: h1 ×${res.h1}`);
      if (res.zoomBlocked) f.push('1.4.4: meta viewport blokuje powiększanie');
      if (res.autoplay) f.push(`1.4.2/2.2.2: automatyczne odtwarzanie ×${res.autoplay}`);
      const stops = res.tab.filter(Boolean);
      if (!stops.length) f.push('2.1.1: Tab nie trafia w żaden element');
      const unseen = stops.filter((s) => !s.seen);
      if (unseen.length) f.push(`2.4.7 do sprawdzenia ręcznie: bez obrysu ani cienia przy fokusie ×${unseen.length} (np. „${unseen[0].name}”)`);
      const off = stops.filter((s) => !s.onScreen);
      if (off.length) f.push(`2.4.3/2.4.11 do sprawdzenia: fokus poza ekranem ×${off.length} (np. „${off[0].name}”)`);
      if (res.motion.smooth) f.push('2.3.3: płynne przewijanie mimo „ogranicz ruch”');
      if (res.motion.running) f.push(`2.3.3: animacje w pętli mimo „ogranicz ruch” ×${res.motion.running}`);
      if (res.jsErrors) f.push(`błędy JavaScript ×${res.jsErrors}`);
    }
    out.push(res);
    if (!process.env.JSON) {
      console.log((f.length ? 'UWAGA ' : 'OK    ') + url);
      f.forEach((x) => console.log('        ' + x));
      if (!res.error) console.log(`        pierwszy Tab: „${(res.tab.find(Boolean) || {}).name || '-'}”; axe do oceny ręcznej: ${res.review.join(', ') || 'nic'}`);
    }
    await page.close();
  }
  await browser.close();
  if (process.env.JSON) console.log(JSON.stringify(out, null, 1));
  else console.log(`\nstron ${out.length}, z uwagami ${out.filter((r) => r.flags.length).length}. Automat nie zastępuje przeglądu ręcznego.`);
})();
