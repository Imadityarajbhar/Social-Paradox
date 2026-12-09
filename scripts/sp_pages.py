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
# WORK (CASE STUDIES) - matches SocialParadoxWork
# ----------------------------------------------------------------------------

def work_body():
    wa = whatsapp_href()
    marq = SHARED["marquee"]("SELECTED WORK \u00b7 VERIFIED FOUNDER CAMPAIGNS &amp; WEB BUILDS", SHARED.get("CLIENT_ITEMS"))
    reels_grid_html = "".join(reel_card(slug, title, cat, cap) for slug, title, cat, cap in REEL_GALLERY)
    return f"""
<!-- 01 - CASE STUDIES HERO -->
<section id="work" class="sp-sec-ivory sp-py-lg">
  <div class="sp-wrap sp-subhero-grid">
    <div class="sp-subhero-copy">
      <span class="sp-pill sp-pill-yellow">FOUNDER PORTFOLIO \u00b7 VERIFIED CASE STUDIES</span>
      <h1 class="t-display-xl" style="color:var(--sp-charcoal)">WORK THAT SPEAKS FOR <span class="sp-hl">ITSELF.</span></h1>
      <p class="t-body-lg c-muted" style="max-width:36rem">Selected paid media campaigns and website builds created by our founders, with verified Ads Manager data and explicit project attribution.</p>
      <div class="sp-hero-ctas">
        <a class="sp-btn sp-btn-blue" href="#featured-cases">
          <span>See Our Work</span>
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
        <span class="t-headline-lg tabular-nums" style="color:var(--sp-charcoal)">55 Chats</span>
        <span class="t-body-sm c-muted">Moccino (\u20b98.65)</span>
      </div>
      <div class="sp-metric">
        <span class="t-headline-lg tabular-nums" style="color:var(--sp-charcoal)">54 Chats</span>
        <span class="t-body-sm c-muted">Shaadigraphy (\u20b916.30)</span>
      </div>
      <div class="sp-metric">
        <span class="t-headline-lg tabular-nums" style="color:var(--sp-charcoal)">2 Sites</span>
        <span class="t-body-sm c-muted">AG &amp; AIM's Builds</span>
      </div>
    </div>
  </div>
</section>

{marq}

<!-- 02 - FEATURED CASE STUDIES 01-02 (DARK FLAGSHIP CARDS) -->
<section id="featured-cases" class="sp-sec-dark sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head-col">
      <span class="t-mono-sm c-yellow">VERIFIED ADS MANAGER CASE STUDIES</span>
      <h2 class="t-display-lg" style="color:var(--sp-white)">PROOF BEHIND THE WORK.</h2>
    </div>

    <div class="sp-grid-2">
      <article id="moccino-cafe" class="sp-case-split">
        <div class="sp-case-split-media">
          {reel_player("showreel", "Paid media campaign creative format showcase")}
        </div>
        <div class="sp-case-split-body">
          <span class="t-mono-sm c-yellow">01 / HOSPITALITY \u00b7 SADAR, NAGPUR \u00b7 FOUNDER WORK</span>
          <h3 class="t-headline-md" style="color:var(--sp-white)">Moccino Cafe</h3>
          <p class="t-body-sm c-muted-dark">Earlier client campaign work by the founder: a locally targeted Meta campaign connecting a Nagpur cafe with kitchen and floor staff prospects on WhatsApp, delivering 55 messaging conversations on \u20b9475.81 spent.</p>
          <span class="t-mono-sm c-green" style="padding-top:8px; border-top:1px solid var(--sp-border-dark);">55 CONVERSATIONS \u00b7 \u20b98.65 / CHAT \u00b7 \u20b9475.81 SPEND</span>
          <a href="{wa}" target="_blank" rel="noopener noreferrer" class="sp-link-ul" style="align-self:flex-start; margin-top:4px;">Start a Conversation \u2192</a>
        </div>
      </article>

      <article id="shaadigraphy" class="sp-case-split blue">
        <div class="sp-case-split-media">
          {reel_player("roka-glow", "Wedding reels visual creative format showcase")}
        </div>
        <div class="sp-case-split-body">
          <span class="t-mono-sm c-soft-blue">02 / WEDDING PHOTOGRAPHY \u00b7 FREELANCE BY ADITYA</span>
          <h3 class="t-headline-md" style="color:var(--sp-white)">Shaadigraphy</h3>
          <p class="t-body-sm c-muted-dark">Freelance client work (not a Social Paradox client): two messaging campaigns starting 30 conversations (\u20b9456.63, \u20b915.22 each) and 24 conversations (\u20b9423.73, \u20b917.66 each), plus a separate 178 profile-visit campaign (\u20b9185.39, ~\u20b91.04 each).</p>
          <span class="t-mono-sm c-green" style="padding-top:8px; border-top:1px solid var(--sp-border-dark);">54 CHATS (\u20b916.30 WEIGHTED) \u00b7 178 PROFILE VISITS</span>
          <a href="{wa}" target="_blank" rel="noopener noreferrer" class="sp-link-ul" style="align-self:flex-start; margin-top:4px;">Discuss Your Project \u2192</a>
        </div>
      </article>
    </div>
  </div>
</section>

<!-- 03 - ACROSS SECTORS & FULL REELS ARCHIVE -->
<section id="reels" class="sp-sec-white sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head">
      <div class="sp-sec-head-col">
        <span class="t-mono-sm c-muted">PRODUCTION REELS</span>
        <h2 class="t-display-lg" style="color:var(--sp-charcoal)">9:16 FILMS &amp; VISUALS.</h2>
      </div>
      <a class="sp-link-ul" href="contact.html">Discuss Your Project \u2192</a>
    </div>
    <div class="sp-grid-3">{reels_grid_html}</div>
  </div>
</section>

{websites_showcase_section(theme_cls="sp-sec-dark", uid="websites", cta_href="website-development.html")}

<!-- 04 - VERIFIED ATTRIBUTION & EVIDENCE STANDARDS -->
<section id="attribution" class="sp-sec-ivory sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head-col">
      <span class="t-mono-sm c-muted">ATTRIBUTION &amp; EVIDENCE POLICY</span>
      <h2 class="t-display-lg" style="color:var(--sp-charcoal)">HOW WE REPORT EVERY RESULT.</h2>
    </div>

    <div class="sp-grid-2">
      <article class="sp-quote-card white">
        <span class="sp-pill sp-pill-yellow" style="align-self:flex-start;">01 / VERIFIED SCOPE BOUNDARIES</span>
        <p class="t-body-lg" style="color:var(--sp-charcoal)">
          Moccino Cafe (55 conversations) and Shaadigraphy (54 conversations plus 178 profile visits) record Meta messaging and visit actions read directly from GrwthXpert Ads Manager lifetime data. Bookings, hires and client revenue belong solely to client records and are never assumed.
        </p>
        <span class="t-mono-sm c-muted sp-quote-foot">NO FABRICATED LEADS OR REVENUE CLAIMS</span>
      </article>

      <article class="sp-quote-card white">
        <span class="sp-pill sp-pill-soft-blue" style="align-self:flex-start;">02 / FOUNDER WORK ATTRIBUTION</span>
        <p class="t-body-lg" style="color:var(--sp-charcoal)">
          AG Elements (ecommerce store) and AIM Soft Skill Training (website build) were developed by Aditya Rajbhar during prior employment at My Digital Savvy, and Shaadigraphy reflects freelance work. Each entry is labelled truthfully rather than claimed as Social Paradox client outcomes.
        </p>
        <span class="t-mono-sm c-muted sp-quote-foot">SOCIAL PARADOX \u00b7 NAGPUR, MAHARASHTRA</span>
      </article>
    </div>
  </div>
</section>
"""


# ----------------------------------------------------------------------------
# ABOUT - matches SocialParadoxAbout
# ----------------------------------------------------------------------------

def about_body():
    wa = whatsapp_href()
    return f"""
<!-- 01 - ABOUT HERO -->
<section id="about" class="sp-sec-ivory sp-py-lg">
  <div class="sp-wrap sp-svc-grid">
    <div class="sp-svc-body">
      <span class="sp-pill sp-pill-yellow">SOCIAL-FIRST CREATIVE &amp; GROWTH AGENCY \u00b7 NAGPUR</span>
      <h1 class="t-display-xl" style="color:var(--sp-charcoal)">FROM <span class="sp-hl">ATTENTION</span> TO ACTION.</h1>
      <p class="t-body-lg c-muted" style="max-width:36rem">Founded in Nagpur by Aditya Rajbhar, Umakant Mishra and Ameen Pathan. We connect creative production, performance marketing and digital experiences for businesses across Hospitality, Education and Manufacturing.</p>
      <div class="sp-hero-ctas">
        <a class="sp-btn sp-btn-blue" href="work.html">
          <span>See Our Work</span>
          {ARROW_SVG}
        </a>
        <a class="sp-btn sp-btn-green" href="{wa}" target="_blank" rel="noopener noreferrer">
          {CHAT_SVG}
          <span>Let's Talk</span>
        </a>
      </div>

      <div class="sp-metrics-row" style="max-width:32rem;">
        <div class="sp-metric">
          <span class="t-headline-lg tabular-nums" style="color:var(--sp-charcoal)">3 Founders</span>
          <span class="t-body-sm c-muted">Nagpur Studio</span>
        </div>
        <div class="sp-metric">
          <span class="t-headline-lg tabular-nums" style="color:var(--sp-charcoal)">100%</span>
          <span class="t-body-sm c-muted">Client Ad Control</span>
        </div>
        <div class="sp-metric">
          <span class="t-headline-lg tabular-nums" style="color:var(--sp-charcoal)">1 System</span>
          <span class="t-body-sm c-muted">Reels, Ads &amp; Web</span>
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

<!-- 02 - THE PHILOSOPHY (DARK 3-CARD BAND) -->
<section id="philosophy" class="sp-sec-dark sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head-col" style="max-width:48rem;">
      <span class="t-mono-sm c-yellow">CORE PRINCIPLE</span>
      <h2 class="t-display-lg" style="color:var(--sp-white)">CREATIVE GETS ATTENTION. STRATEGY GIVES IT DIRECTION.</h2>
    </div>

    <div class="sp-grid-3">
      <article class="sp-step-card">
        <span class="t-mono-sm c-yellow">01 / CREATIVE</span>
        <h3 class="t-headline-md" style="color:var(--sp-white)">Ideas Worth Watching</h3>
        <p class="t-body-sm c-muted-dark">Short-form videos, brand films and campaign creatives built through purposeful storytelling and consistent execution.</p>
      </article>

      <article class="sp-step-card">
        <span class="t-mono-sm c-soft-blue">02 / PERFORMANCE</span>
        <h3 class="t-headline-md" style="color:var(--sp-white)">Measured Campaigns</h3>
        <p class="t-body-sm c-muted-dark">Meta ad campaigns built around meaningful reach, conversations and enquiries inside your own business ad account.</p>
      </article>

      <article class="sp-step-card">
        <span class="t-mono-sm c-green">03 / DIGITAL EXPERIENCES</span>
        <h3 class="t-headline-md" style="color:var(--sp-white)">Built For Enquiries</h3>
        <p class="t-body-sm c-muted-dark">Websites and ecommerce storefronts engineered so visitors understand your offer clearly and enquire easily.</p>
      </article>
    </div>
  </div>
</section>

<!-- 03 - INSIDE THE STUDIO -->
<section id="studio" class="sp-sec-white sp-py-lg">
  <div class="sp-wrap sp-studio-grid">
    <div class="sp-studio-photos">
      <div class="sp-reel-screen" style="border:2px solid var(--sp-charcoal);">
        <img src="assets/media/hotel-rajwada.jpg" alt="On-set vertical reel production">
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

      <a class="sp-btn sp-btn-blue" href="services.html">
        <span>Explore Services</span>
        {ARROW_SVG}
      </a>
    </div>
  </div>
</section>
"""


# ----------------------------------------------------------------------------
# CONTACT - Stitch Ivory/White/Charcoal layout + verified channels & form
# ----------------------------------------------------------------------------

def contact_body():
    wa = whatsapp_href()
    return f"""
<!-- 01 - CONTACT HERO -->
<section id="contact-hero" class="sp-sec-ivory sp-py-lg">
  <div class="sp-wrap sp-subhero-grid">
    <div class="sp-subhero-copy">
      <span class="sp-pill sp-pill-yellow">CONTACT \u00b7 {ADDRESS_SHORT}</span>
      <h1 class="t-display-xl" style="color:var(--sp-charcoal)">YOUR NEXT STAGE OF GROWTH STARTS WITH A <span class="sp-hl">CONVERSATION.</span></h1>
      <p class="t-body-lg c-muted" style="max-width:36rem">Tell us about your business, your goals and where you need support. Let's find the right way forward across content, ads and your website.</p>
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

<!-- 02 - DIRECT CHANNELS & ENQUIRY FORM -->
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
