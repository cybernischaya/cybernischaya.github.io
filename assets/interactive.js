/* NCG interactive pieces: the scam-page filters, the quiz, the practice
   messages and the checklist print button. Every one of them is an
   enhancement: with JS off the pages still show their content, and nothing a
   visitor picks is sent anywhere or stored. */
(function () {
  'use strict';

  var doc = document;
  doc.documentElement.classList.add('js-ui');

  /* ---------------------------------------------------------------- filters */
  var form = doc.getElementById('scam-filters');
  if (form) {
    var cards = Array.prototype.slice.call(doc.querySelectorAll('#scam-cards .scam-card'));
    var input = doc.getElementById('scam-q');
    var status = doc.getElementById('scam-status');
    var empty = doc.getElementById('scam-empty');
    var chips = Array.prototype.slice.call(form.querySelectorAll('.chip'));
    var state = { q: '', needs: [], who: [] };

    function norm(s) { return (s || '').toLowerCase(); }

    function apply() {
      var term = norm(state.q).trim();
      var shown = 0;
      cards.forEach(function (card) {
        var ok = !term || norm(card.textContent).indexOf(term) !== -1;
        if (ok && state.needs.length) {
          var n = (card.getAttribute('data-needs') || '').split(' ');
          ok = state.needs.some(function (v) { return n.indexOf(v) !== -1; });
        }
        if (ok && state.who.length) {
          var w = (card.getAttribute('data-who') || '').split(' ');
          ok = state.who.some(function (v) { return w.indexOf(v) !== -1; });
        }
        card.hidden = !ok;
        if (ok) shown++;
      });
      empty.hidden = shown !== 0;
      status.innerHTML = '<span class="hi">' + shown + ' पेज</span>'
        + '<span class="en">' + shown + (shown === 1 ? ' page' : ' pages') + '</span>';
    }

    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        var group = chip.getAttribute('data-filter');
        var value = chip.getAttribute('data-value');
        var on = chip.getAttribute('aria-pressed') === 'true';
        chip.setAttribute('aria-pressed', String(!on));
        var list = state[group];
        var at = list.indexOf(value);
        if (on && at !== -1) list.splice(at, 1);
        if (!on && at === -1) list.push(value);
        apply();
      });
    });

    function reset() {
      state.q = '';
      state.needs = [];
      state.who = [];
      input.value = '';
      chips.forEach(function (c) { c.setAttribute('aria-pressed', 'false'); });
      apply();
      input.focus();
    }

    Array.prototype.forEach.call(doc.querySelectorAll('[data-reset]'), function (b) {
      b.addEventListener('click', reset);
    });

    input.addEventListener('input', function () { state.q = input.value; apply(); });
    form.addEventListener('submit', function (e) { e.preventDefault(); apply(); });

    /* a shared link like /scams/?q=loan opens already filtered */
    try {
      var q = new URLSearchParams(window.location.search).get('q');
      if (q) { input.value = q; state.q = q; }
    } catch (e) {}
    apply();
  }

  /* ------------------------------------------------------------------ quiz */
  var quiz = doc.getElementById('quiz');
  if (quiz) {
    var items = Array.prototype.slice.call(quiz.querySelectorAll('.quiz__item'));
    var result = doc.getElementById('quiz-result');
    var scores = Array.prototype.slice.call(doc.querySelectorAll('.quiz-score'));
    var done = 0;
    var right = 0;

    items.forEach(function (item) {
      var answer = parseInt(item.getAttribute('data-ans'), 10);
      var opts = Array.prototype.slice.call(item.querySelectorAll('.quiz__opt'));
      var key = item.querySelector('.quiz__key');

      opts.forEach(function (btn) {
        btn.addEventListener('click', function () {
          if (item.classList.contains('is-answered')) return;
          var picked = parseInt(btn.getAttribute('data-i'), 10);
          var ok = picked === answer;

          item.classList.add('is-answered');
          opts.forEach(function (b) {
            var i = parseInt(b.getAttribute('data-i'), 10);
            b.setAttribute('aria-pressed', String(b === btn));
            b.setAttribute('aria-disabled', 'true');
            if (i === answer) b.classList.add('is-correct');
            if (b === btn && !ok) b.classList.add('is-wrong');
          });
          item.classList.toggle('is-ok', ok);
          item.classList.toggle('is-no', !ok);
          item.querySelector('.quiz__verdict--ok').hidden = !ok;
          item.querySelector('.quiz__verdict--no').hidden = ok;
          if (key) key.open = true;

          done++;
          if (ok) right++;
          scores.forEach(function (el) { el.textContent = String(right); });

          if (done === items.length && result) {
            result.hidden = false;
            result.setAttribute('tabindex', '-1');
            result.focus();
          }
        });
      });
    });

    var restart = doc.getElementById('quiz-restart');
    if (restart) {
      restart.addEventListener('click', function () {
        items.forEach(function (item) {
          item.classList.remove('is-answered', 'is-ok', 'is-no');
          var key = item.querySelector('.quiz__key');
          if (key) key.open = false;
          Array.prototype.forEach.call(item.querySelectorAll('.quiz__opt'), function (b) {
            b.classList.remove('is-correct', 'is-wrong');
            b.removeAttribute('aria-pressed');
            b.removeAttribute('aria-disabled');
          });
          item.querySelector('.quiz__verdict--ok').hidden = true;
          item.querySelector('.quiz__verdict--no').hidden = true;
        });
        done = 0;
        right = 0;
        scores.forEach(function (el) { el.textContent = '0'; });
        if (result) result.hidden = true;
        var first = quiz.querySelector('.quiz__opt');
        if (first) first.focus();
        quiz.scrollIntoView({ block: 'start' });
      });
    }
  }

  /* -------------------------------------------------------------- practice */
  var practice = doc.getElementById('practice');
  if (practice) {
    Array.prototype.forEach.call(practice.querySelectorAll('.train'), function (card) {
      var signs = Array.prototype.slice.call(card.querySelectorAll('.sign'));
      var check = card.querySelector('[data-check]');
      var score = card.querySelector('.train__score');
      var nums = Array.prototype.slice.call(card.querySelectorAll('.train__n'));
      var key = card.querySelector('.train__key');

      function mark() {
        var caught = 0;
        signs.forEach(function (b) {
          var real = b.getAttribute('data-ok') === '1';
          var picked = b.getAttribute('aria-pressed') === 'true';
          b.classList.toggle('is-caught', real && picked);
          b.classList.toggle('is-missed', real && !picked);
          b.classList.toggle('is-wrong', !real && picked);
          if (real && picked) caught++;
        });
        nums.forEach(function (el) { el.textContent = String(caught); });
      }

      signs.forEach(function (b) {
        b.addEventListener('click', function () {
          var on = b.getAttribute('aria-pressed') === 'true';
          b.setAttribute('aria-pressed', String(!on));
          if (card.classList.contains('is-checked')) mark();
        });
      });

      if (check) {
        check.addEventListener('click', function () {
          card.classList.add('is-checked');
          if (key) key.open = true;
          if (score) score.hidden = false;
          mark();
        });
      }
    });
  }

  /* ------------------------------------------------------------- checklist */
  Array.prototype.forEach.call(doc.querySelectorAll('[data-print]'), function (b) {
    b.addEventListener('click', function () { window.print(); });
  });
})();
