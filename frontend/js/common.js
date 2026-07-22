/* ============================================================
   CodeMentor AI — shared behavior
   Loaded on every page. Each piece guards itself (checks the
   element exists) so pages can opt in to only the markup they need.
   ============================================================ */

/* ---------- loading screen ---------- */
window.addEventListener('load', () => {
  const ls = document.getElementById('loading-screen');
  if (ls) setTimeout(() => ls.classList.add('hide'), 350);
});

/* ---------- ambient particle background ---------- */
(function initParticles(){
  const canvas = document.getElementById('particles');
  if (!canvas) return;
  if (canvas.dataset.autoParticles === 'false') return; // page already runs its own particle system
  const ctx = canvas.getContext('2d');
  let w, h, particles = [];
  function resize(){ w = canvas.width = window.innerWidth; h = canvas.height = document.body.scrollHeight; }
  window.addEventListener('resize', resize); resize();
  const N = 60;
  for (let i = 0; i < N; i++){
    particles.push({
      x: Math.random()*w, y: Math.random()*h, r: Math.random()*1.6+0.4,
      vx: (Math.random()-0.5)*0.15, vy: (Math.random()-0.5)*0.15,
      c: Math.random()>0.5 ? '76,139,255' : '52,211,240'
    });
  }
  function tick(){
    ctx.clearRect(0,0,w,h);
    particles.forEach(p=>{
      p.x += p.vx; p.y += p.vy;
      if (p.x<0||p.x>w) p.vx*=-1;
      if (p.y<0||p.y>h) p.vy*=-1;
      ctx.beginPath();
      ctx.arc(p.x,p.y,p.r,0,Math.PI*2);
      ctx.fillStyle = `rgba(${p.c},0.5)`;
      ctx.fill();
    });
    requestAnimationFrame(tick);
  }
  tick();
})();

/* ---------- scroll progress bar ---------- */
(function(){
  const bar = document.getElementById('scroll-progress');
  if (!bar) return;
  window.addEventListener('scroll', () => {
    const h = document.documentElement;
    const scrolled = (h.scrollTop) / (h.scrollHeight - h.clientHeight) * 100;
    bar.style.width = (isFinite(scrolled) ? scrolled : 0) + '%';
  });
})();

/* ---------- back to top ---------- */
(function(){
  const btn = document.getElementById('back-to-top');
  if (!btn) return;
  window.addEventListener('scroll', () => {
    btn.classList.toggle('visible', window.scrollY > 500);
  });
  btn.addEventListener('click', () => window.scrollTo({top:0, behavior:'smooth'}));
})();

/* ---------- mobile nav toggle ---------- */
(function(){
  const toggle = document.getElementById('nav-toggle');
  const links = document.querySelector('.nav-links');
  if (!toggle || !links) return;
  toggle.addEventListener('click', () => links.classList.toggle('open'));
})();

/* ---------- highlight active nav link ---------- */
(function(){
  const here = (location.pathname.split('/').pop() || 'index.html');
  document.querySelectorAll('.nav-links a').forEach(a => {
    const href = a.getAttribute('href');
    if (href && href.split('#')[0] === here) a.classList.add('active');
  });
})();

/* ---------- custom cursor (desktop only) ---------- */
(function(){
  if (window.matchMedia('(hover: none), (pointer: coarse)').matches) return;
  const dot = document.createElement('div'); dot.className = 'cursor-dot';
  const ring = document.createElement('div'); ring.className = 'cursor-ring';
  document.body.appendChild(dot); document.body.appendChild(ring);
  let rx = 0, ry = 0, tx = 0, ty = 0;
  window.addEventListener('mousemove', e => {
    dot.style.left = e.clientX + 'px'; dot.style.top = e.clientY + 'px';
    tx = e.clientX; ty = e.clientY;
  });
  function loop(){
    rx += (tx-rx)*0.18; ry += (ty-ry)*0.18;
    ring.style.left = rx + 'px'; ring.style.top = ry + 'px';
    requestAnimationFrame(loop);
  }
  loop();
  document.addEventListener('mouseover', e => {
    if (e.target.closest('a, button, .glass-card, input, textarea')) ring.classList.add('hovering');
  });
  document.addEventListener('mouseout', e => {
    if (e.target.closest('a, button, .glass-card, input, textarea')) ring.classList.remove('hovering');
  });
})();

/* ---------- button ripple effect ---------- */
document.addEventListener('click', (e) => {
  const btn = e.target.closest('.btn');
  if (!btn) return;
  const rect = btn.getBoundingClientRect();
  const ripple = document.createElement('span');
  const size = Math.max(rect.width, rect.height);
  ripple.className = 'ripple';
  ripple.style.width = ripple.style.height = size + 'px';
  ripple.style.left = (e.clientX - rect.left - size/2) + 'px';
  ripple.style.top = (e.clientY - rect.top - size/2) + 'px';
  btn.appendChild(ripple);
  setTimeout(() => ripple.remove(), 650);
});

/* ---------- scroll-reveal ---------- */
(function(){
  const items = document.querySelectorAll('.reveal');
  if (!items.length) return;
  const io = new IntersectionObserver((entries) => {
    entries.forEach(entry => { if (entry.isIntersecting) entry.target.classList.add('in'); });
  }, { threshold: 0.15 });
  items.forEach(el => io.observe(el));
})();

/* ---------- page transition on internal navigation ---------- */
(function(){
  const overlay = document.getElementById('page-transition');
  if (!overlay) return;
  document.addEventListener('click', (e) => {
    const link = e.target.closest('a');
    if (!link) return;
    const href = link.getAttribute('href');
    if (!href || href.startsWith('#') || href.startsWith('http') || link.target === '_blank') return;
    if (!href.endsWith('.html')) return;
    e.preventDefault();
    overlay.classList.add('active');
    setTimeout(() => { window.location.href = href; }, 420);
  });
})();

/* ---------- toast notifications ---------- */
window.showToast = function(message){
  let stack = document.getElementById('toast-stack');
  if (!stack){
    stack = document.createElement('div');
    stack.id = 'toast-stack';
    document.body.appendChild(stack);
  }
  const toast = document.createElement('div');
  toast.className = 'toast';
  toast.textContent = message;
  stack.appendChild(toast);
  setTimeout(() => toast.remove(), 3600);
};

/* ---------- animated number counters (used by about/dashboard pages) ---------- */
window.animateCounters = function(selector){
  document.querySelectorAll(selector).forEach(el => {
    const target = parseFloat(el.dataset.count);
    const suffix = el.dataset.suffix || '';
    const decimals = el.dataset.count.includes('.') ? el.dataset.count.split('.')[1].length : 0;
    let started = false;
    const io = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting && !started){
          started = true;
          const start = performance.now();
          const duration = 1400;
          function step(now){
            const p = Math.min((now-start)/duration, 1);
            const eased = 1 - Math.pow(1-p, 3);
            el.textContent = (target*eased).toFixed(decimals) + suffix;
            if (p < 1) requestAnimationFrame(step);
          }
          requestAnimationFrame(step);
        }
      });
    }, { threshold: 0.4 });
    io.observe(el);
  });
};
