# -*- coding: utf-8 -*-
"""Build the NCG multi-page site from one shell plus the content in content.py.

Run from the repository root:  python3 _tools/build_pages.py
It writes scams/index.html, scams/<slug>/index.html, if-scammed/index.html and
about/index.html. It does not touch index.html, which is maintained by hand.

_tools/ starts with an underscore, so GitHub Pages' Jekyll build leaves it out
of the published site.
"""

import datetime
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import (SCAMS, LAST_REVIEWED_HI, LAST_REVIEWED_EN,  # noqa: E402
                     QUIZ, PRACTICE, CHECKLIST, NEEDS, WHO, SCAM_TAGS, OG_CARDS)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://cybernischaya.github.io"
def _asset_v(rel):
    """Content hash of one asset file, 8 hex chars, for cache-busting.

    GitHub Pages serves everything with cache-control: max-age=600, so a deploy
    can otherwise pair new HTML with ten-minute-old CSS. The URL changes whenever
    the bytes change, so a deploy can never serve a stale stylesheet.
    """
    path = os.path.join(ROOT, rel)
    with open(path, "rb") as fh:
        return hashlib.sha1(fh.read()).hexdigest()[:8]


_HASHED = set()


def _hashed_rel(rel):
    """assets/components.css -> assets/components.<sha1[:8]>.css"""
    d, name = os.path.split(rel)
    stem, ext = os.path.splitext(name)
    return ((d + "/") if d else "") + "%s.%s%s" % (stem, _asset_v(rel), ext)


def asset_url(rel):
    """URL of a content-hashed copy of one asset, and write that copy.

    A query string is not enough: GitHub Pages' edge cache answers a
    never-requested ?v=... with x-cache: HIT, so it keys on the path alone.
    Renaming the file changes the path, so the CDN has no old object to serve.
    """
    out_rel = _hashed_rel(rel)
    src = os.path.join(ROOT, rel)
    dst = os.path.join(ROOT, out_rel)
    with open(src, "rb") as fh:
        data = fh.read()
    if not os.path.exists(dst) or open(dst, "rb").read() != data:
        with open(dst, "wb") as fh:
            fh.write(data)
    _HASHED.add(out_rel)
    return "/" + out_rel


def prune_assets():
    """Drop hashed copies this build no longer points at, keeping one older set.

    A visitor whose HTML is up to ten minutes old (max-age=600) can still ask
    for the previous name, so the previous generation stays.
    """
    pat = re.compile(r"^(.+)\.([0-9a-f]{8})\.(css|js)$")
    groups = {}
    for d in ("assets", "."):
        full = os.path.join(ROOT, d)
        for name in os.listdir(full):
            m = pat.match(name)
            if not m:
                continue
            rel = (d + "/" if d != "." else "") + name
            if rel in _HASHED:
                continue
            groups.setdefault((d, m.group(1), m.group(3)), []).append(rel)
    for key, rels in groups.items():
        rels.sort(key=lambda r: os.path.getmtime(os.path.join(ROOT, r)), reverse=True)
        for rel in rels[1:]:
            os.remove(os.path.join(ROOT, rel))



NAV = [
    ("/", "होम", "Home"),
    ("/scams/", "सुरक्षा सीखें", "Learn safety"),
    ("/quiz/", "क्विज़", "Quiz"),
    ("/if-scammed/", "ठगी हो गई", "If scammed"),
    ("/help/", "आधिकारिक मदद", "Official help"),
    ("/about/", "NCG के बारे में", "About"),
    ("/#contact", "संपर्क", "Contact"),
]

JS_UI = '<script>document.documentElement.classList.add("js-ui");</script>\n'
INTERACTIVE_JS = '<script src="%s" defer></script>' % asset_url("assets/interactive.js")

SHIELD = """      <svg class="brand__mark" viewBox="0 0 64 64" fill="none" aria-hidden="true">
        <rect width="64" height="64" rx="14" fill="#0B1428"/>
        <path d="M32 12l14 6v12c0 10-6 17-14 22-8-5-14-12-14-22V18z" stroke="#21D4FD" stroke-width="3.5" stroke-linejoin="round"/>
        <path d="M24.5 31.5l5.2 5.2 9.8-10.4" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
      </svg>"""

PHONE_ICON = """<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6A19.79 19.79 0 0 1 2.12 4.18 2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.9.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/></svg>"""


def esc(text):
    return (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


DEFAULT_OG = "/assets/img/og-1200x630.jpg"
DEFAULT_OG_ALT = ("Nischaya Cyber Guardians — साइबर ठगी से बचाव, "
                  "cyber safety in Hindi and English")


def head(title_hi, title_en, desc, path, active, extra_head="", jsonld=""):
    url = SITE + path
    # One card per shareable page, built from the same table by build_og.py.
    card = OG_CARDS.get(path)
    if card:
        og_path = "/assets/img/og/" + card[3]
        og_alt = "%s. %s" % (card[1], card[2])
    else:
        og_path, og_alt = DEFAULT_OG, DEFAULT_OG_ALT
    nav_items = []
    for href, hi, en in NAV:
        current = ' aria-current="page"' if href == active else ""
        nav_items.append(
            '        <li><a class="site-nav__link" href="%s"%s>'
            '<span class="hi">%s</span><span class="en">%s</span></a></li>'
            % (href, current, hi, en)
        )
    return """<!DOCTYPE html>
<html lang="hi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title_hi)s | Nischaya Cyber Guardians, बलिया</title>
<meta name="description" content="%(desc)s">
<meta name="theme-color" content="#FFFFFF">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self' https://api.web3forms.com https://parth-ncg.radhekrishna-mandir.workers.dev; form-action https://api.web3forms.com; base-uri 'self'; object-src 'none'">
<meta name="color-scheme" content="light">
<link rel="canonical" href="%(url)s">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Nischaya Cyber Guardians">
<meta property="og:title" content="%(title_hi)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(url)s">
<meta property="og:locale" content="hi_IN">
<meta property="og:locale:alternate" content="en_IN">
<meta property="og:image" content="%(og_url)s">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="%(og_alt)s">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="%(og_url)s">
<meta name="twitter:image:alt" content="%(og_alt)s">
<meta name="twitter:title" content="%(title_hi)s">
<meta name="twitter:description" content="%(desc)s">
<link rel="icon" href="data:image/svg+xml,%%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%%3E%%3Crect width='64' height='64' rx='12' fill='%%230B1428'/%%3E%%3Cpath d='M32 12l14 6v12c0 10-6 17-14 22-8-5-14-12-14-22V18z' fill='none' stroke='%%2321D4FD' stroke-width='4'/%%3E%%3C/svg%%3E">
<link rel="stylesheet" href="%(css_tokens)s">
<link rel="stylesheet" href="%(css_base)s">
<link rel="stylesheet" href="%(css_components)s">
%(extra_head)s%(jsonld)s</head>
<body class="ncg-ui" id="top">

<a class="ncg-skip" href="#main"><span class="hi">मुख्य सामग्री पर जाएँ</span><span class="en">Skip to content</span></a>

<header class="site-header">
  <div class="ncg-container site-header__inner">
    <a class="brand" href="/">
%(shield)s
      <span class="brand__text">
        <span class="brand__name">Nischaya Cyber Guardians</span>
        <span class="brand__sub">NCG · Cyber Safety</span>
      </span>
    </a>

    <button class="nav-toggle" id="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">
      <svg class="nav-toggle__open" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>
      <svg class="nav-toggle__close" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>
      <span><span class="hi">मेन्यू</span><span class="en">Menu</span></span>
    </button>

    <nav class="site-nav" id="site-nav" aria-label="मुख्य मेन्यू / Main menu">
      <ul class="site-nav__list">
%(nav)s
      </ul>
      <div class="lang" role="group" aria-label="भाषा / Language">
        <button class="lang__btn" type="button" data-lang="hi" aria-pressed="true" lang="hi">हिंदी</button>
        <button class="lang__btn" type="button" data-lang="en" aria-pressed="false" lang="en">English</button>
      </div>
    </nav>
  </div>
</header>

<main id="main">
""" % dict(title_hi=esc(title_hi), desc=esc(desc), url=url, nav="\n".join(nav_items),
           shield=SHIELD, extra_head=extra_head, jsonld=jsonld,
           og_url=SITE + og_path, og_alt=esc(og_alt),
           css_tokens=asset_url("assets/tokens.css"),
           css_base=asset_url("assets/base.css"),
           css_components=asset_url("assets/components.css"),
           js_site=asset_url("assets/site.js"),
           js_parth=asset_url("parth.js"))


def breadcrumb(trail):
    parts = []
    for i, (href, hi, en) in enumerate(trail):
        label = '<span class="hi">%s</span><span class="en">%s</span>' % (hi, en)
        if href:
            parts.append('<li><a href="%s">%s</a></li>' % (href, label))
        else:
            parts.append('<li aria-current="page">%s</li>' % label)
    return ('<nav class="crumbs" aria-label="ब्रेडक्रंब / Breadcrumb"><div class="ncg-container">'
            '<ol>%s</ol></div></nav>' % "".join(parts))


YEAR = datetime.date.today().year


def footer(extra_scripts=""):
    # The copyright year is generated at build time, not typed in, so a rebuild
    # in a later year never leaves a stale year in the footer.
    # The two script tags are filled in here, not by %-formatting: _FOOTER is a
    # plain string, so a %(name)s placeholder in it would ship literally.
    html = _FOOTER.replace("© 2026", "© %d" % YEAR)
    site = '<script src="%s" defer></script>' % asset_url("assets/site.js")
    if extra_scripts:
        site = extra_scripts + "\n" + site
    html = html.replace('<script src="%(js_site)s" defer></script>', site)
    html = html.replace('<script src="%(js_parth)s" defer></script>',
                        '<script src="%s" defer></script>' % asset_url("parth.js"))
    return html


_FOOTER = """
</main>

<footer class="site-footer">
  <div class="ncg-container">
    <div class="footer-grid">
      <div>
        <h2>Nischaya Cyber Guardians</h2>
        <p style="font-size:var(--ncg-fs-200);color:var(--ncg-text-on-dark-muted)">
          <span class="hi">मुफ़्त साइबर सुरक्षा जागरूकता। हिंदी और English।</span>
          <span class="en">Free cyber safety awareness. Hindi and English.</span>
        </p>
      </div>
      <div>
        <h2><span class="hi">पेज</span><span class="en">Pages</span></h2>
        <ul class="footer-list">
          <li><a href="/about/"><span class="hi">NCG के बारे में</span><span class="en">About NCG</span></a></li>
          <li><a href="/scams/"><span class="hi">साइबर ठगी के प्रकार</span><span class="en">Scam types</span></a></li>
          <li><a href="/if-scammed/"><span class="hi">ठगी हो गई तो</span><span class="en">If you are scammed</span></a></li>
          <li><a href="/quiz/"><span class="hi">क्विज़</span><span class="en">Quiz</span></a></li>
          <li><a href="/practice/"><span class="hi">अभ्यास</span><span class="en">Practice</span></a></li>
          <li><a href="/checklist/"><span class="hi">चेकलिस्ट</span><span class="en">Checklist</span></a></li>
          <li><a href="/#contact"><span class="hi">संपर्क</span><span class="en">Contact</span></a></li>
          <li><a href="/privacy/"><span class="hi">निजता और अस्वीकरण</span><span class="en">Privacy and disclaimer</span></a></li>
          <li><a href="/profile/"><span class="hi">हरिओम (संस्थापक)</span><span class="en">Hariom (founder)</span></a></li>
        </ul>
      </div>
      <div>
        <h2><span class="hi">आधिकारिक लिंक</span><span class="en">Official links</span></h2>
        <ul class="footer-list">
          <li><a href="tel:1930">1930 <span class="hi">हेल्पलाइन</span><span class="en">helpline</span></a></li>
          <li><a href="https://cybercrime.gov.in/" target="_blank" rel="noopener noreferrer">cybercrime.gov.in</a></li>
          <li><a href="https://www.sancharsaathi.gov.in/sfc/" target="_blank" rel="noopener noreferrer">sancharsaathi.gov.in</a></li>
          <li><a href="/#sources"><span class="hi">स्रोत</span><span class="en">Sources</span></a></li>
        </ul>
      </div>
    </div>
    <div class="footer-note">
      <p><span class="hi"><strong>NCG एक स्वतंत्र जागरूकता पहल है।</strong> यह सरकारी विभाग, पुलिस, बैंक, नियामक या आधिकारिक शिकायत पोर्टल नहीं है। यहाँ दी गई जानकारी सिर्फ़ जागरूकता के लिए है, कानूनी या पेशेवर सलाह नहीं। बाहरी लिंक दूसरी वेबसाइटों पर ले जाते हैं, उनका पता (domain) खुद जाँचें।</span><span class="en"><strong>NCG is an independent awareness initiative.</strong> It is not a government department, police unit, bank, regulator or official complaint portal. The information here is for awareness only and is not legal or professional advice. External links lead to other websites; check the domain yourself.</span></p>
      <p><span class="hi">© 2026 निश्चय साइबर गार्जियन्स।</span><span class="en">© 2026 Nischaya Cyber Guardians.</span></p>
    </div>
  </div>
</footer>

<div class="callbar" aria-label="तुरंत मदद / Quick help">
  <a class="ncg-btn ncg-btn--danger" href="tel:1930"><span class="hi">1930</span><span class="en">1930</span></a>
  <a class="ncg-btn ncg-btn--secondary" href="https://cybercrime.gov.in/" target="_blank" rel="noopener noreferrer"><span class="hi">शिकायत</span><span class="en">Complaint</span></a>
</div>

<script src="%(js_site)s" defer></script>
<script src="%(js_parth)s" defer></script>
</body>
</html>
"""


def ul(items_hi, items_en, cls=""):
    rows = []
    for hi, en in zip(items_hi, items_en):
        rows.append('<li><span class="hi">%s</span><span class="en">%s</span></li>' % (hi, en))
    c = (' class="%s"' % cls) if cls else ""
    return "<ul%s>\n            %s\n          </ul>" % (c, "\n            ".join(rows))


def ol(items_hi, items_en):
    rows = []
    for hi, en in zip(items_hi, items_en):
        rows.append('<li><span class="hi">%s</span><span class="en">%s</span></li>' % (hi, en))
    return "<ol>\n            %s\n          </ol>" % "\n            ".join(rows)


def sources_block(sources):
    rows = []
    for hi, en, url in sources:
        rows.append('<li><span class="hi">%s:</span><span class="en">%s:</span> '
                    '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a></li>'
                    % (hi, en, url, url.split("//")[-1].rstrip("/")))
    return "<ul>\n            %s\n          </ul>" % "\n            ".join(rows)


def reviewed_line():
    return ('<p class="form-note"><span class="hi">आख़िरी बार जाँचा गया: %s। नियम और नंबर बदल सकते हैं, '
            'इसलिए शिकायत से पहले आधिकारिक साइट पर मौजूदा जानकारी देख लें।</span>'
            '<span class="en">Last reviewed: %s. Rules and numbers can change, so check the current '
            'instructions on the official site before you act.</span></p>'
            % (LAST_REVIEWED_HI, LAST_REVIEWED_EN))


def write(path, html):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", path, len(html.encode()), "bytes")


def scam_page(s):
    title_hi = s["hi_title"]
    title_en = s["en_title"]
    desc = s["hi_lead"][:150]
    path = "/scams/%s/" % s["slug"]
    body = []
    body.append(breadcrumb([("/", "होम", "Home"), ("/scams/", "साइबर ठगी के प्रकार", "Scam types"),
                            (None, title_hi, title_en)]))
    body.append('<section class="section">\n  <div class="ncg-container">')
    body.append('    <div class="section__head">\n      <p class="eyebrow">Scam type</p>')
    body.append('      <h1><span class="hi">%s</span><span class="en">%s</span></h1>' % (title_hi, title_en))
    body.append('      <p class="lead-lg"><span class="hi">%s</span><span class="en">%s</span></p>'
                % (s["hi_lead"], s["en_lead"]))
    body.append("    </div>")
    # urgent strip on every scam page
    body.append("""    <div class="urgent urgent--compact">
      <p><span class="hi"><strong>पैसा कट गया है?</strong> पहले <a href="tel:1930">1930</a> पर कॉल करें और अपने बैंक को बताएँ।</span><span class="en"><strong>Money already gone?</strong> Call <a href="tel:1930">1930</a> first and tell your bank.</span></p>
    </div>""")
    body.append('    <div class="stack">')

    body.append('      <section class="ncg-card">\n        <h2><span class="hi">पहचान कैसे करें</span><span class="en">Warning signs</span></h2>\n        %s\n      </section>'
                % ul(s["hi_signs"], s["en_signs"], "signlist"))
    body.append('      <section class="ncg-card">\n        <h2><span class="hi">शुरुआत कैसे होती है</span><span class="en">How it usually starts</span></h2>\n        <p><span class="hi">%s</span><span class="en">%s</span></p>\n      </section>'
                % (s["hi_start"], s["en_start"]))
    body.append('      <section class="ncg-card">\n        <h2><span class="hi">कभी न करें</span><span class="en">What never to do</span></h2>\n        %s\n      </section>'
                % ul(s["hi_never"], s["en_never"], "neverlist"))
    body.append('      <section class="ncg-card">\n        <h2><span class="hi">भुगतान, क्लिक या जवाब देने से पहले</span><span class="en">Before you pay, click or reply</span></h2>\n        %s\n      </section>'
                % ol(s["hi_safe"], s["en_safe"]))
    body.append('      <section class="ncg-card">\n        <h2><span class="hi">अगर पहले ही ठगी हो गई</span><span class="en">If you are already affected</span></h2>\n        %s\n        <p class="card-more"><a class="ncg-btn ncg-btn--ghost" href="/if-scammed/"><span class="hi">पूरे कदम देखें →</span><span class="en">See the full steps →</span></a></p>\n      </section>'
                % ol(s["hi_affected"], s["en_affected"]))
    body.append('      <section class="ncg-card ncg-card--plain">\n        <h2><span class="hi">आधिकारिक स्रोत</span><span class="en">Official sources</span></h2>\n        %s\n        %s\n      </section>'
                % (sources_block(s["sources"]), reviewed_line()))
    body.append("    </div>")
    body.append("  </div>\n</section>")
    return head(title_hi, title_en, desc, path, "/scams/") + "\n".join(body) + footer()


def scams_index():
    path = "/scams/"
    title_hi = "साइबर ठगी के प्रकार और बचाव"
    title_en = "Scam types and how to stay out of them"
    desc = "बारह आम साइबर ठगियाँ: UPI/OTP, नकली लिंक, नकली नौकरी, लोन ऐप, डिजिटल अरेस्ट और अन्य। पहचानें, बचें, और खोज व फ़िल्टर से अपना पेज चुनें।"
    body = []
    body.append(breadcrumb([("/", "होम", "Home"), (None, "साइबर ठगी के प्रकार", "Scam types")]))
    body.append('<section class="section">\n  <div class="ncg-container">')
    body.append('    <div class="section__head">\n      <p class="eyebrow">Learn safety</p>')
    body.append('      <h1><span class="hi">%s</span><span class="en">%s</span></h1>' % (title_hi, title_en))
    body.append('      <p class="lead-lg"><span class="hi">हर ठगी एक ही चीज़ माँगती है: OTP, PIN, पैसे भेजना, या फ़ोन में रिमोट एक्सेस। जहाँ यह माँगा जाए, वहीं रुक जाएँ। नीचे हर ठगी का अलग पेज है: पहचान, बचाव और ठगी हो जाने पर क्या करें।</span><span class="en">Almost every scam wants one of four things: an OTP, a PIN, money sent to someone, or remote access to your phone. Stop the moment you are asked. Each scam below has its own page: the warning signs, how to stay out of it, and what to do if it already happened.</span></p>')
    body.append("    </div>")
    body.append("    </div>")
    body.append(filters())
    body.append('    <div class="card-grid" id="scam-cards">')
    for s in SCAMS:
        needs, who = SCAM_TAGS[s["slug"]]
        body.append('      <article class="ncg-card scam-card" data-needs="%s" data-who="%s">\n'
                    '        <h2 class="scam-card__title"><a href="/scams/%s/"><span class="hi">%s</span><span class="en">%s</span></a></h2>\n'
                    '        <p class="scam-card__what"><span class="hi">%s</span><span class="en">%s</span></p>\n'
                    '      </article>'
                    % (" ".join(needs), " ".join(who), s["slug"], s["hi_title"], s["en_title"],
                       s["hi_lead"].split("\u0964")[0] + "\u0964", s["en_lead"].split(".")[0] + "."))
    body.append("    </div>")
    body.append('''    <div class="empty" id="scam-empty" hidden>
      <p><span class="hi">इस खोज और इन फ़िल्टर से कोई पेज नहीं मिला।</span><span class="en">No page matches this search and these filters.</span></p>
      <p><span class="hi">शब्द छोटा करके देखें, या सब फ़िल्टर हटा दें।</span><span class="en">Try a shorter word, or clear the filters.</span></p>
      <button class="ncg-btn" type="button" data-reset><span class="hi">सब हटाएँ</span><span class="en">Clear all</span></button>
    </div>''')
    body.append('    <p class="stack-gap"><a class="ncg-btn" href="/if-scammed/"><span class="hi">ठगी हो गई है? ज़रूरी कदम</span><span class="en">Already scammed? The steps to take</span></a> '
                '<a class="ncg-btn ncg-btn--ghost" href="/quiz/"><span class="hi">क्विज़ से खुद को जाँचें</span><span class="en">Test yourself with the quiz</span></a></p>')
    body.append("  </div>\n</section>")
    return (head(title_hi, title_en, desc, path, "/scams/", extra_head=JS_UI)
            + "\n".join(body) + footer(INTERACTIVE_JS))


def filters():
    """Search box and the two filter groups on /scams/.

    With JavaScript off the form is hidden and every card stays on the page,
    so the page still reads as a plain list.
    """
    need_chips = "".join(
        '<button class="chip" type="button" data-filter="needs" data-value="%s" aria-pressed="false">'
        '<span class="hi">%s</span><span class="en">%s</span></button>' % (v, hi, en)
        for v, hi, en in NEEDS)
    who_chips = "".join(
        '<button class="chip" type="button" data-filter="who" data-value="%s" aria-pressed="false">'
        '<span class="hi">%s</span><span class="en">%s</span></button>' % (v, hi, en)
        for v, hi, en in WHO)
    return """    <form class="filters" id="scam-filters" role="search" aria-label="ठगी के पेज / Scam pages">
      <div class="filters__search">
        <label class="filters__label" for="scam-q"><span class="hi">पेज खोजें</span><span class="en">Search the pages</span></label>
        <input class="filters__input" id="scam-q" type="search" name="q" autocomplete="off" placeholder="OTP, loan, नौकरी, लोन …">
      </div>
      <fieldset class="filters__group">
        <legend><span class="hi">क्या माँगा जाता है</span><span class="en">What the scam asks for</span></legend>
        <div class="chips">%s</div>
      </fieldset>
      <fieldset class="filters__group">
        <legend><span class="hi">किसके लिए सबसे उपयोगी</span><span class="en">Most useful for</span></legend>
        <div class="chips">%s</div>
      </fieldset>
      <div class="filters__foot">
        <p class="filters__status" id="scam-status" role="status" aria-live="polite"><span class="hi">%d पेज</span><span class="en">%d pages</span></p>
        <button class="ncg-btn ncg-btn--ghost" type="button" data-reset><span class="hi">सब हटाएँ</span><span class="en">Clear all</span></button>
      </div>
    </form>""" % (need_chips, who_chips, len(SCAMS), len(SCAMS))


def if_scammed():
    path = "/if-scammed/"
    title_hi = "ठगी हो गई? यह करें, इसी क्रम में"
    title_en = "Scammed? Do this, in this order"
    desc = "पैसा कट गया, OTP बता दिया, अकाउंट हैक हो गया या कोई धमका रहा है: 1930, बैंक, cybercrime.gov.in और सबूत — सही क्रम में क्या करें।"
    body = []
    body.append(breadcrumb([("/", "होम", "Home"), (None, "ठगी हो गई", "If scammed")]))
    body.append('<section class="section">\n  <div class="ncg-container">')
    body.append('    <div class="section__head">\n      <p class="eyebrow">First steps</p>')
    body.append('      <h1><span class="hi">%s</span><span class="en">%s</span></h1>' % (title_hi, title_en))
    body.append('      <p class="lead-lg"><span class="hi">पहले कुछ घंटे सबसे ज़रूरी होते हैं। जितनी जल्दी शिकायत, उतना ज़्यादा मौका पैसा रुक जाए। नीचे दिए कदम इसी क्रम में उठाएँ।</span><span class="en">The first few hours matter most. The earlier you report, the better the chance the money is stopped. Take the steps below in this order.</span></p>')
    body.append("    </div>")
    body.append("""    <div class="urgent">
      <h2><span class="hi">पैसा कट गया है? यह पहले पढ़ें</span><span class="en">Money already gone? Read this first</span></h2>
      <p><span class="hi">तुरंत 1930 पर कॉल करें और अपने बैंक या पेमेंट ऐप को बताएँ।</span><span class="en">Call 1930 right away and tell your bank or payment app.</span></p>
      <div class="urgent__actions">
        <a class="ncg-btn ncg-btn--danger" href="tel:1930">%s <span class="hi">1930 पर कॉल करें</span><span class="en">Call 1930</span></a>
        <a class="ncg-btn ncg-btn--secondary" href="https://cybercrime.gov.in/" target="_blank" rel="noopener noreferrer"><span class="hi">cybercrime.gov.in पर शिकायत</span><span class="en">Complaint on cybercrime.gov.in</span></a>
      </div>
      <ul class="urgent__list">
        <li><span class="hi">शिकायत करने से पैसा वापस मिलने की गारंटी नहीं होती। यह जाँच पर निर्भर करता है।</span><span class="en">Reporting does not guarantee that the money comes back. That depends on the investigation.</span></li>
        <li><span class="hi">"पैसा वापस दिलवा देंगे" कहने वाले किसी भी व्यक्ति को पैसा न दें।</span><span class="en">Never pay anyone who says they will recover your money for you.</span></li>
      </ul>
    </div>""" % PHONE_ICON)
    body.append('    <div class="stack stack-gap">')
    body.append('      <section>\n        <h2><span class="hi">पैसों की ठगी में, इसी क्रम में</span><span class="en">For suspected financial fraud, in this order</span></h2>\n        <ol class="steps">')
    steps = [
        ("तुरंत 1930 पर कॉल करें",
         "यह पैसों की साइबर ठगी के लिए सरकारी हेल्पलाइन है। साथ रखें: मोबाइल नंबर, बैंक या वॉलेट, जिस खाते या UPI से पैसा गया, ट्रांजैक्शन ID, तारीख और स्क्रीनशॉट। कॉल के बाद SMS में स्वीकृति नंबर आएगा, उसे सँभाल कर रखें।",
         "Call 1930 right away",
         "This is the government helpline for financial cyber fraud. Keep ready: your mobile number, the bank or wallet, the account or UPI the money left from, the transaction ID, the date and a screenshot. You will get an acknowledgement number by SMS; keep it."),
        ("बैंक को भी बताएँ",
         "बैंक के आधिकारिक नंबर पर कॉल करके कार्ड, UPI और नेट बैंकिंग तुरंत बंद करवाएँ। नंबर बैंक की वेबसाइट, पासबुक या ऐप से लें।",
         "Tell your bank as well",
         "Call your bank's official number and get the card, UPI and net banking blocked immediately. Take the number from the bank's website, passbook or app."),
        ("स्वीकृति नंबर से ऑनलाइन शिकायत पूरी करें",
         "cybercrime.gov.in पर जाकर SMS वाले स्वीकृति नंबर से शिकायत पूरी करें। यह कदम ज़रूरी है। शिकायत अपने आप आपके थाने तक पहुँच जाती है।",
         "Complete the online complaint with the acknowledgement number",
         "Go to cybercrime.gov.in and complete the complaint with the acknowledgement number from the SMS. This step is required. The complaint reaches your police station on its own."),
        ("सबूत सँभाल कर रखें",
         "ट्रांजैक्शन SMS, बैंक स्टेटमेंट, चैट, स्क्रीनशॉट, ठगी वाला नंबर और UPI ID, कुछ भी डिलीट न करें।",
         "Save the evidence",
         "Transaction SMS, bank statement, chats, screenshots, the fraudster's number and UPI ID: do not delete anything."),
        ("\"पैसा वापस दिलवा देंगे\" वालों से बचें",
         "साइबर सेल, वकील या रिकवरी एजेंट बनकर कॉल करने वाले ज़्यादातर दूसरे ठग होते हैं। पैसा देने से पहले थाने या 1930 से जाँच करें।",
         "Avoid \"we will recover your money\" agents",
         "Most callers claiming to be cyber cell, a lawyer or a recovery agent are a second scam. Verify through the police station or 1930 before paying anyone."),
        ("अपना हक़ जानें (RBI के नियम)",
         "कौन सा नियम लागू है यह लेन-देन की तारीख़ तय करती है। 31 दिसंबर 2026 तक के लेन-देन पर 2017 का सर्कुलर: 3 कार्य दिवस में बताने पर ज़िम्मेदारी शून्य, 4 से 7 दिन में सीमित, 7 दिन के बाद बैंक की नीति। 1 जनवरी 2027 से: 5 कैलेंडर दिन में बताने पर ज़िम्मेदारी शून्य, और लापरवाही की हालत में छोटे नुकसान पर मुआवज़ा भी। पूरा ब्यौरा होम पेज पर है।",
         "Know your rights (RBI rules)",
         "Which rule applies depends on the date of the transaction. Up to 31 December 2026 the 2017 circular applies: report within 3 working days for zero liability, 4 to 7 days for a cap, and after 7 days the bank's policy. From 1 January 2027: zero liability if you report within 5 calendar days, plus compensation for a small loss even where you were negligent. The full detail is on the home page."),
    ]
    for hi_t, hi_p, en_t, en_p in steps:
        body.append('          <li><h3><span class="hi">%s</span><span class="en">%s</span></h3><p><span class="hi">%s</span><span class="en">%s</span></p></li>'
                    % (hi_t, en_t, hi_p, en_p))
    body.append('        </ol>\n        <p class="card-more"><a class="ncg-btn ncg-btn--ghost" href="/#rights"><span class="hi">RBI के नियम पढ़ें →</span><span class="en">Read the RBI rules →</span></a></p>\n      </section>')

    # account compromise
    body.append('      <section class="ncg-card">\n        <h2><span class="hi">अकाउंट हैक हो गया है</span><span class="en">If an account is compromised</span></h2>\n        %s\n      </section>' % ul(
        ["उसी प्लेटफ़ॉर्म के आधिकारिक account recovery से अकाउंट वापस लें।",
         "भरोसेमंद डिवाइस से पासवर्ड बदलें और दो-चरणीय सुरक्षा (2FA) चालू करें।",
         "सभी अनजान सेशन साइन आउट करें और रिकवरी ईमेल व फ़ोन जाँचें।",
         "अपने संपर्कों को बता दें कि आपके नाम से पैसे या OTP की माँग हो सकती है।"],
        ["Recover the account through that platform's own official process.",
         "Change the password from a trusted device and turn on two-factor authentication.",
         "Sign out every session you do not recognise, and check the recovery email and phone.",
         "Tell your contacts that someone may ask them for money or OTPs in your name."], "ticklist"))

    # threats
    body.append('      <section class="ncg-card">\n        <h2><span class="hi">धमकी या ब्लैकमेल हो रहा है</span><span class="en">If you are being threatened or blackmailed</span></h2>\n        %s\n      </section>' % ul(
        ["पैसा न दें और कोई नई फ़ोटो, वीडियो या जानकारी न भेजें।",
         "कॉल, चैट और स्क्रीनशॉट सुरक्षित रखें।",
         "पुलिस कभी वीडियो कॉल पर पूछताछ या पैसा नहीं माँगती; ऐसी कॉल काट दें।",
         "किसी भरोसेमंद व्यक्ति को बताएँ। महिलाएँ 181 पर भी कॉल कर सकती हैं।"],
        ["Do not pay, and do not send more photos, video or personal details.",
         "Save the calls, chats and screenshots.",
         "Police never question you or demand money over a video call; hang up.",
         "Tell someone you trust. Women can also call 181."], "ticklist"))

    body.append('      <section class="ncg-card ncg-card--plain">\n        <h2><span class="hi">आधिकारिक स्रोत</span><span class="en">Official sources</span></h2>\n        %s\n        %s\n      </section>'
                % (sources_block([
                    ("cybercrime.gov.in, नागरिक वित्तीय साइबर ठगी रिपोर्टिंग", "cybercrime.gov.in, citizen financial cyber fraud reporting", "https://cybercrime.gov.in/"),
                    ("cyberpolice.nic.in, CFCFRMS FAQ", "cyberpolice.nic.in, CFCFRMS FAQ", "https://cyberpolice.nic.in/Download/CFCFRMS_FAQ.pdf"),
                    ("cybercrime.gov.in FAQ (112, 181 और 1930)", "cybercrime.gov.in FAQ (112, 181 and 1930)", "https://cybercrime.gov.in/Webform/Accept.aspx/FAQ.aspx"),
                    ("CSIR-NAL, Cyber Jaagrookta (1930 का 24x7 चालू रहना)", "CSIR-NAL, Cyber Jaagrookta (1930 runs 24x7)", "https://www.nal.res.in/en/cyber-jagrookta"),
                    ("RBI, Limiting Liability of Customers in Unauthorised Electronic Banking Transactions", "RBI, Limiting Liability of Customers in Unauthorised Electronic Banking Transactions", "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=11040"),
                ]), reviewed_line()))
    body.append("    </div>")
    body.append("  </div>\n</section>")
    return head(title_hi, title_en, desc, path, "/if-scammed/") + "\n".join(body) + footer()


def about():
    path = "/about/"
    title_hi = "NCG के बारे में"
    title_en = "About NCG"
    desc = "निश्चय साइबर गार्जियन्स: एक स्वतंत्र साइबर सुरक्षा जागरूकता पहल, जुलाई 2024 में शुरू। NCG क्या करता है, किस स्रोत से लिखता है और क्या नहीं है।"
    body = []
    body.append(breadcrumb([("/", "होम", "Home"), (None, "NCG के बारे में", "About NCG")]))
    body.append('<section class="section">\n  <div class="ncg-container">')
    body.append('    <div class="section__head">\n      <p class="eyebrow">About</p>')
    body.append('      <h1><span class="hi">%s</span><span class="en">%s</span></h1>' % (title_hi, title_en))
    body.append('      <p class="lead-lg"><span class="hi">निश्चय साइबर गार्जियन्स (NCG) जुलाई 2024 में शुरू हुआ एक साइबर सुरक्षा जागरूकता अभियान है। इसका काम सीधा है: आम लोगों को ऑनलाइन ठगी पहचानना और उससे बचना सिखाना, और अगर किसी के साथ ठगी हो जाए तो सही सरकारी रास्ता दिखाना।</span><span class="en">Nischaya Cyber Guardians (NCG) is a cyber safety awareness initiative started in July 2024. Its aim is simple: help ordinary people spot online fraud before it hits them, and point them to the right official route if it does.</span></p>')
    body.append("    </div>")
    body.append('    <div class="stack">')
    body.append('      <section class="ncg-card">\n        <h2><span class="hi">NCG क्या नहीं है</span><span class="en">What NCG is not</span></h2>\n        %s\n      </section>' % ul(
        ["NCG सरकारी विभाग, पुलिस, बैंक या नियामक नहीं है।",
         "NCG कोई शिकायत दर्ज नहीं करता और कोई आधिकारिक शिकायत पोर्टल नहीं है।",
         "NCG पैसा वापस नहीं दिलाता और किसी जाँच की गारंटी नहीं देता।",
         "NCG कानूनी या पेशेवर सलाह नहीं देता।"],
        ["NCG is not a government department, a police unit, a bank or a regulator.",
         "NCG does not file complaints and is not an official complaint portal.",
         "NCG cannot recover money and does not promise any investigation.",
         "NCG does not give legal or professional advice."], "neverlist"))
    body.append('      <section class="ncg-card">\n        <h2><span class="hi">NCG क्या करता है</span><span class="en">What NCG does</span></h2>\n        %s\n      </section>' % ul(
        ["आम ठगियों को आसान भाषा में समझाता है, हिंदी और English में।",
         "ठगी हो जाने पर सही क्रम में कदम बताता है और आधिकारिक चैनल तक पहुँचाता है।",
         "हर जानकारी के साथ आधिकारिक स्रोत और आख़िरी जाँच की तारीख देता है।",
         "गलती दिखे तो सुधारता है; सुधार का रास्ता नीचे दिया है।"],
        ["Explains common scams in plain language, in Hindi and English.",
         "Sets out the right order of steps after a fraud, and points to the official channels.",
         "Gives an official source and a last-reviewed date with the information.",
         "Corrects mistakes; the route for a correction is below."], "ticklist"))
    body.append('      <section class="ncg-card">\n        <h2><span class="hi">NCG कौन चलाता है</span><span class="en">Who runs NCG</span></h2>\n        <p><span class="hi">NCG को हरिओम चलाते हैं, जिन्होंने इसे जुलाई 2024 में शुरू किया। उनके बारे में और संपर्क के लिंक <a href="/profile/">प्रोफ़ाइल पेज</a> पर हैं।</span><span class="en">NCG is run by Hariom, who started it in July 2024. His profile and links are on the <a href="/profile/">profile page</a>.</span></p>\n      </section>')
    body.append('      <section class="ncg-card">\n        <h2><span class="hi">संपादकीय नीति</span><span class="en">Editorial policy</span></h2>\n        %s\n        <p><span class="hi">कोई गलती दिखे या कोई जानकारी पुरानी लगे तो <a href="/#contact">संपर्क फ़ॉर्म</a> से बताएँ। हम जाँच कर सुधार करेंगे।</span><span class="en">If you spot a mistake or something that looks out of date, tell us through the <a href="/#contact">contact form</a>. We will check and correct it.</span></p>\n      </section>' % ul(
        ["जहाँ संभव हो, सीधे आधिकारिक स्रोत का लिंक दिया जाता है।",
         "पुष्ट तथ्य और सामान्य सलाह को अलग-अलग रखा जाता है।",
         "हर पेज पर आख़िरी जाँच की तारीख दी जाती है।",
         "अपुष्ट आँकड़े, नकली प्रशंसापत्र और बिना जाँचे नंबर प्रकाशित नहीं किए जाते।"],
        ["Where possible, we link straight to the official source.",
         "Confirmed facts are kept separate from general guidance.",
         "Every page carries a last-reviewed date.",
         "Unverified statistics, invented testimonials and unchecked numbers are not published."], "ticklist"))
    body.append('      <section class="ncg-card ncg-card--plain">\n        <h2><span class="hi">आधिकारिक स्रोत</span><span class="en">Official sources</span></h2>\n        %s\n        %s\n      </section>'
                % (sources_block([
                    ("cybercrime.gov.in, नागरिक वित्तीय साइबर ठगी रिपोर्टिंग", "cybercrime.gov.in, citizen financial cyber fraud reporting", "https://cybercrime.gov.in/"),
                    ("cybercrime.gov.in FAQ (112, 181 और 1930)", "cybercrime.gov.in FAQ (112, 181 and 1930)", "https://cybercrime.gov.in/Webform/Accept.aspx/FAQ.aspx"),
                    ("CSIR-NAL, Cyber Jaagrookta (1930 का 24x7 चालू रहना)", "CSIR-NAL, Cyber Jaagrookta (1930 runs 24x7)", "https://www.nal.res.in/en/cyber-jagrookta"),
                    ("sancharsaathi.gov.in/sfc (संदिग्ध ठगी वाली कॉल या SMS)", "sancharsaathi.gov.in/sfc (suspected fraud calls or SMS)", "https://www.sancharsaathi.gov.in/sfc/"),
                    ("RBI, Limiting Liability of Customers in Unauthorised Electronic Banking Transactions", "RBI, Limiting Liability of Customers in Unauthorised Electronic Banking Transactions", "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=11040"),
                ]), reviewed_line()))
    body.append("    </div>")
    body.append("  </div>\n</section>")
    return head(title_hi, title_en, desc, path, "/about/") + "\n".join(body) + footer()


# ---------------------------------------------------------------------------
# Official help directory.
# Every entry below was fetched from the organisation's own site on the date
# shown. A phone number appears only where that official page displays it.
# CERT-In's own "Incident Reporting" deep link returned "URL not found", so only
# the site root is published for it.
# ---------------------------------------------------------------------------
HELP = [
    {
        "name_hi": "1930, राष्ट्रीय साइबर ठगी हेल्पलाइन",
        "name_en": "1930, national cyber fraud helpline",
        "what_hi": "पैसों की साइबर ठगी की तुरंत शिकायत के लिए सरकारी हेल्पलाइन। पैसा कटते ही कॉल करें।",
        "what_en": "The government helpline for reporting financial cyber fraud immediately. Call it the moment money is taken.",
        "phone": "1930",
        "url": None,
        "src_hi": "cyberpolice.nic.in, CFCFRMS FAQ (1930 हेल्पलाइन) और CSIR-NAL, Cyber Jaagrookta (24x7)",
        "src_en": "cyberpolice.nic.in, CFCFRMS FAQ (1930 helpline) and CSIR-NAL, Cyber Jaagrookta (24x7)",
        "src_url": "https://www.nal.res.in/en/cyber-jagrookta",
    },
    {
        "name_hi": "राष्ट्रीय साइबर अपराध रिपोर्टिंग पोर्टल (NCRP)",
        "name_en": "National Cyber Crime Reporting Portal (NCRP)",
        "what_hi": "सभी तरह के साइबर अपराध की ऑनलाइन शिकायत। पोर्टल का विशेष ध्यान महिलाओं और बच्चों के खिलाफ साइबर अपराध पर है। शिकायत पुलिस के पास जाती है।",
        "what_en": "Online complaints for all cyber crime, with a special focus on cyber crime against women and children. Complaints are handled by the police.",
        "phone": None,
        "url": "https://cybercrime.gov.in/",
        "src_hi": "cybercrime.gov.in FAQ पेज",
        "src_en": "cybercrime.gov.in FAQ page",
        "src_url": "https://cybercrime.gov.in/Webform/Accept.aspx/FAQ.aspx",
    },
    {
        "name_hi": "112, पुलिस और आपातकालीन हेल्पलाइन",
        "name_en": "112, police and emergency helpline",
        "what_hi": "तुरंत खतरे, हिंसा या आपात स्थिति के लिए राष्ट्रीय पुलिस हेल्पलाइन।",
        "what_en": "The national police helpline for immediate danger, violence or an emergency.",
        "phone": "112",
        "url": None,
        "src_hi": "cybercrime.gov.in FAQ",
        "src_en": "cybercrime.gov.in FAQ",
        "src_url": "https://cybercrime.gov.in/Webform/Accept.aspx/FAQ.aspx",
    },
    {
        "name_hi": "181, महिला हेल्पलाइन",
        "name_en": "181, women's helpline",
        "what_hi": "महिलाओं के लिए राष्ट्रीय हेल्पलाइन। सेक्सटॉर्शन, धमकी या घरेलू हिंसा में मदद और सहारा।",
        "what_en": "The national helpline for women. Support in cases of sextortion, threats or domestic violence.",
        "phone": "181",
        "url": None,
        "src_hi": "cybercrime.gov.in FAQ",
        "src_en": "cybercrime.gov.in FAQ",
        "src_url": "https://cybercrime.gov.in/Webform/Accept.aspx/FAQ.aspx",
    },
    {
        "name_hi": "भारतीय रिज़र्व बैंक (RBI)",
        "name_en": "Reserve Bank of India (RBI)",
        "what_hi": "देश का केंद्रीय बैंक। बैंकों और RBI में रजिस्टर्ड संस्थाओं से जुड़ी शिकायत का रास्ता इसकी वेबसाइट पर है। साइबर ठगी की शिकायत 1930 और cybercrime.gov.in पर होती है, RBI पर नहीं।",
        "what_en": "The country's central bank. Its site carries the route for complaints about banks and RBI-regulated entities. Cyber fraud itself is reported on 1930 and cybercrime.gov.in, not to the RBI.",
        "phone": None,
        "url": "https://www.rbi.org.in/",
        "src_hi": "rbi.org.in मुखपृष्ठ",
        "src_en": "rbi.org.in home page",
        "src_url": "https://www.rbi.org.in/",
    },
    {
        "name_hi": "नेशनल पेमेंट्स कॉरपोरेशन ऑफ़ इंडिया (NPCI)",
        "name_en": "National Payments Corporation of India (NPCI)",
        "what_hi": "UPI और दूसरे रिटेल पेमेंट सिस्टम चलाने वाली संस्था। यह उपभोक्ता शिकायत का पोर्टल नहीं है; पेमेंट से जुड़ी शिकायत अपने बैंक या पेमेंट ऐप से करें।",
        "what_en": "The body that runs UPI and other retail payment systems. It is not a consumer complaints desk; take a payment complaint to your bank or payment app.",
        "phone": None,
        "url": "https://www.npci.org.in/",
        "src_hi": "npci.org.in मुखपृष्ठ",
        "src_en": "npci.org.in home page",
        "src_url": "https://www.npci.org.in/",
    },
    {
        "name_hi": "भारतीय प्रतिभूति और विनिमय बोर्ड (SEBI)",
        "name_en": "Securities and Exchange Board of India (SEBI)",
        "what_hi": "शेयर बाज़ार और निवेश का नियामक। निवेश की शिकायत के लिए टोल फ्री हेल्पलाइन और ऑनलाइन शिकायत का रास्ता इसकी वेबसाइट पर है। जिस ब्रोकर या सलाहकार से निवेश कर रहे हैं, वह SEBI में रजिस्टर्ड है या नहीं, यहीं जाँचें।",
        "what_en": "The regulator for the securities market and investments. Its site carries a toll-free helpline and an online complaint route. Check here whether a broker or adviser you are dealing with is registered with SEBI.",
        "phone": "1800 266 7575 / 1800 22 7575",
        "url": "https://www.sebi.gov.in/",
        "src_hi": "sebi.gov.in मुखपृष्ठ (Toll Free Helpline)",
        "src_en": "sebi.gov.in home page (Toll Free Helpline)",
        "src_url": "https://www.sebi.gov.in/",
    },
    {
        "name_hi": "इंडियन कंप्यूटर इमरजेंसी रिस्पॉन्स टीम (CERT-In)",
        "name_en": "Indian Computer Emergency Response Team (CERT-In)",
        "what_hi": "कंप्यूटर सुरक्षा घटनाओं पर काम करने वाली राष्ट्रीय नोडल एजेंसी। वेबसाइट पर घटना और भेद्यता की रिपोर्टिंग का अलग हिस्सा है।",
        "what_en": "The national nodal agency for responding to computer security incidents. Its site has a separate incident and vulnerability reporting section.",
        "phone": None,
        "url": "https://www.cert-in.org.in/",
        "src_hi": "cert-in.org.in मुखपृष्ठ",
        "src_en": "cert-in.org.in home page",
        "src_url": "https://www.cert-in.org.in/",
    },
    {
        "name_hi": "संचार साथी, चक्षु (धोखाधड़ी वाली कॉल और SMS)",
        "name_en": "Sanchar Saathi, Chakshu (fraud calls and SMS)",
        "what_hi": "संदिग्ध ठगी वाली कॉल, SMS या WhatsApp संदेश की शिकायत। पोर्टल पर लिखा है कि शिकायत 30 दिन के अंदर करें।",
        "what_en": "Report a suspected fraud call, SMS or WhatsApp message. The portal states that the report should be made within 30 days.",
        "phone": None,
        "url": "https://www.sancharsaathi.gov.in/sfc/",
        "src_hi": "sancharsaathi.gov.in/sfc",
        "src_en": "sancharsaathi.gov.in/sfc",
        "src_url": "https://www.sancharsaathi.gov.in/sfc/",
    },
    {
        "name_hi": "राष्ट्रीय उपभोक्ता हेल्पलाइन (NCH)",
        "name_en": "National Consumer Helpline (NCH)",
        "what_hi": "सामान या सेवा से जुड़ी उपभोक्ता शिकायत के लिए। ऑनलाइन शिकायत, WhatsApp और ऐप से भी शिकायत की सुविधा है।",
        "what_en": "For consumer complaints about goods or services. It takes complaints through its website, WhatsApp and an app as well.",
        "phone": "8800001915",
        "url": "https://consumerhelpline.gov.in/",
        "src_hi": "consumerhelpline.gov.in मुखपृष्ठ",
        "src_en": "consumerhelpline.gov.in home page",
        "src_url": "https://consumerhelpline.gov.in/",
    },
]


def help_page():
    path = "/help/"
    title_hi = "आधिकारिक मदद: सरकारी नंबर और पोर्टल"
    title_en = "Official help: government numbers and portals"
    desc = "जाँचे हुए आधिकारिक नंबर और पोर्टल: 1930, cybercrime.gov.in, 112, 181, RBI, NPCI, SEBI, CERT-In, संचार साथी और उपभोक्ता हेल्पलाइन।"
    body = []
    body.append(breadcrumb([("/", "होम", "Home"), (None, "आधिकारिक मदद", "Official help")]))
    body.append('<section class="section">\n  <div class="ncg-container">')
    body.append('    <div class="section__head">\n      <p class="eyebrow">Official help</p>')
    body.append('      <h1><span class="hi">%s</span><span class="en">%s</span></h1>' % (title_hi, title_en))
    body.append('      <p class="lead-lg"><span class="hi">नीचे दिए हर नंबर और लिंक को उसकी आधिकारिक वेबसाइट पर 16 दिसंबर 2026 को जाँचा गया है। नंबर और प्रक्रिया बदल सकते हैं, इसलिए शिकायत से पहले आधिकारिक साइट पर मौजूदा जानकारी देख लें।</span><span class="en">Every number and link below was checked on the organisation\'s own website on 16 December 2026. Numbers and procedures change, so check the current instructions on the official site before you act.</span></p>')
    body.append("    </div>")
    body.append("""    <div class="urgent urgent--compact">
      <p><span class="hi"><strong>पैसा कट गया है?</strong> पहले <a href="tel:1930">1930</a> पर कॉल करें और अपने बैंक को बताएँ।</span><span class="en"><strong>Money already gone?</strong> Call <a href="tel:1930">1930</a> first and tell your bank.</span></p>
    </div>""")
    body.append('    <div class="stack">')
    for e in HELP:
        parts = ['      <section class="ncg-card help-item">']
        parts.append('        <h2><span class="hi">%s</span><span class="en">%s</span></h2>' % (e["name_hi"], e["name_en"]))
        parts.append('        <p><span class="hi">%s</span><span class="en">%s</span></p>' % (e["what_hi"], e["what_en"]))
        contact = []
        if e["phone"]:
            tel = e["phone"].split(" / ")[0].replace(" ", "")
            contact.append('<a class="ncg-btn ncg-btn--danger" href="tel:%s">%s %s</a>'
                           % (tel, PHONE_ICON, e["phone"]))
        if e["url"]:
            contact.append('<a class="ncg-btn ncg-btn--secondary" href="%s" target="_blank" rel="noopener noreferrer">%s</a>'
                           % (e["url"], e["url"].split("//")[-1].rstrip("/")))
        if contact:
            parts.append('        <div class="help-item__actions">%s</div>' % "".join(contact))
        parts.append('        <p class="form-note"><span class="hi">स्रोत: <a href="%s" target="_blank" rel="noopener noreferrer">%s</a>, 16 दिसंबर 2026 को जाँचा गया।</span><span class="en">Source: <a href="%s" target="_blank" rel="noopener noreferrer">%s</a>, checked 16 December 2026.</span></p>'
                     % (e["src_url"], e["src_hi"], e["src_url"], e["src_en"]))
        parts.append('      </section>')
        body.append("\n".join(parts))
    body.append('      <section class="ncg-card ncg-card--plain">\n        <h2><span class="hi">इन बातों का ध्यान रखें</span><span class="en">Keep these in mind</span></h2>\n        %s\n      </section>'
                % ul(["कोई भी शिकायत पैसा वापस मिलने की गारंटी नहीं है।",
                      "NCG इनमें से कोई संस्था नहीं है और कोई शिकायत दर्ज नहीं करता।",
                      "नंबर हमेशा आधिकारिक वेबसाइट से लें, सर्च रिज़ल्ट या WhatsApp फ़ॉरवर्ड से नहीं।",
                      "किसी भी हेल्पलाइन पर OTP, PIN या पासवर्ड न बताएँ; कोई सरकारी हेल्पलाइन यह नहीं माँगती।"],
                     ["No complaint guarantees that money comes back.",
                      "NCG is none of these organisations and files no complaints.",
                      "Always take a number from the official website, not from a search result or a WhatsApp forward.",
                      "Never give an OTP, PIN or password on any helpline; no government helpline asks for one."], "neverlist"))
    body.append("    </div>")
    body.append("  </div>\n</section>")
    return head(title_hi, title_en, desc, path, "/help/") + "\n".join(body) + footer()



# ---------------------------------------------------------------------------
# Milestone 5: quiz, practice messages and the printable checklist.
# All three are client-side only. Nothing a visitor types or ticks leaves the
# browser, and nothing is stored.
# ---------------------------------------------------------------------------
def quiz_page():
    path = "/quiz/"
    title_hi = "साइबर सुरक्षा क्विज़: 12 सवाल"
    title_en = "Cyber safety quiz: 12 questions"
    desc = "बारह असली जैसी स्थितियाँ, हर जवाब के साथ कारण। कोई नाम या नंबर नहीं माँगा जाता, कुछ भी कहीं नहीं भेजा जाता।"
    body = []
    body.append(breadcrumb([("/", "होम", "Home"), (None, "क्विज़", "Quiz")]))
    body.append('<section class="section">\n  <div class="ncg-container">')
    body.append('    <div class="section__head">\n      <p class="eyebrow">Quiz</p>')
    body.append('      <h1><span class="hi">%s</span><span class="en">%s</span></h1>' % (title_hi, title_en))
    body.append('      <p class="lead-lg"><span class="hi">हर सवाल एक आम स्थिति है। जवाब चुनने के बाद आपको कारण दिखेगा, और वह कारण साइट के उसी पेज से लिया गया है जिससे सवाल बना है। कुल 12 सवाल हैं।</span><span class="en">Each question is an everyday situation. After you choose, you see the reason, and the reason comes from the same page on this site the question was built from. There are 12 questions.</span></p>')
    body.append('      <p class="form-note"><span class="hi">यह कोई परीक्षा नहीं है। नाम, नंबर या ईमेल नहीं माँगा जाता, जवाब कहीं भेजे नहीं जाते और स्कोर सेव नहीं होता।</span><span class="en">This is not an exam. No name, number or email is asked for, answers are not sent anywhere, and the score is not saved.</span></p>')
    body.append("    </div>")
    body.append('    <ol class="quiz" id="quiz">')
    for n, q in enumerate(QUIZ, 1):
        opts = []
        for i, (hi, en) in enumerate(zip(q["opts_hi"], q["opts_en"])):
            opts.append('          <button class="quiz__opt" type="button" data-i="%d">'
                        '<span class="quiz__letter" aria-hidden="true">%s</span>'
                        '<span class="quiz__opttext"><span class="hi">%s</span><span class="en">%s</span></span></button>'
                        % (i, "ABC"[i], hi, en))
        body.append('''      <li class="quiz__item" data-ans="%(ans)d">
        <p class="quiz__count">%(n)d / %(total)d</p>
        <h2 class="quiz__q"><span class="hi">%(q_hi)s</span><span class="en">%(q_en)s</span></h2>
        <div class="quiz__opts" role="group" aria-label="जवाब के विकल्प / Answer options">
%(opts)s
        </div>
        <p class="quiz__verdict quiz__verdict--ok" hidden><span class="hi">सही: यह सुरक्षित तरीका है।</span><span class="en">Correct: that is the safe way.</span></p>
        <p class="quiz__verdict quiz__verdict--no" hidden><span class="hi">यह सुरक्षित तरीका नहीं है। नीचे पेज का अपना जवाब पढ़ें।</span><span class="en">That is not the safe way. Read the page's own answer below.</span></p>
        <details class="quiz__key">
          <summary><span class="hi">जवाब और कारण देखें</span><span class="en">Show the answer and the reason</span></summary>
          <p class="quiz__why"><span class="hi">%(why_hi)s</span><span class="en">%(why_en)s</span></p>
          <p class="card-more"><a class="ncg-btn ncg-btn--ghost" href="/scams/%(slug)s/"><span class="hi">पूरा पेज पढ़ें →</span><span class="en">Read the full page →</span></a></p>
        </details>
      </li>''' % dict(ans=q["ans"], n=n, total=len(QUIZ), q_hi=q["q_hi"], q_en=q["q_en"],
                        opts="\n".join(opts), why_hi=q["why_hi"], why_en=q["why_en"], slug=q["slug"]))
    body.append("    </ol>")
    body.append('''    <div class="quiz__result" id="quiz-result" hidden>
      <h2><span class="hi">आपके जवाब</span><span class="en">Your answers</span></h2>
      <p><span class="hi">आपने <strong class="quiz-score">0</strong> / %(total)d सवाल सही किए।</span><span class="en">You got <strong class="quiz-score">0</strong> / %(total)d right.</span></p>
      <p><span class="hi">यह स्कोर कहीं सेव नहीं होता और कोई इसे देखता नहीं। जिन सवालों में जवाब छूटा, वहाँ दिया "पूरा पेज पढ़ें" लिंक खोलकर एक बार पढ़ लें।</span><span class="en">This score is not saved anywhere and nobody sees it. For the ones you missed, open the "read the full page" link there and read it once.</span></p>
      <div class="quiz__actions">
        <button class="ncg-btn ncg-btn--secondary" type="button" id="quiz-restart"><span class="hi">फिर से करें</span><span class="en">Start again</span></button>
        <a class="ncg-btn" href="/practice/"><span class="hi">नकली संदेश पहचानें</span><span class="en">Spot the fake message</span></a>
      </div>
    </div>''' % dict(total=len(QUIZ)))
    body.append('    <div class="stack stack-gap">')
    body.append('''      <section class="ncg-card">
        <h2><span class="hi">आगे क्या करें</span><span class="en">What to do next</span></h2>
        <p><span class="hi">जवाबों के कारण उसी ठगी के पेज से आए हैं। किसी पेज को पूरा पढ़ने के लिए <a href="/scams/">साइबर ठगी के प्रकार</a> खोलें, और ठगी हो जाने पर क्या करना है वह <a href="/if-scammed/">यहाँ</a> दिया है।</span><span class="en">The reasons behind the answers come from the page for that scam. To read one in full, open <a href="/scams/">scam types</a>, and the steps after a fraud are <a href="/if-scammed/">here</a>.</span></p>
      </section>
      <section class="ncg-card">
        <h2><span class="hi">अभ्यास और चेकलिस्ट</span><span class="en">Practice and checklist</span></h2>
        <p><span class="hi">नकली संदेशों में ख़तरे के संकेत पहचानने का अभ्यास करें, और अपने खातों की जाँच के लिए छपने वाली चेकलिस्ट ले जाएँ।</span><span class="en">Practise spotting the warning signs in fake messages, and take the printable checklist for your own accounts.</span></p>
        <p class="card-more"><a class="ncg-btn ncg-btn--secondary" href="/practice/"><span class="hi">अभ्यास करें</span><span class="en">Practise</span></a> <a class="ncg-btn ncg-btn--ghost" href="/checklist/"><span class="hi">चेकलिस्ट</span><span class="en">Checklist</span></a></p>
      </section>''')
    body.append("    </div>")
    body.append("  </div>\n</section>")
    return (head(title_hi, title_en, desc, path, "/quiz/", extra_head=JS_UI)
            + "\n".join(body) + footer(INTERACTIVE_JS))


def practice_page():
    path = "/practice/"
    title_hi = "अभ्यास: नकली संदेश पहचानें"
    title_en = "Practice: spot the fake message"
    desc = "चार नकली संदेश, सिर्फ़ अभ्यास के लिए। ख़तरे के संकेत चुनें और हर संकेत का कारण पढ़ें। इनमें कोई काम करने वाला लिंक या असली नंबर नहीं है।"
    body = []
    body.append(breadcrumb([("/", "होम", "Home"), (None, "अभ्यास", "Practice")]))
    body.append('<section class="section">\n  <div class="ncg-container">')
    body.append('    <div class="section__head">\n      <p class="eyebrow">Practice</p>')
    body.append('      <h1><span class="hi">%s</span><span class="en">%s</span></h1>' % (title_hi, title_en))
    body.append('      <p class="lead-lg"><span class="hi">नीचे चार संदेश हैं। चारों नकली हैं और सिर्फ़ अभ्यास के लिए बनाए गए हैं। हर संदेश में जो ख़तरे के संकेत दिखें उन्हें चुनें, फिर "जाँचें" दबाएँ।</span><span class="en">Four messages below. All four are fake and made only for practice. In each one, pick the warning signs you can see, then press "check".</span></p>')
    body.append('      <p class="form-note"><span class="hi">इनमें दिए पते (.invalid) काम नहीं करते और नंबर अधूरा है, ताकि गलती से कोई उन पर क्लिक या कॉल न करे। आप जो चुनते हैं वह कहीं नहीं भेजा जाता।</span><span class="en">The addresses here (.invalid) do not work and the number is incomplete, so nobody can click or call one by accident. What you pick is not sent anywhere.</span></p>')
    body.append("    </div>")
    body.append('    <div class="stack" id="practice">')
    for m in PRACTICE:
        signs = []
        for i, sg in enumerate(m["signs"]):
            signs.append('          <button class="sign" type="button" data-i="%d" data-ok="%d" aria-pressed="false">'
                         '<span class="sign__box" aria-hidden="true"></span>'
                         '<span class="hi">%s</span><span class="en">%s</span></button>'
                         % (i, 1 if sg["ok"] else 0, sg["hi"], sg["en"]))
        why = []
        for sg in m["signs"]:
            why.append('            <li data-ok="%d"><span class="hi"><strong>%s</strong> %s</span>'
                       '<span class="en"><strong>%s</strong> %s</span></li>'
                       % (1 if sg["ok"] else 0, sg["hi"], sg["why_hi"], sg["en"], sg["why_en"]))
        body.append('''      <article class="train" data-slug="%(slug)s">
        <p class="train__badge"><span class="hi">अभ्यास उदाहरण</span><span class="en">Training example</span></p>
        <p class="train__meta"><span class="hi">%(kind_hi)s · %(from_hi)s</span><span class="en">%(kind_en)s · %(from_en)s</span></p>
        <p class="train__body"><span class="hi">%(body_hi)s</span><span class="en">%(body_en)s</span></p>
        <p class="train__ask"><span class="hi">इस संदेश में ख़तरे के कौन-कौन से संकेत हैं? जो दिखें उन्हें चुनें।</span><span class="en">Which warning signs are in this message? Pick the ones you can see.</span></p>
        <div class="train__signs" role="group" aria-label="ख़तरे के संकेत / Warning signs">
%(signs)s
        </div>
        <div class="train__foot">
          <button class="ncg-btn ncg-btn--secondary" type="button" data-check><span class="hi">जाँचें</span><span class="en">Check</span></button>
          <p class="train__score" hidden><span class="hi">आपने 4 में से <strong class="train__n">0</strong> संकेत पकड़े।</span><span class="en">You caught <strong class="train__n">0</strong> of 4 signs.</span></p>
        </div>
        <details class="quiz__key train__key">
          <summary><span class="hi">संकेत और कारण देखें</span><span class="en">Show the signs and the reasons</span></summary>
          <ul class="train__why">
%(why)s
          </ul>
          <p class="card-more"><a class="ncg-btn ncg-btn--ghost" href="/scams/%(slug)s/"><span class="hi">इस तरह की ठगी का पेज →</span><span class="en">The page for this scam →</span></a></p>
        </details>
      </article>''' % dict(slug=m["slug"], kind_hi=m["kind_hi"], kind_en=m["kind_en"],
                        from_hi=m["from_hi"], from_en=m["from_en"],
                        body_hi=m["body_hi"], body_en=m["body_en"],
                        signs="\n".join(signs), why="\n".join(why)))
    body.append("    </div>")
    body.append('''    <div class="stack stack-gap">
      <section class="ncg-card">
        <h2><span class="hi">आगे क्या करें</span><span class="en">What to do next</span></h2>
        <p><span class="hi">इसी तरह का संदेश असली ज़िंदगी में आए तो सबसे सुरक्षित काम है रुक जाना: लिंक न खोलें, पैसा न भेजें, और नंबर अपने आप आधिकारिक साइट से लें।</span><span class="en">If a message like this arrives for real, the safest move is to stop: do not open the link, do not send money, and take the number yourself from the official site.</span></p>
        <p class="card-more"><a class="ncg-btn" href="/quiz/"><span class="hi">क्विज़ करें</span><span class="en">Take the quiz</span></a> <a class="ncg-btn ncg-btn--ghost" href="/scams/"><span class="hi">सभी ठगियाँ</span><span class="en">All scam types</span></a></p>
      </section>
    </div>''')
    body.append("  </div>\n</section>")
    return (head(title_hi, title_en, desc, path, "/practice/", extra_head=JS_UI)
            + "\n".join(body) + footer(INTERACTIVE_JS))


def checklist_page():
    path = "/checklist/"
    title_hi = "सुरक्षा चेकलिस्ट"
    title_en = "Safety checklist"
    desc = "छापने लायक सुरक्षा चेकलिस्ट: खाते और लॉगिन, भुगतान, फ़ोन और ऐप, और ठगी हो जाने पर ज़रूरी कदम। टिक सिर्फ़ आपके ब्राउज़र में रहते हैं।"
    body = []
    body.append(breadcrumb([("/", "होम", "Home"), (None, "चेकलिस्ट", "Checklist")]))
    body.append('<section class="section">\n  <div class="ncg-container">')
    body.append('    <div class="section__head">\n      <p class="eyebrow">Checklist</p>')
    body.append('      <h1><span class="hi">%s</span><span class="en">%s</span></h1>' % (title_hi, title_en))
    body.append('      <p class="lead-lg"><span class="hi">इसे छापकर या स्क्रीन पर देखकर अपने खातों की जाँच करें। जो ठीक न मिले, उसे उसी दिन ठीक कर लें।</span><span class="en">Print this or read it on screen and go through your own accounts. Fix whatever is not in place the same day.</span></p>')
    body.append('      <p class="form-note"><span class="hi">जो टिक लगाएँ वे सिर्फ़ इस पेज पर रहते हैं: कहीं सेव नहीं होते, किसी को नहीं भेजे जाते, और पेज दोबारा खोलने पर मिट जाते हैं।</span><span class="en">The ticks stay on this page only: nothing is saved, nothing is sent anywhere, and they clear when the page is reloaded.</span></p>')
    body.append("    </div>")
    body.append('    <div class="checklist" id="checklist">')
    for sec in CHECKLIST:
        items = []
        for hi, en in sec["items"]:
            items.append('          <li><label class="check">'
                         '<input type="checkbox">'
                         '<span class="check__box" aria-hidden="true"></span>'
                         '<span class="check__text"><span class="hi">%s</span><span class="en">%s</span></span>'
                         '</label></li>' % (hi, en))
        body.append('      <section class="ncg-card checklist__sec">\n'
                    '        <h2><span class="hi">%s</span><span class="en">%s</span></h2>\n'
                    '        <ul class="checklist__list">\n%s\n        </ul>\n'
                    '      </section>' % (sec["hi"], sec["en"], "\n".join(items)))
    body.append("    </div>")
    body.append('''    <p class="stack-gap">
      <button class="ncg-btn ncg-btn--secondary" type="button" data-print><span class="hi">छापें</span><span class="en">Print</span></button>
      <a class="ncg-btn ncg-btn--ghost" href="/if-scammed/"><span class="hi">ठगी हो जाए तो क्या करें</span><span class="en">If a fraud happens</span></a>
    </p>''')
    body.append("  </div>\n</section>")
    return (head(title_hi, title_en, desc, path, "/checklist/", extra_head=JS_UI)
            + "\n".join(body) + footer(INTERACTIVE_JS))




def profile_page():
    path = "/profile/"
    title_hi = "हरिओम, संस्थापक"
    title_en = "Hariom, founder"
    desc = "हरिओम: निश्चय साइबर गार्जियन्स के संस्थापक। NCG जुलाई 2024 में शुरू हुआ। पहचान, काम और LinkedIn, Instagram व GitHub के लिंक।"
    body = []
    body.append(breadcrumb([("/", "होम", "Home"), (None, "हरिओम", "Hariom")]))
    body.append('<section class="section">\n  <div class="ncg-container">')
    body.append('''    <div class="profile">
      <div class="profile__photo">
        <img src="/assets/img/hariom-800.jpg" width="800" height="800" alt="हरिओम — Hariom, founder of Nischaya Cyber Guardians">
      </div>
      <div class="profile__text">
        <p class="eyebrow">Profile</p>
        <h1>Hariom</h1>
        <p class="profile__role"><span class="hi">संस्थापक, निश्चय साइबर गार्जियन्स</span><span class="en">Founder, Nischaya Cyber Guardians</span></p>
        <p><span class="hi">निश्चय साइबर गार्जियन्स (NCG) जुलाई 2024 में शुरू हुआ, और इसे हरिओम चलाते हैं। यह एक मुफ़्त जागरूकता पहल है: साइबर ठगियाँ आसान भाषा में समझाना, और ठगी हो जाने पर आधिकारिक शिकायत तक का सही रास्ता बताना।</span><span class="en">Nischaya Cyber Guardians (NCG) started in July 2024 and is run by Hariom. It is a free awareness initiative: scams explained in plain language, and the right route to an official complaint if a fraud has already happened.</span></p>
        <p><span class="hi">यहाँ के पेज वह खुद लिखते और जाँचते हैं: हर नंबर और नियम आधिकारिक साइट पर देखकर, और हर पेज पर जाँच की तारीख के साथ। कोई गलती दिखे तो सुधारते भी हैं।</span><span class="en">He writes and checks the pages here himself, confirming each number and rule on the official site and putting a checked date on every page. When a mistake is pointed out, he corrects it.</span></p>
        <ul class="profile__links">
          <li><a class="ncg-btn ncg-btn--secondary" href="https://www.linkedin.com/in/hariom-mishra-7a09a0447" target="_blank" rel="noopener noreferrer">LinkedIn</a></li>
          <li><a class="ncg-btn ncg-btn--secondary" href="https://www.instagram.com/hariom_ietg/" target="_blank" rel="noopener noreferrer">Instagram</a></li>
          <li><a class="ncg-btn ncg-btn--secondary" href="https://github.com/cybernischaya" target="_blank" rel="noopener noreferrer">GitHub</a></li>
        </ul>
      </div>
    </div>''')
    body.append("  </div>\n</section>")
    person = '''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Person","name":"Hariom","jobTitle":"Founder","url":"https://cybernischaya.github.io/profile/","image":"https://cybernischaya.github.io/assets/img/hariom-800.jpg","worksFor":{"@type":"Organization","name":"Nischaya Cyber Guardians","url":"https://cybernischaya.github.io/"},"sameAs":["https://www.linkedin.com/in/hariom-mishra-7a09a0447","https://www.instagram.com/hariom_ietg/","https://github.com/cybernischaya"]}
</script>\n'''
    return (head(title_hi, title_en, desc, path, "/profile/", jsonld=person)
            + "\n".join(body) + footer())


def privacy_page():
    path = "/privacy/"
    title_hi = "निजता और अस्वीकरण"
    title_en = "Privacy and disclaimer"
    desc = "यह साइट क्या सेव करती है और क्या नहीं, संपर्क फ़ॉर्म क्या जमा करता है, सारथी से बात करने पर क्या होता है, और NCG क्या नहीं है।"
    body = []
    body.append(breadcrumb([("/", "होम", "Home"), (None, "निजता और अस्वीकरण", "Privacy and disclaimer")]))
    body.append('<section class="section">\n  <div class="ncg-container">')
    body.append('    <div class="section__head">\n      <p class="eyebrow">Privacy</p>')
    body.append('      <h1><span class="hi">%s</span><span class="en">%s</span></h1>' % (title_hi, title_en))
    body.append('      <p class="lead-lg"><span class="hi">यह पेज बताता है कि साइट क्या सेव करती है और क्या नहीं। इसे आख़िरी बार 16 दिसंबर 2026 को लिखा गया था।</span><span class="en">This page says what the site saves and what it does not. It was last written on 16 December 2026.</span></p>')
    body.append("    </div>")
    body.append('    <div class="stack">')

    body.append('''      <section class="ncg-card">
        <h2><span class="hi">साइट क्या सेव करती है</span><span class="en">What the site saves</span></h2>
        <ul class="ticklist">
          <li><span class="hi">कोई खाता नहीं बनता, कोई लॉगिन नहीं है।</span><span class="en">No account is created and there is no login.</span></li>
          <li><span class="hi">कोई विज्ञापन, ट्रैकिंग या एनालिटिक्स नहीं है।</span><span class="en">No advertising, tracking or analytics.</span></li>
          <li><span class="hi">कोई कुकी नहीं सेट होती।</span><span class="en">No cookies are set.</span></li>
          <li><span class="hi">सिर्फ़ एक चीज़ ब्राउज़र में रखी जाती है: आपकी भाषा की पसंद (हिंदी या English), ताकि अगली बार वही भाषा खुले। इसे ब्राउज़र की सेटिंग से कभी भी मिटाया जा सकता है।</span><span class="en">Only one thing is kept in your browser: your language choice (Hindi or English), so the same one opens next time. It can be cleared from your browser settings at any time.</span></li>
        </ul>
      </section>''')

    body.append('''      <section class="ncg-card">
        <h2><span class="hi">सारथी से बात करने पर</span><span class="en">When you talk to Sarthi</span></h2>
        <p><span class="hi">सारथी इस साइट का सहायक है, जो हर पेज के कोने में गोल बटन से खुलता है। आप जो लिखते हैं, वह जवाब पाने के लिए सहायक सेवा को भेजा जाता है। यह साइट का वह हिस्सा है जहाँ आपका लिखा हुआ ब्राउज़र से बाहर जाता है।</span><span class="en">Sarthi is this site's assistant and opens from the round button in the corner of every page. What you type is sent to the assistant service to get an answer. This is the one part of the site where something you write leaves your browser.</span></p>
        <p><span class="hi">इस साइट के पेज उस बातचीत की कॉपी नहीं रखते। सहायक सेवा की अपनी नीति हो सकती है, इसलिए वहाँ OTP, PIN, पासवर्ड, कार्ड नंबर या कोई पहचान संख्या कभी न लिखें। ऐसी कोई बात किसी भी सहायक से न कहें।</span><span class="en">The pages of this site keep no copy of that conversation. The assistant service may have its own policy, so never type an OTP, PIN, password, card number or any ID number there. Do not tell any assistant that kind of thing.</span></p>
        <p><span class="hi">सारथी एक सहायक है, आधिकारिक हेल्पलाइन नहीं। पैसा कट गया हो तो पहले <a href="tel:1930">1930</a> पर कॉल करें और अपने बैंक को बताएँ।</span><span class="en">Sarthi is an assistant, not an official helpline. If money has been taken, call <a href="tel:1930">1930</a> first and tell your bank.</span></p>
      </section>''')

    body.append('''      <section class="ncg-card">
        <h2><span class="hi">क्विज़, अभ्यास और चेकलिस्ट</span><span class="en">Quiz, practice and checklist</span></h2>
        <p><span class="hi">क्विज़ के जवाब, अभ्यास के निशान और चेकलिस्ट के टिक सिर्फ़ आपके ब्राउज़र में उसी पल रहते हैं। वे कहीं भेजे नहीं जाते, सेव नहीं होते, और पेज बंद करने पर मिट जाते हैं। कहीं कोई नाम, ईमेल या फ़ोन नंबर नहीं माँगा जाता।</span><span class="en">Quiz answers, practice marks and checklist ticks live only in your browser at that moment. They are not sent anywhere, not saved, and they clear when you close the page. No name, email or phone number is asked for anywhere.</span></p>
      </section>''')

    body.append('''      <section class="ncg-card">
        <h2><span class="hi">संपर्क फ़ॉर्म क्या जमा करता है</span><span class="en">What the contact form collects</span></h2>
        <p><span class="hi">होम पेज पर छोटा फ़ॉर्म है। वह सिर्फ़ यह जमा करता है: आपका नाम, ईमेल या फ़ोन में से जो आप भरें (दोनों में से कम से कम एक, ताकि जवाब भेजा जा सके), और आपका मैसेज। इसके अलावा कुछ नहीं माँगा जाता।</span><span class="en">The home page has a short form. It collects only this: your name, whichever of email or phone you fill in (at least one of the two, so a reply can be sent), and your message. Nothing else is asked for.</span></p>
        <p><span class="hi">मैसेज Web3Forms नाम की सेवा से होकर जाता है, जो उसे प्रोसेस करके cybernischaya@gmail.com पर पहुँचाता है। वह सेवा जमा किए मैसेज अपने पास कुछ समय रखती है (उसकी नीति में तीन साल तक लिखा है) और उसकी अपनी <a href="https://web3forms.com/privacy" target="_blank" rel="noopener noreferrer">privacy policy</a> है। NCG एक व्यक्ति चलाता है, इसलिए जवाब में समय लग सकता है।</span><span class="en">The message travels through a service called Web3Forms, which processes it and passes it to cybernischaya@gmail.com. That service keeps stored messages for a period (its policy says up to three years) and has its own <a href="https://web3forms.com/privacy" target="_blank" rel="noopener noreferrer">privacy policy</a>. NCG is one person, so a reply can take time.</span></p>
        <p><span class="hi">फ़ॉर्म में OTP, PIN, पासवर्ड, कार्ड नंबर या कोई पहचान संख्या कभी न लिखें। ज़रूरत हो तो सिर्फ़ यह बताएँ कि किस तरह की ठगी हुई, बिना निजी नंबर के।</span><span class="en">Never put an OTP, PIN, password, card number or any ID number in the form. If you need to describe what happened, say what kind of fraud it was without personal numbers.</span></p>
      </section>
      <section class="ncg-card">
        <h2><span class="hi">दूसरे रास्ते</span><span class="en">Other routes</span></h2>
        <ul class="ticklist">
          <li><span class="hi">सवाल पूछने के लिए सारथी इस्तेमाल करें।</span><span class="en">Use Sarthi for questions.</span></li>
          <li><span class="hi">किसी पेज में गलती दिखे तो <a href="https://github.com/cybernischaya/cybernischaya.github.io/issues" target="_blank" rel="noopener noreferrer">सार्वजनिक repository के issues</a> पर लिखें। वहाँ लिखी बात मालिक तक पहुँचती है।</span><span class="en">If a page has a mistake, write it on the <a href="https://github.com/cybernischaya/cybernischaya.github.io/issues" target="_blank" rel="noopener noreferrer">public repository's issues</a>. What is written there reaches the owner.</span></li>
        </ul>
      </section>''')

    body.append('''      <section class="ncg-card">
        <h2><span class="hi">पुराना पेज /preset-1/</span><span class="en">The old /preset-1/ page</span></h2>
        <p><span class="hi">साइट पर एक पुराना पेज <code>/preset-1/</code> भी मौजूद है, जो इस नए डिज़ाइन से अलग है। उस पेज पर Cloudflare Web Analytics लगा हुआ है, जो बिना कुकी के बुनियादी आँकड़े (कौन-सा पेज खुला, कहाँ से आया) दर्ज करता है। बाकी पेजों पर कोई एनालिटिक्स नहीं है।</span><span class="en">The site also still carries an older page at <code>/preset-1/</code>, separate from this design. That one page runs Cloudflare Web Analytics, which records basic figures (which page opened, roughly where from) without cookies. No other page has any analytics.</span></p>
      </section>
      <section class="ncg-card">
        <h2><span class="hi">बाहरी लिंक और दूसरी साइटें</span><span class="en">External links and other sites</span></h2>
        <p><span class="hi">इस साइट से खुलने वाले सरकारी और दूसरे लिंक उनकी अपनी वेबसाइटों पर ले जाते हैं। वहाँ कौन-सी जानकारी ली जाती है, यह उनकी नीति पर है, NCG के हाथ में नहीं। पता (domain) खुद देखें।</span><span class="en">The government and other links here open their own websites. What those sites collect is up to their own policies, not NCG's. Check the domain yourself.</span></p>
      </section>''')

    body.append('''      <section class="ncg-card">
        <h2><span class="hi">अस्वीकरण</span><span class="en">Disclaimer</span></h2>
        <ul class="neverlist">
          <li><span class="hi"><strong>NCG सरकारी संस्था नहीं है।</strong> यह किसी विभाग, पुलिस, बैंक, नियामक या आधिकारिक शिकायत पोर्टल से जुड़ा नहीं है और कोई शिकायत दर्ज नहीं करता।</span><span class="en"><strong>NCG is not a government body.</strong> It is not connected to any department, police unit, bank, regulator or official complaint portal, and it files no complaints.</span></li>
          <li><span class="hi">यहाँ दी जानकारी सिर्फ़ जागरूकता के लिए है, कानूनी या पेशेवर सलाह नहीं।</span><span class="en">The information here is for awareness only and is not legal or professional advice.</span></li>
          <li><span class="hi">शिकायत करने से पैसा वापस मिलने की गारंटी नहीं होती।</span><span class="en">Reporting does not guarantee that money comes back.</span></li>
          <li><span class="hi">नंबर और नियम बदलते रहते हैं, इसलिए हर पेज पर आख़िरी जाँच की तारीख दी जाती है और शिकायत से पहले आधिकारिक साइट देखने को कहा जाता है।</span><span class="en">Numbers and rules change, so every page carries a last-checked date and asks you to confirm on the official site before you act.</span></li>
        </ul>
      </section>''')
    body.append("    </div>")
    body.append("  </div>\n</section>")
    return (head(title_hi, title_en, desc, path, "/privacy/")
            + "\n".join(body) + footer())


def sitemap():
    urls = [("/", "2026-12-16"), ("/scams/", "2026-12-16"), ("/if-scammed/", "2026-12-16"),
            ("/about/", "2026-12-16"), ("/help/", "2026-12-16"), ("/quiz/", "2026-12-16"),
            ("/practice/", "2026-12-16"), ("/checklist/", "2026-12-16"),
            ("/privacy/", "2026-12-16"), ("/profile/", "2026-12-16")]
    for s in SCAMS:
        urls.append(("/scams/%s/" % s["slug"], "2026-12-16"))
    rows = "\n".join(
        "  <url>\n    <loc>%s%s</loc>\n    <lastmod>%s</lastmod>\n  </url>" % (SITE, u, d)
        for u, d in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n' % rows)


def stamp_index():
    """Put the same content-hash query on the asset links in index.html.

    index.html is maintained by hand, so this step keeps its cache-busting
    generated rather than hand-edited. Idempotent: the pattern matches an
    existing ?v=... and replaces it with the current hash.
    """
    path = os.path.join(ROOT, "index.html")
    with open(path, encoding="utf-8") as fh:
        html = fh.read()
    for rel in ("assets/tokens.css", "assets/base.css", "assets/components.css",
                "assets/site.js", "assets/interactive.js", "parth.js"):
        d, name = os.path.split(rel)
        stem, ext = os.path.splitext(name)
        pattern = ((re.escape("/" + d + "/") if d else "/") + re.escape(stem)
                   + r"(?:\.[0-9a-f]{8})?" + re.escape(ext) + r"(?:\?v=[0-9a-f]+)?")
        html = re.sub(pattern, asset_url(rel), html)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(html)


def main():
    for s in SCAMS:
        write("scams/%s/index.html" % s["slug"], scam_page(s))
    write("scams/index.html", scams_index())
    write("if-scammed/index.html", if_scammed())
    write("about/index.html", about())
    write("help/index.html", help_page())
    write("quiz/index.html", quiz_page())
    write("practice/index.html", practice_page())
    write("checklist/index.html", checklist_page())
    write("privacy/index.html", privacy_page())
    write("profile/index.html", profile_page())
    write("sitemap.xml", sitemap())
    stamp_index()
    prune_assets()


if __name__ == "__main__":
    main()
