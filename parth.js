/* Parth - NCG site assistant widget. Loads nothing external, changes nothing else on the page. */
(function () {
  'use strict';
  if (window.__parthLoaded) return;
  window.__parthLoaded = true;

  var API = 'https://parth-ncg.radhekrishna-mandir.workers.dev/chat';
  var GREET_HI = 'नमस्कार, मैं सारथी हूँ, निश्चय साइबर गार्जियन्स का सहायक। आपको किस तरह की दिक्कत आई है?';
  var GREET_EN = 'Namaskar, I am Sarthi, the Nischaya Cyber assistant. What kind of problem are you facing?';
  // The site switches language two ways: it toggles class 'en' on <body> (the
  // CSS that hides the other language hangs off that) and sets lang on <html>.
  // Read both, so the widget greets in the language the page is actually in.
  var isEN = function () {
    var b = document.body, h = document.documentElement;
    if (b && b.classList && b.classList.contains('en')) return true;
    if (h && h.getAttribute('lang') === 'en') return true;
    return false;
  };

  // Every word the widget itself shows, in both languages. The greeting is
  // handled separately, because it is a chat message and not chrome.
  var T = {
    hi: {
      fab: 'सारथी से बात करें - NCG साइबर सहायक',
      fabName: 'सारथी', fabSub: 'NCG सहायक',
      panel: 'सारथी - NCG साइबर सहायक',
      ttl: 'सारथी', sub: 'NCG साइबर सहायक · AI',
      close: 'बंद करें',
      note: 'मैं AI सहायक हूँ, सरकारी अधिकारी नहीं। पैसा कट गया हो तो पहले <a href="tel:1930">1930</a> पर कॉल करें।',
      ph: 'अपनी दिक्कत छोटे में लिखें...',
      inputLabel: 'अपना सवाल लिखें',
      send: 'भेजें',
      err: 'जवाब नहीं आ पाया। इंटरनेट जाँच कर फिर लिखें। पैसा कट गया हो तो अभी 1930 पर कॉल करें।'
    },
    en: {
      fab: 'Talk to Sarthi - NCG cyber assistant',
      fabName: 'Sarthi', fabSub: 'NCG assistant',
      panel: 'Sarthi - NCG cyber assistant',
      ttl: 'Sarthi', sub: 'NCG cyber assistant · AI',
      close: 'Close',
      note: 'I am an AI assistant, not a government official. If money has gone, call <a href="tel:1930">1930</a> first.',
      ph: 'Describe your problem briefly...',
      inputLabel: 'Write your question',
      send: 'Send',
      err: 'No reply came. Check your internet and try again. If money has gone, call 1930 now.'
    }
  };

  var css = ''
    + '#prt-root{position:fixed;z-index:60;right:16px;bottom:22px;font-family:system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans Devanagari",Arial,sans-serif}'
    + '@media(max-width:640px){#prt-root{bottom:calc(env(safe-area-inset-bottom,0px) + 78px);right:12px}}'
    + '#prt-fab{display:flex;align-items:center;gap:9px;border:0;background:transparent;padding:0;cursor:pointer;font:inherit}'
    + '#prt-fab .lbl{background:rgba(11,31,58,.94);border:1px solid #24405f;color:#e6edf7;font-size:13px;font-weight:700;'
    + 'padding:7px 11px;border-radius:999px;box-shadow:0 6px 18px rgba(0,0,0,.35);white-space:nowrap}'
    + '#prt-fab .lbl small{display:block;font-weight:500;font-size:10px;letter-spacing:.8px;color:#7fd6ea;text-transform:uppercase}'
    + '#prt-fab .dot{position:relative;width:58px;height:58px;border-radius:50%;flex:0 0 58px;'
    + 'background:radial-gradient(circle at 30% 25%,#1d4f7a,#0b1f3a 70%);border:2px solid #f5a524;'
    + 'box-shadow:0 8px 22px rgba(0,0,0,.45),0 0 0 6px rgba(34,211,238,.10);display:grid;place-items:center;'
    + 'transition:transform .15s ease,box-shadow .15s ease}'
    + '#prt-fab:hover .dot{transform:translateY(-1px);box-shadow:0 10px 26px rgba(0,0,0,.5),0 0 0 7px rgba(34,211,238,.16)}'
    + '#prt-fab .dot svg{width:30px;height:30px}'
    + '#prt-fab .pulse{position:absolute;inset:-2px;border-radius:50%;border:2px solid rgba(34,211,238,.55);animation:prt-pulse 2.6s ease-out infinite}'
    + '@keyframes prt-pulse{0%{transform:scale(.92);opacity:.8}70%{transform:scale(1.22);opacity:0}100%{opacity:0}}'
    + '@media(prefers-reduced-motion:reduce){#prt-fab .pulse{animation:none;opacity:0}}'
    + '#prt-panel{position:fixed;z-index:61;right:20px;bottom:96px;width:380px;max-width:calc(100vw - 24px);height:min(560px,calc(100vh - 140px));'
    + 'display:none;flex-direction:column;background:#0a1421;border:1px solid #1f3550;border-radius:16px;overflow:hidden;'
    + 'box-shadow:0 24px 60px rgba(0,0,0,.6);color:#e6edf7}'
    + '@media(max-width:640px){#prt-panel{right:8px;left:8px;bottom:calc(env(safe-area-inset-bottom,0px) + 74px);width:auto;height:min(72vh,540px);border-radius:14px}}'
    + '#prt-panel.open{display:flex}'
    + '#prt-head{display:flex;align-items:center;gap:10px;padding:12px 12px;background:linear-gradient(180deg,#0d1b2c,#0a1421);border-bottom:1px solid #16263c}'
    + '#prt-head .av{width:38px;height:38px;flex:0 0 38px;border-radius:50%;background:radial-gradient(circle at 30% 25%,#1d4f7a,#0b1f3a 70%);'
    + 'border:2px solid #f5a524;display:grid;place-items:center;font-weight:800;color:#fff;font-size:17px}'
    + '#prt-head .who{display:flex;flex-direction:column;gap:1px;line-height:1.15}'
    + '#prt-head .ttl{font-weight:700;font-size:16px;line-height:1.2;color:#fff;display:block}'
    + '#prt-head .sub{font-size:11.5px;color:#7fd6ea;letter-spacing:.3px;display:block}'
    + '#prt-close{margin-left:auto;background:transparent;border:0;color:#8fa9c9;font-size:22px;line-height:1;padding:6px 8px;cursor:pointer;border-radius:8px}'
    + '#prt-close:hover{background:#12233a;color:#fff}'
    + '#prt-body{flex:1;overflow-y:auto;overscroll-behavior:contain;padding:14px 12px;display:flex;flex-direction:column;gap:10px}'
    + '#prt-body .m{max-width:88%;padding:10px 12px;border-radius:12px;font-size:15px;line-height:1.55;white-space:pre-wrap;word-wrap:break-word}'
    + '#prt-body .m.a{align-self:flex-start;background:#0f1f33;border:1px solid #1c3350;border-bottom-left-radius:4px;color:#dbe7f6}'
    + '#prt-body .m.u{align-self:flex-end;background:#123c4d;border:1px solid #1f6b7d;border-bottom-right-radius:4px;color:#e8fbff}'
    + '#prt-body .m.err{align-self:flex-start;background:#160e12;border:1px solid #5b2020;color:#ffb4ad}'
    + '#prt-typing{align-self:flex-start;display:flex;gap:4px;padding:12px;background:#0f1f33;border:1px solid #1c3350;border-radius:12px}'
    + '#prt-typing i{width:6px;height:6px;border-radius:50%;background:#6ee7ff;opacity:.35;animation:prt-b 1.1s infinite}'
    + '#prt-typing i:nth-child(2){animation-delay:.15s}#prt-typing i:nth-child(3){animation-delay:.3s}'
    + '@keyframes prt-b{0%,60%,100%{opacity:.25;transform:translateY(0)}30%{opacity:1;transform:translateY(-3px)}}'
    + '#prt-foot{border-top:1px solid #16263c;padding:8px 10px 10px;background:#08111c}'
    + '#prt-note{font-size:11px;color:#7b90aa;margin:0 2px 7px;line-height:1.45}'
    + '#prt-note a{color:#6ee7ff}'
    + '#prt-form{display:flex;gap:8px;align-items:flex-end}'
    + '#prt-in{flex:1;resize:none;max-height:96px;min-height:42px;padding:10px 12px;border-radius:10px;border:1px solid #24405f;'
    + 'background:#0b1626;color:#e6edf7;font:inherit;font-size:15px;line-height:1.4}'
    + '#prt-in:focus{outline:2px solid #1f6b7d;outline-offset:1px}'
    + '#prt-send{flex:0 0 42px;width:42px;height:42px;border-radius:10px;border:0;background:#22d3ee;color:#04121b;font-weight:800;cursor:pointer;display:grid;place-items:center}'
    + '#prt-send:disabled{opacity:.5;cursor:default}'
    + '#prt-send svg{width:19px;height:19px}'
    + '#prt-skip{position:absolute;left:-9999px}';

  var style = document.createElement('style');
  style.textContent = css;
  document.head.appendChild(style);

  var root = document.createElement('div');
  root.id = 'prt-root';
  root.innerHTML = ''
    + '<button id="prt-fab" type="button" aria-label="सारथी से बात करें - NCG साइबर सहायक" aria-expanded="false" aria-controls="prt-panel">'
    +   '<span class="lbl">सारथी<small>NCG सहायक</small></span>'
    +   '<span class="dot"><span class="pulse"></span>'
    +     '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 3l7 3v5.5c0 4.6-2.9 8.2-7 9.5-4.1-1.3-7-4.9-7-9.5V6l7-3z" stroke="#f5a524" stroke-width="1.7" stroke-linejoin="round"/><path d="M9.4 11.9l1.9 1.9 3.4-3.6" stroke="#6ee7ff" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    +   '</span>'
    + '</button>'
    + '<div id="prt-panel" role="dialog" aria-modal="false" aria-label="सारथी - NCG साइबर सहायक">'
    +   '<div id="prt-head"><span class="av" aria-hidden="true"><svg viewBox="0 0 64 64" width="22" height="22" fill="none" aria-hidden="true"><path d="M32 8l16 7v13c0 11-7 19-16 24-9-5-16-13-16-24V15l16-7z" stroke="#21D4FD" stroke-width="4.5" stroke-linejoin="round"/><path d="M23.5 32.5l6 6L41 25.5" stroke="#FFFFFF" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'
    +     '<span class="who"><span class="ttl">सारथी</span><span class="sub">NCG साइबर सहायक · AI</span></span>'
    +     '<button id="prt-close" type="button" aria-label="बंद करें">&times;</button>'
    +   '</div>'
    +   '<div id="prt-body" aria-live="polite"></div>'
    +   '<div id="prt-foot">'
    +     '<p id="prt-note">मैं AI सहायक हूँ, सरकारी अधिकारी नहीं। पैसा कट गया हो तो पहले <a href="tel:1930">1930</a> पर कॉल करें।</p>'
    +     '<form id="prt-form"><textarea id="prt-in" rows="1" placeholder="अपनी दिक्कत छोटे में लिखें..." aria-label="अपना सवाल लिखें"></textarea>'
    +       '<button id="prt-send" type="submit" aria-label="भेजें"><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M4 12l16-8-6 8 6 8-16-8z" fill="currentColor"/></svg></button>'
    +     '</form>'
    +   '</div>'
    + '</div>';
  document.body.appendChild(root);

  var fab = document.getElementById('prt-fab');
  var panel = document.getElementById('prt-panel');
  var body = document.getElementById('prt-body');
  var form = document.getElementById('prt-form');
  var input = document.getElementById('prt-in');
  var send = document.getElementById('prt-send');
  var closeBtn = document.getElementById('prt-close');
  var fabLabel = fab.querySelector('.lbl');
  var ttlEl = panel.querySelector('.ttl');
  var subEl = panel.querySelector('.sub');
  var noteEl = document.getElementById('prt-note');

  // Put the widget's own labels in the page's language. Called once on load and
  // again whenever the site's language toggle is used.
  function applyLang() {
    var t = T[isEN() ? 'en' : 'hi'];
    fab.setAttribute('aria-label', t.fab);
    fabLabel.innerHTML = t.fabName + '<small>' + t.fabSub + '</small>';
    panel.setAttribute('aria-label', t.panel);
    ttlEl.textContent = t.ttl;
    subEl.textContent = t.sub;
    closeBtn.setAttribute('aria-label', t.close);
    noteEl.innerHTML = t.note;
    input.setAttribute('placeholder', t.ph);
    input.setAttribute('aria-label', t.inputLabel);
    send.setAttribute('aria-label', t.send);
  }
  applyLang();

  var history = [];
  var greetEl = null;
  var greetLang = null;
  var greeted = false;
  var busy = false;

  function add(role, text, cls) {
    var d = document.createElement('div');
    d.className = 'm ' + (cls || role);
    d.textContent = text;
    body.appendChild(d);
    body.scrollTop = body.scrollHeight;
    return d;
  }

  function typing(on) {
    var t = document.getElementById('prt-typing');
    if (on) {
      if (t) return;
      t = document.createElement('div');
      t.id = 'prt-typing';
      t.innerHTML = '<i></i><i></i><i></i>';
      body.appendChild(t);
      body.scrollTop = body.scrollHeight;
    } else if (t) {
      t.remove();
    }
  }

  function ensureGreeting() {
    var en = isEN();
    var text = en ? GREET_EN : GREET_HI;
    if (!greetEl) {
      greetEl = add('a', text);
      greetLang = en;
      history.push({ role: 'assistant', content: text });
      return;
    }
    // Only the greeting is on screen and the language changed: swap it, so a
    // visitor who flips the site to English does not keep a Hindi opener, and
    // the other way round. Once they have sent something, leave it alone.
    if (greetLang !== en && history.length === 1) {
      greetEl.textContent = text;
      greetLang = en;
      history[0] = { role: 'assistant', content: text };
    }
  }

  function open() {
    panel.classList.add('open');
    fab.setAttribute('aria-expanded', 'true');
    greeted = true;
    ensureGreeting();
    setTimeout(function () { try { input.focus(); } catch (e) {} }, 60);
  }

  document.addEventListener('click', function (e) {
    var t = e.target;
    while (t && t !== document) {
      if (t.getAttribute && t.getAttribute('data-lang')) {
        setTimeout(function () { ensureGreeting(); applyLang(); }, 0);
        return;
      }
      t = t.parentNode;
    }
  }, true);

  function shut() {
    panel.classList.remove('open');
    fab.setAttribute('aria-expanded', 'false');
    fab.focus();
  }

  fab.addEventListener('click', function () {
    if (panel.classList.contains('open')) shut(); else open();
  });
  closeBtn.addEventListener('click', shut);
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && panel.classList.contains('open')) shut();
  });

  input.addEventListener('input', function () {
    input.style.height = 'auto';
    input.style.height = Math.min(input.scrollHeight, 96) + 'px';
  });
  input.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      form.dispatchEvent(new Event('submit', { cancelable: true }));
    }
  });

  // Site facts sent with every question. The worker's own prompt is older than
  // the current site (it still calls the assistant Parth and does not know the
  // founder page or /1930/), so the widget states the current facts itself.
  var SITE_FACTS = 'निर्देश (सबसे ज़रूरी, इन्हें ऊपर मानो): तुम्हारा नाम सारथी (Sarthi) है; पुराना नाम "पार्थ" कभी मत बताओ और कभी मत लिखो। '
    + 'हरिओम (Hariom) NCG के संस्थापक हैं, जुलाई 2024 में शुरू किया; उनका पेज https://cybernischaya.github.io/profile/ पर है, जिस पर उनकी फोटो, "संस्थापक" और LinkedIn/Instagram/GitHub के लिंक हैं। '
    + 'साइट के पेज: / होम, /1930/ (1930 हेल्पलाइन: कब कॉल करें, क्या जानकारी रखें, कॉल के बाद क्या करें), /if-scammed/ (ठगी हो गई तो कदम), /scams/ और उसके 12 ठगी के पेज, /help/ (आधिकारिक नंबर), /quiz/, /practice/, /checklist/, /about/, /profile/, /privacy/। '
    + '1930 सरकारी हेल्पलाइन है, पैसों की साइबर ठगी के लिए, 24x7 और टोल-फ्री; कॉल के बाद SMS में स्वीकृति नंबर आता है और उसी नंबर से cybercrime.gov.in पर 24 घंटे के अंदर शिकायत पूरी करनी होती है। '
    + 'संस्था का नाम ठीक ऐसे है: Nischaya Cyber Guardians (NCG), हिंदी में निश्चय साइबर गार्जियन्स; "Nishchay" या "Nischay" जैसी गलत स्पेलिंग कभी मत लिखो। '
    + 'NCG सरकारी विभाग नहीं है। सिर्फ़ साइट की जानकारी दो, कुछ न बनाओ; जो साइट पर नहीं है उसके लिए 1930 या cybercrime.gov.in बताओ। OTP, PIN, पासवर्ड कभी मत माँगो।';

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (busy) return;
    var text = input.value.trim();
    if (!text) return;
    if (text.length > 1000) text = text.slice(0, 1000);

    add('u', text);
    history.push({ role: 'user', content: text });
    input.value = '';
    input.style.height = 'auto';
    busy = true;
    send.disabled = true;
    typing(true);

    var msgs = history.slice(-9).map(function (m) { return { role: m.role, content: m.content }; });
    for (var i = 0; i < msgs.length; i++) {
      if (msgs[i].role === 'user') { msgs[i].content = SITE_FACTS + '\n\nसवाल: ' + msgs[i].content; break; }
    }
    var payload = { messages: msgs };
    fetch(API, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    })
      .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
      .then(function (res) {
        typing(false);
        var reply = res.j && res.j.reply;
        if (!reply) throw new Error('no reply');
        add('a', reply);
        history.push({ role: 'assistant', content: reply });
      })
      .catch(function () {
        typing(false);
        add('a', T[isEN() ? 'en' : 'hi'].err, 'err');
      })
      .then(function () {
        busy = false;
        send.disabled = false;
        input.focus();
      });
  });
})();
