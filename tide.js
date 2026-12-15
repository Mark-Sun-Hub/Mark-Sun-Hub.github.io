'use strict';

// The contour follows reading progress without entering the text column.
(() => {
  const scene = document.querySelector('#tide');
  const control = document.querySelector('#motion');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  let paused = reduce.matches;
  try { paused ||= localStorage.getItem('ks-motion') === 'off'; } catch {}

  // Nested ellipses share an off-screen centre, so the lines never cross.
  const contours = scene.querySelector('.contours');
  for (let i = 0; i < 9; i++) {
    const ring = document.createElementNS('http://www.w3.org/2000/svg', 'ellipse');
    ring.setAttribute('cx', 118);
    ring.setAttribute('cy', 160);
    ring.setAttribute('rx', 30 + 10 * i);
    ring.setAttribute('ry', 49 + 13 * i);
    ring.setAttribute('stroke-opacity', 1 - .1 * i);
    ring.setAttribute('vector-effect', 'non-scaling-stroke');
    contours.append(ring);
  }

  let raf = 0, last = 0, pageY = 0, targetY = 0, depth = 0, stretch = 0;
  const limit = (value, min, max) => Math.max(min, Math.min(max, value));
  const scrollOffset = () => limit(scrollY, 0, depth);

  function render() {
    const progress = depth ? pageY / depth : 0;
    const position = 25 + progress * 50 + stretch * 2;
    const reach = .94 - .18 * Math.sin(Math.PI * progress) + stretch * .06;
    scene.style.setProperty('--position', position.toFixed(2) + '%');
    scene.style.setProperty('--reach', reach.toFixed(3));
  }

  function step(time) {
    const dt = limit(time - last, 1, 50);
    last = time;
    const delta = targetY - pageY;
    const pressure = limit(delta / 115, -1, 1);
    stretch += (pressure - stretch) * (1 - Math.exp(-dt / 105));
    pageY += delta * (1 - Math.exp(-dt / 83));
    if (Math.abs(delta) < .3 && Math.abs(stretch) < .004) {
      pageY = targetY;
      stretch = 0;
      raf = 0;
    } else {
      raf = requestAnimationFrame(step);
    }
    render();
  }

  function follow() {
    if (paused || document.hidden) return;
    targetY = scrollOffset();
    if (!raf && targetY !== pageY) {
      last = performance.now();
      raf = requestAnimationFrame(step);
    }
  }

  function updateBounds() {
    depth = Math.max(0, document.documentElement.scrollHeight - innerHeight);
    if (!paused) targetY = pageY = scrollOffset();
    render();
  }

  function syncMotion() {
    scene.classList.toggle('still', paused);
    const label = paused ? control.dataset.play : control.dataset.pause;
    control.setAttribute('aria-label',label);
    control.title = label;
    control.classList.toggle('paused',paused);
    if (paused || document.hidden) {
      cancelAnimationFrame(raf);
      raf = 0;
      stretch = 0;
    } else {
      follow();
    }
  }

  updateBounds();
  syncMotion();
  control.hidden = false;
  control.addEventListener('click', () => {
    paused = !paused;
    try { localStorage.setItem('ks-motion',paused ? 'off' : 'on'); } catch {}
    syncMotion();
  });
  reduce.addEventListener('change', event => {
    paused = event.matches;
    try { paused ||= localStorage.getItem('ks-motion') === 'off'; } catch {}
    syncMotion();
  });
  document.addEventListener('visibilitychange',syncMotion);
  window.addEventListener('scroll',follow,{passive:true});
  window.addEventListener('resize',updateBounds);
  window.addEventListener('pageshow',updateBounds);
  if ('ResizeObserver' in window) new ResizeObserver(updateBounds).observe(document.body);
})();
