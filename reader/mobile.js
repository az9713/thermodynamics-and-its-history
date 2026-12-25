// Read dimensions in one pass before changing styles. Recheck after rotation.
(() => {
  function fitMath() {
    const changes = [];
    for (const box of document.querySelectorAll('mjx-container')) {
      const wide = box.scrollWidth > box.clientWidth;
      if (box.classList.contains('wide-math') !== wide) changes.push([box, wide]);
    }
    for (const [box, wide] of changes) box.classList.toggle('wide-math', wide);
  }
  window.addEventListener('load', async () => {
    await window.MathJax?.startup?.promise;
    await document.fonts.ready;
    fitMath();
    // Only width changes require another pass. Changing equation height inside
    // a ResizeObserver callback would otherwise trigger a notification loop.
    let width = document.body.clientWidth;
    new ResizeObserver(() => {
      if (width !== document.body.clientWidth) {
        width = document.body.clientWidth;
        requestAnimationFrame(fitMath);
      }
    }).observe(document.body);
  });
})();

// A search hit can be inside a closed hint or a chapter menu.
function revealChapterTarget() {
  const target = document.querySelector(':target');
  const panel = target?.closest('details');
  if (panel && !panel.open) {
    panel.open = true;
    target.scrollIntoView();
  }
}
window.addEventListener('hashchange', revealChapterTarget);
window.addEventListener('DOMContentLoaded', revealChapterTarget);
