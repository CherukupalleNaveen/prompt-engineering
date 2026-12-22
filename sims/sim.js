// When a simulation is embedded in a slide, pass arrow/space keys up so slides keep advancing.
addEventListener('keydown', e => {
  if (parent === window || /INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) return;
  if (e.target.tagName === 'BUTTON' && (e.key === ' ' || e.key === 'Enter')) return;
  if (['ArrowRight', 'ArrowLeft', ' ', 'PageDown', 'PageUp', 'f', 'm', 'n', 'p', 's', 't'].includes(e.key)) {
    e.preventDefault(); parent.postMessage({ deckKey: e.key }, '*');
  }
});
const $ = s => document.querySelector(s);
const esc = s => String(s).replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
