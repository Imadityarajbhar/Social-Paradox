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
<!-- 01 — SERVICES HERO -->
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
          <span>WhatsApp Enquiry</span>
        </a>
      </div>
    </div>

    <div class="sp-subhero-stats">
      <div class="sp-metric">
        <span class="t-headline-lg tabular-nums" style="color:var(--sp-charcoal)">30+</span>
        <span class="t-body-sm c-muted">Clients</span>
      </div>
      <div class="sp-metric">
        <span class="t-headline-lg tabular-nums" style="color:var(--sp-charcoal)">600+</span>
        <span class="t-body-sm c-muted">Videos</span>
      </div>
      <div class="sp-metric">
        <span class="t-headline-lg tabular-nums" style="color:var(--sp-charcoal)">99%</span>
        <span class="t-body-sm c-muted">Happy</span>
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


def _faq_section(items, intro="Clear answers before we begin. Anything else? Ask on the discovery call."):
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
        ("content", "01 / PILLAR", "Content Marketing", "Hook-led 9:16 reels and shoots.", "content-production.html", "fashion-editorial", None),
        ("paid", "02 / PILLAR", "Paid Media", "Meta & Google funnels built for enquiries.", "paid-advertising.html", "showreel", "paid-media"),
        ("web", "03 / PILLAR", "Website", "Fast mobile-first conversion pages.", "website-development.html", "hotel-rajwada", "website"),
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
        "3 CORE SERVICES \u00b7 1 GROWTH SYSTEM",
        'SERVICES BUILT TO <span class="sp-hl">BRING CLIENTS.</span>',
        "Content marketing, paid media and conversion websites planned under one roof so attention turns directly into WhatsApp enquiries and booked calls.",
        cta_label="See Our Work",
        cta_href="work.html",
    )
    overview_cards = f"""
<section id="all-services" class="sp-sec-white sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head">
      <div class="sp-sec-head-col">
        <span class="t-mono-sm c-muted">WHAT WE DO</span>
        <h2 class="t-display-lg" style="color:var(--sp-charcoal)">THREE CONNECTED SERVICES.</h2>
      </div>
      <a href="work.html" class="sp-link-ul">See Client Results \u2192</a>
    </div>

    <div class="sp-grid-3">
      <a href="#content-marketing" class="sp-pillar-card">
        <div class="sp-pillar-media">
          <video autoplay muted loop playsinline preload="metadata" poster="assets/media/fashion-editorial.jpg" aria-label="Content Marketing 9:16 reel preview">
            <source src="assets/media/fashion-editorial.mp4" type="video/mp4">
          </video>
        </div>
        <div style="display:flex; flex-direction:column; gap:4px;">
          <span class="t-mono-sm c-muted">01 / SERVICE</span>
          <h3 class="t-headline-md" style="color:var(--sp-charcoal)">Content Marketing</h3>
          <p class="t-body-sm c-muted">Hook-led 9:16 reels, shoots and brand films built for organic reach and trust.</p>
        </div>
      </a>

      <a href="#paid-media" class="sp-pillar-card featured">
        <div class="sp-pillar-media">
          {service_mockup_html("paid-media")}
        </div>
        <div style="display:flex; flex-direction:column; gap:4px;">
          <span class="t-mono-sm c-yellow">02 / SERVICE</span>
          <h3 class="t-headline-md" style="color:var(--sp-white)">Paid Media</h3>
          <p class="t-body-sm c-muted-dark">Meta &amp; Google ad campaigns that test creatives weekly and scale enquiries.</p>
        </div>
      </a>

      <a href="#website" class="sp-pillar-card blue-edge">
        <div class="sp-pillar-media">
          {service_mockup_html("website")}
        </div>
        <div style="display:flex; flex-direction:column; gap:4px;">
          <span class="t-mono-sm c-muted">03 / SERVICE</span>
          <h3 class="t-headline-md" style="color:var(--sp-charcoal)">Website</h3>
          <p class="t-body-sm c-muted">Fast, mobile-first conversion sites engineered for booked calls and WhatsApp leads.</p>
        </div>
      </a>
    </div>
  </div>
</section>
"""
    content_band = _pillar_band(
        "content-marketing", "sp-sec-ivory", "sp-pill-yellow", "01 / CONTENT MARKETING", "CONTENT MARKETING",
        "Attention starts with strong storytelling. We script monthly retention hooks, film on location at your venue, cafe, campus or factory, and edit 9:16 reels ready for both organic growth and paid ad scaling.",
        [
            ("01 / STRATEGY", "Monthly content calendar built around audience hooks and real brand proof."),
            ("02 / PRODUCTION", "On-location video shoots, founder interviews and clean product photography."),
            ("03 / POST-EDIT", "9:16 vertical cuts, captions, color grading and crisp sound design."),
        ],
        "fashion-editorial", "9:16 REELS", "Explore Content Marketing", dark=False, cta_href="content-production.html",
    )
    paid_band = _pillar_band(
        "paid-media", "sp-sec-dark", "sp-pill-soft-blue", "02 / PAID MEDIA", "PAID MEDIA",
        "Great reels deserve targeted distribution. We structure Meta (Instagram & Facebook) and high-intent Google campaigns around real enquiries, testing hooks every week inside ad accounts you own 100%.",
        [
            ("01 / META ADS", "Prospecting, local targeting, retargeting and direct WhatsApp lead flows."),
            ("02 / GOOGLE ADS", "High-intent search capture for buyers actively searching your category."),
            ("03 / REPORTING", "Plain-language weekly creative audits and transparent management vs ad spend."),
        ],
        "showreel", "META & GOOGLE", "Explore Paid Media", dark=True, cta_href="paid-advertising.html", mockup_kind="paid-media",
    )
    web_band = _pillar_band(
        "website", "sp-sec-white", "sp-pill-green", "03 / WEBSITE", "WEBSITE DEVELOPMENT",
        "Clicks from reels and ads leak away on slow, confusing templates. We architect fast, mobile-first D2C storefronts, training academy sites and B2B audit funnels designed directly around WhatsApp conversations and bookings.",
        [
            ("01 / STOREFRONTS", "Editorial D2C catalogues (like AG Elements) with quick-add grids, trust strips and gift finders."),
            ("02 / ACADEMIES", "Training & coaching hubs (like AIM's Academy) pairing program clarity with enquiry routing."),
            ("03 / B2B FUNNELS", "High-contrast audit platforms (like My Digital Savvy) built for speed, SEO and direct lead intake."),
        ],
        "hotel-rajwada", "CONVERSION UI", "Explore Website Builds", dark=False, cta_href="website-development.html", mockup_kind="website",
    )
    steps = _steps_section("HOW THEY CONNECT", "ONE ENGINE. ZERO SILOS.", [
        ("STEP 01", "Content Captures Attention", "Authentic 9:16 reels show your real work and stop local & buyer scroll."),
        ("STEP 02", "Paid Media Scales Reach", "Winning hooks become targeted Meta and Google ads reaching ready buyers."),
        ("STEP 03", "Website Closes Enquiries", "Mobile-first pages convert traffic directly into WhatsApp chats & booked calls."),
    ])
    return hero + marquee("CONTENT MARKETING \u00b7 PAID MEDIA \u00b7 WEBSITES") + overview_cards + content_band + paid_band + web_band + steps


# ----------------------------------------------------------------------------
# 01 PAID ADVERTISING
# ----------------------------------------------------------------------------

def paid_ads_body():
    hero = _service_hero(
        "02 / PAID MEDIA \u00b7 META & GOOGLE",
        'PAID MEDIA THAT TURNS ATTENTION INTO <span class="sp-hl">ENQUIRIES.</span>',
        "Targeted Meta (Facebook & Instagram) and high-intent search campaigns structured around enquiries, leads and booked WhatsApp conversations.",
        cta_label="Let's Plan Your Campaign",
    )
    pillar = _pillar_band(
        "paid-media", "sp-sec-dark", "sp-pill-soft-blue", "02 / PILLAR", "PAID MEDIA",
        "Every campaign starts with one goal: reaching buyers who are ready to act, testing creative winners and cutting wasted spend.",
        [
            ("01 / META ADS", "Creative testing, retargeting and WhatsApp lead flows."),
            ("02 / GOOGLE ADS", "High-intent search capture with clear attribution."),
            ("03 / OPTIMISE", "Weekly performance reviews reported in plain language."),
        ],
        "showreel", "9:16 AD", "Discuss Paid Media", dark=True, mockup_kind="paid-media",
    )
    honest = _pillar_band(
        "standards", "sp-sec-white", "sp-pill-yellow", "HONEST REPORTING", "WHAT WE DON'T PROMISE",
        "Plenty of agencies guarantee fixed leads or instant ROAS. We don't guess: you keep full ownership of your ad account and see every number directly.",
        [
            ("OWNERSHIP", "Your ad account, pixels and audiences stay in your business name."),
            ("TRANSPARENCY", "Management fee and media budget are quoted separately in writing."),
            ("NO GUESSWORK", "Real account metrics reported monthly instead of cherry-picked screenshots."),
        ],
        "sukoon-biryani", "META ADS", "Start a Conversation", dark=False,
    )
    steps = _steps_section("HOW CAMPAIGNS RUN", "FROM AUDIT TO SCALE.", [
        ("STEP 01", "Audit & Funnel Strategy", "Map offer clarity, unit economics, target audiences and conversion leaks."),
        ("STEP 02", "Creative & Launch", "Produce hook-first ad creatives, set tracking and launch approved budgets."),
        ("STEP 03", "Test & Scale Winners", "Cut underperforming ad sets weekly and double down on profitable hooks."),
    ])
    faq = _faq_section([
        ("How much should I budget for ads?", "Media spend depends on your city, category and goal. Management fees and platform ad spend are explained separately so you know exactly where every rupee goes."),
        ("Which platforms do you manage?", "Our core focus is Meta (Facebook & Instagram) plus targeted search campaigns when high-intent queries fit your business."),
        ("How soon do campaigns stabilise?", "Campaigns typically exit their learning phase in the first two to three weeks. We review creative performance weekly and adjust based on real enquiries."),
        ("Do I keep ownership of the ad account?", "Yes, always. Accounts run in your business's name with full admin ownership."),
    ])
    return hero + marquee("PAID MEDIA \u00b7 META & SEARCH CAMPAIGNS") + pillar + honest + steps + faq + _other_services("paid")


# ----------------------------------------------------------------------------
# 02 CONTENT PRODUCTION
# ----------------------------------------------------------------------------

def content_production_body():
    hero = _service_hero(
        "01 / CONTENT MARKETING \u00b7 600+ VIDEOS",
        'CONTENT WORTH <span class="sp-hl">WATCHING.</span>',
        "Scripted, shot and edited 9:16 reels, brand films and location photography built to stop the scroll across Hospitality, Education and Manufacturing.",
        cta_label="Book a Shoot Call",
    )
    pillar = _pillar_band(
        "content-marketing", "sp-sec-white", "sp-pill-yellow", "01 / PILLAR", "CONTENT MARKETING",
        "Hook-led 9:16 video and photography produced from concept to final edit, planned so every shoot delivers weeks of publish-ready content.",
        [
            ("01 / HOOKS", "Monthly scripting built around 3-second retention hooks."),
            ("02 / SHOOTS", "On-location filming and product photography at your venue or plant."),
            ("03 / EDITING", "9:16 cuts, sound design, colour grading and captions."),
        ],
        "fashion-editorial", "9:16 REEL", "Discuss Content Marketing", dark=False,
    )
    reels_band = f"""
<section id="reels" class="sp-sec-dark sp-py-lg sp-stack-xl">
  <div class="sp-wrap">
    <div class="sp-sec-head">
      <div class="sp-sec-head-col">
        <span class="t-mono-sm c-yellow">SHIPPED PRODUCTIONS</span>
        <h2 class="t-display-lg" style="color:var(--sp-white)">BUILT FOR THE FEED.</h2>
      </div>
      <a class="sp-link-ul" href="work.html#reels">Watch all videos \u2192</a>
    </div>
  </div>
  <div class="sp-carousel-band">
    {reels_carousel()}
  </div>
</section>
"""
    steps = _steps_section("PRODUCTION WORKFLOW", "PLANNED BEFORE FILMING.", [
        ("STEP 01", "Script & Shot List", "We align on audience hooks and approve every script before shoot day."),
        ("STEP 02", "On-Location Shoot", "Clean lighting, crisp audio and guided direction at your venue or campus."),
        ("STEP 03", "Edit & Client Sign-Off", "Sound-designed 9:16 reels delivered ready to post after your approval."),
    ])
    faq = _faq_section([
        ("Where do you travel for shoots?", "Most shoots happen on location in Nagpur, Chandrapur and across Vidarbha, with wider travel scoped per project."),
        ("Who approves concepts and edits?", "You do. Both scripts before filming and final edits before delivery require your approval."),
        ("How many reels come from a shoot day?", "Shoot days are planned around a specific monthly content calendar, scoped upfront in writing based on your format mix."),
        ("Can you manage posting too?", "Yes. Social media scheduling, replies and monthly reporting can be paired cleanly with production."),
    ])
    return hero + marquee("CREATE \u00b7 600+ VIDEOS PRODUCED") + pillar + reels_band + steps + faq + _other_services("content")


# ----------------------------------------------------------------------------
# 03 WEBSITE DEVELOPMENT
# ----------------------------------------------------------------------------

def _web_architecture_section():
    specs = [
        ("01 / TRAFFIC MATCH", "Message-Matched First Screens",
         "Visitors arriving from 9:16 reels or Meta ads see the exact offer, visual mood and clear dual actions within 3 seconds — like our hero splits for AG Elements and AIM's Academy."),
        ("02 / VISUAL SYSTEM", "Calibrated Brand Typography & Surface",
         "No recycled single template: boutique jewellery calls for warm editorial serif hierarchy, training hubs need structured clarity, and B2B agencies convert on high-contrast proof."),
        ("03 / CONVERSION FLOW", "Frictionless Action & Lead Routing",
         "Built-in Gift Finders, Quick-Add product shelves, multi-field academy forms, free audit requests and direct WhatsApp triggers placed right where buyer questions peak."),
        ("04 / TECHNICAL CORE", "Core Speed, SEO & 100% Ownership",
         "Semantic heading trees, clean metadata, Google Analytics/Pixel readiness and fast mobile loading hosted cleanly in your business's own domain and name."),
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
        <span class="t-mono-sm c-yellow">INSIDE EVERY BUILD</span>
        <h2 class="t-display-lg" style="color:var(--sp-white)">HOW OUR WEBSITES TURN CLICKS INTO LEADS.</h2>
      </div>
      <a class="sp-link-ul" href="work.html#websites">Inspect Live Case Studies \u2192</a>
    </div>
    <div class="sp-grid-2">{cards}</div>
  </div>
</section>
"""


def website_dev_body():
    hero = _service_hero(
        "03 / CONVERSION WEBSITES \u00b7 MOBILE-FIRST",
        'WEBSITES BUILT TO <span class="sp-hl">CONVERT.</span>',
        "Fast, mobile-first storefronts, training academy portals and agency audit funnels designed so every reel view and ad click lands cleanly on a conversion path.",
        cta_label="See Our Work",
        cta_href="work.html#websites",
    )
    pillar = _pillar_band(
        "website", "sp-sec-white", "sp-pill-green", "03 / PILLAR", "WEBSITE ENGINEERING",
        "Attention from social content and paid media breaks down if your landing page feels slow or generic. We build bespoke web systems aligned directly to how your buyers decide.",
        [
            ("01 / E-COMMERCE", "925 silver stores like AG Elements with category circles, Trust Strips, Gift Finder & Quick Add."),
            ("02 / ACADEMIES", "Training portals like AIM's Academy balancing syllabus proof, partner strips & consultation forms."),
            ("03 / AGENCY & B2B", "Dark performance sites like My Digital Savvy combining proof stats with Free Audit workflows."),
        ],
        "hotel-rajwada", "FUNNEL UI", "Discuss Your Website", dark=False, mockup_kind="website",
    )
    arch = _web_architecture_section()
    steps = _steps_section("BUILD PROCESS", "SCOPED FIRST. BUILT CLEANLY.", [
        ("STEP 01", "Sitemap & Funnel Scope", "We map page hierarchy, proof sections, lead captures and exact written cost before writing code."),
        ("STEP 02", "Custom UI System & Copy", "Tailored typography, palette, responsive mobile-first wireframes and crisp conversion copy."),
        ("STEP 03", "Build, QA & Live Handover", "Tested across desktop and mobile viewports, wired to analytics and launched on your own domain."),
    ])
    faq = _faq_section([
        ("Who owns the domain and codebase?", "You do. Domain registration, hosting and all files remain in your business's name."),
        ("Can you build e-commerce stores as well as academy or service sites?", "Yes. We build D2C storefronts (like AG Elements), multi-program education portals (like AIM's Academy) and custom B2B funnel websites (like My Digital Savvy)."),
        ("Can I see live examples you have built?", "Yes. Explore AG Elements, AIM's Academy and My Digital Savvy right on this page above — each preview links directly to the live site."),
        ("How is pricing handled?", "Every build is quoted as a fixed upfront written scope after we align on page count and functional requirements."),
    ])
    return hero + marquee("BUILD \u00b7 STOREFRONTS \u00b7 ACADEMIES \u00b7 AUDIT FUNNELS") + pillar + arch + websites_showcase_section(theme_cls="sp-sec-ivory", uid="website-work", cta_href="contact.html") + steps + faq + _other_services("web")
