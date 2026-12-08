# -*- coding: utf-8 -*-
"""Work, About and Contact pages for Social Paradox (Stitch visual architecture).

Verified real client projects & contact channels only.
"""
from sp_partials import (
    ARROW_SVG, CHAT_SVG, EMAIL, ADDRESS, ADDRESS_SHORT, MAPS_URL,
    INSTAGRAM, INSTAGRAM_HANDLE, WHATSAPP_DISPLAY, whatsapp_href,
    REEL_GALLERY, reel_player, reel_card, websites_showcase_section,
)

SHARED = dict()


# ----------------------------------------------------------------------------
# WORK (CASE STUDIES) — matches SocialParadoxWork
# ----------------------------------------------------------------------------

def work_body():
    wa = whatsapp_href()
    marq = SHARED["marquee"]("SELECTED WORK \u00b7 REAL PROJECTS, REAL NUMBERS", SHARED.get("CLIENT_ITEMS"))
    reels_grid_html = "".join(reel_card(slug, title, cat, cap) for slug, title, cat, cap in REEL_GALLERY)
    return f"""
<!-- 01 — CASE STUDIES HERO -->
<section id="work" class="sp-sec-ivory sp-py-lg">
  <div class="sp-wrap sp-subhero-grid">
    <div class="sp-subhero-copy">
      <span class="sp-pill sp-pill-yellow">HOSPITALITY \u00b7 EDUCATION \u00b7 MANUFACTURING</span>
      <h1 class="t-display-xl" style="color:var(--sp-charcoal)">PROOF IN EVERY <span class="sp-hl">FRAME.</span></h1>
      <p class="t-body-lg c-muted" style="max-width:36rem">Real projects for businesses across Nagpur, Chandrapur and Vidarbha, with the outcomes those businesses reported.</p>
      <div class="sp-hero-ctas">
        <a class="sp-btn sp-btn-blue" href="contact.html">
          <span>Book a Discovery Call</span>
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

{marq}

<!-- 02 — FEATURED CASE STUDIES 01-02 (DARK FLAGSHIP CARDS) -->
<section id="featured-cases" class="sp-sec-dark sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head-col">
      <span class="t-mono-sm c-yellow">FEATURED WORK</span>
      <h2 class="t-display-lg" style="color:var(--sp-white)">FLAGSHIP GROWTH LOOPS.</h2>
    </div>

    <div class="sp-grid-2">
      <article id="sukoon-biryani" class="sp-case-split">
        <div class="sp-case-split-media">
          {reel_player("sukoon-biryani", "Sukoon Biryani Dastan'e Sukoon reel")}
        </div>
        <div class="sp-case-split-body">
          <span class="t-mono-sm c-yellow">01 / HOSPITALITY \u00b7 ~4 MONTHS</span>
          <h3 class="t-headline-md" style="color:var(--sp-white)">Sukoon Biryani</h3>
          <p class="t-body-sm c-muted-dark">Founder-led content production introducing the people behind the original Chandrapur outlet, reporting 2.4x local search &amp; DMs, +62% repeat dine-in orders, and +18K local followers.</p>
          <span class="t-mono-sm c-green" style="padding-top:8px; border-top:1px solid var(--sp-border-dark);">2.4X SEARCH &amp; DMS \u00b7 +62% REPEAT DINERS</span>
          <a href="{wa}" target="_blank" rel="noopener noreferrer" class="sp-link-ul" style="align-self:flex-start; margin-top:4px;">Discuss Similar Project \u2192</a>
        </div>
      </article>

      <article id="the-mango-tree" class="sp-case-split blue">
        <div class="sp-case-split-media">
          {reel_player("mango-tree", "The Mango Tree signature menu reel")}
        </div>
        <div class="sp-case-split-body">
          <span class="t-mono-sm c-soft-blue">02 / CONCEPT CAF\u00c9 \u00b7 1-MONTH LAUNCH</span>
          <h3 class="t-headline-md" style="color:var(--sp-white)">The Mango Tree</h3>
          <p class="t-body-sm c-muted-dark">One-month organic pre-launch reel campaign for a 150+ seat concept cafe with zero paid ads, delivering 600K+ organic views, 35-40K engagements and 250+ opening-night guests at 10 PM.</p>
          <span class="t-mono-sm c-green" style="padding-top:8px; border-top:1px solid var(--sp-border-dark);">600K+ ORGANIC VIEWS \u00b7 ZERO PAID ADS</span>
          <a href="{wa}" target="_blank" rel="noopener noreferrer" class="sp-link-ul" style="align-self:flex-start; margin-top:4px;">Discuss Similar Project \u2192</a>
        </div>
      </article>
    </div>
  </div>
</section>

<!-- 03 — ACROSS SECTORS & FULL REELS ARCHIVE -->
<section id="reels" class="sp-sec-white sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head">
      <div class="sp-sec-head-col">
        <span class="t-mono-sm c-muted">PRODUCTIONS ACROSS SECTORS</span>
        <h2 class="t-display-lg" style="color:var(--sp-charcoal)">REELS &amp; FILMS WE'VE SHIPPED.</h2>
      </div>
      <a class="sp-link-ul" href="contact.html">Request More Examples \u2192</a>
    </div>
    <div class="sp-grid-3">{reels_grid_html}</div>
  </div>
</section>

{websites_showcase_section(theme_cls="sp-sec-dark", uid="websites", cta_href="website-development.html")}

<!-- 04 — CLIENT PROOF & CASE REEL (CADD CENTRE CHANDRAPUR) -->
<section id="cadd-centre" class="sp-sec-ivory sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head-col">
      <span class="t-mono-sm c-muted">CHANDRAPUR INSTITUTE \u00b7 CLIENT PROOF</span>
      <h2 class="t-display-lg" style="color:var(--sp-charcoal)">CADD CENTRE CHANDRAPUR &amp; PARTNER FEEDBACK.</h2>
    </div>

    <div class="sp-case-split" style="margin-bottom:8px;">
      <div class="sp-case-split-media">
        {reel_player("cadd-centre", "CADD Centre Chandrapur institute reel")}
      </div>
      <div class="sp-case-split-body">
        <span class="t-mono-sm c-green">03 / CHANDRAPUR INSTITUTE \u00b7 ON-CAMPUS SHOOT</span>
        <h3 class="t-headline-md" style="color:var(--sp-white)">CADD Centre Chandrapur</h3>
        <p class="t-body-sm c-muted-dark">Student-led narrative reel highlighting 1-on-1 CAD training, lab sessions and certification guidance for engineering learners in Chandrapur.</p>
        <span class="t-mono-sm c-yellow" style="padding-top:8px; border-top:1px solid var(--sp-border-dark);">CAMPUS REEL \u00b7 100% CLIENT-APPROVED</span>
        <a href="{wa}" target="_blank" rel="noopener noreferrer" class="sp-link-ul" style="align-self:flex-start; margin-top:4px;">Discuss Similar Project \u2192</a>
      </div>
    </div>

    <div class="sp-grid-2">
      <article class="sp-quote-card white">
        <span class="sp-pill sp-pill-yellow" style="align-self:flex-start;">01 / VERIFIED CLIENT</span>
        <p class="t-body-lg" style="color:var(--sp-charcoal)">
          &#34;Working with Social Paradox has been a truly professional and creative experience. Their team conducted a complete content shoot for our centre, capturing the essence of what we stand for. From concept to execution, everything was handled smoothly and with great attention to detail. The team was punctual, cooperative, and highly skilled in showcasing our work through visually engaging and meaningful content.&#34;
        </p>
        <span class="t-mono-sm c-muted sp-quote-foot">CADD CENTRE \u00b7 CHANDRAPUR INSTITUTE</span>
      </article>

      <article class="sp-quote-card white">
        <span class="sp-pill sp-pill-soft-blue" style="align-self:flex-start;">02 / HONEST SCOPE</span>
        <p class="t-body-lg" style="color:var(--sp-charcoal)">
          Every figure on this page comes from projects we delivered directly. Paid campaign dashboards and custom client websites are shared privately on discovery calls so sensitive business metrics stay confidential.
        </p>
        <span class="t-mono-sm c-muted sp-quote-foot">ONLY REAL WORK SHOWN \u00b7 NAGPUR &amp; CHANDRAPUR</span>
      </article>
    </div>
  </div>
</section>
"""


# ----------------------------------------------------------------------------
# ABOUT — matches SocialParadoxAbout
# ----------------------------------------------------------------------------

def about_body():
    wa = whatsapp_href()
    return f"""
<!-- 01 — ABOUT HERO -->
<section id="about" class="sp-sec-ivory sp-py-lg">
  <div class="sp-wrap sp-svc-grid">
    <div class="sp-svc-body">
      <span class="sp-pill sp-pill-yellow">ABOUT SOCIAL PARADOX \u00b7 NAGPUR, INDIA</span>
      <h1 class="t-display-xl" style="color:var(--sp-charcoal)">BUILT TO MAKE BRANDS <span class="sp-hl">IMPOSSIBLE</span> TO IGNORE.</h1>
      <p class="t-body-lg c-muted" style="max-width:36rem">One team uniting 9:16 reels, paid media and conversion websites for businesses across Nagpur, Chandrapur and India.</p>
      <div class="sp-hero-ctas">
        <a class="sp-btn sp-btn-blue" href="contact.html">
          <span>Book a Discovery Call</span>
          {ARROW_SVG}
        </a>
        <a class="sp-btn sp-btn-green" href="{wa}" target="_blank" rel="noopener noreferrer">
          {CHAT_SVG}
          <span>WhatsApp Enquiry</span>
        </a>
      </div>

      <div class="sp-metrics-row" style="max-width:32rem;">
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

    <div class="sp-about-media">
      <div class="sp-about-frame">
        <img src="assets/media/fashion-editorial.jpg" alt="Social Paradox studio shoot on location">
        <span class="sp-pill sp-pill-dark" style="position:absolute; top:16px; left:16px;">STUDIO TEAM \u00b7 NAGPUR</span>
      </div>
    </div>
  </div>
</section>

<!-- 02 — THE PHILOSOPHY (DARK 3-CARD BAND) -->
<section id="philosophy" class="sp-sec-dark sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head-col" style="max-width:48rem;">
      <span class="t-mono-sm c-yellow">THE PARADOX</span>
      <h2 class="t-display-lg" style="color:var(--sp-white)">ATTENTION WITHOUT CONVERSION IS JUST NOISE.</h2>
    </div>

    <div class="sp-grid-3">
      <article class="sp-step-card">
        <span class="t-mono-sm c-yellow">01 / STORY FIRST</span>
        <h3 class="t-headline-md" style="color:var(--sp-white)">Hooks That Earn Watch Time</h3>
        <p class="t-body-sm c-muted-dark">Human-led 9:16 storytelling built to stop the scroll across hospitality, campus and B2B feeds.</p>
      </article>

      <article class="sp-step-card">
        <span class="t-mono-sm c-soft-blue">02 / DATA BACKED</span>
        <h3 class="t-headline-md" style="color:var(--sp-white)">Creative Meets Paid Scale</h3>
        <p class="t-body-sm c-muted-dark">We test creatives inside Meta &amp; search campaigns so ad spend amplifies what already works.</p>
      </article>

      <article class="sp-step-card">
        <span class="t-mono-sm c-green">03 / BUILT TO CLOSE</span>
        <h3 class="t-headline-md" style="color:var(--sp-white)">Zero-Friction Funnels</h3>
        <p class="t-body-sm c-muted-dark">Clicks land on fast mobile pages wired cleanly to WhatsApp enquiries and discovery calls.</p>
      </article>
    </div>
  </div>
</section>

<!-- 03 — INSIDE THE STUDIO -->
<section id="studio" class="sp-sec-white sp-py-lg">
  <div class="sp-wrap sp-studio-grid">
    <div class="sp-studio-photos">
      <div class="sp-reel-screen" style="border:2px solid var(--sp-charcoal);">
        <img src="assets/media/sukoon-biryani.jpg" alt="On-set vertical reel production">
      </div>
      <div class="sp-reel-screen" style="border:2px solid var(--sp-charcoal);">
        <img src="assets/media/showreel.jpg" alt="Paid media creative shoot">
      </div>
    </div>

    <div class="sp-studio-copy">
      <span class="sp-pill sp-pill-soft-blue">HOW WE OPERATE</span>
      <h2 class="t-display-lg" style="color:var(--sp-charcoal)">ONE TEAM. FROM SCRIPT TO SCALE.</h2>
      <p class="t-body-md c-muted">One tight crew owns your entire acquisition loop in Byramji Town, Nagpur. No disconnected agencies.</p>

      <div class="sp-spec-list">
        <div class="sp-spec-row">
          <span class="t-mono-sm c-muted k">01 / IN-HOUSE</span>
          <span class="t-body-sm">Scripting, location shoots, reels and editing under one roof.</span>
        </div>
        <div class="sp-spec-row">
          <span class="t-mono-sm c-muted k">02 / APPROVAL</span>
          <span class="t-body-sm">Every script, creative and rollout is signed off by you before publishing.</span>
        </div>
        <div class="sp-spec-row">
          <span class="t-mono-sm c-muted k">03 / DIRECT</span>
          <span class="t-body-sm">Fast WhatsApp communication, clear budgets and honest monthly reporting.</span>
        </div>
      </div>

      <a class="sp-btn sp-btn-blue" href="paid-advertising.html">
        <span>Explore Our Services</span>
        {ARROW_SVG}
      </a>
    </div>
  </div>
</section>
"""


# ----------------------------------------------------------------------------
# CONTACT — Stitch Ivory/White/Charcoal layout + verified channels & form
# ----------------------------------------------------------------------------

def contact_body():
    wa = whatsapp_href()
    return f"""
<!-- 01 — CONTACT HERO -->
<section id="contact-hero" class="sp-sec-ivory sp-py-lg">
  <div class="sp-wrap sp-subhero-grid">
    <div class="sp-subhero-copy">
      <span class="sp-pill sp-pill-yellow">CONTACT \u00b7 {ADDRESS_SHORT}</span>
      <h1 class="t-display-xl" style="color:var(--sp-charcoal)">LET'S TALK ABOUT YOUR <span class="sp-hl">BUSINESS.</span></h1>
      <p class="t-body-lg c-muted" style="max-width:36rem">Tell us what you're building and what you want to achieve. Reach us directly on WhatsApp, email, or submit the enquiry form below.</p>
    </div>

    <div class="sp-subhero-stats" style="grid-template-columns:1fr; gap:14px;">
      <div class="sp-metric" style="flex-direction:row; flex-wrap:wrap; justify-content:space-between; align-items:baseline; gap:4px 12px; border-left:0; padding-left:0; border-bottom:1px solid var(--sp-border-light); padding-bottom:10px;">
        <span class="t-mono-sm c-muted">WHATSAPP</span>
        <span class="t-body-md" style="font-weight:700; color:var(--sp-charcoal)">{WHATSAPP_DISPLAY}</span>
      </div>
      <div class="sp-metric" style="flex-direction:row; flex-wrap:wrap; justify-content:space-between; align-items:baseline; gap:4px 12px; border-left:0; padding-left:0; border-bottom:1px solid var(--sp-border-light); padding-bottom:10px;">
        <span class="t-mono-sm c-muted">EMAIL</span>
        <span class="t-body-md" style="font-weight:700; color:var(--sp-charcoal)">{EMAIL}</span>
      </div>
      <div class="sp-metric" style="flex-direction:row; flex-wrap:wrap; justify-content:space-between; align-items:baseline; gap:4px 12px; border-left:0; padding-left:0;">
        <span class="t-mono-sm c-muted">STUDIO</span>
        <span class="t-body-md" style="font-weight:700; color:var(--sp-charcoal)">Byramji Town, Nagpur</span>
      </div>
    </div>
  </div>
</section>

<!-- 02 — DIRECT CHANNELS & ENQUIRY FORM -->
<section id="enquiry" class="sp-sec-white sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-grid-3" style="grid-template-columns:repeat(auto-fit, minmax(230px, 1fr));">
      <a class="sp-contact-card" href="{wa}" target="_blank" rel="noopener noreferrer">
        <span class="sp-pill sp-pill-green">FASTEST</span>
        <h2 class="t-headline-md">WhatsApp</h2>
        <p class="t-body-sm c-muted">{WHATSAPP_DISPLAY} \u00b7 Direct chat for quick project quotes.</p>
        <span class="sp-link-ul">Start Chat \u2192</span>
      </a>
      <a class="sp-contact-card" href="mailto:{EMAIL}?subject=Project%20enquiry">
        <span class="sp-pill sp-pill-yellow">EMAIL</span>
        <h2 class="t-headline-md">Email Us</h2>
        <p class="t-body-sm c-muted">{EMAIL}</p>
        <span class="sp-link-ul">Write Email \u2192</span>
      </a>
      <a class="sp-contact-card" href="{INSTAGRAM}" target="_blank" rel="noopener noreferrer">
        <span class="sp-pill sp-pill-soft-blue">REELS</span>
        <h2 class="t-headline-md">Instagram</h2>
        <p class="t-body-sm c-muted">{INSTAGRAM_HANDLE} \u00b7 Recent shoots &amp; work.</p>
        <span class="sp-link-ul">Open Profile \u2192</span>
      </a>
      <a class="sp-contact-card" href="{MAPS_URL}" target="_blank" rel="noopener noreferrer">
        <span class="sp-pill sp-pill-dark">OFFICE</span>
        <h2 class="t-headline-md">Visit Nagpur</h2>
        <p class="t-body-sm c-muted">{ADDRESS}</p>
        <span class="sp-link-ul">Open Maps \u2192</span>
      </a>
    </div>

    <div class="sp-svc-grid" style="align-items:flex-start; padding-top:16px;">
      <div class="sp-svc-media" style="justify-content:flex-start;">
        <div class="sp-sec-head-col" style="gap:10px;">
          <span class="t-mono-sm c-muted">PROJECT ENQUIRY</span>
          <h2 class="t-display-lg" style="color:var(--sp-charcoal)">TELL US WHAT YOU'RE BUILDING.</h2>
          <p class="t-body-md c-muted">Submitting opens your email client pre-addressed to <a href="mailto:{EMAIL}" class="sp-link-ul">{EMAIL}</a>. Nothing is stored on this static site.</p>
        </div>
      </div>

      <div class="sp-svc-body" style="width:100%;">
        <form class="sp-form" id="contact-form" novalidate style="width:100%;">
          <div class="sp-field">
            <label for="cf-name">Your name *</label>
            <input id="cf-name" name="name" type="text" autocomplete="name" required placeholder="e.g. Rahul Sharma">
          </div>
          <div class="sp-field">
            <label for="cf-biz">Business name</label>
            <input id="cf-biz" name="business" type="text" autocomplete="organization" placeholder="Your cafe, hotel, institute or factory">
          </div>
          <div class="sp-form-two">
            <div class="sp-field">
              <label for="cf-email">Email *</label>
              <input id="cf-email" name="email" type="email" autocomplete="email" required placeholder="you@business.com">
            </div>
            <div class="sp-field">
              <label for="cf-phone">Phone / WhatsApp</label>
              <input id="cf-phone" name="phone" type="tel" autocomplete="tel" placeholder="+91">
            </div>
          </div>
          <div class="sp-field">
            <label for="cf-service">What do you need?</label>
            <select id="cf-service" name="service">
              <option value="Content Marketing & Reels">Content Marketing &amp; 9:16 Reels</option>
              <option value="Paid Advertising">Paid Advertising (Meta &amp; Google)</option>
              <option value="Website Development">Conversion Website / Landing Funnel</option>
              <option value="Full Acquisition System">All 3 Pillars (Content + Ads + Web)</option>
            </select>
          </div>
          <div class="sp-field">
            <label for="cf-msg">Your message *</label>
            <textarea id="cf-msg" name="message" rows="5" required placeholder="Tell us about your business, goal and timeline..."></textarea>
          </div>
          <p class="sp-form-error" id="cf-error" role="alert" aria-live="polite" hidden>Please enter your name, a valid email address, and a short message.</p>
          <button class="sp-btn sp-btn-blue" type="submit" style="align-self:flex-start;">
            <span>Send Enquiry</span>
            {ARROW_SVG}
          </button>
          <p class="sp-form-success" id="cf-success" role="status" aria-live="polite" hidden>Your email app should open with your message ready. Or email us directly at <a href="mailto:{EMAIL}" class="sp-link-ul">{EMAIL}</a>.</p>
        </form>
      </div>
    </div>
  </div>
</section>
"""
