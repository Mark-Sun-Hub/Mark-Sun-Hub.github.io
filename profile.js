'use strict';

const root = document.documentElement;
const themeButton = document.querySelector('#theme');
const darkMode = window.matchMedia('(prefers-color-scheme: dark)');
const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
let preference = root.dataset.theme;
function applyTheme() {
  const theme = preference || (darkMode.matches ? 'dark' : 'light');
  root.dataset.theme = theme;
  themeButton.setAttribute('aria-pressed', String(theme === 'dark'));
}
applyTheme();
themeButton.hidden = false;

// Closely spaced contours compress toward a virtual point of contact.
// Render only while the pointer moves or the contours are settling.
const portrait = document.querySelector('.portrait');
const canvas = portrait.querySelector('canvas');
const ctx = canvas.getContext('2d');
let blue, frame = 0;
let x = 0, y = 0, tx = 0, ty = 0;

function draw() {
  if (!ctx) return;
  const layers = canvas.clientWidth < 200 ? 10 : 23;
  const turn = Math.PI * 2;
  ctx.clearRect(-260, -260, 520, 520);
  ctx.strokeStyle = blue;
  ctx.lineWidth = layers === 10 ? 2.35 : 1;
  for (let n = 0; n < layers; n++) {
    const t = n / (layers - 1);
    ctx.globalAlpha = .9 - .67 * t;
    ctx.beginPath();
    for (let j = 0; j < 240; j++) {
      const a = j * turn / 240;
      const dx = Math.cos(a), dy = Math.sin(a);
      const pressure = Math.max(0, dx * x + dy * y);
      const ripple = 16 * Math.sin(3*a + 3.25*t) + 9 * Math.cos(5*a - 2.1*t)
                   + 7 * Math.sin(2*a + 2.5*t);
      const radius = 140 + t * 69 + (.18 + .82*t) * ripple
                   - 24 * pressure * pressure * Math.sin(t * 2.7);
      ctx.lineTo(dx * radius, dy * radius);
    }
    ctx.closePath();
    ctx.stroke();
  }
  ctx.globalAlpha = 1;
}
function sizeCanvas() {
  if (!ctx) return;
  blue = getComputedStyle(root).getPropertyValue('--wave').trim();
  const pixels = Math.round(canvas.clientWidth * Math.min(3, window.devicePixelRatio || 1));
  canvas.width = canvas.height = pixels;
  const unit = pixels / 480;
  ctx.setTransform(unit, 0, 0, unit, pixels / 2, pixels / 2);
  draw();
}
function animate() {
  x += (tx - x) * .13;
  y += (ty - y) * .13;
  if (Math.abs(tx-x) + Math.abs(ty-y) < .004) {
    x = tx; y = ty; frame = 0;
  } else {
    frame = requestAnimationFrame(animate);
  }
  draw();
}
function target(a, b) {
  tx = a; ty = b;
  if (!frame) frame = requestAnimationFrame(animate);
}
portrait.addEventListener('pointermove', event => {
  if (reduced.matches || event.pointerType === 'touch') return;
  const rect = portrait.getBoundingClientRect();
  const a = 2 * (event.clientX - rect.left) / rect.width - 1;
  const b = 2 * (event.clientY - rect.top) / rect.height - 1;
  const m = Math.max(1, Math.hypot(a,b));
  target(a/m,b/m);
});
portrait.addEventListener('pointerleave', () => { if (x || y || frame) target(0,0); });
reduced.addEventListener('change', () => {
  cancelAnimationFrame(frame);
  x = y = tx = ty = frame = 0;
  draw();
});
sizeCanvas();
if ('ResizeObserver' in window) new ResizeObserver(sizeCanvas).observe(portrait);
else window.addEventListener('resize',sizeCanvas);
themeButton.addEventListener('click', () => {
  preference = root.dataset.theme === 'dark' ? 'light' : 'dark';
  try { localStorage.setItem('ks-theme',preference); } catch {}
  applyTheme();
  sizeCanvas();
});
darkMode.addEventListener('change', () => { applyTheme(); sizeCanvas(); });

const viewer = document.querySelector('#viewer');
if (typeof viewer.showModal === 'function') {
  const heading = viewer.querySelector('h3');
  const figure = viewer.querySelector('img');
  const credit = viewer.querySelector('.image-credit');
  const bib = viewer.querySelector('.bib');
  const pre = bib.querySelector('pre');
  const copy = bib.querySelector('.copy');
  const status = bib.querySelector('[role=status]');
  document.querySelectorAll('article').forEach(article => {
    const link = article.querySelector('.zoom');
    const cite = article.querySelector('.cite');
    const venue = article.querySelector('.venue').textContent.trim();
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      heading.textContent = venue + ' · Fig. 1';
      figure.alt = link.querySelector('img').alt;
      figure.src = link.href;
      credit.replaceChildren(article.querySelector('.rights').cloneNode(true));
      credit.hidden = false;
      figure.hidden = false;
      bib.hidden = true;
      viewer.showModal();
    });
    cite.hidden = false;
    cite.addEventListener('click', () => {
      heading.textContent = venue + ' · BibTeX';
      credit.hidden = true;
      figure.hidden = true;
      pre.textContent = article.querySelector('.citation').content.textContent.trim();
      bib.hidden = false;
      status.textContent = '';
      viewer.showModal();
    });
  });
  copy.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(pre.textContent);
      status.textContent = copy.dataset.done;
    } catch {
      const range = document.createRange();
      range.selectNodeContents(pre);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = copy.dataset.manual;
    }
  });
  viewer.querySelector('.close').addEventListener('click', () => viewer.close());
  viewer.addEventListener('click', event => {
    if (event.target !== viewer) return;
    const box = viewer.getBoundingClientRect();
    if (event.clientX < box.left || event.clientX > box.right ||
        event.clientY < box.top || event.clientY > box.bottom) viewer.close();
  });
}
