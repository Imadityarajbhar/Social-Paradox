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
    ("cadd-centre", "CADD Centre Chandrapur", "Institute \u00b7 Student Story",
     "On-campus CAD coaching and student storytelling reel filmed in Chandrapur."),
]

WEBSITE_PORTFOLIO = [
    {
        "img": "website-showcase.png",
        "title": "AG Elements",
        "url": "https://www.agelements.in/",
        "domain": "agelements.in",
        "tag": "01 / D2C JEWELLERY STOREFRONT",
        "desc": "925 sterling silver e-commerce storefront crafted around high-intent category navigation, verified buyer trust and friction-free checkout.",
        "arch": "Playfair Display serif headers + Hanken Grotesk body on editorial white & soft lavender surfaces with jewel-violet offer strips.",
        "features": ["Quick-Add Store Grid", "Gift Finder Funnel", "Founder Note & FAQ"],
    },
    {
        "img": "website-showcase-aims.png",
        "title": "AIM's Academy",
        "url": "https://aimsoftskilltraining.in/",
        "domain": "aimsoftskilltraining.in",
        "tag": "02 / TRAINING & CAREER ACADEMY",
        "desc": "Soft-skills training and personality development site built for Chandrapur students, working professionals and institutional batches.",
        "arch": "Poppins display + DM Sans copy, full-bleed classroom hero, institution partner bar and clear 5-pillar course differentiation.",
        "features": ["Course vs Consult CTAs", "Institutional Logos", "5-Field Enquiry Form"],
    },
    {
        "img": "website-showcase-trading.png",
        "title": "My Digital Savvy",
        "url": "https://www.mydigitalsavvy.com/",
        "domain": "mydigitalsavvy.com",
        "tag": "03 / AGENCY AUDIT FUNNEL",
        "desc": "High-contrast dark B2B performance marketing site designed to convert local search and paid ad traffic into booked audit calls.",
        "arch": "#080808 dark surface, bold Inter uppercase display, verifiable metrics strip (185+ clients, 320+ reviews, 4.9 rating) and modular service cards.",
        "features": ["Sector-Adaptive Hero", "Deliverables Matrix", "Free Audit Capture"],
    },
]

FEED_REELS = [
    ("hotel-rajwada", "Hotel Rajwada", "9:16 REEL", "Hospitality 9:16 reel for Hotel Rajwada"),
    ("acciojob-campus", "AccioJob", "9:16 REEL", "Education 9:16 reel for AccioJob"),
    ("cadd-centre", "CADD Centre", "9:16 REEL", "Chandrapur institute 9:16 reel for CADD Centre"),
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
    <a class="sp-btn sp-btn-blue" href="work.html"><span>See Our Work</span> {ARROW_SVG}</a>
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
            primary_label="See Our Work", primary_href="work.html", uid=None):
    return ""


def website_browser_frame(img_file, alt, title, dark=False):
    theme = " dark" if dark else ""
    return f"""<div class="sp-ui-mock sp-ui-web sp-ui-site{theme}" aria-label="{title}">
  <div class="sp-ui-browser{theme}">
    <span class="sp-ui-dots" aria-hidden="true"><i></i><i></i><i></i></span>
    <span class="sp-ui-url"><span class="lock" aria-hidden="true"></span>{title}</span>
  </div>
  <div class="sp-ui-site-stage">
    <div class="sp-ui-site-viewport">
      <img src="assets/media/{img_file}" alt="{alt}">
    </div>
  </div>
</div>"""


def websites_showcase_section(theme_cls="sp-sec-dark", uid="websites", cta_href="contact.html"):
    is_dark = theme_cls == "sp-sec-dark"
    kicker_cls = "c-yellow" if is_dark else "c-muted"
    head_color = "var(--sp-white)" if is_dark else "var(--sp-charcoal)"
    cards = "".join(
        f"""
      <article class="sp-web-card{' dark' if is_dark else ''}">
        <div class="sp-web-preview">
          {website_browser_frame(w["img"], f"{w['title']} full-page live capture", w["domain"], dark=False)}
        </div>
        <div class="sp-web-body">
          <span class="t-mono-sm {'c-soft-blue' if is_dark else 'c-muted'}">{w["tag"]}</span>
          <div class="sp-web-title-row">
            <h3 class="t-headline-md" style="color:{head_color}">{w["title"]}</h3>
            <a class="sp-web-live-link" href="{w["url"]}" target="_blank" rel="noopener noreferrer">Visit Site \u2197</a>
          </div>
          <p class="t-body-sm {'c-muted-dark' if is_dark else 'c-muted'}">{w["desc"]}</p>
          <p class="sp-web-arch t-body-sm {'c-muted-dark' if is_dark else 'c-muted'}"><strong>UI System:</strong> {w["arch"]}</p>
          <div class="sp-web-chips">
            {''.join(f'<span class="sp-web-chip">{feat}</span>' for feat in w["features"])}
          </div>
        </div>
      </article>"""
        for w in WEBSITE_PORTFOLIO
    )
    return f"""
<section id="{uid}" class="{theme_cls} sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head">
      <div class="sp-sec-head-col">
        <span class="t-mono-sm {kicker_cls}">CONVERSION WEBSITES \u00b7 LIVE CLIENT BUILDS</span>
        <h2 class="t-display-lg" style="color:{head_color}">WEBSITES WE'VE DESIGNED &amp; BUILT.</h2>
      </div>
      <a class="sp-link-ul" href="{cta_href}">Start Your Website \u2192</a>
    </div>
    <div class="sp-grid-3">{cards}</div>
  </div>
</section>
"""


def service_mockup_html(kind):
    if kind == "paid-media":
        return """<div class="sp-ui-mock sp-ui-ads sp-ui-site dark" aria-label="Meta Ads Manager paid media campaign dashboard preview">
  <div class="sp-ui-browser dark">
    <span class="sp-ui-dots" aria-hidden="true"><i></i><i></i><i></i></span>
    <span class="sp-ui-url"><span class="lock" aria-hidden="true"></span>Meta Ads Manager</span>
  </div>
  <div class="sp-ui-ads-stage">
    <img src="assets/media/paid-media-showcase.png" alt="Meta Ads Manager multi-campaign dashboard overview managed by Social Paradox" width="1918" height="722">
  </div>
  <div class="sp-ui-foot">CAMPAIGNS \u00b7 AD SETS \u00b7 BREAKDOWNS</div>
</div>"""
    if kind == "website":
        return """<div class="sp-ui-mock sp-ui-web sp-ui-site" data-site-switcher aria-label="Full-page live client website portfolio switcher">
  <div class="sp-ui-browser">
    <span class="sp-ui-dots" aria-hidden="true"><i></i><i></i><i></i></span>
    <div class="sp-site-tabs" role="tablist" aria-label="Live client website previews">
      <button type="button" class="sp-site-tab is-active" role="tab" aria-selected="true" data-site-tab="0" data-site-src="assets/media/website-showcase.png" data-site-alt="AG Elements 925 silver jewellery e-commerce storefront">AG Elements</button>
      <button type="button" class="sp-site-tab" role="tab" aria-selected="false" data-site-tab="1" data-site-src="assets/media/website-showcase-aims.png" data-site-alt="AIM's Training Academy soft skills website">AIM's</button>
      <button type="button" class="sp-site-tab" role="tab" aria-selected="false" data-site-tab="2" data-site-src="assets/media/website-showcase-trading.png" data-site-alt="My Digital Savvy dark B2B agency website">DigitalSavvy</button>
    </div>
  </div>
  <div class="sp-ui-site-stage">
    <div class="sp-ui-site-viewport">
      <img src="assets/media/website-showcase.png" alt="AG Elements 925 silver jewellery e-commerce storefront" width="1280" height="7800" data-site-img>
    </div>
  </div>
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
    wa = whatsapp_href()
    return f"""
{manifesto_band()}
<!-- ================= STUDIO INFO + CENTER LOGO + 2-COL NAV + UPPERCASE WORDMARK FOOTER ================= -->
<footer id="book" class="sp-footer">
  <div class="sp-wrap">
    <div class="sp-footer-top">
      <div class="sp-footer-info">
        <div class="sp-footer-meta-blk">
          <span class="sp-footer-label">Address:</span>
          <a href="{MAPS_URL}" target="_blank" rel="noopener noreferrer">{ADDRESS}</a>
        </div>

        <div class="sp-footer-meta-blk">
          <span class="sp-footer-label">Contact:</span>
          <a href="{wa}" target="_blank" rel="noopener noreferrer">{WHATSAPP_DISPLAY}</a>
          <a href="mailto:{EMAIL}">{EMAIL}</a>
        </div>

        <div class="sp-socials">{SOCIALS_HTML}</div>
      </div>

      <div class="sp-footer-brand-center">
        <a href="index.html" class="sp-footer-logo" aria-label="Social Paradox home">
          {LOGO_HTML}
        </a>
      </div>

      <div class="sp-footer-cols">
        <nav aria-label="Studio Links" class="sp-footer-col">
          <span class="sp-footer-heading t-mono-sm c-yellow">STUDIO</span>
          <a href="index.html">Home</a>
          <a href="index.html#reels">Showcase</a>
          <a href="work.html">Case Studies</a>
          <a href="about.html">How We Work</a>
          <a href="contact.html">Contact</a>
        </nav>

        <nav aria-label="Services Links" class="sp-footer-col">
          <span class="sp-footer-heading t-mono-sm c-yellow">SERVICES</span>
          <a href="services.html">All Services</a>
          <a href="content-production.html">Content Marketing</a>
          <a href="paid-advertising.html">Paid Media</a>
          <a href="website-development.html">Conversion Websites</a>
          <a href="{wa}" target="_blank" rel="noopener noreferrer">WhatsApp Directly \u2192</a>
        </nav>
      </div>
    </div>

    <div class="sp-footer-wordmark" aria-hidden="true">SOCIAL PARADOX</div>

    <div class="sp-footer-bottom">
      <span>\u00a9 2026 Social Paradox. All rights reserved.</span>
      <span>Made with caffeine and good edits.</span>
    </div>
  </div>
</footer>

<script src="assets/js/main.js"></script>
</body>
</html>
"""
