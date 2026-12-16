# -*- coding: utf-8 -*-
"""Build a 404 page for GitHub Pages. Run from the repo root after build_pages."""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_pages as B  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

body = []
body.append(B.breadcrumb([("/", "होम", "Home"), (None, "पेज नहीं मिला", "Page not found")]))
body.append('<section class="section">\n  <div class="ncg-container">')
body.append('    <div class="section__head">\n      <p class="eyebrow">404</p>')
body.append('      <h1><span class="hi">यह पेज नहीं मिला</span><span class="en">This page was not found</span></h1>')
body.append('      <p class="lead-lg"><span class="hi">जिस पता पर आप आए हैं, वह इस साइट पर नहीं है। नीचे से आगे बढ़ें: ज़्यादातर लोग ठगी के पेज या आधिकारिक नंबर ढूँढते हुए यहाँ पहुँचते हैं।</span><span class="en">The address you came from is not on this site. Carry on from here: most people who land here were looking for a scam page or an official number.</span></p>')
body.append('      <p class="form-note"><span class="hi">अगर किसी पेज का पुराना लिंक टूटा है, तो <a href="https://github.com/cybernischaya/cybernischaya.github.io/issues" target="_blank" rel="noopener noreferrer">issues</a> पर बताएँ।</span><span class="en">If an old link to a page is broken, tell us on <a href="https://github.com/cybernischaya/cybernischaya.github.io/issues" target="_blank" rel="noopener noreferrer">issues</a>.</span></p>')
body.append("    </div>")
body.append('    <div class="card-grid">')
for href, hi, en in [("/", "मुख्य पेज", "Home"), ("/scams/", "साइबर ठगी के प्रकार", "Scam types"),
                     ("/if-scammed/", "ठगी हो गई तो", "If you are scammed"),
                     ("/help/", "आधिकारिक नंबर और पोर्टल", "Official numbers and portals"),
                     ("/quiz/", "क्विज़", "Quiz"), ("/checklist/", "सुरक्षा चेकलिस्ट", "Safety checklist")]:
    body.append('      <article class="ncg-card"><h2 class="scam-card__title"><a href="%s">'
                '<span class="hi">%s</span><span class="en">%s</span></a></h2></article>' % (href, hi, en))
body.append("    </div>")
body.append('    <div class="urgent urgent--compact stack-gap">'
            '<p><span class="hi"><strong>पैसा कट गया है?</strong> पहले <a href="tel:1930">1930</a> पर कॉल करें और अपने बैंक को बताएँ।</span>'
            '<span class="en"><strong>Money already gone?</strong> Call <a href="tel:1930">1930</a> first and tell your bank.</span></p></div>')
body.append("  </div>\n</section>")

html = (B.head("यह पेज नहीं मिला", "This page was not found",
               "यह पता इस साइट पर नहीं है। मुख्य पेज, ठगी के पेज, आधिकारिक नंबर और क्विज़ के लिंक यहाँ हैं।",
               "/404.html", "") + "\n".join(body) + B.footer())
# a 404 must not be indexed and must not claim a canonical URL
html = re.sub(r'<link rel="canonical"[^>]*>\n', '', html)
html = re.sub(r'<meta property="og:url"[^>]*>\n', '', html)
html = html.replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"', 1)
open(os.path.join(ROOT, '404.html'), 'w', encoding='utf-8').write(html)
print('wrote 404.html', len(html))
