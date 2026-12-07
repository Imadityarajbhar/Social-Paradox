# -*- coding: utf-8 -*-
"""Shared partials for the Social Paradox site (head, header, footer, CTA, marquee).

VERIFIED BUSINESS DATA
----------------------
- Address, email, Facebook and LinkedIn were verified against the live business
  website (https://www.socialparadox.in/) in December 2026.
- WhatsApp number verified directly by the owner in December 2026 (international
  format, no '+' or spaces).
- Instagram is the OFFICIAL AGENCY ACCOUNT (@social.paradox_) confirmed by the
  owner. Do NOT replace it with any personal profile.

Do not add or change any detail here without verifying it first.
"""

# ---------------------------------------------------------------- verified config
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

# Verified by the owner (December 2026). International format, digits only.
WHATSAPP_NUMBER = "919028519217"
WHATSAPP_DISPLAY = "+91 90285 19217"

WA_MESSAGE = "Hi Social Paradox, I'm interested in your services. I'd like to discuss a project."


def whatsapp_href(message=WA_MESSAGE):
    """Return a wa.me link, or '' while no verified number is configured."""
    if not WHATSAPP_NUMBER:
        return ""
    from urllib.parse import quote
    return f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(message)}"


def contact_secondary():
    """Secondary CTA for CTA boxes: WhatsApp when verified, email otherwise."""
    wa = whatsapp_href()
    if wa:
        return ("Talk to Us on WhatsApp", wa, True)  # True -> external link
    return ("Email Us", f"mailto:{EMAIL}?subject=Project%20enquiry", False)

# ---------------------------------------------------------------- svg snippets

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
           "%3Ccircle cx='32' cy='32' r='30' fill='%231c0c36'/%3E"
           "%3Cpath d='M32 4a28 28 0 0 1 0 56z' fill='%235ba49e'/%3E"
           "%3Ccircle cx='32' cy='32' r='9' fill='%23f7f7f7'/%3E%3C/svg%3E")

LOGO_SVG = """
<svg class="mark" viewBox="0 0 64 64" aria-hidden="true">
  <circle cx="32" cy="32" r="30" fill="#1c0c36"/>
  <path d="M32 2a30 30 0 0 1 0 60z" fill="#5ba49e"/>
  <circle cx="32" cy="32" r="10" fill="#f7f7f7"/>
  <circle cx="32" cy="32" r="4.5" fill="#1c0c36"/>
</svg>
"""

ARROW_SVG = '<svg class="arr" width="16" height="16" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHEV_SVG = '<svg class="chev" width="11" height="11" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M6 9l6 6 6-6" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHECK_SVG = '<span class="ck" aria-hidden="true"><svg width="12" height="12" viewBox="0 0 24 24" fill="none"><path d="M4 12.5l5 5L20 6.5" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'

BADGE_TEXT_DEFAULT = "SOCIAL PARADOX \u2022 ADVERTISE \u2022 CREATE \u2022 BUILD \u2022 "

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
    f'<a href="{url}" target="_blank" rel="noopener" aria-label="{name}">'
    f'<svg width="17" height="17" {SOCIAL_ICONS[name][1]} fill="currentColor" aria-hidden="true">'
    f'<path d="{SOCIAL_ICONS[name][0]}"/></svg></a>'
    for name, url in SOCIAL_LINKS
)

# ---------------------------------------------------------------- json-ld

def local_business_jsonld():
    import json
    data = {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "name": "Social Paradox",
        "description": ("Digital marketing & creative agency helping businesses grow through "
                        "paid advertising, content production and website development."),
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
    return ('<script type="application/ld+json">'
            + json.dumps(data, ensure_ascii=False) + "</script>")

# ---------------------------------------------------------------- <head>

def head(title, description, slug="", jsonld=True):
    """slug '' -> home (canonical /). Others -> /<slug>."""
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
<link rel="canonical" href="{canon}">
{og}
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/styles.css">
<noscript><style>.reveal,.reveal-left,.reveal-right,.reveal-scale,.silk-reveal{{opacity:1 !important;transform:none !important;clip-path:none !important}}</style></noscript>
{ld}
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
"""

# ---------------------------------------------------------------- header

NAV = [
    ("home", "Home", "index.html"),
    ("services", "Services", None),   # dropdown
    ("work", "Work", "work.html"),
    ("about", "About", "about.html"),
    ("contact", "Contact", "contact.html"),
]


def header(active=""):
    def nav_cls(key):
        return "active" if key == active else ""

    services_dropdown = f"""
        <div class="dropdown">
          <a href="paid-advertising.html"><span class="dot">01</span> Paid Advertising</a>
          <a href="content-production.html"><span class="dot">02</span> Content Production</a>
          <a href="website-development.html"><span class="dot">03</span> Website Development</a>
          <div class="dd-div"></div>
          <a href="index.html#capabilities"><span class="dot">+</span> More ways we help</a>
          <div class="dd-note">Not sure what you need? <a href="contact.html">Talk to us</a> and we'll figure it out together.</div>
        </div>"""

    items = []
    for key, label, href in NAV:
        if key == "services":
            items.append(f"""
      <div class="nav-item">
        <a class="nav-link {nav_cls('services')}" href="index.html#services" aria-haspopup="true" aria-expanded="false">Services {CHEV_SVG}</a>
        {services_dropdown}
      </div>""")
        else:
            items.append(f"""
      <div class="nav-item"><a class="nav-link {nav_cls(key)}" href="{href}">{label}</a></div>""")

    return f"""
<!-- ================= HEADER ================= -->
<header class="site-header">
  <div class="container header-inner">
    <a class="logo" href="index.html" aria-label="Social Paradox home">
      {LOGO_SVG}
      <span>Social<em>Paradox</em></span>
    </a>

    <nav class="main-nav" aria-label="Main">{"".join(items)}
    </nav>

    <div class="header-actions">
      <a class="btn btn-accent" href="contact.html">Start a Project {ARROW_SVG}</a>
      <button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-menu">
        <span></span><span></span><span></span>
      </button>
    </div>
  </div>
</header>

<!-- Mobile menu -->
<div class="mobile-menu" id="mobile-menu" role="dialog" aria-modal="true" aria-label="Mobile navigation" aria-hidden="true">
  <a class="mm-link" style="--d:.06s" href="index.html"><span class="idx">01</span> Home</a>
  <a class="mm-link" style="--d:.11s" href="paid-advertising.html"><span class="idx">02</span> Paid Advertising</a>
  <a class="mm-link" style="--d:.16s" href="content-production.html"><span class="idx">03</span> Content Production</a>
  <a class="mm-link" style="--d:.21s" href="website-development.html"><span class="idx">04</span> Website Development</a>
  <a class="mm-link" style="--d:.26s" href="work.html"><span class="idx">05</span> Work</a>
  <a class="mm-link" style="--d:.31s" href="about.html"><span class="idx">06</span> About</a>
  <a class="mm-link" style="--d:.36s" href="contact.html"><span class="idx">07</span> Contact</a>
  <div class="mm-sub">
    <a class="btn btn-accent" href="contact.html">Start a Project {ARROW_SVG}</a>
    <a class="btn btn-outline-light" href="mailto:{EMAIL}">{EMAIL}</a>
  </div>
</div>
"""

# ---------------------------------------------------------------- badge

def badge_svg(text=BADGE_TEXT_DEFAULT, uid="b1"):
    return f"""
    <svg viewBox="0 0 120 120" aria-hidden="true">
      <defs><path id="{uid}" d="M60,60 m-46,0 a46,46 0 1,1 92,0 a46,46 0 1,1 -92,0"/></defs>
      <text><textPath href="#{uid}">{text}</textPath></text>
    </svg>
    <span class="badge-core">
      <svg width="34" height="34" viewBox="0 0 64 64" aria-hidden="true">
        <circle cx="32" cy="32" r="30" fill="none" stroke="currentColor" stroke-width="4"/>
        <path d="M32 2a30 30 0 0 1 0 60z" fill="#5ba49e" stroke="none"/>
        <circle cx="32" cy="32" r="8" fill="currentColor"/>
      </svg>
    </span>"""

# ---------------------------------------------------------------- marquee

PILLAR_ITEMS = ["ADVERTISE", "CREATE", "BUILD"]
CLIENT_ITEMS = ["SUKOON BIRYANI", "THE MANGO TREE", "CCADD CENTRE",
                "HOSPITALITY", "EDUCATION", "MANUFACTURING",
                "CAF\u00c9S &amp; RESTAURANTS", "HEALTHCARE"]


def marquee(label="ADVERTISE. CREATE. BUILD.", items=None, dark=False):
    items = PILLAR_ITEMS if items is None else items
    items = list(items) + list(items)  # ensure seamless loop width
    row = "".join(
        f'<span class="marquee-item">{b}<span class="sep"></span></span>' for b in items
    )
    dark_cls = " on-dark" if dark else ""
    return f"""
<section class="logos-strip{dark_cls}">
  <div class="container">
    <p class="strip-label">{label}</p>
  </div>
  <div class="marquee">
    <div class="marquee-track">{row}</div>
    <div class="marquee-track" aria-hidden="true">{row}</div>
  </div>
</section>
"""

# ---------------------------------------------------------------- CTA box

def cta_box(kicker="LET'S TALK",
            headline='READY TO GROW<br>YOUR <span class="accent">BUSINESS?</span>',
            sub="Tell us what you're building and what you want to achieve. "
                "Let's find the right way to make it happen.",
            primary=("Start a Conversation", "contact.html"),
            secondary=None, uid="cbadge"):
    label, href, external = secondary or contact_secondary()
    rel = ' target="_blank" rel="noopener"' if external else ""
    return f"""
<section class="cta-section" id="book">
  <div class="container">
    <div class="cta-box reveal-scale">
      <div class="badge-spin">{badge_svg(uid=uid)}</div>
      <span class="eyebrow">{kicker}</span>
      <h2 class="h-lg">{headline}</h2>
      <p class="lead" style="text-align:center">{sub}</p>
      <div class="hero-cta" style="justify-content:center">
        <a class="btn btn-accent btn-lg" href="{primary[1]}">{primary[0]} {ARROW_SVG}</a>
        <a class="btn btn-outline-light" href="{href}"{rel}>{label} {ARROW_SVG}</a>
      </div>
    </div>
  </div>
</section>
"""


# ---------------------------------------------------------------- video reels

REEL_GALLERY = [
    ("showreel", "Agency Showreel", "Showreel \u00b7 Multi-Brand",
     "A 29-second cut across hospitality, food, festive and narrative shoots."),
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


def reel_player(slug, title, preload="none"):
    return (
        f'<div class="reel-frame silk-reveal">'
        f'<video class="reel-video" controls playsinline preload="{preload}" '
        f'poster="assets/media/{slug}.jpg" aria-label="{title} video">'
        f'<source src="assets/media/{slug}.mp4" type="video/mp4">'
        f'</video></div>'
    )


def reel_card(slug, title, category, caption, delay=0):
    return f"""
<article class="reel-card reveal" style="--d:{delay}s">
  {reel_player(slug, title)}
  <div class="reel-body">
    <span class="art-chip">{category}</span>
    <h3 class="h-sm">{title}</h3>
    <p>{caption}</p>
  </div>
</article>"""

# ---------------------------------------------------------------- footer

def footer():
    return f"""
<!-- ================= FOOTER ================= -->
<footer class="site-footer on-dark">
  <div class="container">
    <div class="footer-top">
      <div class="footer-brand">
        <a class="logo" href="index.html" style="color:var(--cream)">
          {LOGO_SVG}
          <span>Social<em>Paradox</em></span>
        </a>
        <p>Digital Marketing &amp; Creative Agency. Helping businesses get noticed, build trust and grow online.</p>
        <div class="socials">{SOCIALS_HTML}</div>
      </div>
      <div class="footer-col">
        <b class="f-title">Explore</b>
        <ul>
          <li><a href="index.html">Home</a></li>
          <li><a href="index.html#services">Services</a></li>
          <li><a href="work.html">Work</a></li>
          <li><a href="about.html">About</a></li>
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <b class="f-title">Core services</b>
        <ul>
          <li><a href="paid-advertising.html">Paid Advertising</a></li>
          <li><a href="content-production.html">Content Production</a></li>
          <li><a href="website-development.html">Website Development</a></li>
          <li><a href="index.html#capabilities">More ways we help</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <b class="f-title">Also available</b>
        <ul>
          <li><a href="index.html#capabilities">Social Media Management</a></li>
          <li><a href="index.html#capabilities">Branding</a></li>
          <li><a href="index.html#capabilities">SEO</a></li>
          <li><a href="index.html#capabilities">Influencer Marketing</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <b class="f-title">Contact</b>
        <ul>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="{MAPS_URL}" target="_blank" rel="noopener">{ADDRESS_SHORT}</a></li>
          <li><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram \u00b7 {INSTAGRAM_HANDLE}</a></li>
          <li><a href="contact.html">Start a project</a></li>
        </ul>
      </div>
    </div>

    <div class="footer-mega" aria-hidden="true">Social Paradox</div>

    <div class="footer-bottom">
      <small>\u00a9 2026 Social Paradox \u00b7 Digital Marketing &amp; Creative Agency</small>
      <div class="fb-links">
        <a href="{SITE_URL}" target="_blank" rel="noopener">socialparadox.in</a>
        <a href="{MAPS_URL}" target="_blank" rel="noopener">Nagpur, India</a>
      </div>
      <small>Advertise. Create. Build.</small>
    </div>
  </div>
</footer>

<script src="assets/js/main.js"></script>
</body>
</html>
"""
