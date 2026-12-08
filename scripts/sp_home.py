# -*- coding: utf-8 -*-
"""Home page body for Social Paradox — Exact Stitch Visual Acquisition Funnel."""

from sp_partials import ARROW_SVG, CHAT_SVG, PLAY_SVG, whatsapp_href


def render(partials):
    marq = partials["marquee"]("HOSPITALITY \u00b7 EDUCATION \u00b7 MANUFACTURING")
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
          <video muted loop playsinline preload="metadata" poster="assets/media/sukoon-biryani.jpg" aria-label="Hospitality 9:16 reel for Sukoon Biryani">
            <source src="assets/media/sukoon-biryani.mp4" type="video/mp4">
          </video>
          <span class="sp-hcard-tag">HOSPITALITY</span>
        </div>
      </div>
      <div class="sp-hcard sp-hcard-2" data-depth="0.85">
        <div class="sp-hcard-inner">
          <video muted loop playsinline preload="metadata" poster="assets/media/acciojob-campus.jpg" aria-label="Education 9:16 reel for AccioJob">
            <source src="assets/media/acciojob-campus.mp4" type="video/mp4">
          </video>
          <span class="sp-hcard-tag">EDUCATION</span>
        </div>
      </div>
      <div class="sp-hcard sp-hcard-3" data-depth="0.55">
        <div class="sp-hcard-inner">
          <video muted loop playsinline preload="metadata" poster="assets/media/fashion-editorial.jpg" aria-label="Brand film 9:16 shoot">
            <source src="assets/media/fashion-editorial.mp4" type="video/mp4">
          </video>
          <span class="sp-hcard-tag">B2B</span>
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
      <a href="{wa}" target="_blank" rel="noopener noreferrer" class="sp-link-ul">Chat on WhatsApp \u2192</a>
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

<!-- 04 — VERTICAL 9:16 REEL MOCKUPS -->
<section id="reels" class="sp-sec-dark sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head">
      <div class="sp-sec-head-col">
        <span class="t-mono-sm" style="color:var(--sp-yellow)">9:16 VERTICAL CONTENT</span>
        <h2 class="t-display-lg" style="color:var(--sp-white)">BUILT FOR THE FEED.</h2>
      </div>
      <span class="t-mono-sm" style="color:var(--sp-green)">HOSPITALITY \u00b7 EDUCATION \u00b7 MANUFACTURING</span>
    </div>

    <div class="sp-reels-grid">
      <article class="sp-reel-card">
        <div class="sp-reel-screen">
          <video playsinline preload="none" poster="assets/media/hotel-rajwada.jpg" aria-label="Hospitality 9:16 reel for Hotel Rajwada">
            <source src="assets/media/hotel-rajwada.mp4" type="video/mp4">
          </video>
          <span class="sp-pill sp-pill-dark">9:16 REEL</span>
        </div>
        <div class="sp-reel-foot">
          <span class="t-title-md" style="color:var(--sp-white)">Hospitality</span>
          <button type="button" class="sp-play-btn" data-reel-toggle aria-label="Play Hospitality reel">
            {PLAY_SVG}
          </button>
        </div>
      </article>

      <article class="sp-reel-card">
        <div class="sp-reel-screen">
          <video playsinline preload="none" poster="assets/media/acciojob-campus.jpg" aria-label="Education 9:16 reel for AccioJob">
            <source src="assets/media/acciojob-campus.mp4" type="video/mp4">
          </video>
          <span class="sp-pill sp-pill-dark">9:16 REEL</span>
        </div>
        <div class="sp-reel-foot">
          <span class="t-title-md" style="color:var(--sp-white)">Education</span>
          <button type="button" class="sp-play-btn" data-reel-toggle aria-label="Play Education reel">
            {PLAY_SVG}
          </button>
        </div>
      </article>

      <article class="sp-reel-card">
        <div class="sp-reel-screen">
          <video playsinline preload="none" poster="assets/media/santkrupa-foods.jpg" aria-label="Food and Dining 9:16 reel for Santkrupa Foods">
            <source src="assets/media/santkrupa-foods.mp4" type="video/mp4">
          </video>
          <span class="sp-pill sp-pill-dark">9:16 REEL</span>
        </div>
        <div class="sp-reel-foot">
          <span class="t-title-md" style="color:var(--sp-white)">Santkrupa</span>
          <button type="button" class="sp-play-btn" data-reel-toggle aria-label="Play Santkrupa Foods reel">
            {PLAY_SVG}
          </button>
        </div>
      </article>

      <article class="sp-reel-card">
        <div class="sp-reel-screen">
          <video playsinline preload="none" poster="assets/media/showreel.jpg" aria-label="Paid creative 9:16 showreel">
            <source src="assets/media/showreel.mp4" type="video/mp4">
          </video>
          <span class="sp-pill sp-pill-dark">9:16 AD</span>
        </div>
        <div class="sp-reel-foot">
          <span class="t-title-md" style="color:var(--sp-white)">Showreel</span>
          <button type="button" class="sp-play-btn" data-reel-toggle aria-label="Play Agency Showreel">
            {PLAY_SVG}
          </button>
        </div>
      </article>
    </div>
  </div>
</section>

<!-- 05 — ACQUISITION SYSTEM (3 SERVICES) -->
<section id="system" class="sp-sec-ivory sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head">
      <div class="sp-sec-head-col">
        <span class="t-mono-sm" style="color:var(--sp-muted-light)">3 PILLARS \u00b7 1 ENGINE</span>
        <h2 class="t-display-lg" style="color:var(--sp-charcoal)">HOW WE ACQUIRE CLIENTS.</h2>
      </div>
      <a href="content-production.html" class="sp-link-ul">Explore Services \u2192</a>
    </div>

    <div class="sp-grid-3">
      <a href="content-production.html" class="sp-pillar-card">
        <div class="sp-pillar-media">
          <img src="assets/media/fashion-editorial.jpg" alt="Content Marketing">
        </div>
        <div style="display:flex; flex-direction:column; gap:4px;">
          <span class="t-mono-sm" style="color:var(--sp-muted-light)">01 / SERVICE</span>
          <h3 class="t-headline-md" style="color:var(--sp-charcoal)">Content Marketing</h3>
          <p class="t-body-sm" style="color:var(--sp-muted-light)">9:16 reels &amp; hooks built for organic reach.</p>
        </div>
      </a>

      <a href="paid-advertising.html" class="sp-pillar-card featured">
        <div class="sp-pillar-media">
          <img src="assets/media/mango-tree.jpg" alt="Paid Media">
        </div>
        <div style="display:flex; flex-direction:column; gap:4px;">
          <span class="t-mono-sm" style="color:var(--sp-yellow)">02 / SERVICE</span>
          <h3 class="t-headline-md" style="color:var(--sp-white)">Paid Media</h3>
          <p class="t-body-sm" style="color:var(--sp-muted-dark)">Meta campaigns that scale winning creatives.</p>
        </div>
      </a>

      <a href="website-development.html" class="sp-pillar-card blue-edge">
        <div class="sp-pillar-media">
          <img src="assets/media/chandrapur-1am.jpg" alt="Website Development">
        </div>
        <div style="display:flex; flex-direction:column; gap:4px;">
          <span class="t-mono-sm" style="color:var(--sp-muted-light)">03 / SERVICE</span>
          <h3 class="t-headline-md" style="color:var(--sp-charcoal)">Website</h3>
          <p class="t-body-sm" style="color:var(--sp-muted-light)">Fast conversion pages built for booked calls.</p>
        </div>
      </a>
    </div>
  </div>
</section>

<!-- 06 — CASE STUDIES -->
<section id="cases" class="sp-sec-dark sp-py-lg">
  <div class="sp-wrap sp-stack-xl">
    <div class="sp-sec-head">
      <div class="sp-sec-head-col">
        <span class="t-mono-sm" style="color:var(--sp-soft-blue)">CASE STUDIES</span>
        <h2 class="t-display-lg" style="color:var(--sp-white)">PROVEN CLIENT WORK.</h2>
      </div>
      <a href="work.html" class="sp-link-ul">View All Case Studies \u2192</a>
    </div>

    <div class="sp-grid-3">
      <article class="sp-case-mini">
        <div class="sp-reel-screen">
          <img src="assets/media/sukoon-biryani.jpg" alt="Sukoon Biryani case study">
          <span class="sp-pill sp-pill-dark">HOSPITALITY</span>
        </div>
        <h3 class="t-headline-md" style="color:var(--sp-white)">Sukoon Biryani</h3>
        <p class="t-body-sm" style="color:var(--sp-muted-dark)">2.4x local search &amp; DMs and +62% repeat dine-in orders in ~4 months.</p>
        <a href="work.html#sukoon-biryani" class="sp-link-ul" style="align-self:flex-start;">See Case Study \u2192</a>
      </article>

      <article class="sp-case-mini blue">
        <div class="sp-reel-screen">
          <img src="assets/media/mango-tree.jpg" alt="The Mango Tree case study">
          <span class="sp-pill sp-pill-dark">CONCEPT CAF\u00c9</span>
        </div>
        <h3 class="t-headline-md" style="color:var(--sp-white)">The Mango Tree</h3>
        <p class="t-body-sm" style="color:var(--sp-muted-dark)">600K+ organic views &amp; 250+ opening-night guests with zero paid ads.</p>
        <a href="work.html#the-mango-tree" class="sp-link-ul" style="align-self:flex-start;">See Case Study \u2192</a>
      </article>

      <article class="sp-case-mini green">
        <div class="sp-reel-screen">
          <img src="assets/media/santkrupa-foods.jpg" alt="CCADD Centre and regional production work">
          <span class="sp-pill sp-pill-dark">HEALTHCARE</span>
        </div>
        <h3 class="t-headline-md" style="color:var(--sp-white)">CCADD Centre</h3>
        <p class="t-body-sm" style="color:var(--sp-muted-dark)">Full on-location shoot from concept to final edit, 100% client-approved.</p>
        <a href="work.html#ccadd-centre" class="sp-link-ul" style="align-self:flex-start;">See Case Study \u2192</a>
      </article>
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
        <span class="t-mono-sm sp-quote-foot" style="color:var(--sp-muted-light)">CCADD CENTRE \u00b7 CHANDRAPUR</span>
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
