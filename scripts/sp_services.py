# -*- coding: utf-8 -*-
"""Service pages matching Stitch SocialParadoxServices design grammar.

Pages:
- paid-advertising.html    (Meta & Google Paid Media)
- content-production.html  (9:16 Content Marketing & Production)
- website-development.html (Conversion Websites & Landing Funnels)
"""
from sp_partials import ARROW_SVG, CHAT_SVG, whatsapp_href, marquee, reels_carousel, service_mockup_html, websites_showcase_section

SHARED = dict()


def _service_hero(badge, title_html, sub, cta_label="See Our Work", cta_href="work.html"):
    wa = whatsapp_href()
    return f"""
<!-- 01 - SERVICES HERO -->
<section id="services" class="sp-sec-ivory sp-py-lg">
  <div class="sp-wrap sp-subhero-grid">
    <div class="sp-subhero-copy">
      <span class="sp-pill sp-pill-yellow">{badge}</span>
      <h1 class="t-display-xl" style="color:var(--sp-charcoal)">{title_html}</h1>
      <p class="t-body-lg c-muted" style="max-width:36rem">{sub}</p>
      <div class="sp-hero-ctas">
        <a class="sp-btn sp-btn-blue" href="{cta_href}">
          <span>{cta_label}</span>
          {ARROW_SVG}
        </a>
        <a class="sp-btn sp-btn-green" href="{wa}" target="_blank" rel="noopener noreferrer">
          {CHAT_SVG}
          <span>Let's Talk</span>
        </a>
      </div>
    </div>

    <div class="sp-subhero-stats">
      <div class="sp-metric">
        <span class="t-headline-lg tabular-nums" style="color:var(--sp-charcoal)">3</span>
        <span class="t-body-sm c-muted">Nagpur Founders</span>
      </div>
      <div class="sp-metric">
        <span class="t-headline-lg tabular-nums" style="color:var(--sp-charcoal)">100%</span>
        <span class="t-body-sm c-muted">Client Ad Control</span>
      </div>
      <div class="sp-metric">
        <span class="t-headline-lg tabular-nums" style="color:var(--sp-charcoal)">1</span>
        <span class="t-body-sm c-muted">Connected System</span>
      </div>
    </div>
  </div>
</section>
"""


def _pillar_band(section_id, theme_cls, badge_cls, badge, heading, lead, rows, media_slug, media_tag, cta_text, dark=False, cta_href=None, mockup_kind=None):
    wa = whatsapp_href()
    href = wa if cta_href is None else cta_href
    target_attrs = ' target="_blank" rel="noopener noreferrer"' if cta_href is None else ""
    val_color = "var(--sp-white)" if dark else "var(--sp-charcoal)"
    key_cls = "c-yellow" if dark else "c-muted"
    head_color = "var(--sp-white)" if dark else "var(--sp-charcoal)"
    lead_cls = "c-muted-dark" if dark else "c-muted"
    specs = "".join(
        f'<div class="sp-spec-row"><span class="t-mono-sm {key_cls} k">{k}</span>'
        f'<span class="t-body-sm" style="color:{val_color}">{v}</span></div>'
        for k, v in rows
    )
    if mockup_kind:
        inner_media = service_mockup_html(mockup_kind)
    else:
        inner_media = f'<img src="assets/media/{media_slug}.jpg" alt="{heading} 9:16 preview"><span class="sp-pill sp-pill-dark">{media_tag}</span>'
    media_block = f"""
    <div class="sp-svc-media">
      <div class="sp-reel-screen">
        {inner_media}
      </div>
    </div>"""
    copy_block = f"""
    <div class="sp-svc-body">
      <span class="sp-pill {badge_cls}">{badge}</span>
      <h2 class="t-display-lg" style="color:{head_color}">{heading}</h2>
      <p class="t-body-md {lead_cls}">{lead}</p>
      <div class="sp-spec-list">{specs}</div>
      <a class="sp-btn sp-btn-blue" href="{href}"{target_attrs}>
        <span>{cta_text}</span>
        {ARROW_SVG}
      </a>
    </div>"""
    inner = (copy_block + media_block) if dark else (media_block + copy_block)
    return f"""
<section id="{section_id}" class="{theme_cls} sp-py-lg">
  <div class="sp-wrap sp-svc-grid">
    {inner}
  </div>
</section>
"""


def _steps_section(kicker="HOW WE WORK", title="FROM AUDIT TO SCALE.", steps=None):
    colors = ["c-yellow", "c-soft-blue", "c-green"]
    cards = "".join(
        f"""
<article class="sp-step-card">
  <span class="t-mono-sm {colors[i % 3]}">{num}</span>
  <h3 class="t-headline-md" style="color:var(--sp-white)">{h}</h3>
  <p class="t-body-sm c-muted-dark">{p}</p>
</article>"""
        for i, (num, h, p) in enumerate(steps)
    )
    return f"""
<section id="process" class="sp-sec-dark sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head-col">
      <span class="t-mono-sm c-yellow">{kicker}</span>
      <h2 class="t-display-lg" style="color:var(--sp-white)">{title}</h2>
    </div>
    <div class="sp-grid-3">{cards}</div>
  </div>
</section>
"""


def _faq_section(items, intro="Direct answers about scope, ownership and how we work together."):
    rows = "".join(
        f'<details{" open" if k == 0 else ""}><summary>{q}<span class="sp-faq-x"></span></summary><div class="sp-faq-a">{a}</div></details>'
        for k, (q, a) in enumerate(items)
    )
    return f"""
<section id="faq" class="sp-sec-white sp-py-lg">
  <div class="sp-wrap sp-svc-grid" style="align-items:flex-start;">
    <div class="sp-svc-media" style="justify-content:flex-start;">
      <div class="sp-sec-head-col" style="gap:10px;">
        <span class="t-mono-sm c-muted">FAQ</span>
        <h2 class="t-display-lg" style="color:var(--sp-charcoal)">FAIR QUESTIONS.</h2>
        <p class="t-body-md c-muted">{intro}</p>
      </div>
    </div>
    <div class="sp-svc-body" style="width:100%;">
      <div class="sp-faq-list">{rows}</div>
    </div>
  </div>
</section>
"""


def _other_services(current):
    all_s = [
        ("content", "01 / CAPABILITY", "Content & Social", "Short-form videos, films and social management.", "content-production.html", "fashion-editorial", None),
        ("paid", "02 / CAPABILITY", "Paid Media & Performance", "Targeted campaigns focused on enquiries.", "paid-advertising.html", "showreel", "paid-media"),
        ("web", "03 / CAPABILITY", "Website & Ecommerce", "Digital experiences built to move visitors forward.", "website-development.html", "hotel-rajwada", "website"),
    ]
    def _media_for(key, title, img, mock):
        if mock:
            return service_mockup_html(mock)
        return f'<img src="assets/media/{img}.jpg" alt="{title}">'

    cards = "".join(
        f"""
<a class="sp-pillar-card{' featured' if key == 'paid' else ''}" href="{href}">
  <div class="sp-pillar-media">{_media_for(key, title, img, mock)}</div>
  <div class="sp-sec-head-col" style="gap:6px;">
    <span class="t-mono-sm {'c-yellow' if key == 'paid' else 'c-muted'}">{num}</span>
    <h3 class="t-headline-md" style="color:{'var(--sp-white)' if key == 'paid' else 'var(--sp-charcoal)'}">{title}</h3>
    <p class="t-body-sm {'c-muted-dark' if key == 'paid' else 'c-muted'}">{desc}</p>
  </div>
</a>"""
        for key, num, title, desc, href, img, mock in all_s if key != current
    )
    return f"""
<section class="sp-sec-ivory sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head">
      <div class="sp-sec-head-col">
        <span class="t-mono-sm c-muted">COMPLETE GROWTH SYSTEM</span>
        <h2 class="t-display-lg" style="color:var(--sp-charcoal)">OTHER CORE SERVICES.</h2>
      </div>
      <a class="sp-link-ul" href="work.html">View Case Studies \u2192</a>
    </div>
    <div class="sp-grid-2">{cards}</div>
  </div>
</section>
"""


# ----------------------------------------------------------------------------
# 00 SERVICES OVERVIEW (ALL 3 CORE SERVICES)
# ----------------------------------------------------------------------------

def services_overview_body():
    hero = _service_hero(
        "CONNECTED SERVICES \u00b7 FROM ATTENTION TO ACTION",
        'BUILT AROUND WHAT MOVES YOUR <span class="sp-hl">BUSINESS</span> FORWARD.',
        "Creative production, strategic social media, paid media performance and conversion-focused websites designed as one connected system.",
        cta_label="See Our Work",
        cta_href="work.html",
    )
    overview_cards = f"""
<section id="all-services" class="sp-sec-white sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head">
      <div class="sp-sec-head-col">
        <span class="t-mono-sm c-muted">CORE CAPABILITIES</span>
        <h2 class="t-display-lg" style="color:var(--sp-charcoal)">CREATIVE, PERFORMANCE &amp; DIGITAL EXPERIENCES.</h2>
      </div>
      <a href="work.html" class="sp-link-ul">See Our Work \u2192</a>
    </div>

    <div class="sp-grid-3">
      <a href="#content-marketing" class="sp-pillar-card">
        <div class="sp-pillar-media">
          <video autoplay muted loop playsinline preload="metadata" poster="assets/media/fashion-editorial.jpg" aria-label="Content production and short-form video sample">
            <source src="assets/media/fashion-editorial.mp4" type="video/mp4">
          </video>
        </div>
        <div style="display:flex; flex-direction:column; gap:4px;">
          <span class="t-mono-sm c-muted">01 / CONTENT &amp; SOCIAL</span>
          <h3 class="t-headline-md" style="color:var(--sp-charcoal)">Content Production</h3>
          <p class="t-body-sm c-muted">Short-form videos, brand films and social calendars built through purposeful storytelling.</p>
        </div>
      </a>

      <a href="#paid-media" class="sp-pillar-card featured">
        <div class="sp-pillar-media">
          {service_mockup_html("paid-media")}
        </div>
        <div style="display:flex; flex-direction:column; gap:4px;">
          <span class="t-mono-sm c-yellow">02 / PERFORMANCE</span>
          <h3 class="t-headline-md" style="color:var(--sp-white)">Paid Media</h3>
          <p class="t-body-sm c-muted-dark">Targeted advertising campaigns focused on meaningful reach, messaging conversations and enquiries.</p>
        </div>
      </a>

      <a href="#website" class="sp-pillar-card blue-edge">
        <div class="sp-pillar-media">
          {service_mockup_html("website")}
        </div>
        <div style="display:flex; flex-direction:column; gap:4px;">
          <span class="t-mono-sm c-muted">03 / DIGITAL EXPERIENCES</span>
          <h3 class="t-headline-md" style="color:var(--sp-charcoal)">Websites &amp; Ecommerce</h3>
          <p class="t-body-sm c-muted">Digital experiences built to communicate value clearly and make it easy for visitors to enquire.</p>
        </div>
      </a>
    </div>
  </div>
</section>
"""
    content_band = _pillar_band(
        "content-marketing", "sp-sec-ivory", "sp-pill-yellow", "01 / CONTENT & SOCIAL", "IDEAS WORTH WATCHING. STORIES WORTH REMEMBERING.",
        "We create short-form videos, brand films and campaign creatives paired with consistent social planning and profile optimisation so your brand stands out clearly.",
        [
            ("CREATIVE & STRATEGY", "Creative direction, content calendars, scriptwriting and profile optimisation."),
            ("PRODUCTION & EDIT", "Video production, 9:16 reels and short-form editing tailored to your brand."),
            ("SOCIAL MANAGEMENT", "Consistent creative design, captions, copywriting and channel publishing."),
        ],
        "fashion-editorial", "9:16 VIDEO", "Explore Content & Social", dark=False, cta_href="content-production.html",
    )
    paid_band = _pillar_band(
        "paid-media", "sp-sec-dark", "sp-pill-soft-blue", "02 / PAID MEDIA & PERFORMANCE", "TURN ATTENTION INTO MEASURABLE ACTION.",
        "We build and optimise targeted Meta advertising campaigns focused on meaningful reach, messaging conversations and qualified enquiries inside your own business ad account.",
        [
            ("META CAMPAIGNS", "Campaign strategy, precise local/audience targeting and retargeting setups."),
            ("LEAD & CHAT FLOWS", "Messaging conversation and lead generation structures tracked cleanly."),
            ("OWNERSHIP & REPORT", "Full ad account ownership in your name paired with plain performance reporting."),
        ],
        "showreel", "META ADS", "Explore Paid Media", dark=True, cta_href="paid-advertising.html", mockup_kind="paid-media",
    )
    web_band = _pillar_band(
        "website", "sp-sec-white", "sp-pill-green", "03 / WEBSITES & ECOMMERCE", "DIGITAL EXPERIENCES BUILT TO MOVE VISITORS FORWARD.",
        "We build WordPress business sites, ecommerce storefronts and landing pages that present your offer clearly and turn social or ad traffic into direct enquiries.",
        [
            ("WORDPRESS & LANDING", "Conversion-focused websites and structured multi-program service portals."),
            ("ECOMMERCE STORES", "Category browsing, product pages, cart workflows and card/UPI checkout."),
            ("CONVERSION PATHS", "Clear WhatsApp consultation paths and enquiry forms under your domain ownership."),
        ],
        "hotel-rajwada", "WEB BUILDS", "Explore Websites", dark=False, cta_href="website-development.html", mockup_kind="website",
    )
    steps = _steps_section("HOW THE SYSTEM WORKS", "FROM ATTENTION TO ACTION.", [
        ("STEP 01", "Storytelling & Social Clarity", "Short-form video, social calendars and profile clarity communicate your offer first."),
        ("STEP 02", "Targeted Paid Distribution", "Meta campaigns reach the right local and category audiences at transparent ad costs."),
        ("STEP 03", "Frictionless Website Capture", "Clear landing and storefront journeys convert attention into conversations and orders."),
    ])
    return hero + marquee("CONTENT PRODUCTION \u00b7 PAID MEDIA \u00b7 WEBSITES") + overview_cards + content_band + paid_band + web_band + steps


# ----------------------------------------------------------------------------
# 01 PAID ADVERTISING
# ----------------------------------------------------------------------------

def paid_ads_body():
    hero = _service_hero(
        "02 / PAID MEDIA & PERFORMANCE",
        'TURN ATTENTION INTO <span class="sp-hl">MEASURABLE</span> ACTION.',
        "We build and optimise targeted Meta advertising campaigns focused on meaningful reach, messaging conversations and qualified enquiries.",
        cta_label="See Our Work",
        cta_href="work.html#featured-cases",
    )
    pillar = _pillar_band(
        "paid-media", "sp-sec-dark", "sp-pill-soft-blue", "02 / PERFORMANCE", "PAID MEDIA & PERFORMANCE",
        "Every campaign is structured around the real commercial step your business needs: messaging conversations, profile discovery or lead enquiries.",
        [
            ("META ADS & TARGETING", "Campaign strategy, local and category audience targeting and retargeting."),
            ("CONVERSATION FUNNELS", "Direct WhatsApp and Instagram DM messaging setups and lead forms."),
            ("OPTIMISATION", "Ongoing campaign tuning and plain-language performance reporting."),
        ],
        "showreel", "META ADS", "Discuss Your Project", dark=True, mockup_kind="paid-media",
    )
    honest = _pillar_band(
        "standards", "sp-sec-white", "sp-pill-yellow", "OWNERSHIP & TRANSPARENCY", "ACCOUNT ACCESS & HONESTY",
        "Your ad account belongs to your business from day one. Media spend is paid directly by you to the platform so every rupee remains visible.",
        [
            ("CLIENT OWNERSHIP", "Ad account, pixels and audience data stay in your business name."),
            ("SEPARATE MEDIA SPEND", "Agency management and platform ad spend are always kept separate."),
            ("NO FALSE PROMISES", "No guaranteed sales or invented ROAS promises; performance is reported clearly."),
        ],
        "hotel-rajwada", "PAID MEDIA", "Start a Conversation", dark=False,
    )
    steps = _steps_section("CAMPAIGN WORKFLOW", "AUDIT. STRUCTURE. OPTIMISE.", [
        ("STEP 01", "Offer & Path Review", "Align campaign goals with your creatives, WhatsApp path and website landing page."),
        ("STEP 02", "Campaign Launch", "Set up audiences, tracking events and approved creative variants inside your ad account."),
        ("STEP 03", "Review & Refine", "Monitor cost per conversation or enquiry and refine audiences and creative over time."),
    ])
    faq = _faq_section([
        ("Is media spend included in your service fee?", "No. Media budget is always separate and paid directly by you to Meta from your own ad account. Our fee covers campaign strategy, creative coordination, management and reporting so media spend stays completely transparent."),
        ("Who owns the Meta ad account and pixel?", "You do. Your ad account is created in your business name with your payment method, and all audiences, pixels and historical data remain yours during and after any engagement."),
        ("Do you guarantee leads, bookings or sales?", "No. We build connected campaign structures, creative and tracking, and report real metrics such as messaging conversations and clicks honestly. Final bookings and revenue depend on your offer, follow-up and market."),
        ("Which businesses is paid media suited for?", "We prioritise hospitality, education and manufacturing businesses in Nagpur and Vidarbha, alongside select service and ecommerce brands ready to track real enquiries."),
    ])
    return hero + marquee("PAID MEDIA \u00b7 TARGETED META CAMPAIGNS") + pillar + honest + steps + faq + _other_services("paid")


# ----------------------------------------------------------------------------
# 02 CONTENT PRODUCTION
# ----------------------------------------------------------------------------

def content_production_body():
    hero = _service_hero(
        "01 / CONTENT PRODUCTION & SOCIAL MEDIA",
        'IDEAS WORTH WATCHING. STORIES WORTH <span class="sp-hl">REMEMBERING.</span>',
        "We create short-form videos, brand films and campaign creatives paired with consistent social planning so people recognise and trust your business.",
        cta_label="See Our Work",
        cta_href="work.html#reels",
    )
    pillar = _pillar_band(
        "content-marketing", "sp-sec-white", "sp-pill-yellow", "01 / CREATIVE & SOCIAL", "CONTENT PRODUCTION & MANAGEMENT",
        "Strong content combines purposeful storytelling with consistent channel execution, helping priority Hospitality, Education and Manufacturing brands stand out clearly.",
        [
            ("STORY & SCRIPTING", "Creative direction, content strategy, content calendars and scripting."),
            ("PRODUCTION & REELS", "On-location video shoots, brand films and crisp 9:16 short-form editing."),
            ("SOCIAL MANAGEMENT", "Creative design, captions, copywriting, publishing and profile optimisation."),
        ],
        "fashion-editorial", "9:16 REEL", "Discuss Your Project", dark=False,
    )
    reels_band = f"""
<section id="reels" class="sp-sec-dark sp-py-lg sp-stack-xl">
  <div class="sp-wrap">
    <div class="sp-sec-head">
      <div class="sp-sec-head-col">
        <span class="t-mono-sm c-yellow">PRODUCTION FORMATS</span>
        <h2 class="t-display-lg" style="color:var(--sp-white)">BUILT FOR VERTICAL FEEDS.</h2>
      </div>
      <a class="sp-link-ul" href="work.html#reels">See All Reels \u2192</a>
    </div>
  </div>
  <div class="sp-carousel-band">
    {reels_carousel()}
  </div>
</section>
"""
    steps = _steps_section("PRODUCTION PROCESS", "PLANNED BEFORE SHOOTING.", [
        ("STEP 01", "Direction & Scripting", "We define concepts, messaging angles and scripts aligned to your business goals before filming."),
        ("STEP 02", "Video Production", "Clean filming on location across hotels, campuses, retail spaces or manufacturing facilities."),
        ("STEP 03", "Editing & Publishing", "Short-form edits, captions, creative design and scheduled management after your approval."),
    ])
    faq = _faq_section([
        ("What types of content do you produce?", "We produce short-form 9:16 reels, brand films, campaign creatives and ongoing social media assets, backed by scripts, content calendars and caption copywriting."),
        ("Do you also manage posting and profiles?", "Yes. Social media management includes content calendars, creative design, captions, publishing management and profile optimisation so everything stays cohesive."),
        ("Who approves scripts and finished edits?", "You review and approve concepts and final edits before anything is published or placed into paid advertising campaigns."),
        ("Which industries do shoots serve?", "We focus on Hospitality, Education and Manufacturing businesses in Nagpur and across Vidarbha, while also taking select retail and lifestyle collaborations."),
    ])
    return hero + marquee("CONTENT PRODUCTION \u00b7 SOCIAL MEDIA MANAGEMENT") + pillar + reels_band + steps + faq + _other_services("content")


# ----------------------------------------------------------------------------
# 03 WEBSITE DEVELOPMENT
# ----------------------------------------------------------------------------

def _web_architecture_section():
    specs = [
        ("01 / VALUE CLARITY", "Structured Information Hierarchy",
         "Visitors quickly grasp what you offer through clear category structures, program breakdowns and trust statements without digging through cluttered pages."),
        ("02 / ECOMMERCE & CHECKOUT", "Complete Online Storefronts",
         "From product category browsing and bestseller shelves to shopping carts, card and UPI checkout and verified-purchase reviews, as built for AG Elements."),
        ("03 / SERVICE PORTALS", "Organised Program & Offer Architecture",
         "Clear structuring for multi-program businesses such as AIM Soft Skill Training, organising 6 training areas and 8 named programs cleanly."),
        ("04 / CONVERSION PATHS", "Website & Enquiry Optimisation",
         "WordPress development, dedicated landing pages, contact forms and WhatsApp consultation links designed so interested visitors can enquire immediately."),
    ]
    cards = "".join(
        f"""
<article class="sp-step-card">
  <span class="t-mono-sm c-green">{num}</span>
  <h3 class="t-headline-md" style="color:var(--sp-white)">{title}</h3>
  <p class="t-body-sm c-muted-dark">{copy}</p>
</article>"""
        for num, title, copy in specs
    )
    return f"""
<section id="architecture" class="sp-sec-dark sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head">
      <div class="sp-sec-head-col">
        <span class="t-mono-sm c-yellow">CAPABILITIES &amp; EXECUTION</span>
        <h2 class="t-display-lg" style="color:var(--sp-white)">DIGITAL EXPERIENCES BUILT TO MOVE VISITORS FORWARD.</h2>
      </div>
      <a class="sp-link-ul" href="work.html#websites">See Founder Web Portfolio \u2192</a>
    </div>
    <div class="sp-grid-2">{cards}</div>
  </div>
</section>
"""


def website_dev_body():
    hero = _service_hero(
        "03 / WEBSITES & ECOMMERCE DEVELOPMENT",
        'DIGITAL EXPERIENCES BUILT TO MOVE VISITORS <span class="sp-hl">FORWARD.</span>',
        "We build WordPress websites, ecommerce stores and landing pages that communicate value clearly and make it easier for customers to explore, trust and enquire.",
        cta_label="See Our Work",
        cta_href="work.html#websites",
    )
    pillar = _pillar_band(
        "website", "sp-sec-white", "sp-pill-green", "03 / WEB DEVELOPMENT", "WEBSITE & DIGITAL EXPERIENCES",
        "Content and ads only deliver business enquiries when your destination page supports trust and clear action across mobile and desktop screens.",
        [
            ("WORDPRESS & LANDING", "Clean business sites and landing pages aligned to campaign messaging."),
            ("ECOMMERCE STORES", "Category browsing, product info, shopping carts and card/UPI checkout."),
            ("CONVERSION FOCUS", "Optimised contact forms and WhatsApp enquiry flows without friction."),
        ],
        "hotel-rajwada", "WEB PORTFOLIO", "Discuss Your Project", dark=False, mockup_kind="website",
    )
    arch = _web_architecture_section()
    steps = _steps_section("DEVELOPMENT WORKFLOW", "STRUCTURED TO CONVERT.", [
        ("STEP 01", "Architecture & Offer Mapping", "Organise product categories, services, proof elements and enquiry actions cleanly."),
        ("STEP 02", "Build & Conversion Setup", "Develop WordPress, ecommerce or landing pages with responsive forms and WhatsApp links."),
        ("STEP 03", "Testing & Domain Handover", "Verify checkout, forms and tracking across devices on your own domain and hosting."),
    ])
    faq = _faq_section([
        ("What web development capabilities do you offer?", "We build WordPress websites, online ecommerce storefronts, campaign landing pages and conversion-focused business websites tailored around clear product discovery and easy enquiry submission."),
        ("Who developed AG Elements and AIM Soft Skill Training?", "Both websites were developed by Aditya Rajbhar during his prior employment at My Digital Savvy. They are shown here strictly as founder portfolio work, not Social Paradox client engagements."),
        ("Do clients keep ownership of their website domain and files?", "Yes. Domain registration, hosting accounts and website assets stay under the client's ownership so you retain full control."),
        ("Can social content and paid ads connect directly to the website?", "Yes. We connect landing pages, forms and WhatsApp paths directly with Meta campaigns and pixel tracking so every enquiry follows one clear journey."),
    ])
    return hero + marquee("WORDPRESS \u00b7 ECOMMERCE \u00b7 LANDING PAGES") + pillar + arch + websites_showcase_section(theme_cls="sp-sec-ivory", uid="website-work", cta_href="contact.html") + steps + faq + _other_services("web")
