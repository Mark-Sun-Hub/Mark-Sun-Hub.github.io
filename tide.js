'use strict';

// The two ribbons share a viewBox. Reverse the upper one so their crests
// travel in the same screen direction when the page scrolls.
(() => {
  const scene = document.querySelector('#tide');
  const control = document.querySelector('#motion');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const compact = matchMedia('(max-width: 670px)');
  let paused = reduce.matches;
  try { paused ||= localStorage.getItem('ks-motion') === 'off'; } catch {}

  const groups = [...scene.querySelectorAll('.current')];
  let ribbons, raf = 0, last = 0, pageY = 0, targetY = 0, depth = 0, stretch = 0;
  const limit = (value, min, max) => Math.max(min, Math.min(max, value));
  const coord = value => Math.round(value * 10) / 10;
  const scrollOffset = () => limit(scrollY, 0, depth);

  function build() {
    const count = compact.matches ? 15 : 29;
    ribbons = groups.map(group => {
      group.replaceChildren();
      return Array.from({length: count}, (_, i) => {
        const t = i / (count - 1);
        const path = document.createElementNS('http://www.w3.org/2000/svg','path');
        path.setAttribute('stroke-opacity', (.33 + .67 * Math.sin(Math.PI * t)).toFixed(2));
        path.setAttribute('vector-effect','non-scaling-stroke');
        group.append(path);
        return {path, t};
      });
    });
  }

  function render() {
    const position = depth ? pageY / depth : 0;
    const travel = pageY / Math.max(500, window.innerHeight);
    const phase = travel * 2.3 + position * 1.4;
    const small = compact.matches;
    ribbons.forEach((lines, side) => {
      const sign = side ? -1 : 1;
      const turn = phase * sign + side * 1.9;
      const lift = Math.sin(turn) * 110 - sign * stretch * 62;
      const drift = Math.cos(turn * .92) * 57;
      const lean = (small ? .71 : 1) * (1 + .09 * Math.sin(turn));
      for (const {path, t} of lines) {
        const bend = Math.sin(3.6 * t + turn);
        const start = 245 + 420*t + lift + bend*50;
        const mid = 660 + 85*t + lift*.57 + bend*48;
        const mx = (140 + 145*t + drift + 44*bend) * lean;
        const tangent = (100 + 82*t) * lean;
        const slope = 57 - 112*t + 63*Math.cos(turn + t*3.8) - sign*stretch*35;
        const end = (424 + 375*t + drift) * lean;
        // The common tangent keeps each line smooth through the moving fold.
        path.setAttribute('d', `M-110 ${coord(start)}` +
          ` C${coord(30+52*t)} ${coord(start-72+195*t)} ${coord(mx-tangent)} ${coord(mid-slope)} ${coord(mx)} ${coord(mid)}` +
          ` C${coord(mx+tangent)} ${coord(mid+slope)} ${coord(end-110)} ${coord(990-292*t+lift*.35)} ${coord(end)} 965`);
      }
    });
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

  build();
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
  compact.addEventListener('change', () => { build(); updateBounds(); });
  document.addEventListener('visibilitychange',syncMotion);
  window.addEventListener('scroll',follow,{passive:true});
  window.addEventListener('resize',updateBounds);
  window.addEventListener('pageshow',updateBounds);
  if ('ResizeObserver' in window) new ResizeObserver(updateBounds).observe(document.body);
})();
