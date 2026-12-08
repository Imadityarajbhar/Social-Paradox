# -*- coding: utf-8 -*-
"""Home page body for Social Paradox — Exact Stitch Visual Acquisition Funnel."""

from sp_partials import ARROW_SVG, CHAT_SVG, reels_carousel, service_mockup_html, whatsapp_href


def render(partials):
    marq = partials["marquee"]("Brands we\u2019ve worked with")
    wa = whatsapp_href()
    return f"""
<!-- 01 — MINIMAL VISUAL HERO (100VH) -->
<section id="hero" class="sp-hero">
  <div class="sp-wrap sp-hero-grid">
    <div class="sp-hero-copy">
      <span class="sp-pill sp-pill-yellow">HOSPITALITY \u00b7 EDUCATION \u00b7 MANUFACTURING</span>

      <div class="sp-hero-head">
        <h1 class="t-display-xl" style="color:var(--sp-charcoal)">
          MAKE YOUR <span class="sp-hl">BRAND</span> IMPOSSIBLE TO IGNORE.
        </h1>
        <p class="sp-hero-help">
          9:16 reels, paid media &amp; conversion websites built to bring you clients.
        </p>
      </div>

      <div class="sp-hero-ctas">
        <a href="contact.html" class="sp-btn sp-btn-blue">
          <span>Book a Discovery Call</span>
          {ARROW_SVG}
        </a>
        <a href="{wa}" target="_blank" rel="noopener noreferrer" class="sp-btn sp-btn-green">
          {CHAT_SVG}
          <span>WhatsApp Enquiry</span>
        </a>
      </div>

      <div class="sp-metrics-row">
        <div class="sp-metric">
          <span class="t-headline-lg tabular-nums" style="color:var(--sp-charcoal)">30+</span>
          <span class="t-body-sm" style="color:var(--sp-muted-light)">Clients</span>
        </div>
        <div class="sp-metric">
          <span class="t-headline-lg tabular-nums" style="color:var(--sp-charcoal)">600+</span>
          <span class="t-body-sm" style="color:var(--sp-muted-light)">Videos</span>
        </div>
        <div class="sp-metric">
          <span class="t-headline-lg tabular-nums" style="color:var(--sp-charcoal)">99%</span>
          <span class="t-body-sm" style="color:var(--sp-muted-light)">Happy</span>
        </div>
      </div>
    </div>

    <div class="sp-hero-reels" data-hero-reels>
      <div class="sp-hcard sp-hcard-1" data-depth="0.45">
        <div class="sp-hcard-inner">
          <video autoplay muted loop playsinline preload="metadata" poster="assets/media/sukoon-biryani.jpg" aria-label="Hospitality 9:16 reel for Sukoon Biryani">
            <source src="assets/media/sukoon-biryani.mp4" type="video/mp4">
          </video>
          <span class="sp-hcard-tag">HOSPITALITY</span>
        </div>
      </div>
      <div class="sp-hcard sp-hcard-2" data-depth="0.85">
        <div class="sp-hcard-inner">
          <video autoplay muted loop playsinline preload="metadata" poster="assets/media/acciojob-campus.jpg" aria-label="Education 9:16 reel for AccioJob">
            <source src="assets/media/acciojob-campus.mp4" type="video/mp4">
          </video>
          <span class="sp-hcard-tag">EDUCATION</span>
        </div>
      </div>
      <div class="sp-hcard sp-hcard-3" data-depth="0.55">
        <div class="sp-hcard-inner">
          <video autoplay muted loop playsinline preload="metadata" poster="assets/media/fashion-editorial.jpg" aria-label="Fashion content 9:16 reel">
            <source src="assets/media/fashion-editorial.mp4" type="video/mp4">
          </video>
          <span class="sp-hcard-tag">FASHION</span>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- 02 — CLIENT MARQUEE -->
{marq}

<!-- 03 — BEFORE & AFTER -->
<section id="before-after" class="sp-sec-ivory sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head">
      <div class="sp-sec-head-col">
        <span class="t-mono-sm" style="color:var(--sp-muted-light)">BEFORE &amp; AFTER</span>
        <h2 class="t-display-lg" style="color:var(--sp-charcoal)">THE TRANSFORMATION.</h2>
      </div>
      <a href="{wa}" target="_blank" rel="noopener noreferrer" class="sp-btn sp-btn-green">
        {CHAT_SVG}
        <span>Chat on WhatsApp</span>
      </a>
    </div>

    <div class="sp-ba-grid">
      <article class="sp-ba-card sp-ba-before">
        <div class="sp-ba-media">
          <div class="sp-ba-frame">
            <div class="sp-reel-screen">
              <img src="assets/media/showreel.jpg" alt="Before Social Paradox" style="filter:grayscale(100%); opacity:0.75">
              <span class="sp-pill sp-pill-white">BEFORE</span>
            </div>
          </div>
        </div>
        <div class="sp-ba-copy">
          <span class="t-mono-sm" style="color:var(--sp-muted-light)">01 / BEFORE</span>
          <h3 class="t-headline-md" style="color:var(--sp-charcoal)">Random posts, weak hooks.</h3>
          <div class="sp-ba-list">
            <span class="t-mono-sm" style="color:var(--sp-muted-light)">\u00d7 No 3-second retention</span>
            <span class="t-mono-sm" style="color:var(--sp-muted-light)">\u00d7 Disconnected landing flow</span>
          </div>
        </div>
      </article>

      <article class="sp-ba-card sp-ba-after">
        <div class="sp-ba-media">
          <div class="sp-ba-frame">
            <div class="sp-reel-screen">
              <img src="assets/media/mango-tree.jpg" alt="After Social Paradox">
              <span class="sp-pill sp-pill-green">AFTER</span>
            </div>
          </div>
        </div>
        <div class="sp-ba-copy">
          <span class="t-mono-sm" style="color:var(--sp-yellow)">02 / AFTER</span>
          <h3 class="t-headline-md" style="color:var(--sp-white)">Built to convert attention.</h3>
          <div class="sp-ba-list">
            <span class="t-mono-sm" style="color:var(--sp-green)">\u2713 Studio 9:16 hooks &amp; pacing</span>
            <span class="t-mono-sm" style="color:var(--sp-green)">\u2713 Direct WhatsApp &amp; funnel capture</span>
          </div>
        </div>
      </article>
    </div>
  </div>
</section>

<!-- 04 — VERTICAL 9:16 REEL MOCKUPS CAROUSEL -->
<section id="reels" class="sp-sec-dark sp-py-lg sp-stack-xl">
  <div class="sp-wrap">
    <div class="sp-sec-head">
      <div class="sp-sec-head-col">
        <span class="t-mono-sm" style="color:var(--sp-yellow)">9:16 VERTICAL CONTENT</span>
        <h2 class="t-display-lg" style="color:var(--sp-white)">BUILT FOR THE FEED.</h2>
      </div>
      <span class="t-mono-sm" style="color:var(--sp-green)">HOSPITALITY \u00b7 EDUCATION \u00b7 MANUFACTURING</span>
    </div>
  </div>
  <div class="sp-carousel-band">
    {reels_carousel()}
  </div>
</section>

<!-- 05 — ACQUISITION SYSTEM (CORE CONTENT + 2 SUPPORTING PILLARS) -->
<section id="system" class="sp-sec-ivory sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head">
      <div class="sp-sec-head-col">
        <span class="t-mono-sm" style="color:var(--sp-muted-light)">CONTENT FIRST \u00b7 TWO SUPPORTING PILLARS</span>
        <h2 class="t-display-lg" style="color:var(--sp-charcoal)">THREE WAYS WE GROW BRANDS.</h2>
      </div>
      <a href="services.html" class="sp-link-ul">Explore Services \u2192</a>
    </div>

    <div class="sp-sys-stack">
      <!-- TOP FULL-WIDTH CORE ANCHOR: CONTENT MARKETING -->
      <article class="sp-sys-lead">
        <div class="sp-sys-lead-media">
          <div class="sp-reel-screen">
            <video autoplay muted loop playsinline preload="metadata" poster="assets/media/fashion-editorial.jpg" aria-label="Content Marketing 9:16 reel preview">
              <source src="assets/media/fashion-editorial.mp4" type="video/mp4">
            </video>
            <span class="sp-pill sp-pill-dark">CORE FUEL</span>
          </div>
        </div>
        <div class="sp-sys-lead-body">
          <span class="sp-pill sp-pill-yellow">01 / CORE FOUNDATION \u00b7 STARTS HERE</span>
          <h3 class="t-display-md" style="color:var(--sp-charcoal)">Content Marketing earns attention first.</h3>
          <p class="t-body-md" style="color:var(--sp-muted-light)">
            Without real 9:16 reels and strong hooks, paid ads burn budget and websites sit quiet. Content builds audience trust first \u2014 giving your ads and website something worth scaling.
          </p>
          <div class="sp-sys-lead-actions">
            <a href="content-production.html" class="sp-link-ul">Explore Content Marketing \u2192</a>
            <span class="t-mono-sm" style="color:var(--sp-muted-light)">HOOKS \u00b7 SHOOTS \u00b7 9:16 EDITS</span>
          </div>
        </div>
      </article>

      <!-- CONNECTOR -->
      <div class="sp-sys-bridge">
        <span class="line" aria-hidden="true"></span>
        <span class="t-mono-sm" style="color:var(--sp-muted-light)">SUPPORTED BY TWO GROWTH PILLARS</span>
        <span class="line" aria-hidden="true"></span>
      </div>

      <!-- TWO EQUAL SUPPORTING PILLARS BELOW -->
      <div class="sp-grid-2">
        <article class="sp-sys-pillar dark">
          <div class="sp-sys-mockup-wide">
            {service_mockup_html("paid-media")}
          </div>
          <div class="sp-sys-pillar-copy">
            <span class="t-mono-sm" style="color:var(--sp-yellow)">02 / PILLAR FOR REACH</span>
            <h3 class="t-headline-md" style="color:var(--sp-white)">Paid Media</h3>
            <p class="t-body-sm" style="color:var(--sp-muted-dark)">
              Amplifies your winning content through Meta &amp; Google ad campaigns so ready buyers actually see it.
            </p>
            <a href="paid-advertising.html" class="sp-link-ul" style="align-self:flex-start;">Explore Paid Media \u2192</a>
          </div>
        </article>

        <article class="sp-sys-pillar web">
          <div class="sp-sys-mockup-wide web">
            {service_mockup_html("website")}
          </div>
          <div class="sp-sys-pillar-copy">
            <span class="t-mono-sm" style="color:var(--sp-blue)">03 / PILLAR FOR CONVERSION</span>
            <h3 class="t-headline-md" style="color:var(--sp-charcoal)">Website</h3>
            <p class="t-body-sm" style="color:var(--sp-muted-light)">
              Turns clicks from reels and ads into WhatsApp enquiries and booked calls on fast mobile-first pages.
            </p>
            <a href="website-development.html" class="sp-link-ul" style="align-self:flex-start;">Explore Website \u2192</a>
          </div>
        </article>
      </div>
    </div>
  </div>
</section>

<!-- 06 — CASE STUDIES (MINIMAL BENTO + EDITORIAL SWITCHER + METRIC SPOTLIGHT) -->
<section id="cases" class="sp-sec-dark sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head">
      <div class="sp-sec-head-col">
        <span class="t-mono-sm" style="color:var(--sp-soft-blue)">CASE STUDIES</span>
        <h2 class="t-display-lg" style="color:var(--sp-white)">PROVEN CLIENT WORK.</h2>
      </div>
      <a href="work.html" class="sp-link-ul">View All Case Studies \u2192</a>
    </div>

    <div class="sp-cases-bento" data-cases-switcher>
      <div class="sp-case-tabs" role="tablist" aria-label="Featured client case studies">
        <button type="button" class="sp-case-tab is-active" role="tab" aria-selected="true" aria-controls="case-panel-0" id="case-tab-0" data-case-tab="0">
          <div class="sp-case-tab-meta">
            <span class="t-mono-sm">01 / HOSPITALITY</span>
            <span class="sp-case-chip yellow">2.4x Search &amp; DMs</span>
          </div>
          <div class="sp-case-tab-row">
            <strong>Sukoon Biryani</strong>
            <span class="sp-case-arrow" aria-hidden="true">\u2192</span>
          </div>
        </button>

        <button type="button" class="sp-case-tab" role="tab" aria-selected="false" aria-controls="case-panel-1" id="case-tab-1" data-case-tab="1">
          <div class="sp-case-tab-meta">
            <span class="t-mono-sm">02 / CONCEPT CAF\u00c9</span>
            <span class="sp-case-chip blue">600K+ Views</span>
          </div>
          <div class="sp-case-tab-row">
            <strong>The Mango Tree</strong>
            <span class="sp-case-arrow" aria-hidden="true">\u2192</span>
          </div>
        </button>

        <button type="button" class="sp-case-tab" role="tab" aria-selected="false" aria-controls="case-panel-2" id="case-tab-2" data-case-tab="2">
          <div class="sp-case-tab-meta">
            <span class="t-mono-sm">03 / CHANDRAPUR INSTITUTE</span>
            <span class="sp-case-chip green">100% Approved</span>
          </div>
          <div class="sp-case-tab-row">
            <strong>CADD Centre</strong>
            <span class="sp-case-arrow" aria-hidden="true">\u2192</span>
          </div>
        </button>
      </div>

      <div class="sp-case-stage">
        <article class="sp-case-panel is-active" role="tabpanel" id="case-panel-0" aria-labelledby="case-tab-0" data-case-panel="0">
          <div class="sp-case-panel-media">
            <div class="sp-reel-screen">
              <video autoplay muted loop playsinline preload="metadata" poster="assets/media/sukoon-biryani.jpg" aria-label="Sukoon Biryani 9:16 case study reel">
                <source src="assets/media/sukoon-biryani.mp4" type="video/mp4">
              </video>
              <span class="sp-pill sp-pill-dark">HOSPITALITY</span>
            </div>
          </div>
          <div class="sp-case-panel-body">
            <div class="sp-case-stat">
              <span class="sp-case-num" style="color:var(--sp-yellow)">2.4x</span>
              <span class="t-mono-sm" style="color:var(--sp-muted-dark)">LOCAL SEARCH &amp; DMS \u00b7 ~4 MONTHS</span>
            </div>
            <div class="sp-case-copy">
              <h3 class="t-headline-md" style="color:var(--sp-white)">Sukoon Biryani</h3>
              <p class="t-body-sm" style="color:var(--sp-muted-dark)">Founder-led production that brought +62% repeat dine-in orders and +18K local followers.</p>
            </div>
            <div class="sp-case-foot">
              <a href="work.html#sukoon-biryani" class="sp-link-ul">See Case Study \u2192</a>
            </div>
          </div>
        </article>

        <article class="sp-case-panel blue" role="tabpanel" id="case-panel-1" aria-labelledby="case-tab-1" data-case-panel="1" hidden>
          <div class="sp-case-panel-media">
            <div class="sp-reel-screen">
              <video autoplay muted loop playsinline preload="metadata" poster="assets/media/mango-tree.jpg" aria-label="The Mango Tree 9:16 case study reel">
                <source src="assets/media/mango-tree.mp4" type="video/mp4">
              </video>
              <span class="sp-pill sp-pill-dark">CONCEPT CAF\u00c9</span>
            </div>
          </div>
          <div class="sp-case-panel-body">
            <div class="sp-case-stat">
              <span class="sp-case-num" style="color:var(--sp-soft-blue)">600K+</span>
              <span class="t-mono-sm" style="color:var(--sp-muted-dark)">ORGANIC VIEWS \u00b7 ZERO PAID ADS</span>
            </div>
            <div class="sp-case-copy">
              <h3 class="t-headline-md" style="color:var(--sp-white)">The Mango Tree</h3>
              <p class="t-body-sm" style="color:var(--sp-muted-dark)">One-month pre-launch reel campaign driving 35\u201340K engagements and 250+ opening-night guests.</p>
            </div>
            <div class="sp-case-foot">
              <a href="work.html#the-mango-tree" class="sp-link-ul">See Case Study \u2192</a>
            </div>
          </div>
        </article>

        <article class="sp-case-panel green" role="tabpanel" id="case-panel-2" aria-labelledby="case-tab-2" data-case-panel="2" hidden>
          <div class="sp-case-panel-media">
            <div class="sp-reel-screen">
              <video autoplay muted loop playsinline preload="metadata" poster="assets/media/cadd-centre.jpg" aria-label="CADD Centre Chandrapur 9:16 case study reel">
                <source src="assets/media/cadd-centre.mp4" type="video/mp4">
              </video>
              <span class="sp-pill sp-pill-dark">INSTITUTE</span>
            </div>
          </div>
          <div class="sp-case-panel-body">
            <div class="sp-case-stat">
              <span class="sp-case-num" style="color:var(--sp-green)">100%</span>
              <span class="t-mono-sm" style="color:var(--sp-muted-dark)">CHANDRAPUR INSTITUTE \u00b7 REEL SHOOT</span>
            </div>
            <div class="sp-case-copy">
              <h3 class="t-headline-md" style="color:var(--sp-white)">CADD Centre</h3>
              <p class="t-body-sm" style="color:var(--sp-muted-dark)">On-location campus storytelling showcasing 1-on-1 CAD coaching and practical training for students in Chandrapur.</p>
            </div>
            <div class="sp-case-foot">
              <a href="work.html#cadd-centre" class="sp-link-ul">See Case Study \u2192</a>
            </div>
          </div>
        </article>
      </div>
    </div>
  </div>
</section>

<!-- 07 — TESTIMONIALS -->
<section id="testimonials" class="sp-sec-white sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head-col">
      <span class="t-mono-sm" style="color:var(--sp-muted-light)">TESTIMONIALS</span>
      <h2 class="t-display-lg" style="color:var(--sp-charcoal)">CLIENT PROOF.</h2>
    </div>

    <div class="sp-grid-2">
      <article class="sp-quote-card ivory">
        <span class="sp-pill sp-pill-yellow" style="align-self:flex-start;">01 / VERIFIED CLIENT</span>
        <p class="t-body-lg" style="color:var(--sp-charcoal)">
          &#34;Working with Social Paradox has been a truly professional and creative experience. Their team conducted a complete content shoot for our centre, capturing the essence of what we stand for \u2014 compassion, care, and awareness. From concept to execution, everything was handled smoothly and with great attention to detail.&#34;
        </p>
        <span class="t-mono-sm sp-quote-foot" style="color:var(--sp-muted-light)">CADD CENTRE \u00b7 CHANDRAPUR INSTITUTE</span>
      </article>

      <article class="sp-quote-card ivory">
        <span class="sp-pill sp-pill-soft-blue" style="align-self:flex-start;">02 / MEASURED OUTCOMES</span>
        <p class="t-body-lg" style="color:var(--sp-charcoal)">
          2.4x local search &amp; DMs for Sukoon Biryani, 600K+ organic launch views for The Mango Tree, and 600+ videos shipped for 30+ businesses across Nagpur, Chandrapur and Vidarbha.
        </p>
        <span class="t-mono-sm sp-quote-foot" style="color:var(--sp-muted-light)">REPORTED ACROSS DELIVERED PROJECTS</span>
      </article>
    </div>
  </div>
</section>
"""
