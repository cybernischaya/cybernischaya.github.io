# -*- coding: utf-8 -*-
"""Build the NCG multi-page site from one shell plus the content in content.py.

Run from the repository root:  python3 _tools/build_pages.py
It writes scams/index.html, scams/<slug>/index.html, if-scammed/index.html and
about/index.html. It does not touch index.html, which is maintained by hand.

_tools/ starts with an underscore, so GitHub Pages' Jekyll build leaves it out
of the published site.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import SCAMS, LAST_REVIEWED_HI, LAST_REVIEWED_EN  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://cybernischaya.github.io"

NAV = [
    ("/", "होम", "Home"),
    ("/scams/", "सुरक्षा सीखें", "Learn safety"),
    ("/if-scammed/", "ठगी हो गई", "If scammed"),
    ("/help/", "आधिकारिक मदद", "Official help"),
    ("/about/", "NCG के बारे में", "About"),
    ("/#contact", "संपर्क", "Contact"),
]

SHIELD = """      <svg class="brand__mark" viewBox="0 0 64 64" fill="none" aria-hidden="true">
        <rect width="64" height="64" rx="14" fill="#0B1428"/>
        <path d="M32 12l14 6v12c0 10-6 17-14 22-8-5-14-12-14-22V18z" stroke="#21D4FD" stroke-width="3.5" stroke-linejoin="round"/>
        <path d="M24.5 31.5l5.2 5.2 9.8-10.4" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
      </svg>"""

PHONE_ICON = """<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6A19.79 19.79 0 0 1 2.12 4.18 2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.9.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/></svg>"""


def esc(text):
    return (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def head(title_hi, title_en, desc, path, active):
    url = SITE + path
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
<title>%(title_hi)s | Nischaya Cyber Guardians</title>
<meta name="description" content="%(desc)s">
<meta name="theme-color" content="#0B1428">
<meta name="color-scheme" content="light">
<link rel="canonical" href="%(url)s">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Nischaya Cyber Guardians">
<meta property="og:title" content="%(title_hi)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(url)s">
<meta property="og:locale" content="hi_IN">
<meta property="og:locale:alternate" content="en_IN">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="%(title_hi)s">
<meta name="twitter:description" content="%(desc)s">
<link rel="icon" href="data:image/svg+xml,%%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%%3E%%3Crect width='64' height='64' rx='12' fill='%%230B1428'/%%3E%%3Cpath d='M32 12l14 6v12c0 10-6 17-14 22-8-5-14-12-14-22V18z' fill='none' stroke='%%2321D4FD' stroke-width='4'/%%3E%%3C/svg%%3E">
<link rel="stylesheet" href="/assets/tokens.css">
<link rel="stylesheet" href="/assets/base.css">
<link rel="stylesheet" href="/assets/components.css">
</head>
<body class="ncg-ui" id="top">

<a class="ncg-skip" href="#main">मुख्य सामग्री पर जाएँ / Skip to content</a>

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

    <nav class="site-nav" id="site-nav" aria-label="Main">
      <ul class="site-nav__list">
%(nav)s
      </ul>
      <div class="lang" role="group" aria-label="Language / भाषा">
        <button class="lang__btn" type="button" data-lang="hi" aria-pressed="true" lang="hi">हिंदी</button>
        <button class="lang__btn" type="button" data-lang="en" aria-pressed="false" lang="en">English</button>
      </div>
    </nav>
  </div>
</header>

<main id="main">
""" % dict(title_hi=esc(title_hi), desc=esc(desc), url=url, nav="\n".join(nav_items),
           shield=SHIELD)


def breadcrumb(trail):
    parts = []
    for i, (href, hi, en) in enumerate(trail):
        label = '<span class="hi">%s</span><span class="en">%s</span>' % (hi, en)
        if href:
            parts.append('<li><a href="%s">%s</a></li>' % (href, label))
        else:
            parts.append('<li aria-current="page">%s</li>' % label)
    return ('<nav class="crumbs" aria-label="Breadcrumb"><div class="ncg-container">'
            '<ol>%s</ol></div></nav>' % "".join(parts))


def footer():
    return """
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
          <li><a href="/#contact"><span class="hi">संपर्क</span><span class="en">Contact</span></a></li>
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

<div class="callbar" aria-label="Quick help">
  <a class="ncg-btn ncg-btn--danger" href="tel:1930"><span class="hi">1930</span><span class="en">1930</span></a>
  <a class="ncg-btn ncg-btn--secondary" href="https://cybercrime.gov.in/" target="_blank" rel="noopener noreferrer"><span class="hi">शिकायत</span><span class="en">Complaint</span></a>
</div>

<script src="/assets/site.js" defer></script>
<script src="/parth.js?v=1" defer></script>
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
    desc = "आम साइबर ठगियाँ: UPI/OTP, नकली लिंक, नकली नौकरी, लोन ऐप, डिजिटल अरेस्ट और अन्य। पहचानें और बचें।"
    body = []
    body.append(breadcrumb([("/", "होम", "Home"), (None, "साइबर ठगी के प्रकार", "Scam types")]))
    body.append('<section class="section">\n  <div class="ncg-container">')
    body.append('    <div class="section__head">\n      <p class="eyebrow">Learn safety</p>')
    body.append('      <h1><span class="hi">%s</span><span class="en">%s</span></h1>' % (title_hi, title_en))
    body.append('      <p class="lead-lg"><span class="hi">हर ठगी एक ही चीज़ माँगती है: OTP, PIN, पैसे भेजना, या फ़ोन में रिमोट एक्सेस। जहाँ यह माँगा जाए, वहीं रुक जाएँ। नीचे हर ठगी का अलग पेज है: पहचान, बचाव और ठगी हो जाने पर क्या करें।</span><span class="en">Almost every scam wants one of four things: an OTP, a PIN, money sent to someone, or remote access to your phone. Stop the moment you are asked. Each scam below has its own page: the warning signs, how to stay out of it, and what to do if it already happened.</span></p>')
    body.append("    </div>")
    body.append('    <div class="card-grid">')
    for s in SCAMS:
        body.append('      <article class="ncg-card scam-card">\n'
                    '        <h2 class="scam-card__title"><a href="/scams/%s/"><span class="hi">%s</span><span class="en">%s</span></a></h2>\n'
                    '        <p class="scam-card__what"><span class="hi">%s</span><span class="en">%s</span></p>\n'
                    '      </article>'
                    % (s["slug"], s["hi_title"], s["en_title"],
                       s["hi_lead"].split("।")[0] + "।", s["en_lead"].split(".")[0] + "."))
    body.append("    </div>")
    body.append('    <p class="stack-gap"><a class="ncg-btn" href="/if-scammed/"><span class="hi">ठगी हो गई है? ज़रूरी कदम</span><span class="en">Already scammed? The steps to take</span></a></p>')
    body.append("  </div>\n</section>")
    return head(title_hi, title_en, desc, path, "/scams/") + "\n".join(body) + footer()


def if_scammed():
    path = "/if-scammed/"
    title_hi = "ठगी हो गई? यह करें, इसी क्रम में"
    title_en = "Scammed? Do this, in this order"
    desc = "पैसा कट गया, OTP बता दिया, अकाउंट हैक हो गया या कोई धमका रहा है: सही क्रम में क्या करें।"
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
         "बैंक की ज़िम्मेदारी तय नियमों पर चलती है: 3 कार्य दिवस के अंदर शिकायत पर आपकी ज़िम्मेदारी शून्य, 4 से 7 दिन में सीमित, और 7 दिन के बाद बैंक की अपनी नीति। पूरा ब्यौरा होम पेज पर है।",
         "Know your rights (RBI rules)",
         "Bank liability follows fixed rules: report within 3 working days and your liability is zero, within 4 to 7 days it is capped, and after 7 days the bank's own policy applies. The full detail is on the home page."),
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
    desc = "निश्चय साइबर गार्जियन्स: एक स्वतंत्र साइबर सुरक्षा जागरूकता पहल। NCG क्या करता है और क्या नहीं।"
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


def sitemap():
    urls = [("/", "2026-12-16"), ("/scams/", "2026-12-16"), ("/if-scammed/", "2026-12-16"),
            ("/about/", "2026-12-16"), ("/help/", "2026-12-16")]
    for s in SCAMS:
        urls.append(("/scams/%s/" % s["slug"], "2026-12-16"))
    rows = "\n".join(
        "  <url>\n    <loc>%s%s</loc>\n    <lastmod>%s</lastmod>\n  </url>" % (SITE, u, d)
        for u, d in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n' % rows)


def main():
    for s in SCAMS:
        write("scams/%s/index.html" % s["slug"], scam_page(s))
    write("scams/index.html", scams_index())
    write("if-scammed/index.html", if_scammed())
    write("about/index.html", about())
    write("help/index.html", help_page())
    write("sitemap.xml", sitemap())


if __name__ == "__main__":
    main()
