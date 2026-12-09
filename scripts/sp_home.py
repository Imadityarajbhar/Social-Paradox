# -*- coding: utf-8 -*-
"""Home page body for Social Paradox (Stitch Visual Acquisition Funnel)."""

from sp_partials import ARROW_SVG, CHAT_SVG, reels_carousel, service_mockup_html, whatsapp_href


def render(partials):
    marq = partials["marquee"]("Selected founders' production & campaign experience")
    wa = whatsapp_href()
    return f"""
<!-- 01 - MINIMAL VISUAL HERO (100VH) -->
<section id="hero" class="sp-hero">
  <div class="sp-wrap sp-hero-grid">
    <div class="sp-hero-copy">
      <span class="sp-pill sp-pill-yellow">SOCIAL-FIRST CREATIVE &amp; GROWTH AGENCY \u00b7 NAGPUR</span>

      <div class="sp-hero-head">
        <h1 class="t-display-xl" style="color:var(--sp-charcoal)">
          MAKE YOUR <span class="sp-hl">BRAND</span> IMPOSSIBLE TO IGNORE.
        </h1>
        <p class="sp-hero-help">
          We connect short-form content, paid media and conversion-focused digital experiences to turn attention into enquiries.
        </p>
      </div>

      <div class="sp-hero-ctas">
        <a href="work.html" class="sp-btn sp-btn-blue">
          <span>See Our Work</span>
          {ARROW_SVG}
        </a>
        <a href="{wa}" target="_blank" rel="noopener noreferrer" class="sp-btn sp-btn-green">
          {CHAT_SVG}
          <span>Let's Talk</span>
        </a>
      </div>

      <div class="sp-metrics-row">
        <div class="sp-metric">
          <span class="t-headline-lg tabular-nums" style="color:var(--sp-charcoal)" data-count-to="30" data-count-suffix="+">30+</span>
          <span class="t-body-sm" style="color:var(--sp-muted-light)">Clients worked with</span>
        </div>
        <div class="sp-metric">
          <span class="t-headline-lg tabular-nums" style="color:var(--sp-charcoal)" data-count-to="600" data-count-suffix="+">600+</span>
          <span class="t-body-sm" style="color:var(--sp-muted-light)">Videos created</span>
        </div>
        <div class="sp-metric">
          <span class="t-headline-lg tabular-nums" style="color:var(--sp-charcoal)" data-count-to="99" data-count-suffix="%">99%</span>
          <span class="t-body-sm" style="color:var(--sp-muted-light)">Happy customers</span>
        </div>
      </div>
    </div>

    <div class="sp-hero-reels" data-hero-reels>
      <div class="sp-hcard sp-hcard-1" data-depth="0.45">
        <div class="sp-hcard-inner">
          <video autoplay muted loop playsinline preload="metadata" poster="assets/media/sukoon-biryani.jpg" aria-label="Hospitality short-form vertical video production sample">
            <source src="assets/media/sukoon-biryani.mp4" type="video/mp4">
          </video>
          <span class="sp-hcard-tag">HOSPITALITY</span>
        </div>
      </div>
      <div class="sp-hcard sp-hcard-2" data-depth="0.85">
        <div class="sp-hcard-inner">
          <video autoplay muted loop playsinline preload="metadata" poster="assets/media/acciojob-campus.jpg" aria-label="Education campus vertical video format sample">
            <source src="assets/media/acciojob-campus.mp4" type="video/mp4">
          </video>
          <span class="sp-hcard-tag">EDUCATION</span>
        </div>
      </div>
      <div class="sp-hcard sp-hcard-3" data-depth="0.55">
        <div class="sp-hcard-inner">
          <video autoplay muted loop playsinline preload="metadata" poster="assets/media/fashion-editorial.jpg" aria-label="Fashion editorial 9:16 video production sample">
            <source src="assets/media/fashion-editorial.mp4" type="video/mp4">
          </video>
          <span class="sp-hcard-tag">EDITORIAL</span>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- 02 - CLIENT MARQUEE -->
{marq}

<!-- 03 - BEFORE & AFTER -->
<section id="before-after" class="sp-sec-ivory sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head">
      <div class="sp-sec-head-col">
        <span class="t-mono-sm" style="color:var(--sp-muted-light)">FROM ATTENTION TO ACTION</span>
        <h2 class="t-display-lg" style="color:var(--sp-charcoal)">CREATIVE GETS ATTENTION. STRATEGY GIVES IT DIRECTION.</h2>
      </div>
      <a href="{wa}" target="_blank" rel="noopener noreferrer" class="sp-btn sp-btn-green">
        {CHAT_SVG}
        <span>Let's Talk</span>
      </a>
    </div>

    <div class="sp-ba-grid">
      <article class="sp-ba-card sp-ba-before">
        <div class="sp-ba-media">
          <div class="sp-ba-frame">
            <div class="sp-reel-screen">
              <img src="assets/media/showreel.jpg" alt="Disconnected creative and generic social content example" style="filter:grayscale(100%); opacity:0.75">
              <span class="sp-pill sp-pill-white">DISCONNECTED</span>
            </div>
          </div>
        </div>
        <div class="sp-ba-copy">
          <span class="t-mono-sm" style="color:var(--sp-muted-light)">01 / WITHOUT DIRECTION</span>
          <h3 class="t-headline-md" style="color:var(--sp-charcoal)">Scattered reels, dropped enquiries.</h3>
          <div class="sp-ba-list">
            <span class="t-mono-sm" style="color:var(--sp-muted-light)">\u00d7 Content bought separately from ads</span>
            <span class="t-mono-sm" style="color:var(--sp-muted-light)">\u00d7 Clicks landing without a clear action</span>
          </div>
        </div>
      </article>

      <article class="sp-ba-card sp-ba-after">
        <div class="sp-ba-media">
          <div class="sp-ba-frame">
            <div class="sp-reel-screen">
              <img src="assets/media/mango-tree.jpg" alt="Connected content and conversion funnel example">
              <span class="sp-pill sp-pill-green">CONNECTED</span>
            </div>
          </div>
        </div>
        <div class="sp-ba-copy">
          <span class="t-mono-sm" style="color:var(--sp-yellow)">02 / ONE SYSTEM</span>
          <h3 class="t-headline-md" style="color:var(--sp-white)">From first view to tracked enquiry.</h3>
          <div class="sp-ba-list">
            <span class="t-mono-sm" style="color:var(--sp-green)">\u2713 Strategy-led 9:16 production</span>
            <span class="t-mono-sm" style="color:var(--sp-green)">\u2713 Ads &amp; pages built around action</span>
          </div>
        </div>
      </article>
    </div>
  </div>
</section>

<!-- 04 - VERTICAL 9:16 REEL MOCKUPS CAROUSEL -->
<section id="reels" class="sp-sec-dark sp-py-lg sp-stack-xl">
  <div class="sp-wrap">
    <div class="sp-sec-head">
      <div class="sp-sec-head-col">
        <span class="t-mono-sm" style="color:var(--sp-yellow)">CONTENT PRODUCTION</span>
        <h2 class="t-display-lg" style="color:var(--sp-white)">IDEAS WORTH WATCHING.</h2>
      </div>
      <span class="t-mono-sm" style="color:var(--sp-green)">HOSPITALITY \u00b7 EDUCATION \u00b7 MANUFACTURING</span>
    </div>
  </div>
  <div class="sp-carousel-band">
    {reels_carousel()}
  </div>
</section>

<!-- 05 - ACQUISITION SYSTEM (CORE CONTENT + 2 SUPPORTING PILLARS) -->
<section id="system" class="sp-sec-ivory sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head">
      <div class="sp-sec-head-col">
        <span class="t-mono-sm" style="color:var(--sp-muted-light)">CONNECTED SERVICES</span>
        <h2 class="t-display-lg" style="color:var(--sp-charcoal)">BUILT AROUND WHAT MOVES YOUR BUSINESS FORWARD.</h2>
      </div>
      <a href="services.html" class="sp-link-ul">Explore Services \u2192</a>
    </div>

    <div class="sp-system-stack">
      <!-- WIDE ANCHOR CARD: CONTENT PRODUCTION & SOCIAL MEDIA -->
      <article class="sp-sys-lead">
        <div class="sp-sys-lead-media">
          <div class="sp-reel-screen">
            <video autoplay muted loop playsinline preload="metadata" poster="assets/media/fashion-editorial.jpg" aria-label="Brand film and 9:16 storytelling production">
              <source src="assets/media/fashion-editorial.mp4" type="video/mp4">
            </video>
            <span class="sp-pill sp-pill-dark">CREATIVE CORE</span>
          </div>
        </div>
        <div class="sp-sys-lead-body">
          <span class="sp-pill sp-pill-yellow">01 / CONTENT &amp; SOCIAL MEDIA</span>
          <h3 class="t-display-md" style="color:var(--sp-charcoal)">Stories worth remembering.</h3>
          <p class="t-body-md" style="color:var(--sp-muted-light)">
            We create short-form videos, brand films and campaign creatives paired with consistent social planning so your brand builds recognition and gives every ad a real message to scale.
          </p>
          <div class="sp-sys-lead-actions">
            <a href="content-production.html" class="sp-link-ul">Explore Content &amp; Social \u2192</a>
            <span class="t-mono-sm" style="color:var(--sp-muted-light)">DIRECTION \u00b7 VIDEO \u00b7 CALENDARS</span>
          </div>
        </div>
      </article>

      <!-- CONNECTOR -->
      <div class="sp-sys-bridge">
        <span class="line" aria-hidden="true"></span>
        <span class="t-mono-sm" style="color:var(--sp-muted-light)">CONNECTED PERFORMANCE &amp; DIGITAL EXPERIENCES</span>
        <span class="line" aria-hidden="true"></span>
      </div>

      <!-- TWO EQUAL SUPPORTING PILLARS BELOW -->
      <div class="sp-grid-2">
        <article class="sp-sys-pillar dark">
          <div class="sp-sys-mockup-wide">
            {service_mockup_html("paid-media")}
          </div>
          <div class="sp-sys-pillar-copy">
            <span class="t-mono-sm" style="color:var(--sp-yellow)">02 / PAID MEDIA &amp; PERFORMANCE</span>
            <h3 class="t-headline-md" style="color:var(--sp-white)">Paid Media</h3>
            <p class="t-body-sm" style="color:var(--sp-muted-dark)">
              Targeted Meta advertising campaigns focused on meaningful reach, messaging conversations and qualified business enquiries.
            </p>
            <a href="paid-advertising.html" class="sp-link-ul" style="align-self:flex-start;">Explore Paid Media \u2192</a>
          </div>
        </article>

        <article class="sp-sys-pillar web">
          <div class="sp-sys-mockup-wide web">
            {service_mockup_html("website")}
          </div>
          <div class="sp-sys-pillar-copy">
            <span class="t-mono-sm" style="color:var(--sp-blue)">03 / WEBSITE &amp; ECOMMERCE</span>
            <h3 class="t-headline-md" style="color:var(--sp-charcoal)">Websites &amp; Stores</h3>
            <p class="t-body-sm" style="color:var(--sp-muted-light)">
              Digital experiences that communicate value clearly and make it simple for buyers to explore, trust and enquire.
            </p>
            <a href="website-development.html" class="sp-link-ul" style="align-self:flex-start;">Explore Websites \u2192</a>
          </div>
        </article>
      </div>
    </div>
  </div>
</section>

<!-- 06 - CASE STUDIES (MINIMAL BENTO + EDITORIAL SWITCHER + METRIC SPOTLIGHT) -->
<section id="cases" class="sp-sec-dark sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head">
      <div class="sp-sec-head-col">
        <span class="t-mono-sm" style="color:var(--sp-soft-blue)">PROOF BEHIND THE WORK</span>
        <h2 class="t-display-lg" style="color:var(--sp-white)">WORK THAT SPEAKS FOR ITSELF.</h2>
      </div>
      <a href="work.html" class="sp-link-ul">See Our Work \u2192</a>
    </div>

    <div class="sp-cases-bento" data-cases-switcher>
      <div class="sp-case-tabs" role="tablist" aria-label="Verified founder campaign and website case studies">
        <button type="button" class="sp-case-tab is-active" role="tab" aria-selected="true" aria-controls="case-panel-0" id="case-tab-0" data-case-tab="0">
          <div class="sp-case-tab-meta">
            <span class="t-mono-sm">01 / PAID MEDIA \u00b7 FOUNDER</span>
            <span class="sp-case-chip yellow">55 Conversations</span>
          </div>
          <div class="sp-case-tab-row">
            <strong>Moccino Cafe</strong>
            <span class="sp-case-arrow" aria-hidden="true">\u2192</span>
          </div>
        </button>

        <button type="button" class="sp-case-tab" role="tab" aria-selected="false" aria-controls="case-panel-1" id="case-tab-1" data-case-tab="1">
          <div class="sp-case-tab-meta">
            <span class="t-mono-sm">02 / PERFORMANCE \u00b7 FREELANCE</span>
            <span class="sp-case-chip blue">54 Conversations</span>
          </div>
          <div class="sp-case-tab-row">
            <strong>Shaadigraphy</strong>
            <span class="sp-case-arrow" aria-hidden="true">\u2192</span>
          </div>
        </button>

        <button type="button" class="sp-case-tab" role="tab" aria-selected="false" aria-controls="case-panel-2" id="case-tab-2" data-case-tab="2">
          <div class="sp-case-tab-meta">
            <span class="t-mono-sm">03 / WEB BUILDS \u00b7 FOUNDER</span>
            <span class="sp-case-chip green">AG &amp; AIM's</span>
          </div>
          <div class="sp-case-tab-row">
            <strong>Ecommerce &amp; Training Sites</strong>
            <span class="sp-case-arrow" aria-hidden="true">\u2192</span>
          </div>
        </button>
      </div>

      <div class="sp-case-stage">
        <article class="sp-case-panel is-active" role="tabpanel" id="case-panel-0" aria-labelledby="case-tab-0" data-case-panel="0">
          <div class="sp-case-panel-media">
            <div class="sp-reel-screen">
              <video autoplay muted loop playsinline preload="metadata" poster="assets/media/showreel.jpg" aria-label="Paid media creative execution format">
                <source src="assets/media/showreel.mp4" type="video/mp4">
              </video>
              <span class="sp-pill sp-pill-dark">HOSPITALITY \u00b7 SADAR</span>
            </div>
          </div>
          <div class="sp-case-panel-body">
            <div class="sp-case-stat">
              <span class="sp-case-num" style="color:var(--sp-yellow)">55</span>
              <span class="t-mono-sm" style="color:var(--sp-muted-dark)">MESSAGING CONVERSATIONS \u00b7 \u20b98.65 EACH (\u20b9475.81 SPEND)</span>
            </div>
            <div class="sp-case-copy">
              <h3 class="t-headline-md" style="color:var(--sp-white)">Moccino Cafe</h3>
              <p class="t-body-sm" style="color:var(--sp-muted-dark)">Locally targeted Meta campaign connecting a Nagpur cafe with staff candidates on WhatsApp. Earlier founder client campaign work (Ads Manager lifetime export).</p>
            </div>
            <div class="sp-case-foot">
              <a href="work.html#moccino-cafe" class="sp-link-ul">See Case Study \u2192</a>
            </div>
          </div>
        </article>

        <article class="sp-case-panel blue" role="tabpanel" id="case-panel-1" aria-labelledby="case-tab-1" data-case-panel="1" hidden>
          <div class="sp-case-panel-media">
            <div class="sp-reel-screen">
              <video autoplay muted loop playsinline preload="metadata" poster="assets/media/roka-glow.jpg" aria-label="Wedding reels visual creative format">
                <source src="assets/media/roka-glow.mp4" type="video/mp4">
              </video>
              <span class="sp-pill sp-pill-dark">WEDDING PHOTOGRAPHY</span>
            </div>
          </div>
          <div class="sp-case-panel-body">
            <div class="sp-case-stat">
              <span class="sp-case-num" style="color:var(--sp-soft-blue)">\u20b916.30</span>
              <span class="t-mono-sm" style="color:var(--sp-muted-dark)">WEIGHTED COST / CONVERSATION \u00b7 54 CHATS (\u20b9880.36 SPEND)</span>
            </div>
            <div class="sp-case-copy">
              <h3 class="t-headline-md" style="color:var(--sp-white)">Shaadigraphy</h3>
              <p class="t-body-sm" style="color:var(--sp-muted-dark)">Two messaging campaigns (30 + 24 conversations) plus a separate 178 profile-visit campaign (\u20b9185.39). Freelance client work by Aditya Rajbhar.</p>
            </div>
            <div class="sp-case-foot">
              <a href="work.html#shaadigraphy" class="sp-link-ul">See Case Study \u2192</a>
            </div>
          </div>
        </article>

        <article class="sp-case-panel green" role="tabpanel" id="case-panel-2" aria-labelledby="case-tab-2" data-case-panel="2" hidden>
          <div class="sp-case-panel-media">
            <div class="sp-reel-screen">
              <img src="assets/media/website-showcase.png" alt="AG Elements sterling silver jewellery storefront preview" style="object-position:top;">
              <span class="sp-pill sp-pill-dark">FOUNDER PORTFOLIO</span>
            </div>
          </div>
          <div class="sp-case-panel-body">
            <div class="sp-case-stat">
              <span class="sp-case-num" style="color:var(--sp-green)">2 BUILDS</span>
              <span class="t-mono-sm" style="color:var(--sp-muted-dark)">AG ELEMENTS STORE \u00b7 AIM'S 6-AREA ACADEMY</span>
            </div>
            <div class="sp-case-copy">
              <h3 class="t-headline-md" style="color:var(--sp-white)">AG Elements &amp; AIM Soft Skills</h3>
              <p class="t-body-sm" style="color:var(--sp-muted-dark)">Sterling silver ecommerce store with UPI checkout and a 6-area, 8-program training portal. Built by Aditya Rajbhar during prior employment at My Digital Savvy.</p>
            </div>
            <div class="sp-case-foot">
              <a href="work.html#websites" class="sp-link-ul">See Web Builds \u2192</a>
            </div>
          </div>
        </article>
      </div>
    </div>
  </div>
</section>

<!-- 07 - VERIFIED PROOF & ATTRIBUTION -->
<section id="testimonials" class="sp-sec-white sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head-col">
      <span class="t-mono-sm" style="color:var(--sp-muted-light)">VERIFIED EVIDENCE</span>
      <h2 class="t-display-lg" style="color:var(--sp-charcoal)">PROOF BEHIND THE WORK.</h2>
    </div>

    <div class="sp-grid-2">
      <article class="sp-quote-card ivory">
        <span class="sp-pill sp-pill-yellow" style="align-self:flex-start;">01 / VERIFIED ADS MANAGER DATA</span>
        <p class="t-body-lg" style="color:var(--sp-charcoal)">
          Shaadigraphy campaigns initiated 54 messaging conversations across two campaigns (\u20b9880.36 spend, \u20b916.30 weighted cost) plus 178 profile visits (\u20b9185.39 spend). Moccino Cafe initiated 55 WhatsApp conversations at \u20b98.65 each (\u20b9475.81 spend).
        </p>
        <span class="t-mono-sm sp-quote-foot" style="color:var(--sp-muted-light)">GRWTHXPERT ADS MANAGER LIFETIME EXPORT \u00b7 FOUNDER CAMPAIGNS</span>
      </article>

      <article class="sp-quote-card ivory">
        <span class="sp-pill sp-pill-soft-blue" style="align-self:flex-start;">02 / TRANSPARENT ATTRIBUTION</span>
        <p class="t-body-lg" style="color:var(--sp-charcoal)">
          Selected campaigns and digital builds reflect our founders' freelance, campaign and prior-employment portfolio (including AG Elements and AIM Soft Skill Training at My Digital Savvy), clearly labelled rather than claimed as Social Paradox agency volume.
        </p>
        <span class="t-mono-sm sp-quote-foot" style="color:var(--sp-muted-light)">CONVERSATIONS ONLY \u00b7 NO INVENTED SALES CLAIMS</span>
      </article>
    </div>
  </div>
</section>
"""
