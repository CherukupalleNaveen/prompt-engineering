// Tiny slide engine. Keys: → / Space next · ← back · M session menu · F fullscreen
// S notes on screen · P presenter window (notes + timer) · T light/dark theme · Home/End
(() => {
  const slides = [...document.querySelectorAll('.slide')];
  let i = 0, popup = null, t0 = Date.now();
  const add = (cls, html = '') => { const d = document.createElement('div'); d.className = cls; d.innerHTML = html; document.body.appendChild(d); return d; };
  const bar = add('progress'), counter = add('counter');
  const hint = add('hint', '→ next · M sessions · F fullscreen · P presenter notes · T theme · [ ] edge margin');
  setTimeout(() => hint.style.opacity = 0, 6000);  // don't sit on top of slide content
  const menu = add('session-menu', '<h2>Jump to session</h2>' + slides.map((s, k) =>
    s.classList.contains('section') ? `<a href="#${k + 1}" data-k="${k}">${s.querySelector('.kicker')?.textContent || ''} — ${s.querySelector('h1,h2')?.textContent || ''}</a>` : '').join(''));
  menu.onclick = e => { const k = e.target.dataset.k; if (k) { e.preventDefault(); show(+k); menu.classList.remove('open'); } };

  // Stage scale for any screen. `margin` shrinks it a little for TVs/projectors that crop the edges (overscan); [ and ] adjust it.
  let margin = +localStorage.deckMargin || 0.97;
  const fit = () => document.documentElement.style.setProperty('--scale', Math.min(innerWidth / 1280, innerHeight / 720) * margin);
  // Shrink-to-fit: if a slide's content is taller than the 1280×720 stage (long text, different fonts), zoom it out until it fits.
  function fitSlide(s) {
    s.style.zoom = s.style.width = s.style.height = '';
    for (let k = 0; k < 4 && s.scrollHeight > s.clientHeight + 1; k++) {
      const r = (parseFloat(s.style.zoom) || 1) * s.clientHeight / s.scrollHeight * 0.99;
      s.style.zoom = r; s.style.width = 1280 / r + 'px'; s.style.height = 720 / r + 'px';
    }
  }
  function show(n) {
    i = Math.max(0, Math.min(slides.length - 1, n));
    slides.forEach((s, k) => s.classList.toggle('active', k === i));
    fitSlide(slides[i]);
    history.replaceState(null, '', '#' + (i + 1));
    bar.style.width = ((i + 1) / slides.length * 100) + '%';
    counter.textContent = `${i + 1} / ${slides.length}`;
    sync();
  }
  function next() { const h = slides[i].querySelector('.step:not(.shown)'); h ? h.classList.add('shown') : show(i + 1); }
  function prev() { const s = slides[i].querySelectorAll('.step.shown'); s.length ? s[s.length - 1].classList.remove('shown') : show(i - 1); }
  function revealAll() { slides[i].querySelectorAll('.step').forEach(s => s.classList.add('shown')); }

  function sync() {
    if (!popup || popup.closed) return;
    const n = slides[i].querySelector('aside.notes'), nx = slides[i + 1];
    const mins = Math.floor((Date.now() - t0) / 60000);
    popup.document.body.innerHTML = `<div style="font:16px sans-serif;color:#888">Slide ${i + 1}/${slides.length} · ${mins} min elapsed · (click here, arrows work)</div>
      <h2 style="margin:6px 0">${slides[i].querySelector('h1,h2')?.textContent || ''}</h2>
      <div style="font-size:22px;line-height:1.5">${n ? n.innerHTML : '<i>No notes</i>'}</div><hr>
      <div style="color:#888">Next: ${nx ? (nx.querySelector('h1,h2')?.textContent || '') : '— end —'}</div>`;
  }
  function key(e) {
    if (/INPUT|TEXTAREA|SELECT/.test(e.target?.tagName)) return;
    const k = e.key;
    if (['ArrowRight', 'PageDown', ' ', 'Enter'].includes(k)) { e.preventDefault?.(); next(); }
    else if (['ArrowLeft', 'PageUp'].includes(k)) prev();
    else if (k === 'Home') show(0); else if (k === 'End') show(slides.length - 1);
    else if (k === 'a') revealAll();
    else if (k === 'f') document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen();
    else if (k === 's') document.body.classList.toggle('show-notes');
    else if (k === 't') document.body.classList.toggle('light');
    else if (k === 'm') menu.classList.toggle('open');
    else if (k === 'Escape') menu.classList.remove('open');
    else if (k === '[' || k === ']') { margin = Math.min(1, Math.max(0.8, margin + (k === ']' ? 0.01 : -0.01))); localStorage.deckMargin = margin; fit(); }
    else if (k === 'p') {
      popup = window.open('', 'presenter', 'width=720,height=600');
      popup.document.title = 'Presenter notes'; popup.document.body.style.cssText = 'background:#111;color:#eee;font-family:sans-serif;padding:16px';
      popup.document.onkeydown = key; t0 = Date.now(); sync();
    }
  }
  addEventListener('keydown', key);
  // simulations inside iframes forward their non-input key presses here
  addEventListener('message', e => e.data && e.data.deckKey && key({ key: e.data.deckKey, target: null }));
  addEventListener('resize', fit);
  // #12 = slide 12, #s12 = Session 12's first slide
  const fromHash = () => { const h = location.hash.slice(1), k = slides.findIndex(s => s.id === h); return k >= 0 ? k : (parseInt(h) || 1) - 1; };
  addEventListener('hashchange', () => show(fromHash()));
  setInterval(sync, 30000);
  fit();
  show(fromHash());
  document.fonts?.ready.then(() => fitSlide(slides[i]));  // re-measure once web/system fonts have loaded
})();
