/* =====================================================
   CLSEPA — Shared header, footer, and page behaviours
   ===================================================== */

/* ---------- SVG Logo ---------- */
const LOGO_SVG = `<svg class="logo-icon" viewBox="0 0 40 40" fill="none" aria-hidden="true">
  <rect x="2" y="2" width="36" height="36" rx="8" fill="currentColor" opacity=".08" stroke="var(--color-primary)" stroke-width="1.5"/>
  <path d="M12 14h4v12h-4z" fill="var(--color-primary)"/>
  <path d="M20 10l8 10-8 10" stroke="var(--color-secondary)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
  <circle cx="12" cy="12" r="2.5" fill="var(--color-accent)"/>
</svg>`;

/* ---------- Determine current page for aria-current ---------- */
const PAGE = location.pathname.split('/').pop() || 'index.html';
function ac(file) { return PAGE === file ? ' aria-current="page"' : ''; }

/* ---------- HEADER ---------- */
function renderHeader() {
  const h = document.createElement('header');
  h.className = 'site-header';
  h.setAttribute('role', 'banner');
  h.innerHTML = `
  <div class="header-inner container">
    <a href="index.html" class="logo-link" aria-label="CLSEPA Home">
      ${LOGO_SVG}
      <span class="logo-text"><span class="logo-name">CLSEPA</span>Community Legal Services</span>
    </a>
    <nav class="nav-desktop" aria-label="Main navigation">
      <div class="nav-dropdown">
        <a href="programs.html" class="nav-link nav-dropdown-trigger"${ac('programs.html') || ac('programs-immigration.html') || ac('programs-housing.html') || ac('programs-economic.html')}>
          Programs <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m6 9 6 6 6-6"/></svg>
        </a>
        <div class="nav-dropdown-menu">
          <a href="programs.html" class="nav-dropdown-item">All Programs</a>
          <a href="programs-immigration.html" class="nav-dropdown-item">Immigration</a>
          <a href="programs-housing.html" class="nav-dropdown-item">Housing</a>
          <a href="programs-economic.html" class="nav-dropdown-item">Economic Advancement</a>
        </div>
      </div>
      <a href="about.html" class="nav-link"${ac('about.html')}>About</a>
      <a href="get-help.html" class="nav-link"${ac('get-help.html')}>Get Help</a>
      <a href="donate.html" class="nav-link"${ac('donate.html')}>Donate</a>
      <a href="contact.html" class="nav-link"${ac('contact.html')}>Contact</a>
    </nav>
    <div class="header-actions">
      <button class="theme-toggle" aria-label="Toggle dark mode">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>
      </button>
      <a href="get-help.html" class="btn btn-primary hide-mobile">Get Legal Help</a>
      <button class="mobile-toggle" aria-label="Open menu" aria-expanded="false">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 12h18M3 6h18M3 18h18"/></svg>
      </button>
    </div>
  </div>
  <nav class="mobile-nav" id="mobile-nav" aria-label="Mobile navigation">
    <button class="mobile-nav-close" aria-label="Close menu">
      <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 6 6 18M6 6l12 12"/></svg>
    </button>
    <a href="programs.html" class="mobile-nav-link">Programs</a>
    <div class="mobile-nav-sub">
      <a href="programs-immigration.html" class="mobile-nav-link">Immigration</a>
      <a href="programs-housing.html" class="mobile-nav-link">Housing</a>
      <a href="programs-economic.html" class="mobile-nav-link">Economic Advancement</a>
    </div>
    <a href="about.html" class="mobile-nav-link">About</a>
    <a href="get-help.html" class="mobile-nav-link">Get Help</a>
    <a href="donate.html" class="mobile-nav-link">Donate</a>
    <a href="contact.html" class="mobile-nav-link">Contact</a>
    <div style="margin-top:var(--space-6)"><a href="get-help.html" class="btn btn-primary btn-lg" style="width:100%">Get Legal Help</a></div>
  </nav>`;
  document.body.prepend(h);
}

/* ---------- FOOTER ---------- */
function renderFooter() {
  const f = document.createElement('footer');
  f.className = 'site-footer';
  f.setAttribute('role', 'contentinfo');
  f.innerHTML = `<div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <a href="index.html" class="logo-link" aria-label="CLSEPA Home">
          ${LOGO_SVG}
          <span class="logo-text"><span class="logo-name">CLSEPA</span>Community Legal Services</span>
        </a>
        <p>Providing transformative legal services to empower diverse communities in East Palo Alto and beyond since 2002.</p>
      </div>
      <div class="footer-col">
        <h4>Programs</h4>
        <ul class="footer-links" role="list">
          <li><a href="programs-immigration.html">Immigration</a></li>
          <li><a href="programs-housing.html">Housing</a></li>
          <li><a href="programs-economic.html">Economic Advancement</a></li>
          <li><a href="get-help.html">Get Legal Help</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Organization</h4>
        <ul class="footer-links" role="list">
          <li><a href="about.html">About CLSEPA</a></li>
          <li><a href="donate.html">Donate</a></li>
          <li><a href="contact.html">Contact Us</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Get in Touch</h4>
        <ul class="footer-links" role="list">
          <li><a href="tel:+16503266440">(650) 326 6440</a></li>
          <li><a href="mailto:info@clsepa.org">info@clsepa.org</a></li>
          <li>1861 Bay Road</li>
          <li>East Palo Alto, CA 94303</li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <div class="footer-legal">
        <p>Community Legal Services in East Palo Alto (CLSEPA) is a registered 501(c)(3) nonprofit organization. EIN: 22 3866910. All donations are tax deductible to the full extent of the law.</p>
        <p>CLSEPA does not discriminate on the basis of race, color, religion, sex, sexual orientation, gender identity, national origin, disability, age, or veteran status in any of its activities or operations.</p>
        <p>CLSEPA is committed to providing equal access and reasonable accommodations for individuals with disabilities. If you need an accommodation to participate in our services, please contact us.</p>
        <p>We respect your privacy. Information provided through this website is used solely for the purpose of responding to your inquiry and is not shared with third parties. Full privacy policy and terms of service available upon request.</p>
      </div>
      <div class="footer-copy">&copy; 2002 &ndash; 2026 Community Legal Services in East Palo Alto. All rights reserved.</div>
    </div>
  </div>`;
  document.body.appendChild(f);
}

/* ---------- BEHAVIOURS ---------- */
function initBehaviours() {
  /* Theme toggle */
  const root = document.documentElement;
  let theme = matchMedia('(prefers-color-scheme:dark)').matches ? 'dark' : 'light';
  root.setAttribute('data-theme', theme);
  const toggle = document.querySelector('.theme-toggle');
  if (toggle) {
    toggle.addEventListener('click', () => {
      theme = theme === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', theme);
      toggle.innerHTML = theme === 'dark'
        ? '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="5"/><path d="M12 1v2M12 21v2M4.22 4.22l1.42 1.42M18.36 18.36l1.42 1.42M1 12h2M21 12h2M4.22 19.78l1.42-1.42M18.36 5.64l1.42-1.42"/></svg>'
        : '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>';
    });
  }

  /* Scroll shadow */
  const header = document.querySelector('.site-header');
  if (header) {
    window.addEventListener('scroll', () => header.classList.toggle('scrolled', scrollY > 10), { passive: true });
  }

  /* Mobile menu */
  const nav = document.getElementById('mobile-nav');
  const openBtn = document.querySelector('.mobile-toggle');
  const closeBtn = document.querySelector('.mobile-nav-close');
  if (nav && openBtn && closeBtn) {
    openBtn.addEventListener('click', () => { nav.classList.add('open'); openBtn.setAttribute('aria-expanded', 'true'); closeBtn.focus(); });
    closeBtn.addEventListener('click', () => { nav.classList.remove('open'); openBtn.setAttribute('aria-expanded', 'false'); });
    nav.querySelectorAll('a').forEach(a => a.addEventListener('click', () => nav.classList.remove('open')));
  }

  /* Reveal on scroll */
  const obs = new IntersectionObserver(entries => {
    entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('visible'); obs.unobserve(e.target); } });
  }, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });
  document.querySelectorAll('.reveal').forEach(el => obs.observe(el));

  /* Counter animation */
  const cobs = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (e.isIntersecting) { animateCounter(e.target); cobs.unobserve(e.target); }
    });
  }, { threshold: 0.5 });
  document.querySelectorAll('.counter').forEach(el => cobs.observe(el));

  /* Donate amount toggle */
  document.querySelectorAll('.donate-amt').forEach(b => {
    b.addEventListener('click', () => {
      document.querySelectorAll('.donate-amt').forEach(x => x.classList.remove('active'));
      b.classList.add('active');
    });
  });

  /* Lucide icons */
  if (window.lucide) lucide.createIcons();
}

function animateCounter(el) {
  const target = +el.dataset.target;
  const start = +(el.dataset.start || 0);
  const dur = 2000;
  const t0 = performance.now();
  const isYear = el.dataset.start && target >= 1900 && target <= 2100;
  if (start === target) { el.textContent = isYear ? String(target) : target.toLocaleString(); return; }
  (function tick(now) {
    const p = Math.min((now - t0) / dur, 1);
    const v = Math.floor(start + (target - start) * (1 - Math.pow(1 - p, 3)));
    el.textContent = isYear ? String(v) : v.toLocaleString();
    if (p < 1) requestAnimationFrame(tick);
  })(t0);
}

/* ---------- BOOT ---------- */
document.addEventListener('DOMContentLoaded', () => {
  renderHeader();
  renderFooter();
  initBehaviours();
});
