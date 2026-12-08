# -*- coding: utf-8 -*-
"""Shared Stitch-system partials for Social Paradox.

Verified business details preserved:
- Address: Akar Layout, Byramji Town, Nagpur, Maharashtra
- Email: contact@socialparadox.in
- WhatsApp: +91 90285 19217 (wa.me/919028519217)
- Instagram: @social.paradox_
- Social: Facebook & LinkedIn
"""
import json
from urllib.parse import quote

SITE_URL = "https://www.socialparadox.in"
EMAIL = "contact@socialparadox.in"
ADDRESS = "Akar Layout, Byramji Town, Nagpur, Maharashtra"
ADDRESS_SHORT = "Byramji Town, Nagpur"
MAPS_URL = ("https://www.google.com/maps/search/?api=1&query="
            "Akar+Layout,+Byramji+Town,+Nagpur,+Maharashtra")
INSTAGRAM = "https://www.instagram.com/social.paradox_/"
INSTAGRAM_HANDLE = "@social.paradox_"
FACEBOOK = "https://www.facebook.com/imadityarajbhar2004"
LINKEDIN = "https://www.linkedin.com/in/imadityarajbhar/"
WHATSAPP_NUMBER = "919028519217"
WHATSAPP_DISPLAY = "+91 90285 19217"
WA_MESSAGE = "Hi Social Paradox, I'm interested in your services. I'd like to discuss a project."


def whatsapp_href(message=WA_MESSAGE):
    if not WHATSAPP_NUMBER:
        return ""
    return f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(message)}"


def contact_secondary():
    wa = whatsapp_href()
    if wa:
        return ("WhatsApp Enquiry", wa, True)
    return ("Email Us", f"mailto:{EMAIL}?subject=Project%20enquiry", False)


# Clean vector icons matching Stitch UI
ARROW_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17L17 7M8 7h9v9"/></svg>'
CHAT_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>'
PLAY_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>'
PAUSE_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 5h4v14H6zm8 0h4v14h-4z"/></svg>'
VOL_OFF_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 5L6 9H2v6h4l5 4V5z"/><path d="M22 9l-6 6M16 9l6 6"/></svg>'
VOL_ON_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 5L6 9H2v6h4l5 4V5z"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/><path d="M19.07 4.93a10 10 0 0 1 0 14.14"/></svg>'
CHEV_LEFT_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 18l-6-6 6-6"/></svg>'
CHEV_RIGHT_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 18l6-6-6-6"/></svg>'
CHEV_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
CHECK_SVG = '<span class="ck" aria-hidden="true"><svg width="12" height="12" viewBox="0 0 24 24" fill="none"><path d="M4 12.5l5 5L20 6.5" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'

SOCIAL_LINKS = [
    ("Instagram", INSTAGRAM),
    ("Facebook", FACEBOOK),
    ("LinkedIn", LINKEDIN),
]

SOCIAL_ICONS = {
    "Instagram": ('M12 2.2c3.2 0 3.58.01 4.85.07 3.25.15 4.73 1.66 4.88 4.88.06 1.27.07 1.65.07 4.85s-.01 3.58-.07 4.85c-.15 3.22-1.63 4.73-4.88 4.88-1.27.06-1.65.07-4.85.07s-3.58-.01-4.85-.07c-3.25-.15-4.73-1.66-4.88-4.88C2.21 15.58 2.2 15.2 2.2 12s.01-3.58.07-4.85C2.42 3.93 3.9 2.42 7.15 2.27 8.42 2.21 8.8 2.2 12 2.2zm0 3.6a6.2 6.2 0 1 0 0 12.4 6.2 6.2 0 0 0 0-12.4zm0 2.2a4 4 0 1 1 0 8 4 4 0 0 1 0-8zm6.4-3.7a1.44 1.44 0 1 0 0 2.88 1.44 1.44 0 0 0 0-2.88z', "viewBox='0 0 24 24'"),
    "Facebook": ('M13.5 22v-8.1h2.72l.41-3.16H13.5V8.72c0-.91.25-1.53 1.56-1.53h1.67V4.36c-.29-.04-1.28-.12-2.43-.12-2.4 0-4.05 1.46-4.05 4.16v2.34H7.52v3.16h2.73V22h3.25z', "viewBox='0 0 24 24'"),
    "LinkedIn": ('M4.98 3.5C4.98 4.88 3.87 6 2.5 6S0 4.88 0 3.5 1.12 1 2.5 1s2.48 1.12 2.48 2.5zM.22 8.1h4.56V23H.22V8.1zM8.34 8.1h4.37v2.03h.06c.61-1.16 2.1-2.38 4.32-2.38 4.62 0 5.47 3.04 5.47 6.99V23h-4.55v-7.21c0-1.72-.03-3.93-2.4-3.93-2.4 0-2.77 1.87-2.77 3.8V23H8.34V8.1z', "viewBox='0 0 24 23'"),
}

SOCIALS_HTML = "".join(
    f'<a href="{url}" target="_blank" rel="noopener noreferrer" aria-label="{name}">'
    f'<svg width="16" height="16" {SOCIAL_ICONS[name][1]} fill="currentColor" aria-hidden="true">'
    f'<path d="{SOCIAL_ICONS[name][0]}"/></svg></a>'
    for name, url in SOCIAL_LINKS
)

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
           "%3Crect width='64' height='64' rx='14' fill='%231A1613'/%3E"
           "%3Cpath d='M16 44L24 20l8 12 8-12 8 24H16z' fill='%23FFDC64'/%3E%3C/svg%3E")

LOGO_HTML = """<span class="sp-brand">
  <img src="assets/media/wolf-mark-yellow.png" alt="" width="57" height="30">
  <span>Social Paradox</span>
</span>"""

CLIENT_LOGOS = [
    ("logo-09.png", "Sukoon Biryani"),
    ("logo-24.png", "The Mango Tree"),
    ("logo-10.png", "CADD Centre Chandrapur"),
    ("logo-16.png", "Hotel Rajwada"),
    ("logo-13.png", "Santkrupa Foods"),
    ("logo-06.png", "Gravity Cafe"),
    ("logo-07.png", "Kendre Classes"),
    ("logo-08.png", "Yuva Warriors"),
    ("logo-11.png", "Holiday Tickets"),
    ("logo-14.png", "Foodicted"),
    ("logo-15.png", "Kancha's Cafeteria"),
    ("logo-17.png", "BRTC"),
    ("logo-20.png", "Moccino Cafe"),
    ("logo-21.png", "Radiant Coaching Classes"),
    ("logo-22.png", "DGCT Academy"),
    ("logo-23.png", "Mogra Memoirs Flower Shop"),
    ("logo-25.png", "Thrivedu Career Solutions"),
    ("logo-26.png", "Hero Amit Motors"),
    ("logo-04.png", "Partner Brand"),
    ("logo-05.png", "Deepak News"),
    ("logo-12.png", "Cultural Brand"),
    ("logo-18.png", "Public Campaign Partner"),
    ("logo-19.png", "Leadership Campaign Partner"),
]

CLIENT_ITEMS = CLIENT_LOGOS

REEL_GALLERY = [
    ("showreel", "Agency Showreel", "Showreel \u00b7 Multi-Brand",
     "29-second cut across hospitality, food, festive and narrative shoots."),
    ("santkrupa-foods", "Santkrupa Foods", "Food &amp; Dining \u00b7 Testimonial",
     "Customer voices and thali craft showcasing homestyle dining."),
    ("hotel-rajwada", "Hotel Rajwada", "Hospitality \u00b7 Wedding Palace",
     "Suite walkthrough crafted for family and wedding stays."),
    ("fashion-editorial", "Floral Market Editorial", "Fashion \u00b7 Brand Film",
     "Atmospheric outdoor ethnic-wear shoot on location."),
    ("chandrapur-1am", "1 AM, Chandrapur", "Narrative \u00b7 Short Film",
     "Night-time visual storytelling filmed at Chandrapur station."),
    ("roka-glow", "The Glow of Roka", "Events \u00b7 Wedding Highlight",
     "Candid celebration reel capturing styling and ceremony moments."),
    ("roka-story", "Uniform to Roka", "Events \u00b7 Storytelling Reel",
     "Sister-to-bride transition reel built around personal emotion."),
    ("konkan-creator", "Konkan Road Trip", "Creator \u00b7 Travel Campaign",
     "2,500 km Marathi creator travelogue from Chandrapur to Konkan."),
    ("acciojob-campus", "AccioJob Campus Story", "EdTech \u00b7 Student Outcome",
     "On-campus student placement interview and office walkthrough."),
]

FEED_REELS = [
    ("hotel-rajwada", "Hotel Rajwada", "9:16 REEL", "Hospitality 9:16 reel for Hotel Rajwada"),
    ("acciojob-campus", "AccioJob", "9:16 REEL", "Education 9:16 reel for AccioJob"),
    ("sukoon-biryani", "Sukoon Biryani", "9:16 REEL", "Hospitality 9:16 reel for Sukoon Biryani"),
    ("mango-tree", "The Mango Tree", "9:16 REEL", "Concept cafe 9:16 launch reel for The Mango Tree"),
    ("santkrupa-foods", "Santkrupa Foods", "9:16 REEL", "Food and dining 9:16 reel for Santkrupa Foods"),
    ("showreel", "Showreel", "9:16 AD", "Paid creative 9:16 agency showreel"),
    ("fashion-editorial", "Floral Editorial", "9:16 FILM", "Fashion outdoor editorial 9:16 film"),
    ("roka-glow", "Glow of Roka", "9:16 REEL", "Wedding highlight 9:16 reel"),
    ("roka-story", "Uniform to Roka", "9:16 REEL", "Storytelling celebration 9:16 reel"),
    ("konkan-creator", "Konkan Road Trip", "9:16 CREATOR", "Creator travel campaign 9:16 reel"),
    ("chandrapur-1am", "1 AM, Chandrapur", "9:16 FILM", "Narrative short film 9:16 cut"),
]


def local_business_jsonld():
    data = {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "name": "Social Paradox",
        "description": ("9:16 reels, paid media and conversion websites built for hospitality, "
                        "education and manufacturing businesses."),
        "url": SITE_URL,
        "email": EMAIL,
        "telephone": f"+{WHATSAPP_NUMBER}",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Akar Layout, Byramji Town",
            "addressLocality": "Nagpur",
            "addressRegion": "Maharashtra",
            "addressCountry": "IN",
        },
        "sameAs": [INSTAGRAM, FACEBOOK, LINKEDIN],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"


def head(title, description, slug="", jsonld=True):
    canon = f"{SITE_URL}/{slug}" if slug else f"{SITE_URL}/"
    og = f"""
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE_URL}/assets/media/showreel.jpg">
<meta property="og:site_name" content="Social Paradox">"""
    ld = local_business_jsonld() if jsonld else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canon}">{og}
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Commissioner:wght@400;500;600;700&family=Red+Hat+Display:wght@700;800&family=Source+Code+Pro:wght@500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/styles.css">
{ld}
</head>
<body>
<a class="sp-skip" href="#main">Skip to content</a>
"""


def header(active=""):
    def cls(key):
        return " active" if key == active else ""

    return f"""
<!-- ================= STICKY CHARCOAL NAVIGATION ================= -->
<header class="sp-header">
  <div class="sp-header-in">
    <a href="index.html" aria-label="Social Paradox home">
      {LOGO_HTML}
    </a>

    <nav aria-label="Primary Navigation" class="sp-nav">
      <div class="sp-nav-item"><a class="sp-nav-link{cls('home')}" href="index.html">Home</a></div>
      <div class="sp-nav-item"><a class="sp-nav-link" href="index.html#reels">Showcase</a></div>
      <div class="sp-nav-item">
        <a class="sp-nav-link{cls('services')}" href="services.html" aria-haspopup="true" aria-expanded="false">Services {CHEV_SVG}</a>
        <div class="sp-dd">
          <a href="services.html"><span class="dot">ALL</span> Services Overview</a>
          <a href="content-production.html"><span class="dot">01</span> Content Marketing &amp; Reels</a>
          <a href="paid-advertising.html"><span class="dot">02</span> Paid Media (Meta &amp; Google)</a>
          <a href="website-development.html"><span class="dot">03</span> Conversion Websites</a>
        </div>
      </div>
      <div class="sp-nav-item"><a class="sp-nav-link{cls('work')}" href="work.html">Case Studies</a></div>
      <div class="sp-nav-item"><a class="sp-nav-link{cls('about')}" href="about.html">About</a></div>
      <div class="sp-nav-item"><a class="sp-nav-link{cls('contact')}" href="contact.html">Contact</a></div>
    </nav>

    <div class="sp-hdr-right">
      <a class="sp-btn sp-btn-green" href="{whatsapp_href()}" target="_blank" rel="noopener noreferrer">
        {CHAT_SVG}
        <span>WhatsApp Directly</span>
      </a>
      <button class="sp-burger" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-menu">
        <span></span><span></span><span></span>
      </button>
    </div>
  </div>
</header>

<div class="sp-mobile-menu" id="mobile-menu" role="dialog" aria-modal="true" aria-label="Mobile navigation" aria-hidden="true">
  <a class="mm-link" href="index.html"><span class="idx">01</span> Home</a>
  <a class="mm-link" href="index.html#reels"><span class="idx">02</span> Showcase</a>
  <a class="mm-link" href="services.html"><span class="idx">03</span> All Services</a>
  <a class="mm-link" href="content-production.html"><span class="idx">04</span> Content Marketing</a>
  <a class="mm-link" href="paid-advertising.html"><span class="idx">05</span> Paid Media</a>
  <a class="mm-link" href="website-development.html"><span class="idx">06</span> Conversion Websites</a>
  <a class="mm-link" href="work.html"><span class="idx">07</span> Case Studies</a>
  <a class="mm-link" href="about.html"><span class="idx">08</span> About</a>
  <a class="mm-link" href="contact.html"><span class="idx">09</span> Contact</a>
  <div class="mm-sub">
    <a class="sp-btn sp-btn-green" href="{whatsapp_href()}" target="_blank" rel="noopener noreferrer">{CHAT_SVG} <span>WhatsApp Directly</span></a>
    <a class="sp-btn sp-btn-blue" href="contact.html"><span>Book a Discovery Call</span> {ARROW_SVG}</a>
  </div>
</div>
"""


def marquee(label="Brands we've worked with", items=None):
    items = CLIENT_LOGOS if items is None else items
    boxes = "".join(
        f'<div class="sp-marquee-item">'
        f'<div class="sp-marquee-logo"><img src="assets/media/logos/{fname}" alt="{alt}" width="84" height="84"></div>'
        f'</div>'
        for fname, alt in items
    )
    return f"""
<!-- ================= CLIENT LOGO MARQUEE ================= -->
<section aria-label="Clients and Brands" class="sp-marquee-sec">
  <div class="sp-wrap sp-marquee-inner">
    <div class="sp-marquee-lbl">
      <span class="sp-marquee-title">{label}</span>
    </div>
    <div class="sp-marquee-wrap">
      <div class="sp-marquee-track">
        <div class="sp-marquee-grp">{boxes}</div>
        <div class="sp-marquee-grp" aria-hidden="true">{boxes}</div>
      </div>
    </div>
  </div>
</section>
"""


def manifesto_band():
    return """
<!-- ================= WARM YELLOW MANIFESTO BAND ================= -->
<section class="sp-manifesto">
  <div class="sp-wrap sp-manifesto-grid">
    <div class="sp-manifesto-copy">
      <h2 class="t-display-lg">ZERO SILOS. PURE MOMENTUM.</h2>
    </div>
    <div class="sp-manifesto-mark">
      <div class="sp-manifesto-box">
        <img src="assets/media/wolf-mark-dark.png" alt="Social Paradox wolf emblem" width="92" height="49">
        <span>Social Paradox</span>
      </div>
    </div>
  </div>
</section>
"""


def cta_box(kicker="START A PROJECT", headline="LET'S SCALE YOUR BRAND.",
            primary_label="Book a Discovery Call", primary_href="contact.html", uid=None):
    wa = whatsapp_href()
    return f"""
<!-- ================= FINAL CTA ================= -->
<section id="book" class="sp-footer">
  <div class="sp-wrap">
    <div class="sp-footer-cta">
      <div class="sp-sec-head-col" style="max-width:42rem; gap:8px;">
        <span class="t-mono-sm c-yellow">{kicker}</span>
        <h2 class="t-display-xl" style="color:var(--sp-white)">{headline}</h2>
      </div>
      <div class="sp-footer-ctas">
        <a class="sp-btn sp-btn-blue" href="{primary_href}">
          <span>{primary_label}</span>
          {ARROW_SVG}
        </a>
        <a class="sp-btn sp-btn-green" href="{wa}" target="_blank" rel="noopener noreferrer">
          {CHAT_SVG}
          <span>WhatsApp Enquiry</span>
        </a>
      </div>
    </div>
"""


def service_mockup_html(kind):
    if kind == "paid-media":
        return """<div class="sp-ui-mock sp-ui-ads" aria-label="Meta and Google Paid Media campaign interface preview">
  <div class="sp-ui-top">
    <span class="sp-ui-brand">ADS MANAGER</span>
    <span class="sp-ui-status"><span class="live-dot"></span>LIVE</span>
  </div>
  <div class="sp-ui-ad-card">
    <div class="sp-ui-ad-hd"><span>Sponsored Reel</span><span>9:16</span></div>
    <div class="sp-ui-ad-stage">
      <span class="sp-ui-tag yellow">3S HOOK</span>
      <strong>Video Ad Creative</strong>
    </div>
    <div class="sp-ui-ad-cta">Send WhatsApp Message \u2192</div>
  </div>
  <div class="sp-ui-rows">
    <div class="sp-ui-row"><span>Hook Test A</span><em class="win">WINNER</em></div>
    <div class="sp-ui-row"><span>Hook Test B</span><em class="test">TESTING</em></div>
    <div class="sp-ui-row"><span>Retargeting</span><em class="warm">ACTIVE</em></div>
  </div>
  <div class="sp-ui-foot">META \u00b7 GOOGLE \u00b7 LEADS</div>
</div>"""
    if kind == "website":
        return """<div class="sp-ui-mock sp-ui-web" aria-label="Mobile-first conversion website preview">
  <div class="sp-ui-browser">
    <span class="lock" aria-hidden="true"></span>
    <span>yourbrand.in</span>
  </div>
  <div class="sp-ui-web-hero">
    <span class="sp-ui-tag blue">CONVERSION SITE</span>
    <strong>Built to Turn Clicks Into Enquiries.</strong>
    <div class="sp-ui-btns">
      <span class="b blue">Book Call</span>
      <span class="b green">WhatsApp</span>
    </div>
  </div>
  <div class="sp-ui-web-blocks">
    <div class="sp-ui-blk"><strong>Offer &amp; Proof</strong><span>Clear mobile flow</span></div>
    <div class="sp-ui-blk"><strong>Direct Capture</strong><span>WhatsApp &amp; form</span></div>
  </div>
  <div class="sp-ui-foot dark">100% YOUR DOMAIN &amp; CODE</div>
</div>"""
    return ""


def reel_player(slug, title, preload="metadata"):
    return (
        f'<div class="sp-reel-screen">'
        f'<video class="sp-video-el" autoplay muted loop controls playsinline preload="{preload}" '
        f'poster="assets/media/{slug}.jpg" aria-label="{title} video">'
        f'<source src="assets/media/{slug}.mp4" type="video/mp4">'
        f'</video></div>'
    )


def reels_carousel(items=None, aria_label="9:16 Reels Showcase Carousel"):
    items = FEED_REELS if items is None else items
    cards_html = "".join(
        f"""
      <article class="sp-reel-card">
        <div class="sp-reel-screen">
          <video autoplay muted loop playsinline preload="metadata" poster="assets/media/{slug}.jpg" aria-label="{aria}">
            <source src="assets/media/{slug}.mp4" type="video/mp4">
          </video>
          <span class="sp-pill sp-pill-dark">{tag}</span>
        </div>
        <div class="sp-reel-foot">
          <span class="t-title-md" style="color:var(--sp-white)">{title}</span>
          <button type="button" class="sp-play-btn" data-reel-toggle aria-label="Unmute {title} reel" aria-pressed="false">
            {VOL_OFF_SVG}
          </button>
        </div>
      </article>"""
        for slug, title, tag, aria in items
    )
    return f"""
    <div class="sp-carousel-shell" data-feed-carousel>
      <button type="button" class="sp-carousel-arrow prev" data-carousel-prev aria-label="Previous reel">
        {CHEV_LEFT_SVG}
      </button>
      <div class="sp-carousel-viewport" data-carousel-viewport role="region" aria-roledescription="carousel" aria-label="{aria_label}" tabindex="0">
        <div class="sp-carousel-track">{cards_html}
        </div>
      </div>
      <button type="button" class="sp-carousel-arrow next" data-carousel-next aria-label="Next reel">
        {CHEV_RIGHT_SVG}
      </button>
    </div>"""


def reel_card(slug, title, category, caption, delay=0):
    return f"""
<article class="sp-reel-card-light">
  {reel_player(slug, title)}
  <div style="display:flex; flex-direction:column; gap:4px;">
    <span class="t-mono-sm c-muted">{category}</span>
    <h3 class="t-headline-md">{title}</h3>
    <p class="t-body-sm c-muted">{caption}</p>
  </div>
</article>"""


def footer():
    return f"""
{manifesto_band()}
{cta_box()}
    <div class="sp-footer-mid">
      <nav aria-label="Footer Navigation" class="sp-footer-links">
        <a href="services.html">Services</a>
        <a href="content-production.html">Content Marketing</a>
        <a href="paid-advertising.html">Paid Media</a>
        <a href="website-development.html">Websites</a>
        <a href="work.html">Case Studies</a>
        <a href="about.html">About</a>
        <a href="contact.html">Contact</a>
      </nav>
      <div class="sp-socials">{SOCIALS_HTML}</div>
    </div>

    <div class="sp-footer-bar">
      <a href="index.html" aria-label="Social Paradox home">
        {LOGO_HTML}
      </a>
      <span class="t-mono-sm c-muted-dark">HOSPITALITY \u00b7 EDUCATION \u00b7 MANUFACTURING \u00b7 {EMAIL}</span>
    </div>
  </div>
</section>

<script src="assets/js/main.js"></script>
</body>
</html>
"""
