/* NCG site behaviour: language switch and the mobile navigation.
   Everything here is an enhancement. With JS off the page still works:
   Hindi is shown and the navigation list stays visible. */
(function () {
  'use strict';

  var doc = document;
  var html = doc.documentElement;

  /* --- Restrained entrance motion -------------------------------------
     Sections below the first screen fade up once, the first time they reach
     the viewport. Nothing above the fold is touched, so a visitor never sees
     the page they landed on fade in. It runs off the same scroll handler as
     the back-to-top button rather than an IntersectionObserver, so a jump
     down the page (an anchor, a browser restoring a scroll position) still
     clears every section it passed: anything at or above the viewport is
     marked in, and nothing can be left invisible. None of this runs when the
     OS asks for reduced motion, and with JS off no class is added at all. */
  var reduceQ = window.matchMedia ? window.matchMedia('(prefers-reduced-motion: reduce)') : null;
  var revealLeft = [];
  if (!(reduceQ && reduceQ.matches)) {
    revealLeft = Array.prototype.filter.call(doc.querySelectorAll('main .section'), function (sec) {
      if (sec.getBoundingClientRect().top < window.innerHeight * 0.9) { return false; }
      sec.classList.add('reveal');
      return true;
    });
  }
  function revealTick() {
    for (var i = revealLeft.length - 1; i >= 0; i--) {
      if (revealLeft[i].getBoundingClientRect().top < window.innerHeight * 0.92) {
        revealLeft[i].classList.add('is-in');
        revealLeft.splice(i, 1);
      }
    }
  }
  window.addEventListener('load', revealTick);

  /* --- Back to top ------------------------------------------------------
     Appears once the visitor is a screen or so down. Added here, not in the
     markup, so with JS off there is no button and no missing control. Smooth
     scrolling only when motion is allowed. */
  var toTop = doc.createElement('button');
  toTop.type = 'button';
  toTop.className = 'ncg-top';
  toTop.setAttribute('aria-label', '\u090a\u092a\u0930 \u091c\u093e\u090f\u0901 / Back to top');
  toTop.hidden = true;
  toTop.innerHTML = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true">'
    + '<path d="M12 19V6M6 12l6-6 6 6" stroke="currentColor" stroke-width="2" '
    + 'stroke-linecap="round" stroke-linejoin="round"/></svg>';
  doc.body.appendChild(toTop);

  function toTopTick() {
    var show = (window.pageYOffset || doc.documentElement.scrollTop) > 600;
    // Never float over an urgent card. That is the one block where a covered
    // line could cost somebody money, so the button stands down while one is
    // on screen rather than sitting on top of it.
    if (show) {
      var urgents = doc.querySelectorAll('.urgent');
      for (var i = 0; i < urgents.length; i++) {
        var r = urgents[i].getBoundingClientRect();
        if (r.bottom > 0 && r.top < window.innerHeight) { show = false; break; }
      }
    }
    if (toTop.hidden === show) { toTop.hidden = !show; }
  }
  var ticking = false;
  window.addEventListener('scroll', function () {
    if (ticking) { return; }
    ticking = true;
    window.requestAnimationFrame(function () { toTopTick(); revealTick(); ticking = false; });
  }, { passive: true });
  toTopTick();

  toTop.addEventListener('click', function () {
    var smooth = !(reduceQ && reduceQ.matches);
    try { window.scrollTo({ top: 0, behavior: smooth ? 'smooth' : 'auto' }); }
    catch (e) { window.scrollTo(0, 0); }
    var main = doc.getElementById('main');
    if (main) {
      main.setAttribute('tabindex', '-1');
      main.focus({ preventScroll: true });
    }
  });

  /* --- Language ------------------------------------------------------- */
  var langButtons = doc.querySelectorAll('[data-lang]');

  function setLang(lang, store) {
    var isEN = lang === 'en';
    doc.body.classList.toggle('en', isEN);
    Array.prototype.forEach.call(langButtons, function (b) {
      b.setAttribute('aria-pressed', String(b.getAttribute('data-lang') === lang));
    });
    html.lang = isEN ? 'en' : 'hi';
    if (store) {
      try { localStorage.setItem('ncg-lang', lang); } catch (e) {}
    }
  }

  var saved = 'hi';
  try { saved = localStorage.getItem('ncg-lang') || 'hi'; } catch (e) {}
  setLang(saved, false);

  Array.prototype.forEach.call(langButtons, function (b) {
    b.addEventListener('click', function () { setLang(b.getAttribute('data-lang'), true); });
  });

  /* --- Mobile navigation ---------------------------------------------- */
  var toggle = doc.getElementById('nav-toggle');
  var nav = doc.getElementById('site-nav');
  if (!toggle || !nav) return;

  html.classList.add('js-nav');
  nav.hidden = true;
  toggle.setAttribute('aria-expanded', 'false');

  function isOpen() { return toggle.getAttribute('aria-expanded') === 'true'; }

  function openNav() {
    nav.hidden = false;
    toggle.setAttribute('aria-expanded', 'true');
    var first = nav.querySelector('a');
    if (first) first.focus();
  }

  function closeNav(returnFocus) {
    nav.hidden = true;
    toggle.setAttribute('aria-expanded', 'false');
    if (returnFocus) toggle.focus();
  }

  toggle.addEventListener('click', function () {
    if (isOpen()) closeNav(true); else openNav();
  });

  nav.addEventListener('click', function (e) {
    if (e.target.closest('a') && isOpen()) closeNav(false);
  });

  doc.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && isOpen()) closeNav(true);
  });

  doc.addEventListener('click', function (e) {
    if (!isOpen()) return;
    if (e.target.closest('#site-nav') || e.target.closest('#nav-toggle')) return;
    closeNav(false);
  });

  /* Never leave the menu open when the viewport grows past the breakpoint */
  var wide = window.matchMedia('(min-width: 1024px)');
  function syncWide() {
    if (wide.matches) {
      nav.hidden = false;
      toggle.setAttribute('aria-expanded', 'false');
    } else if (!isOpen()) {
      nav.hidden = true;
    }
  }
  if (wide.addEventListener) wide.addEventListener('change', syncWide);
  syncWide();
})();
