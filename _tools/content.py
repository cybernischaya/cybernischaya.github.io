# -*- coding: utf-8 -*-
"""Bilingual content for the NCG scam pages.

Every claim here is general guidance or wording already checked against an
official source in Milestone 1. Only URLs verified in this project are used;
SEBI, NPCI and CERT-In links are deliberately absent until they are checked.
"""

LAST_REVIEWED_HI = "16 दिसंबर 2026"
LAST_REVIEWED_EN = "16 December 2026"

SRC_CYBERCRIME = ("cybercrime.gov.in, नागरिक वित्तीय साइबर ठगी रिपोर्टिंग",
                  "cybercrime.gov.in, citizen financial cyber fraud reporting",
                  "https://cybercrime.gov.in/")
SRC_CFCFRMS = ("cyberpolice.nic.in, CFCFRMS FAQ (स्वीकृति नंबर से पोर्टल पर शिकायत पूरी करना)",
               "cyberpolice.nic.in, CFCFRMS FAQ (completing the portal complaint)",
               "https://cyberpolice.nic.in/Download/CFCFRMS_FAQ.pdf")
SRC_HELPLINES = ("cybercrime.gov.in FAQ (112, 181 और 1930 हेल्पलाइन)",
                 "cybercrime.gov.in FAQ (112, 181 and 1930 helplines)",
                 "https://cybercrime.gov.in/Webform/Accept.aspx/FAQ.aspx")
SRC_1930 = ("CSIR-NAL, Cyber Jaagrookta (1930 का 24x7 चालू रहना)",
            "CSIR-NAL, Cyber Jaagrookta (1930 runs 24x7)",
            "https://www.nal.res.in/en/cyber-jagrookta")
SRC_CHAKSHU = ("sancharsaathi.gov.in/sfc (संदिग्ध ठगी वाली कॉल या SMS की शिकायत)",
               "sancharsaathi.gov.in/sfc (report a suspected fraud call or SMS)",
               "https://www.sancharsaathi.gov.in/sfc/")
SRC_RBI = ("RBI, Limiting Liability of Customers in Unauthorised Electronic Banking Transactions",
           "RBI, Limiting Liability of Customers in Unauthorised Electronic Banking Transactions",
           "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=11040")

SCAMS = [
    {
        "slug": "upi-otp",
        "hi_title": "UPI / OTP ठगी",
        "en_title": "UPI / OTP fraud",
        "hi_lead": "कोई आपसे पैसे भेजने के बहाने QR स्कैन करने, UPI PIN डालने या OTP बताने को कहता है। पैसा आने के लिए कभी OTP या PIN नहीं लगता: OTP सिर्फ़ पैसा कटने पर आता है, और PIN डालने का मतलब है भुगतान को मंज़ूरी देना।",
        "en_lead": "Someone asks you to scan a QR code, enter your UPI PIN or share an OTP in order to send you money. Receiving money never needs an OTP or a PIN. An OTP arrives when money is being taken, and entering your PIN authorises a payment.",
        "hi_signs": [
            "पैसा लेने के लिए OTP, PIN या QR माँगा जाए।",
            "फ़ोन पर कोई अपने आप को बैंक अधिकारी बताए और तुरंत PIN डालने को कहे।",
            "कलेक्ट रिक्वेस्ट भेजी जाए और कहा जाए कि इसे स्वीकार करने से पैसा आएगा।",
            "बिजली, गैस या KYC का डर दिखाकर लिंक भेजा जाए।",
        ],
        "en_signs": [
            "You are asked for an OTP, a PIN or a QR scan in order to receive money.",
            "A caller says they are from your bank and presses you to enter your PIN now.",
            "A collect request is sent with the claim that accepting it will bring money in.",
            "A link arrives with a threat about your electricity, gas or KYC.",
        ],
        "hi_start": "शुरुआत आम तौर पर एक अनजान कॉल, SMS, WhatsApp मैसेज या ऑनलाइन बिक्री के दौरान होती है, जिसमें आपसे कोई छोटा-सा काम करने को कहा जाता है।",
        "en_start": "It usually begins with an unexpected call, SMS, WhatsApp message or an online sale, where you are asked to do one small thing.",
        "hi_never": [
            "OTP, UPI PIN या CVV किसी को न बताएँ, बैंक अधिकारी होने का दावा करने वाले को भी नहीं।",
            "किसी के कहने पर स्क्रीन शेयर करने वाला ऐप न डालें।",
            "कलेक्ट रिक्वेस्ट स्वीकार न करें जब आपने खुद पैसा भेजने का सोचा ही न हो।",
        ],
        "en_never": [
            "Never share an OTP, UPI PIN or CVV with anyone, including someone claiming to be from the bank.",
            "Never install a screen-sharing app because a caller asked you to.",
            "Never accept a collect request you did not expect and did not initiate.",
        ],
        "hi_safe": [
            "भुगतान से पहले पेमेंट ऐप में दिख रहा नाम और रकम पढ़ें।",
            "जिसे पैसा भेजना है, उसका नंबर या UPI ID अपने ऐप से खुद जाँचें।",
            "संदेह हो तो लेन-देन रोक दें और अपने बैंक के आधिकारिक नंबर पर पूछें।",
        ],
        "en_safe": [
            "Before paying, read the name and amount shown inside your payment app.",
            "Check the number or UPI ID you are paying from inside your own app.",
            "If anything feels wrong, stop and ask your bank on its official number.",
        ],
        "hi_affected": [
            "तुरंत 1930 पर कॉल करें और बैंक या पेमेंट ऐप को बताएँ।",
            "SMS में आए स्वीकृति नंबर से cybercrime.gov.in पर शिकायत पूरी करें।",
            "ट्रांजैक्शन ID, तारीख और स्क्रीनशॉट सँभाल कर रखें।",
        ],
        "en_affected": [
            "Call 1930 immediately and tell your bank or payment app.",
            "Complete the complaint on cybercrime.gov.in with the SMS acknowledgement number.",
            "Keep the transaction ID, the date and a screenshot.",
        ],
        "sources": [SRC_CYBERCRIME, SRC_CFCFRMS, SRC_HELPLINES, SRC_1930],
    },
    {
        "slug": "phishing",
        "hi_title": "नकली लिंक / फ़िशिंग",
        "en_title": "Fake links / phishing",
        "hi_lead": "बैंक, डिलीवरी कंपनी, सरकारी दफ़्तर या जानी-पहचानी सेवा जैसा दिखने वाला लिंक, जो लॉगिन, OTP या छोटा-सा शुल्क माँगता है। असली पता (address) में एक अक्षर का फ़र्क़ भी हो सकता है।",
        "en_lead": "A link that looks like your bank, a delivery company, a government office or a service you use, asking you to log in, enter an OTP or pay a small fee. The real address can differ by a single character.",
        "hi_signs": [
            "मैसेज में जल्दी का दबाव हो, जैसे \"24 घंटे में वरना खाता बंद\"।",
            "पता (URL) में अजीब अक्षर, जुड़ा हुआ शब्द या गलत डोमेन हो।",
            "लॉगिन के बाद भी OTP या कार्ड नंबर माँगा जाए।",
            "ऐप डाउनलोड करने को कहा जाए जो ऐप स्टोर से नहीं है।",
        ],
        "en_signs": [
            "The message pushes urgency, such as \"within 24 hours or your account is closed\".",
            "The address has odd characters, an extra word, or the wrong domain.",
            "It asks for an OTP or card details even after you log in.",
            "It asks you to install an app that is not from the app store.",
        ],
        "hi_start": "आम तौर पर SMS, ईमेल या WhatsApp पर एक छोटा मैसेज आता है जिसमें कोई लिंक और जल्दी का दबाव होता है।",
        "en_start": "It usually arrives as a short SMS, email or WhatsApp message carrying a link and some pressure to act quickly.",
        "hi_never": [
            "मैसेज वाले लिंक से बैंक या किसी खाते में लॉगिन न करें।",
            "लिंक वाले पेज पर OTP, PIN, कार्ड नंबर या पासवर्ड न डालें।",
            "मैसेज में आए नंबर पर कॉल करके अपनी जानकारी न बताएँ।",
        ],
        "en_never": [
            "Never log in to your bank or any account from a link in a message.",
            "Never type an OTP, PIN, card number or password on a page opened from a link.",
            "Never call a number from the message and share your details.",
        ],
        "hi_safe": [
            "वेबसाइट अपने बुकमार्क, ऐप या सर्च से खुद खोलें।",
            "पता (address) पढ़ें: डोमेन वही है या नहीं, यह देखें।",
            "जल्दबाज़ी में कोई फ़ैसला न लें; बाद में अपने बैंक से पूछें।",
        ],
        "en_safe": [
            "Open the site yourself from a bookmark, the app, or a search.",
            "Read the address and check that the domain is the real one.",
            "Do not decide under pressure; check with your bank afterwards.",
        ],
        "hi_affected": [
            "अगर लिंक पर जानकारी डाल दी है तो तुरंत बैंक को बताएँ और पासवर्ड बदलें।",
            "भरोसेमंद डिवाइस से 2FA चालू करें।",
            "पैसा कटा हो तो 1930 पर कॉल करें और cybercrime.gov.in पर शिकायत करें।",
        ],
        "en_affected": [
            "If you already entered details, tell your bank at once and change the password.",
            "Turn on two-factor authentication from a trusted device.",
            "If money was taken, call 1930 and report on cybercrime.gov.in.",
        ],
        "sources": [SRC_CYBERCRIME, SRC_HELPLINES, SRC_1930],
    },
    {
        "slug": "job",
        "hi_title": "नकली नौकरी / पार्ट-टाइम ऑफ़र",
        "en_title": "Fake job / part-time offer",
        "hi_lead": "WhatsApp या Telegram पर \"घर से काम, रोज़ ₹2,000\" जैसे ऑफ़र। पहले थोड़ा पैसा देकर भरोसा बनाया जाता है, फिर बड़ी रकम वाले \"टास्क\" में फँसाया जाता है।",
        "en_lead": "\"Work from home, ₹2,000 a day\" offers on WhatsApp or Telegram. A small payment first builds trust, then a bigger \"task\" pulls you in deeper.",
        "hi_signs": [
            "बिना इंटरव्यू और बिना ऑफ़र लेटर नौकरी का वादा।",
            "काम शुरू करने से पहले रजिस्ट्रेशन, ट्रेनिंग या सिक्योरिटी के नाम पर पैसा माँगा जाए।",
            "\"लाइक करो, रिव्यू करो, पैसे कमाओ\" जैसे काम, जिनमें पहले छोटा भुगतान मिलता है।",
            "पैसा निकालने के लिए और जमा करने को कहा जाए।",
        ],
        "en_signs": [
            "A job promised with no interview and no offer letter.",
            "Money asked up front for registration, training or a security deposit.",
            "\"Like videos, write reviews, earn money\" tasks that pay a small amount first.",
            "You are asked to deposit more money in order to withdraw.",
        ],
        "hi_start": "शुरुआत आम तौर पर WhatsApp या Telegram ग्रुप के निमंत्रण से होती है, जहाँ कुछ लोग \"कमाई\" के स्क्रीनशॉट दिखाते हैं।",
        "en_start": "It usually starts with an invitation to a WhatsApp or Telegram group where other people post screenshots of \"earnings\".",
        "hi_never": [
            "नौकरी पाने के लिए पहले पैसा न दें।",
            "आधार, पैन या बैंक पासबुक की फ़ोटो अनजान भर्तीकर्ता को न भेजें।",
            "पैसा निकालने के लिए और पैसा जमा न करें।",
        ],
        "en_never": [
            "Never pay to get a job.",
            "Never send photos of Aadhaar, PAN or a passbook to an unknown recruiter.",
            "Never deposit more money to release a withdrawal.",
        ],
        "hi_safe": [
            "कंपनी का नाम, पता और भर्तीकर्ता अपनी तरफ़ से जाँचें, उनके भेजे लिंक से नहीं।",
            "कंपनी की आधिकारिक वेबसाइट पर करियर पेज देखें।",
            "जो ऑफ़र बहुत अच्छा लगे, उस पर किसी भरोसेमंद व्यक्ति से बात करें।",
        ],
        "en_safe": [
            "Check the company name, address and recruiter independently, not through their own link.",
            "Look for the careers page on the company's official website.",
            "Talk to someone you trust about an offer that looks too good.",
        ],
        "hi_affected": [
            "पैसा भेज दिया है तो तुरंत 1930 पर कॉल करें और बैंक को बताएँ।",
            "स्वीकृति नंबर से cybercrime.gov.in पर शिकायत पूरी करें।",
            "चैट, ग्रुप के स्क्रीनशॉट और भेजे गए पैसे का रिकॉर्ड रखें।",
        ],
        "en_affected": [
            "If you sent money, call 1930 at once and tell your bank.",
            "Complete the complaint on cybercrime.gov.in with the acknowledgement number.",
            "Keep the chat, the group screenshots and the payment record.",
        ],
        "sources": [SRC_CYBERCRIME, SRC_CFCFRMS, SRC_1930],
    },
    {
        "slug": "loan-app",
        "hi_title": "लोन ऐप का जाल",
        "en_title": "Loan app trap",
        "hi_lead": "इंस्टेंट लोन देने का दावा करने वाला ऐप जल्दी पैसा देता है, फिर संपर्क, फ़ोटो और गैलरी तक पहुँच लेकर ब्लैकमेल करता है और ब्याज के नाम पर बहुत ज़्यादा वसूली करता है।",
        "en_lead": "An app that claims to give instant loans lends quickly, then takes your contacts, photos and gallery to blackmail you, and demands far more than you borrowed in the name of interest.",
        "hi_signs": [
            "ऐप इंस्टॉल करते ही संपर्क, फ़ोटो, SMS या गैलरी की परमिशन माँगे।",
            "बिना कागज़ी प्रक्रिया के मिनटों में लोन मंज़ूर हो जाए।",
            "चुकाने की तारीख से पहले ही धमकी भरे कॉल और संपर्कों को मैसेज आएँ।",
            "किसी अनजान लिंक से APK फ़ाइल डाउनलोड करने को कहा जाए।",
        ],
        "en_signs": [
            "The app asks for contacts, photos, SMS or gallery permission as soon as it installs.",
            "A loan is approved in minutes with no paperwork.",
            "Threatening calls and messages to your contacts start before the due date.",
            "You are asked to download an APK file from an unknown link.",
        ],
        "hi_start": "शुरुआत आम तौर पर एक विज्ञापन, SMS या लिंक से होती है जो \"तुरंत लोन, बिना कागज़\" का वादा करता है।",
        "en_start": "It usually starts with an advert, SMS or link promising an instant loan with no paperwork.",
        "hi_never": [
            "जो ऐप संपर्क, फ़ोटो या गैलरी माँगे, उसे परमिशन न दें।",
            "ऐप स्टोर से बाहर की APK फ़ाइल न डालें।",
            "ब्लैकमेल होने पर पैसा न दें; देने से माँग बढ़ती है।",
        ],
        "en_never": [
            "Never grant contacts, photos or gallery permission to a loan app.",
            "Never install an APK from outside the app store.",
            "Never pay a blackmailer; paying increases the demands.",
        ],
        "hi_safe": [
            "लोन सिर्फ़ बैंक या RBI में रजिस्टर्ड NBFC से लें।",
            "ऐप डाउनलोड करने से पहले उसका डेवलपर और समीक्षाएँ देखें।",
            "शर्तें, ब्याज दर और वसूली का तरीका पहले पढ़ें।",
        ],
        "en_safe": [
            "Borrow only from a bank or an RBI-registered NBFC.",
            "Check the developer and the reviews before installing an app.",
            "Read the terms, the interest rate and the recovery method first.",
        ],
        "hi_affected": [
            "ऐप तुरंत हटा दें और उसकी परमिशन बंद करें।",
            "धमकी और ब्लैकमेल के स्क्रीनशॉट रखें, और 1930 पर शिकायत करें।",
            "cybercrime.gov.in पर शिकायत दर्ज करें और अपने संपर्कों को सावधान करें।",
        ],
        "en_affected": [
            "Uninstall the app and revoke its permissions.",
            "Keep screenshots of the threats and report on 1930.",
            "File the complaint on cybercrime.gov.in and warn your contacts.",
        ],
        "sources": [SRC_CYBERCRIME, SRC_HELPLINES, SRC_1930],
    },
    {
        "slug": "lottery-kyc",
        "hi_title": "लॉटरी / इनाम / KYC",
        "en_title": "Lottery / prize / KYC",
        "hi_lead": "\"आपने ₹25 लाख जीते हैं\", \"बिजली बिल आज भरो वरना कनेक्शन कट जाएगा\", \"KYC अपडेट करो\": ऐसे मैसेज लालच या डर पर चलते हैं और एक छोटा-सा शुल्क या OTP माँगते हैं।",
        "en_lead": "\"You have won ₹25 lakh\", \"pay your electricity bill today or the connection is cut\", \"update your KYC\": messages like these run on greed or fear and end up asking for a small fee or an OTP.",
        "hi_signs": [
            "जो लॉटरी या प्रतियोगिता आपने कभी नहीं खेली, उसका इनाम।",
            "इनाम पाने के लिए पहले \"टैक्स\", \"प्रोसेसिंग फ़ीस\" या \"कस्टम शुल्क\" माँगा जाए।",
            "बिजली, पानी या गैस काटने की धमकी के साथ रात में भेजा गया लिंक।",
            "KYC के नाम पर बैंक लिंक या OTP माँगा जाए।",
        ],
        "en_signs": [
            "A prize in a lottery or contest you never entered.",
            "A \"tax\", \"processing fee\" or \"customs fee\" demanded before the prize is released.",
            "A link sent late at night with a threat to cut your power, water or gas.",
            "A bank link or an OTP asked for in the name of KYC.",
        ],
        "hi_start": "शुरुआत आम तौर पर SMS, ईमेल या WhatsApp पर एक इनाम या चेतावनी वाले मैसेज से होती है।",
        "en_start": "It usually begins with an SMS, email or WhatsApp message carrying either a prize or a warning.",
        "hi_never": [
            "इनाम दिलाने के लिए पहले पैसा न भेजें।",
            "KYC के नाम पर भेजे लिंक पर बैंक की जानकारी न डालें।",
            "मैसेज में दिए नंबर पर कॉल करके OTP न बताएँ।",
        ],
        "en_never": [
            "Never send money to release a prize.",
            "Never enter bank details on a link sent in the name of KYC.",
            "Never call the number in the message and share an OTP.",
        ],
        "hi_safe": [
            "बिल या KYC की स्थिति अपने ऐप, बैंक शाखा या आधिकारिक वेबसाइट से जाँचें।",
            "जिस लॉटरी में हिस्सा नहीं लिया, वहाँ कुछ जीतना नहीं है, यह मान लें।",
            "संदिग्ध मैसेज को 1930 या sancharsaathi.gov.in/sfc पर रिपोर्ट करें।",
        ],
        "en_safe": [
            "Check the bill or KYC status in your own app, at the branch, or on the official website.",
            "Assume you cannot win a lottery you never entered.",
            "Report the suspicious message on 1930 or sancharsaathi.gov.in/sfc.",
        ],
        "hi_affected": [
            "पैसा भेज दिया है तो तुरंत 1930 पर कॉल करें और बैंक को बताएँ।",
            "स्वीकृति नंबर से cybercrime.gov.in पर शिकायत पूरी करें।",
            "मैसेज और भुगतान का स्क्रीनशॉट रखें।",
        ],
        "en_affected": [
            "If you sent money, call 1930 at once and tell your bank.",
            "Complete the complaint on cybercrime.gov.in with the acknowledgement number.",
            "Keep screenshots of the message and the payment.",
        ],
        "sources": [SRC_CYBERCRIME, SRC_CHAKSHU, SRC_1930],
    },
    {
        "slug": "sextortion",
        "hi_title": "सेक्सटॉर्शन / नकली फ़ोटो",
        "en_title": "Sextortion / morphed photo",
        "hi_lead": "वीडियो कॉल रिकॉर्ड करके, या किसी की नकली या छेड़छाड़ की गई फ़ोटो दिखाकर पैसे माँगना। डराने के लिए कहा जाता है कि \"सबको भेज देंगे\"।",
        "en_lead": "Recording a video call, or showing a faked or morphed photo, then demanding money with the threat of sending it to everyone.",
        "hi_signs": [
            "अनजान नंबर से वीडियो कॉल और सामने कोई न दिखे।",
            "कॉल के कुछ ही मिनट बाद रिकॉर्डिंग दिखाकर पैसे की माँग।",
            "आपकी फ़ोटो से बनी नकली तस्वीर भेजकर धमकी।",
            "तुरंत भुगतान का दबाव और \"चुप रहो तो कुछ नहीं होगा\" वाली बात।",
        ],
        "en_signs": [
            "A video call from an unknown number where the other side stays invisible.",
            "A recording shown minutes later with a demand for money.",
            "A morphed picture made from your photo, sent as a threat.",
            "Pressure to pay immediately, with \"stay quiet and nothing happens\".",
        ],
        "hi_start": "शुरुआत आम तौर पर सोशल मीडिया पर एक अनजान प्रोफ़ाइल से मैसेज और फिर वीडियो कॉल के न्योते से होती है।",
        "en_start": "It usually starts with a message from an unknown social media profile and an invitation to a video call.",
        "hi_never": [
            "पैसा न दें; देने से माँग बढ़ती है और रुकती नहीं।",
            "कोई नई फ़ोटो, वीडियो या व्यक्तिगत जानकारी न भेजें।",
            "अपनी या परिवार की पहचान सार्वजनिक रूप से उजागर न करें।",
        ],
        "en_never": [
            "Never pay; paying increases the demands and does not end them.",
            "Never send more photos, video or personal details.",
            "Never expose your identity or your family's publicly.",
        ],
        "hi_safe": [
            "अनजान प्रोफ़ाइल से वीडियो कॉल न लें।",
            "अकाउंट की प्राइवेसी सेटिंग जाँचें और अनजान लोगों को हटाएँ।",
            "किसी भरोसेमंद व्यक्ति को बताएँ, अकेले न रहें।",
        ],
        "en_safe": [
            "Do not take video calls from unknown profiles.",
            "Check your account privacy settings and remove people you do not know.",
            "Tell someone you trust; do not carry it alone.",
        ],
        "hi_affected": [
            "पैसा न दें और सारी बातचीत के स्क्रीनशॉट रखें।",
            "1930 पर कॉल करें और cybercrime.gov.in पर शिकायत करें।",
            "महिलाएँ 181 पर भी कॉल कर सकती हैं; ज़रूरत हो तो घर वालों को साथ लें।",
        ],
        "en_affected": [
            "Do not pay, and keep screenshots of the whole conversation.",
            "Call 1930 and report on cybercrime.gov.in.",
            "Women can also call 181; take a family member along if you need to.",
        ],
        "sources": [SRC_CYBERCRIME, SRC_HELPLINES, SRC_1930],
    },
    {
        "slug": "customer-care",
        "hi_title": "नकली कस्टमर केयर",
        "en_title": "Fake customer care",
        "hi_lead": "सर्च में \"कस्टमर केयर नंबर\" ढूँढने पर ठगी का नंबर मिल जाता है। वे रिमोट एक्सेस ऐप डलवाकर, या OTP माँगकर, खाता खाली कर देते हैं।",
        "en_lead": "Searching for a \"customer care number\" can land you on a scam number. They empty the account by talking you into a remote-access app, or by asking for an OTP.",
        "hi_signs": [
            "सर्च रिज़ल्ट या सोशल मीडिया पोस्ट में दिया नंबर।",
            "कॉल पर तुरंत AnyDesk, TeamViewer या कोई \"सपोर्ट\" ऐप डालने को कहा जाए।",
            "रिफ़ंड या \"पुराना ट्रांजैक्शन वापस\" के नाम पर OTP माँगा जाए।",
            "कॉल करने वाला बातचीत दूसरे नंबर पर ले जाए।",
        ],
        "en_signs": [
            "The number comes from a search result or a social media post.",
            "The caller quickly asks you to install AnyDesk, TeamViewer or a \"support\" app.",
            "An OTP is asked for in the name of a refund or \"reversing an old transaction\".",
            "The caller moves the conversation to a different number.",
        ],
        "hi_start": "शुरुआत आम तौर पर किसी समस्या के लिए नंबर ढूँढने और सर्च रिज़ल्ट में दिए नंबर पर कॉल करने से होती है।",
        "en_start": "It usually starts with searching for a number to fix a problem and calling a number that a search result offered.",
        "hi_never": [
            "कॉल पर स्क्रीन शेयर या रिमोट एक्सेस न दें।",
            "OTP, PIN या पासवर्ड न बताएँ।",
            "किसी के भेजे ऐप इंस्टॉल न करें।",
        ],
        "en_never": [
            "Never share your screen or give remote access on a call.",
            "Never share an OTP, PIN or password.",
            "Never install an app someone sends you.",
        ],
        "hi_safe": [
            "नंबर कंपनी की आधिकारिक वेबसाइट, ऐप, कार्ड के पीछे या बिल से लें।",
            "बैंक से जुड़ी बात के लिए बैंक के आधिकारिक नंबर पर ही कॉल करें।",
            "पहले से इंस्टॉल कोई रिमोट ऐप हो तो हटा दें।",
        ],
        "en_safe": [
            "Take the number from the company's official website, app, the back of the card or a bill.",
            "For anything about your bank, call the bank's official number only.",
            "If a remote-access app is already installed, remove it.",
        ],
        "hi_affected": [
            "तुरंत बैंक को बताएँ और कार्ड, UPI और नेट बैंकिंग बंद करवाएँ।",
            "1930 पर कॉल करें और cybercrime.gov.in पर शिकायत करें।",
            "भरोसेमंद डिवाइस से पासवर्ड बदलें और 2FA चालू करें।",
        ],
        "en_affected": [
            "Tell your bank at once and get the card, UPI and net banking blocked.",
            "Call 1930 and report on cybercrime.gov.in.",
            "Change your passwords from a trusted device and turn on 2FA.",
        ],
        "sources": [SRC_CYBERCRIME, SRC_CFCFRMS, SRC_1930],
    },
    {
        "slug": "investment",
        "hi_title": "निवेश / ट्रेडिंग ठगी",
        "en_title": "Investment / trading scam",
        "hi_lead": "\"ट्रेडिंग ग्रुप\", \"पैसा दोगुना\", \"लाइक करो पैसे कमाओ\": पहले थोड़ा मुनाफ़ा दिखाया जाता है, फिर बड़ी रकम डालने पर निकासी रोक दी जाती है।",
        "en_lead": "\"Trading groups\", \"double your money\", \"get paid to like videos\": a small profit is shown first, then withdrawals stop once you invest a large amount.",
        "hi_signs": [
            "पक्का या तय मुनाफ़े का वादा।",
            "निवेश के लिए WhatsApp या Telegram ग्रुप में जुड़ने का दबाव।",
            "ऐप या वेबसाइट पर मुनाफ़ा दिखे लेकिन पैसा निकालने पर नई फ़ीस माँगी जाए।",
            "बहुत कम समय में बहुत ज़्यादा रिटर्न का दावा।",
        ],
        "en_signs": [
            "A guaranteed or fixed return.",
            "Pressure to join a WhatsApp or Telegram group to invest.",
            "A profit shown in an app or website, but a new fee demanded when you withdraw.",
            "A claim of very high returns in a very short time.",
        ],
        "hi_start": "शुरुआत आम तौर पर एक ग्रुप निमंत्रण, विज्ञापन या जान-पहचान वाले की तरह बात करने वाले अकाउंट से होती है।",
        "en_start": "It usually starts with a group invitation, an advert, or an account that talks like someone you know.",
        "hi_never": [
            "किसी अनजान ऐप, ग्रुप या व्यक्ति के खाते में पैसा न भेजें।",
            "निकासी के लिए नई फ़ीस न भरें।",
            "पक्के मुनाफ़े के वादे पर भरोसा न करें।",
        ],
        "en_never": [
            "Never send money to an unknown app, group or personal account.",
            "Never pay a new fee to release a withdrawal.",
            "Never trust a promise of guaranteed profit.",
        ],
        "hi_safe": [
            "जिस ब्रोकर या सलाहकार से निवेश कर रहे हैं, वह SEBI में रजिस्टर्ड है या नहीं, खुद जाँचें।",
            "पैसा सिर्फ़ अपने नाम के बैंक खाते और आधिकारिक चैनल से भेजें।",
            "जल्दबाज़ी में निवेश न करें; पहले लिखित जानकारी लें।",
        ],
        "en_safe": [
            "Check for yourself whether the broker or adviser is registered with SEBI.",
            "Move money only from a bank account in your own name, through official channels.",
            "Do not invest in a hurry; ask for the details in writing first.",
        ],
        "hi_affected": [
            "तुरंत 1930 पर कॉल करें और बैंक को बताएँ।",
            "स्वीकृति नंबर से cybercrime.gov.in पर शिकायत पूरी करें।",
            "ग्रुप, ऐप और भुगतान के स्क्रीनशॉट सुरक्षित रखें।",
        ],
        "en_affected": [
            "Call 1930 at once and tell your bank.",
            "Complete the complaint on cybercrime.gov.in with the acknowledgement number.",
            "Keep screenshots of the group, the app and the payments.",
        ],
        "sources": [SRC_CYBERCRIME, SRC_CFCFRMS, SRC_1930],
    },
    {
        "slug": "account-takeover",
        "hi_title": "सोशल मीडिया अकाउंट हैक",
        "en_title": "Social media account takeover",
        "hi_lead": "कोई आपके इंस्टाग्राम, फ़ेसबुक या WhatsApp में घुसकर आपके दोस्तों से पैसे या OTP माँगता है, या आपके नाम से धोखाधड़ी वाले मैसेज भेजता है।",
        "en_lead": "Someone gets into your Instagram, Facebook or WhatsApp and asks your friends for money or OTPs, or sends fraudulent messages in your name.",
        "hi_signs": [
            "अचानक लॉग आउट हो जाना और पासवर्ड काम न करना।",
            "आपके नाम से दोस्तों को पैसे या OTP माँगने वाले मैसेज जाना।",
            "ईमेल या फ़ोन पर \"लॉगिन की कोशिश\" के अलर्ट जो आपने नहीं किए।",
            "प्रोफ़ाइल की जानकारी या रिकवरी ईमेल बदला हुआ मिलना।",
        ],
        "en_signs": [
            "You are suddenly logged out and your password no longer works.",
            "Friends get messages from your account asking for money or OTPs.",
            "Login alerts arrive by email or SMS for attempts you did not make.",
            "Your profile details or recovery email have been changed.",
        ],
        "hi_start": "शुरुआत आम तौर पर किसी लुभावने लिंक, नकली लॉगिन पेज, या \"अकाउंट वेरिफ़ाई करो\" वाले मैसेज से होती है।",
        "en_start": "It usually starts with a tempting link, a fake login page, or a message asking you to \"verify your account\".",
        "hi_never": [
            "किसी लिंक से आए पेज पर सोशल मीडिया का पासवर्ड न डालें।",
            "किसी को भी लॉगिन कोड या 2FA कोड न बताएँ।",
            "पासवर्ड वही न रखें जो दूसरी साइटों पर है।",
        ],
        "en_never": [
            "Never enter your social media password on a page opened from a link.",
            "Never share a login code or a 2FA code with anyone.",
            "Never reuse the password you use elsewhere.",
        ],
        "hi_safe": [
            "उसी प्लेटफ़ॉर्म के आधिकारिक account recovery से अकाउंट वापस लें।",
            "भरोसेमंद डिवाइस से पासवर्ड बदलें और 2FA चालू करें।",
            "सभी अनजान सेशन साइन आउट करें और रिकवरी ईमेल-फ़ोन जाँचें।",
        ],
        "en_safe": [
            "Recover the account through that platform's own official process.",
            "Change the password from a trusted device and turn on 2FA.",
            "Sign out every session you do not recognise and check the recovery email and phone.",
        ],
        "hi_affected": [
            "अपने संपर्कों को बता दें कि आपके नाम से पैसे या OTP की माँग हो सकती है।",
            "पैसा चला गया हो तो 1930 पर कॉल करें और cybercrime.gov.in पर शिकायत करें।",
            "अकाउंट से जुड़ी सारी जानकारी और स्क्रीनशॉट रखें।",
        ],
        "en_affected": [
            "Tell your contacts that someone may ask them for money or OTPs in your name.",
            "If money was sent, call 1930 and report on cybercrime.gov.in.",
            "Keep everything related to the account and screenshots of it.",
        ],
        "sources": [SRC_CYBERCRIME, SRC_HELPLINES, SRC_1930],
    },
    {
        "slug": "digital-arrest",
        "hi_title": "डिजिटल अरेस्ट / नकली पुलिस",
        "en_title": "Digital arrest / fake police",
        "hi_lead": "वीडियो कॉल पर खुद को पुलिस, CBI या कस्टम अधिकारी बताकर कहा जाता है कि आपके नाम पर पार्सल या केस है, गिरफ़्तारी की धमकी दी जाती है और \"जाँच\" के नाम पर पैसे माँगे जाते हैं।",
        "en_lead": "A video call where the caller claims to be police, CBI or customs, says a parcel or a case is in your name, threatens arrest and demands money in the name of an \"investigation\".",
        "hi_signs": [
            "वीडियो कॉल पर वर्दी या दफ़्तर जैसा माहौल दिखाकर डराया जाए।",
            "बातचीत किसी से न बताने की सख़्त हिदायत दी जाए।",
            "\"जाँच के लिए\" पैसे एक खाते में भेजने को कहा जाए।",
            "लगातार कॉल पर बने रहने का दबाव, घंटों तक कॉल काटने न देना।",
        ],
        "en_signs": [
            "A video call staged to look like a uniform or an office, used to frighten you.",
            "A strict instruction to tell nobody about the conversation.",
            "Money asked to be transferred \"for the investigation\".",
            "Pressure to stay on the call for hours and not hang up.",
        ],
        "hi_start": "शुरुआत आम तौर पर एक अनजान कॉल से होती है जिसमें पार्सल, नंबर या दस्तावेज़ से जुड़ी कोई समस्या बताई जाती है।",
        "en_start": "It usually begins with an unexpected call about a problem with a parcel, a phone number or a document.",
        "hi_never": [
            "पुलिस या किसी जाँच के नाम पर पैसा न भेजें।",
            "कॉल पर OTP, बैंक जानकारी या दस्तावेज़ न दें।",
            "\"किसी को न बताएँ\" वाली हिदायत न मानें।",
        ],
        "en_never": [
            "Never send money in the name of police or an investigation.",
            "Never give an OTP, bank details or documents on a call.",
            "Never follow an instruction to tell nobody.",
        ],
        "hi_safe": [
            "पुलिस वीडियो कॉल पर पूछताछ या पैसा नहीं माँगती। कॉल काट दें।",
            "थाने या 1930 पर खुद जाँच करें।",
            "घर के किसी सदस्य को तुरंत बताएँ।",
        ],
        "en_safe": [
            "Police never question you or demand money over a video call. Hang up.",
            "Check for yourself with the police station or on 1930.",
            "Tell a family member immediately.",
        ],
        "hi_affected": [
            "1930 पर कॉल करें और cybercrime.gov.in पर शिकायत करें।",
            "कॉल, नंबर और स्क्रीनशॉट सुरक्षित रखें।",
            "पैसा चला गया हो तो बैंक को तुरंत बताएँ।",
        ],
        "en_affected": [
            "Call 1930 and report on cybercrime.gov.in.",
            "Keep the call details, the number and screenshots.",
            "If money was sent, tell your bank immediately.",
        ],
        "sources": [SRC_CYBERCRIME, SRC_HELPLINES, SRC_1930],
    },
    {
        "slug": "shopping-delivery",
        "hi_title": "ऑनलाइन शॉपिंग / डिलीवरी ठगी",
        "en_title": "Online shopping / delivery scam",
        "hi_lead": "\"कस्टम शुल्क भरो\", \"डिलीवरी फेल हो गई, दोबारा भेजने के लिए भुगतान करें\" जैसे मैसेज, या ऐसा दुकानदार जो पैसा लेकर सामान नहीं भेजता।",
        "en_lead": "Messages like \"pay the customs fee\" or \"delivery failed, pay to resend\", or a seller who takes the money and never ships.",
        "hi_signs": [
            "जिस ऑर्डर के बारे में आपको पता ही न हो, उसके लिए भुगतान माँगा जाए।",
            "भुगतान किसी व्यक्तिगत UPI ID या QR पर करने को कहा जाए।",
            "दुकान का पता, फ़ोन या समीक्षा कहीं न मिले।",
            "बहुत कम कीमत पर महँगा सामान, और भुगतान पहले करने की शर्त।",
        ],
        "en_signs": [
            "A payment demanded for an order you know nothing about.",
            "Payment asked to a personal UPI ID or a QR code.",
            "No address, phone number or reviews for the shop anywhere.",
            "An expensive item at a very low price, with payment demanded up front.",
        ],
        "hi_start": "शुरुआत आम तौर पर एक SMS, सोशल मीडिया विज्ञापन या अनजान वेबसाइट से होती है जो सस्ता ऑफ़र दिखाती है।",
        "en_start": "It usually starts with an SMS, a social media advert or an unfamiliar website showing a cheap offer.",
        "hi_never": [
            "किसी के भेजे लिंक से भुगतान न करें।",
            "अनजान व्यक्ति के UPI ID या QR पर पैसा न भेजें।",
            "\"रिफ़ंड\" के नाम पर OTP या कार्ड नंबर न दें।",
        ],
        "en_never": [
            "Never pay through a link someone sent you.",
            "Never send money to a personal UPI ID or QR you were given.",
            "Never give an OTP or card number for a \"refund\".",
        ],
        "hi_safe": [
            "भुगतान भरोसेमंद ऐप या वेबसाइट के अंदर ही करें।",
            "दुकानदार का पता, फ़ोन और समीक्षा पहले देखें।",
            "डिलीवरी की स्थिति कूरियर कंपनी की आधिकारिक साइट से जाँचें।",
        ],
        "en_safe": [
            "Pay inside a trusted app or website only.",
            "Check the seller's address, phone number and reviews first.",
            "Check the delivery status on the courier's official site.",
        ],
        "hi_affected": [
            "दुकान या ऐप में शिकायत दर्ज करें और भुगतान का सबूत रखें।",
            "पैसा ठगी से गया हो तो 1930 पर कॉल करें।",
            "cybercrime.gov.in पर शिकायत करें और उपभोक्ता शिकायत के विकल्प भी देखें।",
        ],
        "en_affected": [
            "Raise a complaint inside the shop or app and keep proof of payment.",
            "If the money was taken by fraud, call 1930.",
            "Report on cybercrime.gov.in, and look at the consumer complaint options too.",
        ],
        "sources": [SRC_CYBERCRIME, SRC_CHAKSHU, SRC_1930],
    },
    {
        "slug": "remote-access",
        "hi_title": "रिमोट एक्सेस / स्क्रीन शेयर",
        "en_title": "Remote access / screen sharing",
        "hi_lead": "कॉल करने वाला AnyDesk, TeamViewer या कोई \"सपोर्ट\" ऐप डालने और स्क्रीन शेयर करने को कहता है। ऐसा करते ही आपका बैंकिंग ऐप और SMS उसके सामने खुल जाते हैं।",
        "en_lead": "A caller asks you to install AnyDesk, TeamViewer or a \"support\" app and share your screen. The moment you do, your banking app and your SMS are open in front of them.",
        "hi_signs": [
            "कॉल पर तुरंत कोई ऐप डाउनलोड करने को कहा जाए।",
            "\"स्क्रीन देखकर ही समस्या ठीक होगी\" वाली बात।",
            "ऐप डालने के बाद एक कोड बताने को कहा जाए।",
            "उसी समय खाते से पैसा कटने के SMS आने लगें।",
        ],
        "en_signs": [
            "A caller asks you to download an app straight away.",
            "\"We can only fix it if we can see your screen.\"",
            "You are asked to read out a code after installing the app.",
            "SMS alerts about money leaving the account start arriving at the same time.",
        ],
        "hi_start": "शुरुआत आम तौर पर किसी समस्या के बहाने आई कॉल से होती है, जैसे बैंक, बीमा, या ऑनलाइन खरीदारी में दिक्कत।",
        "en_start": "It usually begins with a call about a problem, such as an issue with your bank, insurance or an online purchase.",
        "hi_never": [
            "किसी कॉलर के कहने पर स्क्रीन शेयर न करें।",
            "AnyDesk, TeamViewer या अनजान \"सपोर्ट\" ऐप न डालें।",
            "ऐप का कोड या OTP किसी को न बताएँ।",
        ],
        "en_never": [
            "Never share your screen because a caller asked.",
            "Never install AnyDesk, TeamViewer or an unknown \"support\" app.",
            "Never read out an app code or an OTP.",
        ],
        "hi_safe": [
            "समस्या हो तो कंपनी के आधिकारिक नंबर पर खुद कॉल करें।",
            "पहले से कोई रिमोट ऐप इंस्टॉल हो तो हटा दें।",
            "बैंकिंग ऐप में लॉगिन अलर्ट चालू रखें।",
        ],
        "en_safe": [
            "If you have a problem, call the company's official number yourself.",
            "If a remote app is already installed, remove it.",
            "Keep login alerts switched on in your banking app.",
        ],
        "hi_affected": [
            "तुरंत बैंक को बताएँ और कार्ड, UPI और नेट बैंकिंग बंद करवाएँ।",
            "ऐप हटाएँ, 1930 पर कॉल करें और cybercrime.gov.in पर शिकायत करें।",
            "भरोसेमंद डिवाइस से पासवर्ड बदलें और 2FA चालू करें।",
        ],
        "en_affected": [
            "Tell your bank at once and get the card, UPI and net banking blocked.",
            "Remove the app, call 1930 and report on cybercrime.gov.in.",
            "Change your passwords from a trusted device and turn on 2FA.",
        ],
        "sources": [SRC_CYBERCRIME, SRC_CFCFRMS, SRC_1930],
    },
]


# ---------------------------------------------------------------------------
# Interactive content for Milestone 5.
#
# House rule for this file: a quiz explanation or a practice hint may only
# restate something the matching scam page already says. Nothing new is
# claimed here. Every item carries the slug of the page it comes from so the
# reader can go and read it.
# ---------------------------------------------------------------------------

# What a scam asks for. Used by the filters on /scams/.
NEEDS = [
    ("otp-pin", "OTP या PIN", "OTP or PIN"),
    ("money", "पैसा", "Money"),
    ("access", "फ़ोन का रिमोट एक्सेस", "Remote access"),
    ("info", "निजी जानकारी", "Personal details"),
]

# Who a page is most useful for. This is a reading aid, not a claim about who
# gets targeted.
WHO = [
    ("everyone", "हर कोई", "Everyone"),
    ("students", "छात्र और नौकरी खोजने वाले", "Students and job seekers"),
    ("families", "परिवार और बुज़ुर्ग", "Families and older people"),
    ("women", "महिलाएँ", "Women"),
    ("investors", "निवेशक", "Investors"),
    ("shoppers", "ऑनलाइन खरीदारी करने वाले", "Online shoppers"),
]

SCAM_TAGS = {
    "upi-otp": (["otp-pin", "money"], ["everyone"]),
    "phishing": (["otp-pin", "info"], ["everyone"]),
    "job": (["money", "info"], ["students"]),
    "loan-app": (["money", "access", "info"], ["students", "families"]),
    "lottery-kyc": (["money", "otp-pin"], ["families"]),
    "sextortion": (["money"], ["women", "students"]),
    "customer-care": (["access", "otp-pin"], ["everyone", "families"]),
    "investment": (["money"], ["investors"]),
    "account-takeover": (["info", "otp-pin"], ["everyone", "students"]),
    "digital-arrest": (["money", "info"], ["families", "everyone"]),
    "shopping-delivery": (["money", "otp-pin"], ["shoppers"]),
    "remote-access": (["access", "otp-pin"], ["everyone", "families"]),
}

# One question per scam page, twelve in all.
QUIZ = [
    {
        "slug": "upi-otp",
        "q_hi": "एक अनजान व्यक्ति WhatsApp पर कहता है कि उसने गलती से आपके खाते में ₹2,000 भेज दिए हैं और वापस लेने के लिए आपको QR स्कैन करके UPI PIN डालना होगा। आप क्या करेंगे?",
        "q_en": "A stranger on WhatsApp says they sent ₹2,000 to your account by mistake and you must scan a QR code and enter your UPI PIN to send it back. What do you do?",
        "opts_hi": [
            "QR स्कैन करके PIN डाल दें, पैसा तो उनका ही है।",
            "कुछ न करें। अपने ऐप में देखें कि पैसा सच में आया या नहीं, और PIN या OTP किसी को न बताएँ।",
            "स्क्रीन शेयर कर दें ताकि वे खुद देख लें।",
        ],
        "opts_en": [
            "Scan the QR and enter the PIN, the money is theirs anyway.",
            "Do nothing of the sort. Check inside your own app whether the money actually arrived, and never share the PIN or an OTP.",
            "Share your screen so they can do it themselves.",
        ],
        "ans": 1,
        "why_hi": "पेज कहता है: पैसा आने के लिए OTP या PIN कभी नहीं लगता। OTP तब आता है जब पैसा कट रहा हो, और PIN डालने का मतलब है भुगतान को मंज़ूरी देना। कलेक्ट रिक्वेस्ट भी तभी स्वीकार करें जब आपने खुद पैसा भेजने का सोचा हो।",
        "why_en": "The page says receiving money never needs an OTP or a PIN. An OTP arrives when money is being taken, and entering your PIN authorises a payment. Accept a collect request only when you meant to send money yourself.",
    },
    {
        "slug": "phishing",
        "q_hi": "SMS आता है: \"आपका बिजली कनेक्शन आज कट जाएगा, यहाँ बिल भरें\" और साथ में एक लिंक है जो बिल्कुल आपकी बिजली कंपनी जैसा दिखता है। आप क्या करेंगे?",
        "q_en": "An SMS says \"your electricity connection is cut today, pay the bill here\" and carries a link that looks exactly like your electricity company. What do you do?",
        "opts_hi": [
            "लिंक खोलकर तुरंत बिल भर दें।",
            "लिंक खोलें, पर OTP न डालें।",
            "लिंक न खोलें। अपने ऐप या आधिकारिक वेबसाइट पर बिल की स्थिति खुद देखें।",
        ],
        "opts_en": [
            "Open the link and pay at once.",
            "Open the link but do not enter the OTP.",
            "Do not open it. Check the bill in your own app or on the official website.",
        ],
        "ans": 2,
        "why_hi": "पेज कहता है: नकली लिंक असली जैसा दिख सकता है और पता एक अक्षर से अलग हो सकता है। मैसेज के लिंक से बैंक या किसी खाते में लॉगिन न करें, और लिंक से खुले पेज पर OTP, PIN, कार्ड नंबर या पासवर्ड न डालें।",
        "why_en": "The page says a fake link can look like the real thing and the address can differ by a single character. Never log in to your bank or any account from a link in a message, and never type an OTP, PIN, card number or password on a page opened from a link.",
    },
    {
        "slug": "job",
        "q_hi": "Telegram पर मैसेज आता है: \"घर से काम, रोज़ ₹2,000\"। शुरू करने के लिए ₹500 का रजिस्ट्रेशन माँगा जाता है। आप क्या करेंगे?",
        "q_en": "A Telegram message says \"work from home, ₹2,000 a day\". To start, they ask for a ₹500 registration fee. What do you do?",
        "opts_hi": [
            "₹500 दे दें, रकम छोटी है।",
            "नौकरी के लिए पैसे न दें। कंपनी का नाम, पता और भर्ती करने वाले को उसके अपने लिंक से नहीं, अलग से जाँचें।",
            "भरोसा बनाने के लिए आधार और पासबुक की फ़ोटो भेज दें।",
        ],
        "opts_en": [
            "Pay the ₹500, it is a small amount.",
            "Never pay for a job. Check the company name, address and recruiter independently, not through their own link.",
            "Send Aadhaar and passbook photos to build trust.",
        ],
        "ans": 1,
        "why_hi": "पेज कहता है: नौकरी के लिए कभी पैसे न दें, अनजान भर्ती करने वाले को आधार, PAN या पासबुक की फ़ोटो न भेजें, और पैसा निकालने के लिए और पैसा जमा न करें।",
        "why_en": "The page says never pay to get a job, never send Aadhaar, PAN or passbook photos to an unknown recruiter, and never deposit more money to release a withdrawal.",
    },
    {
        "slug": "loan-app",
        "q_hi": "एक ऐप तुरंत लोन देने का दावा करता है और इंस्टॉल करते ही कॉन्टैक्ट्स, फ़ोटो और गैलरी की अनुमति माँगता है। आप क्या करेंगे?",
        "q_en": "An app promises an instant loan and, as soon as it is installed, asks for permission to your contacts, photos and gallery. What do you do?",
        "opts_hi": [
            "अनुमति दे दें, लोन ज़रूरी है।",
            "अनुमति न दें और ऐप न रखें। उधार सिर्फ़ बैंक या RBI-रजिस्टर्ड NBFC से लें।",
            "ऐप स्टोर के बाहर से APK डाउनलोड कर लें।",
        ],
        "opts_en": [
            "Allow it, the loan matters.",
            "Do not allow it and do not keep the app. Borrow only from a bank or an RBI-registered NBFC.",
            "Download an APK from outside the app store.",
        ],
        "ans": 1,
        "why_hi": "पेज कहता है: लोन ऐप कॉन्टैक्ट्स, फ़ोटो और गैलरी लेकर ब्लैकमेल करते हैं और उधार से कहीं ज़्यादा माँगते हैं। कॉन्टैक्ट्स, फ़ोटो या गैलरी की अनुमति कभी न दें, स्टोर के बाहर का APK न डालें, और ब्लैकमेल करने वाले को पैसा न दें।",
        "why_en": "The page says loan apps take your contacts, photos and gallery to blackmail you and demand far more than you borrowed. Never grant contacts, photos or gallery permission, never install an APK from outside the app store, and never pay a blackmailer.",
    },
    {
        "slug": "lottery-kyc",
        "q_hi": "मैसेज आता है: \"आपने ₹25 लाख का इनाम जीता है। इनाम पाने के लिए ₹5,000 का टैक्स भेजें।\" आप क्या करेंगे?",
        "q_en": "A message says \"you have won ₹25 lakh. Send ₹5,000 tax to receive the prize.\" What do you do?",
        "opts_hi": [
            "₹5,000 भेज दें, इनाम बड़ा है।",
            "KYC के नाम पर भेजे गए लिंक पर बैंक डिटेल भर दें।",
            "इनाम के लिए पैसा न भेजें। जिस लॉटरी में आपने हिस्सा ही नहीं लिया, उसे जीता हुआ न मानें।",
        ],
        "opts_en": [
            "Send the ₹5,000, the prize is big.",
            "Fill in your bank details on the KYC link.",
            "Send nothing to release a prize. Assume you cannot win a lottery you never entered.",
        ],
        "ans": 2,
        "why_hi": "पेज कहता है: ऐसे मैसेज लालच या डर पर चलते हैं और आख़िर में छोटी फीस या OTP माँगते हैं। इनाम दिलाने के लिए पैसा न भेजें, KYC के नाम पर आए लिंक पर बैंक डिटेल न भरें, और बिल या KYC की स्थिति अपने ऐप, शाखा या आधिकारिक वेबसाइट पर देखें।",
        "why_en": "The page says these messages run on greed or fear and end up asking for a small fee or an OTP. Never send money to release a prize, never enter bank details on a link sent in the name of KYC, and check a bill or KYC status in your own app, at the branch or on the official website.",
    },
    {
        "slug": "sextortion",
        "q_hi": "एक अनजान प्रोफ़ाइल से वीडियो कॉल आती है। कुछ देर बाद वही व्यक्ति आपकी एक मॉर्फ्ड फ़ोटो भेजकर कहता है कि सबको भेज देगा अगर ₹20,000 नहीं दिए। आप क्या करेंगे?",
        "q_en": "A video call comes from an unknown profile. A little later the same person sends a morphed photo of you and says it goes to everyone unless you pay ₹20,000. What do you do?",
        "opts_hi": [
            "₹20,000 दे दें ताकि वे चुप रहें।",
            "पैसा न दें। सबूत सँभालें, भरोसेमंद किसी को बताएँ और शिकायत करें।",
            "और फ़ोटो भेजकर सफ़ाई देने की कोशिश करें।",
        ],
        "opts_en": [
            "Pay the ₹20,000 so they stay quiet.",
            "Do not pay. Keep the evidence, tell someone you trust and report it.",
            "Send more photos to explain yourself.",
        ],
        "ans": 1,
        "why_hi": "पेज कहता है: पैसा देने से माँगें बढ़ती हैं और ख़त्म नहीं होतीं। और फ़ोटो, वीडियो या निजी जानकारी न भेजें, और भरोसेमंद किसी को बताएँ, अकेले न उठाएँ। शिकायत के कदम \"ठगी हो गई\" वाले पेज पर दिए हैं।",
        "why_en": "The page says paying increases the demands and does not end them. Never send more photos, video or personal details, and tell someone you trust rather than carrying it alone. The reporting steps are on the if-scammed page.",
    },
    {
        "slug": "customer-care",
        "q_hi": "आपको अपने बैंक के कस्टमर केयर नंबर की ज़रूरत है। नंबर कहाँ से लेंगे?",
        "q_en": "You need your bank's customer care number. Where do you take it from?",
        "opts_hi": [
            "सर्च रिज़ल्ट में सबसे ऊपर दिख रहा नंबर मिला लें।",
            "बैंक की आधिकारिक वेबसाइट, ऐप या कार्ड के पीछे से।",
            "मैसेज में आए नंबर पर कॉल करें।",
        ],
        "opts_en": [
            "Use the number at the top of the search results.",
            "From the bank's official website, its app, or the back of the card.",
            "Call the number that came in the message.",
        ],
        "ans": 1,
        "why_hi": "पेज कहता है: कस्टमर केयर नंबर खोजने पर नकली नंबर मिल सकता है। नंबर कंपनी की आधिकारिक वेबसाइट, ऐप, कार्ड के पीछे या बिल से लें, और कॉल पर स्क्रीन शेयर या रिमोट एक्सेस न दें।",
        "why_en": "The page says searching for a customer care number can land you on a scam number. Take the number from the company's official website, app, the back of the card or a bill, and never share your screen or give remote access on a call.",
    },
    {
        "slug": "investment",
        "q_hi": "एक \"ट्रेडिंग ग्रुप\" कहता है कि ₹10,000 लगाओ और रोज़ मुनाफ़ा मिलेगा। शुरू में थोड़ा मुनाफ़ा दिखता भी है, फिर पैसा निकालने पर नई फीस माँगी जाती है। आप क्या करेंगे?",
        "q_en": "A \"trading group\" says put in ₹10,000 and earn daily. A little profit does show at first, then a new fee appears when you try to withdraw. What do you do?",
        "opts_hi": [
            "फीस भरकर पैसा निकालने की कोशिश करें।",
            "मुनाफ़ा दिख रहा है, इसलिए और पैसा लगाएँ।",
            "रुक जाएँ। जिस ब्रोकर या सलाहकार से पैसा जा रहा है, वह SEBI में रजिस्टर्ड है या नहीं, खुद जाँचें।",
        ],
        "opts_en": [
            "Pay the fee to release the money.",
            "It is showing profit, so put in more.",
            "Stop. Check for yourself whether the broker or adviser you are paying is registered with SEBI.",
        ],
        "ans": 2,
        "why_hi": "पेज कहता है: पहले छोटा मुनाफ़ा दिखाया जाता है, फिर बड़ी रकम लगने के बाद निकासी रुक जाती है। निकासी के लिए नई फीस न भरें, गारंटीड मुनाफ़े के दावे पर भरोसा न करें, और अनजान ऐप, ग्रुप या निजी खाते में पैसा न भेजें।",
        "why_en": "The page says a small profit is shown first, then withdrawals stop once a large amount is in. Never pay a new fee to release a withdrawal, never trust a promise of guaranteed profit, and never send money to an unknown app, group or personal account.",
    },
    {
        "slug": "account-takeover",
        "q_hi": "आपके दोस्त का WhatsApp अकाउंट मैसेज करता है कि उसका अकाउंट फँस गया है और आपको आए 6 अंकों का कोड भेज दे। आप क्या करेंगे?",
        "q_en": "Your friend's WhatsApp account messages you that it is locked out and asks you to send the six-digit code you just received. What do you do?",
        "opts_hi": [
            "कोड भेज दें, दोस्त ही है।",
            "कोड न भेजें। दोस्त को फ़ोन पर कॉल करके खुद जाँचें, और मामला प्लेटफ़ॉर्म के आधिकारिक तरीके से सुलझाएँ।",
            "अपना पासवर्ड भी भेज दें।",
        ],
        "opts_en": [
            "Send the code, it is a friend.",
            "Do not send it. Call the friend on the phone to check, and settle it through the platform's own official route.",
            "Send your password as well.",
        ],
        "ans": 1,
        "why_hi": "पेज कहता है: लॉगिन या 2FA कोड किसी को न दें, और लिंक से खुले पेज पर सोशल मीडिया पासवर्ड न डालें। अकाउंट उस प्लेटफ़ॉर्म के अपने आधिकारिक तरीके से वापस लें, पासवर्ड बदलें और 2FA चालू करें।",
        "why_en": "The page says never share a login code or a 2FA code with anyone, and never enter a social media password on a page opened from a link. Recover the account through the platform's own official process, change the password and turn on 2FA.",
    },
    {
        "slug": "digital-arrest",
        "q_hi": "वीडियो कॉल पर कोई खुद को पुलिस अधिकारी बताता है, कहता है आपके आधार पर भेजे पार्सल में अवैध सामान मिला है, गिरफ़्तारी होगी, और \"जाँच\" के नाम पर ₹1 लाख माँगता है। साथ में कहता है किसी को न बताएँ। आप क्या करेंगे?",
        "q_en": "On a video call someone says they are a police officer, that a parcel sent on your Aadhaar held illegal goods, that you will be arrested, and asks for ₹1 lakh for the \"investigation\". They also say to tell nobody. What do you do?",
        "opts_hi": [
            "पैसा भेज दें ताकि मामला बढ़े नहीं।",
            "कॉल काट दें। पुलिस वीडियो कॉल पर पूछताछ या पैसा नहीं माँगती। परिवार को तुरंत बताएँ।",
            "बात मान लें और किसी को न बताएँ।",
        ],
        "opts_en": [
            "Pay so the case does not grow.",
            "Hang up. Police never question you or demand money over a video call. Tell your family at once.",
            "Do as they say and tell nobody.",
        ],
        "ans": 1,
        "why_hi": "पेज कहता है: पुलिस वीडियो कॉल पर पूछताछ या पैसा नहीं माँगती। कॉल काटें, पुलिस थाने या 1930 पर खुद जाँचें, और परिवार को तुरंत बताएँ। \"किसी को न बताएँ\" कहने वाली बात कभी न मानें।",
        "why_en": "The page says police never question you or demand money over a video call. Hang up, check for yourself with the police station or on 1930, and tell a family member immediately. Never follow an instruction to tell nobody.",
    },
    {
        "slug": "shopping-delivery",
        "q_hi": "ऑनलाइन खरीदी चीज़ के लिए मैसेज आता है: \"डिलीवरी फेल हो गई, ₹99 भेजकर दोबारा डिलीवरी करवाएँ\" और साथ में एक UPI ID दी गई है। आप क्या करेंगे?",
        "q_en": "A message about something you ordered online says \"delivery failed, send ₹99 to have it delivered again\" and gives a UPI ID. What do you do?",
        "opts_hi": [
            "UPI ID पर ₹99 भेज दें।",
            "मैसेज के लिंक से भुगतान कर दें।",
            "पैसा न भेजें। डिलीवरी की स्थिति कूरियर की आधिकारिक साइट पर खुद देखें, और भुगतान सिर्फ़ भरोसेमंद ऐप या वेबसाइट के अंदर करें।",
        ],
        "opts_en": [
            "Send ₹99 to the UPI ID.",
            "Pay through the link in the message.",
            "Do not pay. Check the delivery status on the courier's official site, and pay only inside a trusted app or website.",
        ],
        "ans": 2,
        "why_hi": "पेज कहता है: किसी के भेजे लिंक से भुगतान न करें और किसी के दिए निजी UPI ID या QR पर पैसा न भेजें। \"रिफ़ंड\" के नाम पर OTP या कार्ड नंबर भी न दें।",
        "why_en": "The page says never pay through a link someone sent you and never send money to a personal UPI ID or QR you were given. Never give an OTP or card number for a \"refund\" either.",
    },
    {
        "slug": "remote-access",
        "q_hi": "बैंक से होने का दावा करने वाला कॉल करता है और कहता है कि \"सिस्टम देखने\" के लिए AnyDesk डालकर स्क्रीन शेयर करें। आप क्या करेंगे?",
        "q_en": "A caller claiming to be from your bank asks you to install AnyDesk and share your screen so they can \"check the system\". What do you do?",
        "opts_hi": [
            "स्क्रीन शेयर कर दें, कॉल बैंक से ही है।",
            "ऐप न डालें और स्क्रीन शेयर न करें। ज़रूरत हो तो बैंक के आधिकारिक नंबर पर खुद कॉल करें।",
            "सिर्फ़ पाँच मिनट के लिए शेयर कर दें।",
        ],
        "opts_en": [
            "Share the screen, the call is from the bank.",
            "Do not install it and do not share your screen. If you need help, call the bank's official number yourself.",
            "Share it for five minutes only.",
        ],
        "ans": 1,
        "why_hi": "पेज कहता है: कॉलर के कहने पर स्क्रीन शेयर न करें, AnyDesk, TeamViewer या अनजान \"सपोर्ट\" ऐप न डालें, और ऐप कोड या OTP न पढ़ें। ऐप पहले से हो तो हटा दें और बैंकिंग ऐप में लॉगिन अलर्ट चालू रखें।",
        "why_en": "The page says never share your screen because a caller asked, never install AnyDesk, TeamViewer or an unknown support app, and never read out an app code or an OTP. Remove a remote app that is already installed and keep login alerts on.",
    },
]

# Training messages for the practice page. Everything here is invented. The
# addresses end in .invalid, which can never resolve, and the phone number is
# masked, so nothing in a sample can be clicked into or called by accident.
PRACTICE = [
    {
        "slug": "shopping-delivery",
        "kind_hi": "SMS", "kind_en": "SMS",
        "from_hi": "अनजान नंबर", "from_en": "Unknown number",
        "body_hi": "आपका पार्सल रास्ते में रुक गया है। पता अधूरा है। 24 घंटे में ₹25 री-डिलीवरी चार्ज भरें, वरना पार्सल वापस चला जाएगा: track-parcel-delivery.invalid/pay",
        "body_en": "Your parcel is stuck in transit. Address incomplete. Pay the ₹25 re-delivery charge within 24 hours, or the parcel goes back: track-parcel-delivery.invalid/pay",
        "signs": [
            {"hi": "24 घंटे की समय-सीमा और \"वरना पार्सल वापस\" की धमकी।", "en": "A 24-hour deadline and the threat that the parcel goes back.",
             "ok": True,
             "why_hi": "जल्दी में फ़ैसला कराना ठगी का आम तरीका है। डिलीवरी की स्थिति कूरियर की आधिकारिक साइट पर खुद देखें।",
             "why_en": "Rushing you into a decision is a common scam method. Check the delivery status on the courier's official site yourself."},
            {"hi": "भुगतान के लिए एक लिंक भेजा गया है।", "en": "A link is sent to take the payment.",
             "ok": True,
             "why_hi": "किसी के भेजे लिंक से भुगतान न करें; भुगतान सिर्फ़ भरोसेमंद ऐप या वेबसाइट के अंदर करें।",
             "why_en": "Never pay through a link someone sent you; pay only inside a trusted app or website."},
            {"hi": "रकम बहुत छोटी (₹25) माँगी गई है।", "en": "The amount asked for is very small (₹25).",
             "ok": True,
             "why_hi": "छोटी रकम देखकर लोग लिंक खोल लेते हैं। रकम छोटी हो तब भी लिंक और भुगतान का तरीका जाँचें।",
             "why_en": "A small amount makes people open the link. Even when the amount is small, check the link and the way you are being asked to pay."},
            {"hi": "संदेश में पार्सल का ज़िक्र है।", "en": "The message mentions a parcel.",
             "ok": False,
             "why_hi": "पार्सल का ज़िक्र होना अपने आप में ख़तरे का संकेत नहीं है। संकेत यह है कि पैसा लिंक से माँगा जा रहा है।",
             "why_en": "Mentioning a parcel is not a warning sign by itself. The sign is that money is being asked for through a link."},
        ],
    },
    {
        "slug": "phishing",
        "kind_hi": "SMS", "kind_en": "SMS",
        "from_hi": "अनजान नंबर", "from_en": "Unknown number",
        "body_hi": "प्रिय ग्राहक, आपका KYC अपडेट नहीं हुआ है। आज रात 12 बजे आपका खाता बंद कर दिया जाएगा। तुरंत अपडेट करें: kyc-update-bank.invalid और अपना OTP दर्ज करें।",
        "body_en": "Dear customer, your KYC is not updated. Your account will be closed tonight at 12. Update now: kyc-update-bank.invalid and enter your OTP.",
        "signs": [
            {"hi": "खाता बंद होने का डर दिखाया गया है।", "en": "It uses the fear of the account being closed.",
             "ok": True,
             "why_hi": "डर या लालच पर फ़ैसला कराना ठगी का तरीका है। KYC की स्थिति अपने ऐप, शाखा या आधिकारिक वेबसाइट पर देखें।",
             "why_en": "Making you decide through fear or greed is a scam method. Check KYC status in your own app, at the branch or on the official website."},
            {"hi": "OTP दर्ज करने को कहा गया है।", "en": "It asks you to enter an OTP.",
             "ok": True,
             "why_hi": "OTP, PIN, कार्ड नंबर या पासवर्ड लिंक से खुले पेज पर कभी न डालें।",
             "why_en": "Never type an OTP, PIN, card number or password on a page opened from a link."},
            {"hi": "KYC अपडेट के लिए लिंक भेजा गया है।", "en": "It sends a link to update KYC.",
             "ok": True,
             "why_hi": "बैंक या कोई आधिकारिक संस्था KYC के नाम पर SMS लिंक से बैंक डिटेल नहीं माँगती। साइट खुद खोलें।",
             "why_en": "A bank or an official body does not collect bank details through an SMS link in the name of KYC. Open the site yourself."},
            {"hi": "संदेश बैंक जैसी भाषा में लिखा है।", "en": "The message is written in the language a bank would use.",
             "ok": False,
             "why_hi": "ठग भी बैंक जैसी भाषा लिखते हैं। भाषा से सच्चाई तय नहीं होती; लिंक और OTP की माँग असली संकेत हैं।",
             "why_en": "Scammers write in a bank's language too. The wording does not settle whether a message is real; the link and the request for an OTP do."},
        ],
    },
    {
        "slug": "job",
        "kind_hi": "WhatsApp", "kind_en": "WhatsApp",
        "from_hi": "अनजान नंबर 98••••••21", "from_en": "Unknown number 98••••••21",
        "body_hi": "घर बैठे काम! रोज़ ₹2,000 कमाएँ। शुरू करने के लिए ₹500 रजिस्ट्रेशन फीस और आधार कार्ड की फ़ोटो भेजें।",
        "body_en": "Work from home! Earn ₹2,000 a day. To start, send the ₹500 registration fee and a photo of your Aadhaar card.",
        "signs": [
            {"hi": "नौकरी शुरू करने के लिए पैसा माँगा गया है।", "en": "It asks for money to start the job.",
             "ok": True,
             "why_hi": "नौकरी के लिए कभी पैसे न दें।",
             "why_en": "Never pay to get a job."},
            {"hi": "आधार कार्ड की फ़ोटो माँगी गई है।", "en": "It asks for a photo of your Aadhaar card.",
             "ok": True,
             "why_hi": "अनजान भर्ती करने वाले को आधार, PAN या पासबुक की फ़ोटो न भेजें।",
             "why_en": "Never send photos of Aadhaar, PAN or a passbook to an unknown recruiter."},
            {"hi": "रोज़ ₹2,000 कमाने का बहुत बड़ा दावा है।", "en": "It makes a very big promise of ₹2,000 a day.",
             "ok": True,
             "why_hi": "बहुत ज़्यादा कमाई का दावा ऐसे ही मैसेज में आता है। कंपनी का नाम, पता और भर्ती करने वाले को अलग से जाँचें।",
             "why_en": "A promise of unusually high earnings is how these messages work. Check the company name, address and recruiter independently."},
            {"hi": "काम घर से करने की बात है।", "en": "It is a work-from-home job.",
             "ok": False,
             "why_hi": "घर से काम करना अपने आप में ठगी नहीं है। संकेत पैसा, दस्तावेज़ और कमाई के दावे हैं।",
             "why_en": "Working from home is not a scam in itself. The signs are the money, the documents and the earnings claim."},
        ],
    },
    {
        "slug": "digital-arrest",
        "kind_hi": "फ़ोन कॉल", "kind_en": "Phone call",
        "from_hi": "अनजान नंबर", "from_en": "Unknown number",
        "body_hi": "\"मैं CBI अधिकारी बोल रहा हूँ। आपके आधार कार्ड पर भेजे पार्सल में अवैध सामान मिला है। यह मामला गोपनीय है, किसी को न बताएँ। वीडियो कॉल पर आइए और ₹50,000 का वेरिफिकेशन कीजिए, वरना गिरफ़्तारी होगी।\"",
        "body_en": "\"I am a CBI officer. A parcel sent on your Aadhaar card held illegal goods. This case is confidential, tell nobody. Come on a video call and complete a ₹50,000 verification, or you will be arrested.\"",
        "signs": [
            {"hi": "गिरफ़्तारी की धमकी दी गई है।", "en": "It threatens arrest.",
             "ok": True,
             "why_hi": "पुलिस वीडियो कॉल पर पूछताछ या पैसा नहीं माँगती। कॉल काटें और पुलिस थाने या 1930 पर खुद जाँचें।",
             "why_en": "Police never question you or demand money over a video call. Hang up and check for yourself with the police station or on 1930."},
            {"hi": "\"किसी को न बताएँ\" कहा गया है।", "en": "It says to tell nobody.",
             "ok": True,
             "why_hi": "किसी को न बताने की शर्त कभी न मानें। परिवार को तुरंत बताएँ।",
             "why_en": "Never follow an instruction to tell nobody. Tell a family member immediately."},
            {"hi": "वीडियो कॉल पर पैसे या \"वेरिफिकेशन\" की माँग है।", "en": "It asks for money or a \"verification\" over a video call.",
             "ok": True,
             "why_hi": "पुलिस या जाँच के नाम पर पैसा न भेजें, और कॉल पर OTP, बैंक डिटेल या दस्तावेज़ न दें।",
             "why_en": "Never send money in the name of police or an investigation, and never give an OTP, bank details or documents on a call."},
            {"hi": "कॉलर ने अपना विभाग बताया है (CBI)।", "en": "The caller names a department (CBI).",
             "ok": False,
             "why_hi": "बड़े विभाग का नाम लेना भरोसा बनाने का तरीका है। नाम से सच्चाई तय नहीं होती; असली संकेत धमकी, गोपनीयता और पैसे की माँग हैं।",
             "why_en": "Naming a big department is how trust is built. The name does not settle whether the call is real; the threat, the secrecy and the demand for money are the real signs."},
        ],
    },
]

# Printable checklist. Plain statements a person can tick off on paper.
CHECKLIST = [
    {
        "hi": "खाते और लॉगिन", "en": "Accounts and logins",
        "items": [
            ("हर अहम खाते पर दो-कदम पुष्टि (2FA) चालू है।",
             "Two-step verification (2FA) is on for every important account."),
            ("हर खाते का पासवर्ड अलग है और कहीं दोबारा इस्तेमाल नहीं हुआ।",
             "Every account has its own password, not reused anywhere."),
            ("रिकवरी ईमेल और फ़ोन नंबर अपडेट हैं।",
             "Recovery email and phone number are up to date."),
            ("जो लॉगिन (sessions) मैं नहीं पहचानता/पहचानती, वे बंद कर दिए हैं।",
             "Sessions I do not recognise are signed out."),
        ],
    },
    {
        "hi": "भुगतान", "en": "Payments",
        "items": [
            ("OTP, UPI PIN और CVV किसी को नहीं बताए, बैंक अधिकारी होने का दावा करने वाले को भी नहीं।",
             "OTP, UPI PIN and CVV are shared with nobody, including anyone claiming to be from the bank."),
            ("कलेक्ट रिक्वेस्ट सिर्फ़ तब स्वीकार करता/करती हूँ जब मैंने खुद पैसा भेजने का सोचा हो।",
             "A collect request is accepted only when I meant to send money myself."),
            ("भुगतान से पहले ऐप में दिख रहा नाम और रकम पढ़ता/पढ़ती हूँ।",
             "Before paying, I read the name and the amount shown inside the app."),
            ("बैंक के SMS और ऐप अलर्ट चालू हैं।",
             "Bank SMS and app alerts are switched on."),
        ],
    },
    {
        "hi": "फ़ोन और ऐप", "en": "Phone and apps",
        "items": [
            ("ऐप सिर्फ़ आधिकारिक ऐप स्टोर से डालता/डालती हूँ, किसी के भेजे APK से नहीं।",
             "Apps come only from the official app store, never from an APK someone sent."),
            ("कोई लोन ऐप कॉन्टैक्ट्स, फ़ोटो या गैलरी की अनुमति नहीं माँगता; जो माँगे वह हटा दिया।",
             "No loan app has contacts, photos or gallery permission; any that asked has been removed."),
            ("AnyDesk, TeamViewer या कोई अनजान \"सपोर्ट\" ऐप फ़ोन में नहीं है।",
             "No AnyDesk, TeamViewer or unknown \"support\" app is on the phone."),
            ("फ़ोन में स्क्रीन लॉक है और सिस्टम अपडेट चालू है।",
             "The phone has a screen lock and system updates are on."),
        ],
    },
    {
        "hi": "अगर ठगी हो जाए", "en": "If a fraud happens",
        "items": [
            ("पैसा कटते ही 1930 पर कॉल करना और बैंक को बताना याद है।",
             "I know to call 1930 the moment money is taken, and to tell the bank."),
            ("SMS में आए स्वीकृति नंबर से cybercrime.gov.in पर शिकायत पूरी करना याद है।",
             "I know to complete the complaint on cybercrime.gov.in with the acknowledgement number from the SMS."),
            ("सबूत सँभालकर रखना याद है: स्क्रीनशॉट, ट्रांजैक्शन ID और तारीख।",
             "I know to keep the evidence: screenshots, the transaction ID and the date."),
            ("पैसा वापस दिलाने का दावा करने वाले को पैसा नहीं देना, यह याद है।",
             "I know not to pay anyone who claims they will recover the money."),
        ],
    },
]


# ---------------------------------------------------------------------------
# Open Graph cards: one 1200x630 image per page people actually share.
# Built by _tools/build_og.py from this table, and referenced from head() in
# build_pages.py, so the image and the tag can never drift apart.
# Fields: eyebrow label, English page title, one-line subtitle, file name.
# English only on the cards: a preview that ships tofu boxes for Devanagari
# would be worse than a plain English card.
# ---------------------------------------------------------------------------
OG_CARDS = {
    "/scams/upi-otp/": ("SCAM EXPLAINED", "UPI / OTP fraud",
                        "How the OTP trick works, and the 1930 route to report it", "upi-otp.jpg"),
    "/scams/phishing/": ("SCAM EXPLAINED", "Fake links / phishing",
                         "The link looks real. Check the domain before you tap.", "phishing.jpg"),
    "/scams/job/": ("SCAM EXPLAINED", "Fake job / part-time offer",
                    "No real employer asks for a fee, a deposit or your bank details", "job.jpg"),
    "/scams/loan-app/": ("SCAM EXPLAINED", "Loan app trap",
                         "Contacts, photos and blackmail: what these apps take", "loan-app.jpg"),
    "/scams/lottery-kyc/": ("SCAM EXPLAINED", "Lottery / prize / KYC",
                            "A prize you never entered is never yours", "lottery-kyc.jpg"),
    "/scams/sextortion/": ("SCAM EXPLAINED", "Sextortion / morphed photo",
                           "Do not pay. Report it. The law is on your side.", "sextortion.jpg"),
    "/scams/customer-care/": ("SCAM EXPLAINED", "Fake customer care",
                              "Search results can be ads for a fake support desk", "customer-care.jpg"),
    "/scams/investment/": ("SCAM EXPLAINED", "Investment / trading scam",
                           "Guaranteed returns are the oldest line there is", "investment.jpg"),
    "/scams/account-takeover/": ("SCAM EXPLAINED", "Social media account takeover",
                                 "How accounts are taken, and how to get yours back", "account-takeover.jpg"),
    "/scams/digital-arrest/": ("SCAM EXPLAINED", "Digital arrest / fake police",
                               "No police force arrests you over a video call", "digital-arrest.jpg"),
    "/scams/shopping-delivery/": ("SCAM EXPLAINED", "Online shopping / delivery scam",
                                  "Fake tracking links and 'parcel held' calls", "shopping-delivery.jpg"),
    "/scams/remote-access/": ("SCAM EXPLAINED", "Remote access / screen sharing",
                              "Screen sharing hands your bank to a stranger", "remote-access.jpg"),
    "/scams/": ("SCAMS", "Twelve scams, explained",
                "How each one works, and the route to report it", "scams.jpg"),
    "/if-scammed/": ("WHAT TO DO", "Scammed? Do this, in this order",
                     "Six steps, starting with the 1930 call", "if-scammed.jpg"),
    "/help/": ("OFFICIAL HELP", "Official help: numbers and portals",
               "1930, cybercrime.gov.in and the other official routes", "help.jpg"),
    "/quiz/": ("QUIZ", "Cyber safety quiz: 12 questions",
               "Twelve questions on the scams people meet every day", "quiz.jpg"),
    "/practice/": ("PRACTICE", "Practice: spot the fake message",
                   "Fake messages, marked up: spot the tell", "practice.jpg"),
    "/checklist/": ("CHECKLIST", "Safety checklist",
                    "A short list to lock down your phone and accounts", "checklist.jpg"),
    "/about/": ("ABOUT", "About NCG",
                "Free cyber-safety awareness in Hindi and English", "about.jpg"),
    "/profile/": ("PROFILE", "Hariom, Founder",
                  "Nischaya Cyber Guardians", "profile.jpg"),
}
