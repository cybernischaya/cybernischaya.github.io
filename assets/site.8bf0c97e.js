/* NCG site behaviour: language switch and the mobile navigation.
   Everything here is an enhancement. With JS off the page still works:
   Hindi is shown and the navigation list stays visible. */
(function () {
  'use strict';

  var doc = document;
  var html = doc.documentElement;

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
