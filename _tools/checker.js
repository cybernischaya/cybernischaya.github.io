/* ==========================================================================
   NCG website checker  ·  page /checker/
   Looks at a link from the outside only: the URL itself, the domain's own
   registration record (RDAP, fetched by the visitor's browser straight from
   the registry) and the patterns Indian scam links share.
   Nothing is sent to NCG and nothing is stored on the site. The only network
   call goes from the visitor's browser to the registry that holds the domain.
   The score is indicative, never a verdict. That wording is repeated in the
   page and in the site's terms (/privacy/).
   ========================================================================== */
(function () {
  'use strict';

  /* --- Reference data ---------------------------------------------------- */

  /* Two-label public suffixes used in India and elsewhere. Without this list
     "sbi.co.in" would be read as the domain "co.in". */
  var MULTI_SUFFIX = (
    'co.in net.in org.in firm.in gen.in ind.in ac.in edu.in gov.in nic.in res.in ' +
    'co.uk org.uk ac.uk gov.uk ltd.uk plc.uk me.uk com.au net.au org.au edu.au gov.au ' +
    'co.jp ne.jp or.jp com.br com.mx com.ar com.co com.pe com.ve com.ec com.uy com.py ' +
    'co.za com.ng com.ke com.gh com.eg com.ma co.il com.sa com.ae com.qa com.kw com.bh com.om ' +
    'com.sg com.my co.id com.ph com.vn co.th com.hk com.tw com.cn com.pk com.bd com.np com.lk ' +
    'com.tr com.ua com.pl co.nz com.ru'
  ).split(' ');

  /* RDAP base per suffix. Only registries that answer with CORS headers are
     listed; every one of these was checked. A suffix that is not here simply
     gets "age unknown" instead of a guess. */
  var RDAP = {
    'com': 'https://rdap.verisign.com/com/v1/', 'net': 'https://rdap.verisign.com/net/v1/',
    'in': 'https://rdap.nixiregistry.in/rdap/', 'co.in': 'https://rdap.nixiregistry.in/rdap/',
    'net.in': 'https://rdap.nixiregistry.in/rdap/', 'org.in': 'https://rdap.nixiregistry.in/rdap/',
    'firm.in': 'https://rdap.nixiregistry.in/rdap/', 'gen.in': 'https://rdap.nixiregistry.in/rdap/',
    'ind.in': 'https://rdap.nixiregistry.in/rdap/', 'ac.in': 'https://rdap.nixiregistry.in/rdap/',
    'edu.in': 'https://rdap.nixiregistry.in/rdap/', 'gov.in': 'https://rdap.nixiregistry.in/rdap/',
    'nic.in': 'https://rdap.nixiregistry.in/rdap/', 'res.in': 'https://rdap.nixiregistry.in/rdap/',
    'org': 'https://rdap.publicinterestregistry.org/rdap/',
    'info': 'https://rdap.identitydigital.services/rdap/', 'pro': 'https://rdap.identitydigital.services/rdap/',
    'asia': 'https://rdap.identitydigital.services/rdap/', 'digital': 'https://rdap.identitydigital.services/rdap/',
    'live': 'https://rdap.identitydigital.services/rdap/', 'support': 'https://rdap.identitydigital.services/rdap/',
    'email': 'https://rdap.identitydigital.services/rdap/', 'boutique': 'https://rdap.identitydigital.services/rdap/',
    'travel': 'https://rdap.identitydigital.services/rdap/',
    'xyz': 'https://rdap.centralnic.com/xyz/', 'icu': 'https://rdap.centralnic.com/icu/',
    'sbs': 'https://rdap.centralnic.com/sbs/', 'cfd': 'https://rdap.centralnic.com/cfd/',
    'monster': 'https://rdap.centralnic.com/monster/', 'quest': 'https://rdap.centralnic.com/quest/',
    'top': 'https://rdap.zdnsgtld.com/top/',
    'online': 'https://rdap.radix.host/rdap/', 'site': 'https://rdap.radix.host/rdap/',
    'store': 'https://rdap.radix.host/rdap/', 'space': 'https://rdap.radix.host/rdap/',
    'website': 'https://rdap.radix.host/rdap/', 'press': 'https://rdap.radix.host/rdap/',
    'host': 'https://rdap.radix.host/rdap/', 'fun': 'https://rdap.radix.host/rdap/',
    'shop': 'https://rdap.gmoregistry.net/rdap/',
    'club': 'https://rdap.nic.club/', 'biz': 'https://rdap.nic.biz/',
    'vip': 'https://rdap.nic.vip/', 'win': 'https://rdap.nic.win/',
    'work': 'https://rdap.nic.work/', 'loan': 'https://rdap.nic.loan/', 'bid': 'https://rdap.nic.bid/',
    'buzz': 'https://rdap.nic.buzz/',
    'click': 'https://rdap.registry.click/rdap/', 'cloud': 'https://rdap.registry.cloud/rdap/',
    'rest': 'https://rdap.registry.bar/rdap/',
    'link': 'https://rdap.uniregistry.net/rdap/',
    'uk': 'https://rdap.nominet.uk/uk/',
    'app': 'https://pubapi.registry.google/rdap/', 'dev': 'https://pubapi.registry.google/rdap/',
    'ca': 'https://rdap.ca.fury.ca/rdap/', 'au': 'https://rdap.cctld.au/rdap/',
    'sg': 'https://rdap.sgnic.sg/rdap/'
  };

  /* Suffixes that are cheap to register and are over-represented in scam
     campaigns. Points, not verdicts: a .xyz can be perfectly honest. */
  var TLD_RISK = {
    'xyz': 12, 'top': 12, 'icu': 12, 'cfd': 12, 'sbs': 12, 'buzz': 10, 'monster': 12,
    'quest': 10, 'rest': 10, 'click': 10, 'link': 8, 'win': 10, 'bid': 10, 'loan': 10,
    'vip': 10, 'work': 8, 'live': 6, 'fun': 8, 'space': 8, 'website': 8, 'press': 8,
    'host': 8, 'support': 8, 'shop': 5, 'store': 5, 'online': 5, 'site': 5, 'club': 5,
    'info': 5, 'biz': 5, 'pro': 4, 'cloud': 4, 'in.net': 10
  };

  /* Official domains for the brands Indian scam links impersonate most.
     A link whose domain is on this list gets a clean "official" finding. */
  var OFFICIAL = {
    'sbi.co.in': 'SBI', 'onlinesbi.sbi': 'SBI', 'sbiyono.sbi': 'SBI YONO', 'sbicard.com': 'SBI Card',
    'hdfcbank.com': 'HDFC Bank', 'hdfcsec.com': 'HDFC Securities', 'hdfclife.com': 'HDFC Life',
    'icicibank.com': 'ICICI Bank', 'icicidirect.com': 'ICICI Direct',
    'icicilombard.com': 'ICICI Lombard', 'iciciprulife.com': 'ICICI Prudential',
    'sbimf.com': 'SBI Mutual Fund', 'kotaksecurities.com': 'Kotak Securities',
    'axisbank.com': 'Axis Bank', 'kotak.com': 'Kotak', 'pnbindia.in': 'PNB', 'bankofbaroda.in': 'Bank of Baroda',
    'canarabank.com': 'Canara Bank', 'unionbankofindia.co.in': 'Union Bank', 'idfcfirstbank.com': 'IDFC First',
    'indusind.com': 'IndusInd', 'yesbank.in': 'Yes Bank', 'rbi.org.in': 'RBI', 'npci.org.in': 'NPCI',
    'irctc.co.in': 'IRCTC', 'indianrail.gov.in': 'Indian Railways', 'uidai.gov.in': 'UIDAI',
    'digilocker.gov.in': 'DigiLocker', 'incometax.gov.in': 'Income Tax', 'gst.gov.in': 'GST',
    'epfindia.gov.in': 'EPFO', 'pmkisan.gov.in': 'PM-Kisan', 'nsp.gov.in': 'NSP',
    'passportindia.gov.in': 'Passport Seva', 'cybercrime.gov.in': 'Cybercrime portal',
    'umang.gov.in': 'UMANG', 'india.gov.in': 'India.gov.in', 'mca.gov.in': 'MCA',
    'sebi.gov.in': 'SEBI', 'npscra.nsdl.co.in': 'NPS',
    'sancharsaathi.gov.in': 'Sanchar Saathi', 'indiapost.gov.in': 'India Post',
    'paytm.com': 'Paytm', 'phonepe.com': 'PhonePe', 'googlepay.com': 'Google Pay', 'bhimupi.org.in': 'BHIM',
    'amazon.in': 'Amazon', 'amazon.com': 'Amazon', 'flipkart.com': 'Flipkart', 'myntra.com': 'Myntra',
    'ajio.com': 'AJIO', 'nykaa.com': 'Nykaa', 'meesho.com': 'Meesho', 'snapdeal.com': 'Snapdeal',
    'swiggy.com': 'Swiggy', 'zomato.com': 'Zomato', 'olacabs.com': 'Ola', 'uber.com': 'Uber',
    'makemytrip.com': 'MakeMyTrip', 'goibibo.com': 'Goibibo', 'ixigo.com': 'ixigo',
    'redbus.in': 'redBus', 'jiomart.com': 'JioMart', 'jiohotstar.com': 'JioHotstar',
    'tataneu.com': 'Tata Neu', 'amazonpay.in': 'Amazon Pay',
    'netflix.com': 'Netflix', 'hotstar.com': 'Hotstar', 'jiocinema.com': 'JioCinema',
    'whatsapp.com': 'WhatsApp', 'instagram.com': 'Instagram', 'facebook.com': 'Facebook',
    'telegram.org': 'Telegram', 'google.com': 'Google', 'gmail.com': 'Gmail', 'apple.com': 'Apple',
    'microsoft.com': 'Microsoft', 'paypal.com': 'PayPal', 'linkedin.com': 'LinkedIn',
    'youtube.com': 'YouTube', 'x.com': 'X', 'twitter.com': 'X',
    'jio.com': 'Jio', 'airtel.in': 'Airtel', 'vodafoneidea.com': 'Vi', 'bsnl.co.in': 'BSNL',
    'licindia.in': 'LIC', 'cred.club': 'CRED', 'groww.in': 'Groww', 'zerodha.com': 'Zerodha',
    'policybazaar.com': 'PolicyBazaar', 'naukri.com': 'Naukri', 'dmart.in': 'DMart',
    'bigbasket.com': 'BigBasket', 'delhivery.com': 'Delhivery', 'dtdc.in': 'DTDC',
    'bluedart.com': 'Blue Dart', 'ekartlogistics.com': 'Ekart', 'binance.com': 'Binance',
    'byjus.com': 'BYJU\'S', 'unacademy.com': 'Unacademy', 'pw.live': 'Physics Wallah',
    'cybernischaya.github.io': 'NCG (this site)'
  };

  /* Names worth impersonating, checked as whole segments of the host and as
     near-miss spellings of the domain label. */
  var BRANDS = [
    'sbi', 'onlinesbi', 'hdfc', 'icici', 'axisbank', 'kotak', 'pnb', 'bankofbaroda', 'canara',
    'unionbank', 'idfc', 'indusind', 'yesbank', 'rbi', 'npci', 'irctc', 'indianrail', 'uidai',
    'digilocker', 'incometax', 'epfo', 'pmkisan', 'passport', 'cybercrime', 'indiapost',
    'paytm', 'phonepe', 'googlepay', 'gpay', 'bhim', 'amazon', 'flipkart', 'myntra', 'ajio',
    'nykaa', 'meesho', 'snapdeal', 'swiggy', 'zomato', 'ola', 'uber', 'netflix', 'hotstar',
    'whatsapp', 'instagram', 'facebook', 'telegram', 'google', 'gmail', 'apple', 'microsoft',
    'paypal', 'linkedin', 'youtube', 'jio', 'airtel', 'vodafone', 'bsnl', 'lic', 'cred',
    'groww', 'zerodha', 'policybazaar', 'naukri', 'dmart', 'bigbasket', 'delhivery', 'dtdc',
    'bluedart', 'ekart', 'binance', 'byjus', 'unacademy', 'sancharsaathi', 'aadhaar', 'upi',
    'makemytrip', 'goibibo', 'redbus', 'ixigo', 'jiomart', 'umang', 'indiapost', 'sbiyono'
  ];

  /* Government-shaped words. On a non-official domain they are a strong sign
     of impersonation, so they score on their own. */
  var GOV_WORDS = ['gov', 'nic', 'police', 'cbi', 'cybercrime', 'rbi', 'uidai', 'incometax',
    'gst', 'epfo', 'passport', 'digilocker', 'sebi', 'irdai', 'ncrp', 'irctc', 'railway'];

  var STRONG_WORDS = ['otp', 'pin', 'cvv', 'kyc', 'aadhaar', 'adhar', 'refund', 'lottery',
    'prize', 'winner', 'jeeta', 'inaam', 'claim', 'unblock', 'suspend', 'netbanking',
    'reactivate', 'deactivate', 'cashback', 'redeem', 'jackpot', 'tollfree', 'customercare',
    'helpline', 'challan', 'subsidy', 'pension', 'yojana', 'pmkisan', 'scholarship',
    'admitcard', 'verification', 'verifyaccount', 'updatekyc', 'kycupdate', 'bonus',
    'freegift', 'lucky', 'vippin', 'panverify', 'panupdate'];

  var WEAK_WORDS = ['login', 'signin', 'account', 'update', 'verify', 'secure', 'support',
    'tracking', 'parcel', 'delivery', 'courier', 'wallet', 'upi', 'offer', 'discount', 'sale',
    'payment', 'pay', 'order', 'bill'];

  var SHORTENERS = ['bit.ly', 'tinyurl.com', 't.co', 'rb.gy', 'cutt.ly', 'is.gd', 'shorturl.at',
    'bit.do', 'ow.ly', 'buff.ly', 'rebrand.ly', 'tiny.cc', 'adf.ly', 'clck.ru', 's.id', 'v.gd',
    't.ly', 'shorte.st', 'shorturl.gg', 'linktr.ee', 'wa.me', 't.me', 'forms.gle'];

  var FREE_HOSTS = ['github.io', 'blogspot.com', 'blogspot.in', 'wixsite.com', 'weebly.com',
    'netlify.app', 'vercel.app', 'pages.dev', 'web.app', 'firebaseapp.com', 'glitch.me',
    '000webhostapp.com', 'infinityfreeapp.com', 'rf.gd', 'byethost.com', 'herokuapp.com',
    'godaddysites.com', 'myshopify.com', 'tumblr.com', 'wordpress.com', 'weeblysite.com'];

  /* --- Helpers ----------------------------------------------------------- */

  function clamp(n, lo, hi) { return Math.max(lo, Math.min(hi, n)); }

  /* Levenshtein distance, used for near-miss spellings ("paytrn", "sbi-kyc"). */
  function lev(a, b) {
    if (Math.abs(a.length - b.length) > 2) { return 3; }
    var prev = [], cur = [], i, j;
    for (j = 0; j <= b.length; j++) { prev[j] = j; }
    for (i = 1; i <= a.length; i++) {
      cur[0] = i;
      for (j = 1; j <= b.length; j++) {
        cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1,
                          prev[j - 1] + (a.charAt(i - 1) === b.charAt(j - 1) ? 0 : 1));
      }
      prev = cur.slice();
    }
    return prev[b.length];
  }

  /* 0->o, 1->l, 3->e, 5->s, 8->b and friends, so "paytm-0ffer" reads as a
     misspelling of a brand rather than a different word. */
  function foldDigits(s) {
    return s.replace(/0/g, 'o').replace(/1/g, 'l').replace(/3/g, 'e')
            .replace(/4/g, 'a').replace(/5/g, 's').replace(/7/g, 't')
            .replace(/8/g, 'b').replace(/\$/g, 's');
  }

  /* Punycode decoding, so "xn--pypal-4ve" can be shown to the visitor as the
     letters it actually draws. Returns null when the label is malformed. */
  function punyDecode(input) {
    var base = 36, tMin = 1, tMax = 26, skew = 38, initialBias = 72, initialN = 128,
        out = [], i = 0, n = initialN, bias = initialBias, basic = input.lastIndexOf('-'),
        j, index, oldi, w, k, digit, t, code, len, delta, kk;
    if (basic < 0) { basic = 0; }
    for (j = 0; j < basic; j++) {
      if (input.charCodeAt(j) >= 0x80) { return null; }
      out.push(input.charCodeAt(j));
    }
    index = basic > 0 ? basic + 1 : 0;
    while (index < input.length) {
      oldi = i; w = 1;
      for (k = base; ; k += base) {
        if (index >= input.length) { return null; }
        code = input.charCodeAt(index++);
        digit = code >= 48 && code <= 57 ? code - 22
              : code >= 65 && code <= 90 ? code - 65
              : code >= 97 && code <= 122 ? code - 97 : base;
        if (digit >= base) { return null; }
        i += digit * w;
        t = k <= bias ? tMin : (k >= bias + tMax ? tMax : k - bias);
        if (digit < t) { break; }
        w *= base - t;
      }
      len = out.length + 1;
      delta = i - oldi;
      for (kk = 0; delta > ((base - tMin) * tMax) >> 1; kk += base) {
        delta = Math.floor(delta / (base - tMin));
      }
      bias = Math.floor(kk + (base - tMin + 1) * delta / (delta + skew));
      n += Math.floor(i / len);
      i %= len;
      out.splice(i++, 0, n);
    }
    try {
      return String.fromCodePoint.apply(String, out);
    } catch (e) {
      return null;
    }
  }

  function hasNonLatin(s) {
    for (var i = 0; i < s.length; i++) {
      var c = s.codePointAt(i);
      if (c > 0x24F && !(c >= 0x900 && c <= 0x97F)) { return true; }   // not Latin, not Devanagari
    }
    return false;
  }

  function hasMixedScript(s) {
    return /[a-z]/i.test(s) && /[\u0370-\u03FF\u0400-\u04FF]/.test(s);
  }

  function parseInput(raw) {
    var text = String(raw || '').trim();
    if (!text) { return { error: 'empty' }; }
    var m = text.match(/https?:\/\/[^\s<>"']+/i) ||
            text.match(/(?:www\.)?[a-z0-9][a-z0-9.-]*\.[a-z]{2,}(?::\d+)?(?:[\/?#][^\s<>"']*)?/i);
    var candidate = (m ? m[0] : text).replace(/[)\].,;:'"]+$/, '');
    if (!/^[a-z][a-z0-9+.-]*:\/\//i.test(candidate)) { candidate = 'https://' + candidate; }
    var u;
    try { u = new URL(candidate); } catch (e) { return { error: 'invalid' }; }
    if (!u.hostname || u.hostname.indexOf('.') < 0) { return { error: 'invalid' }; }
    return { url: u };
  }

  /* --- The scoring pass -------------------------------------------------- */

  function analyse(u) {
    var host = u.hostname.toLowerCase().replace(/\.$/, '');
    var path = (u.pathname || '') + (u.search || '');
    var f = [];
    function add(level, points, hi, en) {
      f.push({ level: level, points: points || 0, hi: hi, en: en });
    }

    var labels = host.split('.');
    var suffix = labels[labels.length - 1];
    var two = labels.slice(-2).join('.');
    if (MULTI_SUFFIX.indexOf(two) >= 0 && labels.length >= 3) { suffix = two; }
    /* On a free host one more label belongs to the suffix: "cybernischaya.github.io"
       is a site, not a subdomain of "github.io". Without this the free-host
       finding would hide which site is really being checked. */
    var privateSuffix = '';
    FREE_HOSTS.forEach(function (h) {
      if ((host === h || host.slice(-(h.length + 1)) === '.' + h) &&
          labels.length > h.split('.').length) { privateSuffix = h; }
    });
    if (privateSuffix) { suffix = privateSuffix; }
    var suffixParts = suffix.split('.').length;
    var regLabel = labels[labels.length - suffixParts - 1] || '';
    var subLabels = labels.slice(0, labels.length - suffixParts - 1);
    var regDomain = (regLabel ? regLabel + '.' : '') + suffix;
    if (/^\d{1,3}(\.\d{1,3}){3}$/.test(host)) { regDomain = host; }
    var official = OFFICIAL[regDomain] || '';
    var govSuffix = /^(gov|nic)\.(in|uk|au|sg)$/.test(suffix);

    /* 1. Transport */
    if (u.protocol === 'http:') {
      add('risk', 8, 'लिंक एन्क्रिप्टेड नहीं है (http)। जो कुछ भी भरा जाएगा, वह बीच में पढ़ा जा सकता है।',
          'The link is not encrypted (http). Anything typed into it can be read on the way.');
    } else if (u.protocol === 'https:') {
      add('ok', 0, 'लिंक HTTPS पर है (कनेक्शन एन्क्रिप्टेड)। ध्यान दें: HTTPS होने का मतलब साइट ईमानदार है, यह नहीं।',
          'The link uses HTTPS, so the connection is encrypted. That does not by itself make the site honest.');
    } else {
      add('warn', 10, 'लिंक का प्रोटोकॉल असामान्य है (' + u.protocol.replace(':', '') + ')।',
          'The link uses an unusual protocol (' + u.protocol.replace(':', '') + ').');
    }

    /* 2. Address shape */
    var isIP = /^\d{1,3}(\.\d{1,3}){3}$/.test(host) || host.indexOf(':') >= 0;
    if (isIP) {
      add('risk', 18, 'लिंक में नाम की जगह सीधा IP नंबर है। असली बैंक या कंपनी ऐसा लिंक नहीं भेजती।',
          'The link points at a bare IP address instead of a name. Real banks and companies do not send links like this.');
    }
    if (u.username || u.password) {
      add('risk', 16, 'लिंक में "@" है। इसके पहले का हिस्सा नकली है और असली पता "@" के बाद छिपा होता है।',
          'The link contains "@". Everything before it is decoration; the real address is what comes after it.');
    }
    if (u.port && u.port !== '80' && u.port !== '443') {
      add('warn', 6, 'लिंक एक गैर-मानक पोर्ट (' + u.port + ') पर जा रहा है।',
          'The link goes to a non-standard port (' + u.port + ').');
    }
    if (/xn--/i.test(host)) {
      var decoded = host.split('.').map(function (l) {
        return l.indexOf('xn--') === 0 ? (punyDecode(l.slice(4)) || l) : l;
      }).join('.');
      if (hasNonLatin(decoded) || hasMixedScript(decoded)) {
        add('risk', 26, 'इस पते में दूसरी भाषा के अक्षर छिपे हैं: ' + decoded + '। यह जान-बूझकर किसी जाने-पहचाने नाम जैसा दिखाया गया है।',
            'This address hides letters from another script: ' + decoded + '. It is drawn to look like a familiar name.');
      } else {
        add('warn', 8, 'पते में एन्कोड किए हुए अक्षर हैं (' + decoded + ')।',
            'The address contains encoded characters (' + decoded + ').');
      }
    }

    /* 3. Brand impersonation */
    var segs = host.split(/[.\-_]+/);
    if (official) {
      add('ok', 0, 'यह ' + official + ' का आधिकारिक डोमेन है।',
          'This is the official domain of ' + official + '.');
    } else if (!isIP && !govSuffix) {
      var hit = '', i, b;
      for (i = 0; i < BRANDS.length; i++) {
        b = BRANDS[i];
        if (segs.indexOf(b) >= 0) { hit = b; break; }
        if (b.length >= 4 && (regLabel.indexOf(b) === 0 ||
            regLabel.slice(-b.length) === b)) { hit = b; break; }
      }
      /* Near-miss spellings: "amaz0n", "paytrn", "sbl". Checked on the whole
         label and on each hyphen-separated piece, after digit folding. */
      var folded = foldDigits(regLabel);
      var near = '';
      var pieces = [folded].concat(segs.map(foldDigits));
      for (i = 0; i < BRANDS.length && !near; i++) {
        b = BRANDS[i];
        if (b.length < 4) { continue; }
        var limit = b.length >= 8 ? 2 : 1;
        for (var k = 0; k < pieces.length; k++) {
          var piece = pieces[k];
          if (!piece || Math.abs(piece.length - b.length) > 2) { continue; }
          var d = lev(piece, b);
          if (d === 0) { near = b; break; }        // only reachable through digit folding
          if (d > 0 && d <= limit) { near = b; break; }
        }
      }
      /* A longer, more specific name wins the message: "paytrn-upi.in" is
         about paytm, not about the generic word upi. */
      if (near && (!hit || near.length > hit.length)) { hit = ''; }
      if (hit) {
        add('risk', 26, 'पते में "' + hit + '" लिखा है, पर यह डोमेन उस कंपनी का नहीं है (' + regDomain + ')। यही सबसे आम ठगी वाला तरीका है।',
            'The address contains "' + hit + '", but this domain is not that company\'s (' + regDomain + '). This is the most common impersonation trick.');
      } else if (near) {
        add('risk', 24, 'यह पता "' + near + '" जैसा दिखने के लिए जान-बूझकर थोड़ा बदला गया है (' + regDomain + ')।',
            'This address is a near-miss spelling of "' + near + '" (' + regDomain + '), changed on purpose to look familiar.');
      }
      var govHit = GOV_WORDS.filter(function (w) { return segs.indexOf(w) >= 0; });
      if (govHit.length) {
        add('risk', 18, 'पते में सरकारी जैसा शब्द "' + govHit[0] + '" है, पर डोमेन सरकारी नहीं है।',
            'The address uses the government-style word "' + govHit[0] + '" on a domain that is not a government one.');
      }
    } else if (govSuffix) {
      add('ok', 0, 'यह सरकारी डोमेन है (' + suffix + ')।',
          'This is a government domain (' + suffix + ').');
    }

    /* 4. Cheap and heavily abused suffixes */
    var tldPoints = TLD_RISK[suffix] || 0;
    if (tldPoints) {
      add(tldPoints >= 10 ? 'risk' : 'warn', tldPoints,
          '"' + suffix + '" जैसे सस्ते डोमेन ठगी में बहुत इस्तेमाल होते हैं। इसका मतलब हर ऐसी साइट ठगी नहीं, पर जाँच ज़रूरी है।',
          'Cheap domains ending in ".' + suffix + '" are used heavily in scam campaigns. Not every such site is a scam, but it deserves a check.');
    }

    /* 5. Words that scams put in the address */
    var hostWords = (regLabel + ' ' + subLabels.join(' ')).toLowerCase().replace(/[^a-z0-9]+/g, ' ');
    var pathWords = path.toLowerCase().replace(/[^a-z0-9]+/g, ' ');
    var found = [], strong = 0;
    STRONG_WORDS.forEach(function (w) {
      var inHost = hostWords.indexOf(w) >= 0;
      var inPath = pathWords.indexOf(w) >= 0;
      if (!inHost && !inPath) { return; }
      found.push(w);
      strong += inHost ? 6 : 4;
    });
    var weakHits = 0;
    WEAK_WORDS.forEach(function (w) {
      if (pathWords.indexOf(w) >= 0 || hostWords.indexOf(w) >= 0) { weakHits++; }
    });
    var wordPoints = clamp(strong + Math.min(weakHits * 2, 6), 0, 20);
    if (found.length) {
      add('risk', wordPoints,
          'पते में ठगी वाले शब्द हैं: ' + found.slice(0, 4).join(', ') + '। ये शब्द अपने आप में गलत नहीं, पर ठग इन्हीं को इस्तेमाल करते हैं।',
          'The address carries scam-shaped words: ' + found.slice(0, 4).join(', ') + '. The words are not proof on their own; scammers just lean on them.');
    } else if (weakHits >= 2) {
      add('warn', Math.min(weakHits * 2, 6), 'पते में कुछ आम शब्द हैं (login, account जैसे)।',
          'The address carries a few common words (login, account and similar).');
    }

    /* 6. Structure of the address itself */
    var shape = 0;
    var hyphens = (regLabel.match(/-/g) || []).length;
    if (hyphens >= 2) { shape += hyphens >= 4 ? 8 : 5; }
    var digits = (regLabel.match(/\d/g) || []).length;
    if (digits >= 3) { shape += 4; }
    if (regLabel.length > 24) { shape += 4; }
    if (subLabels.length >= 3) { shape += 5; }
    if ((path.match(/%[0-9a-f]{2}/gi) || []).length >= 3) { shape += 4; }
    if (/\.(apk|exe|zip|rar|scr|bat|jar|msi|html?|php)(\/|$|\?)/i.test(path)) { shape += 6; }
    if (/[?&](url|redirect|continue|next|return|goto|target)=/i.test(u.search)) { shape += 5; }
    if (u.href.length > 120) { shape += 3; }
    if (u.pathname.split('/').filter(Boolean).length > 5) { shape += 2; }
    if (shape) {
      var bits = [];
      if (hyphens >= 2) { bits.push('कई हाइफ़न'); }
      if (digits >= 3) { bits.push('कई अंक'); }
      if (subLabels.length >= 3) { bits.push('कई सबडोमेन'); }
      if (/\.(apk|exe|zip|rar|scr|bat|jar|msi)(\/|$|\?)/i.test(path)) { bits.push('फ़ाइल डाउनलोड'); }
      if (/[?&](url|redirect|continue|next|return|goto|target)=/i.test(u.search)) { bits.push('कहीं और भेजने वाला पैरामीटर'); }
      add('warn', clamp(shape, 0, 22),
          'लिंक की बनावट असामान्य है' + (bits.length ? ' (' + bits.join(', ') + ')' : '') + '।',
          'The link is built unusually' + (bits.length ? ' (' + bits.join(', ') + ')' : '') + '.');
    }

    /* 7. Wrapped links and free hosts */
    var shortener = SHORTENERS.filter(function (s) {
      return host === s || host.slice(-(s.length + 1)) === '.' + s;
    })[0];
    if (shortener) {
      add('warn', 16, 'यह छोटा लिंक है (' + shortener + ')। असली पता इसमें छिपा रहता है, इसलिए इसे खोलने से पहले पता नहीं पता चलेगा।',
          'This is a shortened link (' + shortener + '). The real address stays hidden until it opens.');
    }
    var free = FREE_HOSTS.filter(function (h) {
      return host === h || host.slice(-(h.length + 1)) === '.' + h;
    })[0];
    if (free && !official) {
      add('warn', 6, 'यह मुफ़्त होस्टिंग पर बनी साइट है (' + free + ')। कोई भी कुछ मिनट में ऐसी साइट बना सकता है, इसलिए नाम से भरोसा न करें।',
          'This site sits on free hosting (' + free + '). Anyone can put one up in minutes, so do not trust it by its name.');
    }

    return {
      host: host, regDomain: regDomain, suffix: suffix, path: path,
      findings: f, official: official, isIP: isIP, privateSuffix: privateSuffix
    };
  }

  function scoreOf(findings) {
    var total = 0;
    findings.forEach(function (x) { if (x.level === 'risk' || x.level === 'warn') { total += x.points; } });
    return clamp(Math.round(total), 0, 100);
  }

  function bandOf(score) {
    if (score >= 60) { return 'high'; }
    if (score >= 35) { return 'suspicious'; }
    if (score >= 15) { return 'caution'; }
    return 'low';
  }

  /* --- Domain age, straight from the registry ---------------------------- */

  var CACHE_KEY = 'ncg-checker-rdap-v1';

  function cacheGet(domain) {
    try {
      var all = JSON.parse(window.localStorage.getItem(CACHE_KEY) || '{}');
      var v = all[domain];
      if (v && (Date.now() - v.t) < 7 * 86400000) { return v; }
    } catch (e) { /* private mode, or a full quota */ }
    return null;
  }

  function cacheSet(domain, value) {
    try {
      var all = JSON.parse(window.localStorage.getItem(CACHE_KEY) || '{}');
      var keys = Object.keys(all);
      if (keys.length > 60) { all = {}; }          // keep the store small
      value.t = Date.now();
      all[domain] = value;
      window.localStorage.setItem(CACHE_KEY, JSON.stringify(all));
    } catch (e) { /* nothing breaks without the cache */ }
  }

  function rdapBase(domain) {
    var parts = domain.split('.');
    for (var i = 0; i < parts.length; i++) {
      var key = parts.slice(i).join('.');
      if (RDAP[key]) { return RDAP[key]; }
    }
    return '';
  }

  function rdapLookup(domain) {
    var cached = cacheGet(domain);
    if (cached) { return Promise.resolve(cached); }
    var base = rdapBase(domain);
    if (!base) { return Promise.resolve({ unknown: true }); }
    var ctrl = window.AbortController ? new AbortController() : null;
    var timer = ctrl ? setTimeout(function () { ctrl.abort(); }, 7000) : null;
    return fetch(base + 'domain/' + encodeURIComponent(domain), {
      headers: { Accept: 'application/rdap+json' },
      mode: 'cors',
      signal: ctrl ? ctrl.signal : undefined
    }).then(function (res) {
      if (timer) { clearTimeout(timer); }
      if (res.status === 404) {
        var miss = { notFound: true };
        cacheSet(domain, miss);
        return miss;
      }
      if (!res.ok) { return { unknown: true }; }
      return res.json().then(function (json) {
        var reg = '';
        (json.events || []).forEach(function (ev) {
          if (ev.eventAction === 'registration') { reg = ev.eventDate; }
        });
        var value = { reg: reg, status: (json.status || []).join(' ') };
        cacheSet(domain, value);
        return value;
      });
    }).catch(function () {
      if (timer) { clearTimeout(timer); }
      return { unknown: true };
    });
  }

  function ageText(days) {
    if (days < 60) { return days + ' दिन'; }
    if (days < 730) { return Math.round(days / 30) + ' महीने'; }
    var years = days / 365.25;
    if (years >= 10) { return Math.round(years) + ' साल'; }
    return years.toFixed(1).replace('.0', '') + ' साल';
  }

  function ageFinding(info) {
    if (info && info.privateSuffix) {
      return { level: 'info', points: 0,
        hi: 'यह साइट मुफ़्त होस्टिंग के सबडोमेन पर है, इसलिए इसकी अपनी रजिस्ट्रेशन तारीख नहीं होती।',
        en: 'This site sits on a free-hosting subdomain, so it has no registration date of its own.' };
    }
    if (!info || info.unknown) {
      return { level: 'info', points: 0,
        hi: 'डोमेन की उम्र नहीं मिल पाई (रजिस्ट्री ने जवाब नहीं दिया या यह सफ़िक्स सूची में नहीं है)। इसे खतरे का निशान न मानें।',
        en: 'The domain age could not be read (the registry did not answer, or this suffix is not in the list). Treat that as unknown, not as a warning.' };
    }
    if (info.notFound) {
      return { level: 'risk', points: 30,
        hi: 'रजिस्ट्री में इस डोमेन का कोई रिकॉर्ड नहीं मिला। जिस साइट का डोमेन ही दर्ज न हो, वह चल नहीं सकती।',
        en: 'The registry holds no record of this domain. A site whose domain is not even registered cannot be running.' };
    }
    if (info.status && /hold/i.test(info.status)) {
      return { level: 'risk', points: 20,
        hi: 'यह डोमेन रजिस्ट्री में सस्पेंड (hold) है। ऐसा अक्सर शिकायत के बाद होता है।',
        en: 'The registry has this domain on hold, which often follows complaints against it.' };
    }
    if (!info.reg) {
      return { level: 'info', points: 0,
        hi: 'रजिस्ट्री में रजिस्ट्रेशन की तारीख नहीं मिली।',
        en: 'The registry record has no registration date.' };
    }
    var days = Math.floor((Date.now() - new Date(info.reg).getTime()) / 86400000);
    if (!isFinite(days) || days < 0) {
      return { level: 'info', points: 0,
        hi: 'रजिस्ट्री में रजिस्ट्रेशन की तारीख पढ़ी नहीं जा सकी।',
        en: 'The registration date in the registry could not be read.' };
    }
    var age = ageText(days);
    var when = info.reg.slice(0, 10);
    if (days <= 30) {
      return { level: 'risk', points: 24,
        hi: 'यह डोमेन सिर्फ़ ' + age + ' पुराना है (' + when + ' को बना)। ठगी वाली साइटें आम तौर पर कुछ ही हफ़्ते पुरानी होती हैं।',
        en: 'This domain is only ' + age + ' old (registered ' + when + '). Scam sites are usually a few weeks old.' };
    }
    if (days <= 90) {
      return { level: 'risk', points: 16,
        hi: 'यह डोमेन ' + age + ' पुराना है (' + when + ' को बना)। नई साइट पर पैसा देने से पहले दो बार सोचें।',
        en: 'This domain is ' + age + ' old (registered ' + when + '). Think twice before paying a site this new.' };
    }
    if (days <= 180) {
      return { level: 'warn', points: 10,
        hi: 'यह डोमेन ' + age + ' पुराना है (' + when + ' को बना)।',
        en: 'This domain is ' + age + ' old (registered ' + when + ').' };
    }
    if (days <= 365) {
      return { level: 'warn', points: 5,
        hi: 'यह डोमेन ' + age + ' पुराना है (' + when + ' को बना)।',
        en: 'This domain is ' + age + ' old (registered ' + when + ').' };
    }
    return { level: 'ok', points: 0,
      hi: 'यह डोमेन ' + age + ' पुराना है (' + when + ' को बना)। पुराना डोमेन होना अच्छा संकेत है, गारंटी नहीं।',
      en: 'This domain is ' + age + ' old (registered ' + when + '). An old domain is a good sign, not a guarantee.' };
  }

  /* --- Rendering --------------------------------------------------------- */

  var VERDICTS = {
    low: {
      hi: 'कोई बड़ी चेतावनी नहीं मिली',
      en: 'No major warning in the address',
      subHi: 'इसका मतलब यह नहीं कि साइट पक्का ईमानदार है। साइट खोलकर नाम, मैसेज और माँगी जा रही चीज़ खुद देखें। पैसा, OTP या PIN देने से पहले दो बार सोचें।',
      subEn: 'This does not prove the site is honest. Open it and look at the name, the message and what it asks for. Think twice before giving money, an OTP or a PIN.'
    },
    caution: {
      hi: 'थोड़ा ध्यान दें',
      en: 'Be careful with this one',
      subHi: 'कुछ चीज़ें ठीक नहीं लग रहीं। बिना जान-पहचान वाली साइट पर पैसा, OTP, PIN या कार्ड की जानकारी न डालें।',
      subEn: 'A few things do not look right. Do not enter money, an OTP, a PIN or card details on a site you do not know.'
    },
    suspicious: {
      hi: 'संदिग्ध लग रहा है',
      en: 'This looks suspicious',
      subHi: 'कई चेतावनी के संकेत मिले हैं। अगर यह लिंक SMS, WhatsApp या किसी कॉल से आया है, तो उसे खोलना ही छोड़ दें और बैंक के असली ऐप से काम करें।',
      subEn: 'Several warning signs together. If this link came by SMS, WhatsApp or a call, skip it and use the bank\'s own app instead.'
    },
    high: {
      hi: 'बहुत ज़्यादा खतरा',
      en: 'High risk',
      subHi: 'इस लिंक पर कुछ भी न भरें: न OTP, न PIN, न कार्ड, न आधार। पैसा गया हो तो 1930 पर कॉल करें।',
      subEn: 'Do not enter anything on this link: no OTP, no PIN, no card, no Aadhaar. If money has gone, call 1930.'
    }
  };

  var ICONS = { risk: '!', warn: '!', ok: '\u2713', info: 'i' };
  var RANK = { risk: 0, warn: 1, info: 2, ok: 3 };

  function span(cls, hi, en) {
    var s = document.createElement('span');
    s.className = cls;
    s.appendChild(document.createTextNode(hi));
    return s;
  }

  function bilingual(hi, en) {
    var wrap = document.createElement('span');
    var a = document.createElement('span'); a.className = 'hi'; a.textContent = hi;
    var b = document.createElement('span'); b.className = 'en'; b.textContent = en;
    wrap.appendChild(a); wrap.appendChild(b);
    return wrap;
  }

  function render(state) {
    var score = state.score;
    var band = bandOf(score);
    var v = VERDICTS[band];

    var meter = document.getElementById('ck-meter');
    meter.setAttribute('data-band', band);
    document.getElementById('ck-score').textContent = String(score);
    var needle = document.getElementById('ck-needle');
    needle.style.transform = 'rotate(' + (-90 + score * 1.8).toFixed(1) + 'deg)';

    var bandEl = document.getElementById('ck-band');
    bandEl.textContent = '';
    bandEl.appendChild(bilingual(v.hi, v.en));
    bandEl.setAttribute('data-band', band);

    var subEl = document.getElementById('ck-sub');
    subEl.textContent = '';
    subEl.appendChild(bilingual(v.subHi, v.subEn));

    var list = document.getElementById('ck-signals');
    list.textContent = '';
    var sorted = state.findings.slice().sort(function (x, y) {
      if (RANK[x.level] !== RANK[y.level]) { return RANK[x.level] - RANK[y.level]; }
      return y.points - x.points;
    });
    sorted.forEach(function (item) {
      var li = document.createElement('li');
      li.className = 'ck__sig ck__sig--' + item.level;
      var icon = document.createElement('span');
      icon.className = 'ck__sig-icon';
      icon.setAttribute('aria-hidden', 'true');
      icon.textContent = ICONS[item.level] || 'i';
      var body = document.createElement('span');
      body.className = 'ck__sig-text';
      body.appendChild(bilingual(item.hi, item.en));
      if (item.points > 0) {
        var pts = document.createElement('span');
        pts.className = 'ck__sig-pts';
        pts.textContent = '+' + item.points;
        body.appendChild(pts);
      }
      li.appendChild(icon);
      li.appendChild(body);
      list.appendChild(li);
    });

    var facts = document.getElementById('ck-facts');
    facts.textContent = '';
    var base = rdapBase(state.result.regDomain);
    var line = 'डोमेन: ' + state.result.regDomain +
      (base ? '  ·  रजिस्ट्री: ' + base.replace('https://', '').split('/')[0] : '  ·  रजिस्ट्री: सूची में नहीं');
    facts.appendChild(bilingual(line, 'Domain: ' + state.result.regDomain +
      (base ? '  ·  registry: ' + base.replace('https://', '').split('/')[0] : '  ·  registry: not in list')));

    document.getElementById('ck-result').hidden = false;
    var live = document.getElementById('ck-live');
    live.textContent = (band === 'low' ? 'स्कोर ' : 'स्कोर ') + score + '/100';
  }

  /* --- Wiring ------------------------------------------------------------ */

  var seq = 0;

  function showError(kind) {
    var box = document.getElementById('ck-error');
    box.textContent = '';
    if (kind === 'empty') {
      box.appendChild(bilingual('पहले कोई लिंक डालें।', 'Enter a link first.'));
    } else {
      box.appendChild(bilingual('यह लिंक पढ़ा नहीं जा सका। ऐसा दिखना चाहिए: example.com या https://example.com/page',
                                'That link could not be read. It should look like example.com or https://example.com/page'));
    }
    box.hidden = false;
    document.getElementById('ck-input').focus();
  }

  function run(raw) {
    var parsed = parseInput(raw);
    if (parsed.error) { showError(parsed.error); return; }
    document.getElementById('ck-error').hidden = true;
    var result = analyse(parsed.url);
    var mine = ++seq;
    var baseScore = scoreOf(result.findings);
    render({ result: result, findings: result.findings, score: baseScore });

    var pending = document.getElementById('ck-pending');
    pending.hidden = false;
    pending.textContent = '';
    pending.appendChild(bilingual('डोमेन की उम्र रजिस्ट्री से देखी जा रही है…',
                                  'Reading the domain age from the registry…'));

    var lookup = result.privateSuffix ? Promise.resolve({ privateSuffix: true })
                                     : rdapLookup(result.regDomain);
    lookup.then(function (info) {
      if (mine !== seq) { return; }
      pending.hidden = true;
      var findings = result.findings.concat([ageFinding(info)]);
      render({ result: result, findings: findings, score: scoreOf(findings) });
    });
  }

  function start() {
    var form = document.getElementById('ck-form');
    var input = document.getElementById('ck-input');
    if (!form || !input) { return; }

    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      run(input.value);
    });

    Array.prototype.forEach.call(document.querySelectorAll('[data-ck-example]'), function (btn) {
      btn.addEventListener('click', function () {
        input.value = btn.getAttribute('data-ck-example');
        run(input.value);
      });
    });

    var again = document.getElementById('ck-again');
    if (again) {
      again.addEventListener('click', function () {
        input.value = '';
        document.getElementById('ck-result').hidden = true;
        document.getElementById('ck-pending').hidden = true;
        input.focus();
        window.scrollTo({ top: document.getElementById('check').offsetTop - 80, behavior: 'smooth' });
      });
    }

    /* A link pasted from WhatsApp often arrives with the whole message; the
       parser takes the first URL out of it, so nothing else is needed here. */
    input.addEventListener('paste', function () {
      document.getElementById('ck-error').hidden = true;
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', start);
  } else {
    start();
  }
}());
