# -*- coding: utf-8 -*-
"""Home page body for Social Paradox — Digital Marketing & Creative Agency.

Copy follows the approved positioning:
"Get noticed. Build trust. Grow your business."  /  ADVERTISE. CREATE. BUILD.
All statistics shown are verified from the agency's live site (30+ clients,
600+ videos, 99% happy customers) and its published process claims.
"""

ICONS = {
    "target": '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1"/></svg>',
    "content": '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M8 5.5v13l11-6.5z"/></svg>',
    "code": '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M8 7l-5 5 5 5M16 7l5 5-5 5"/></svg>',
    "idea": '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.7.6 1 1.4 1 2.5h6c0-1.1.3-1.9 1-2.5A6 6 0 0 0 12 3z"/></svg>',
    "compass": '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/></svg>',
    "link": '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13a5 5 0 0 0 7.5.5l2-2a5 5 0 0 0-7-7l-1 1"/><path d="M14 11a5 5 0 0 0-7.5-.5l-2 2a5 5 0 0 0 7 7l1-1"/></svg>',
}

# ----- homepage sections data ------------------------------------------------

CAPABILITIES = [
    ("Social Media Management", "Day-to-day posting, scheduling, replies and monthly reporting for your pages."),
    ("Branding &amp; Brand Identity", "Logos, visual identity and brand assets your business can use everywhere."),
    ("Search Engine Optimisation (SEO)", "Helping your business get found when customers search on Google."),
    ("Influencer Marketing", "Collaborations with creators who already have your audience's trust."),
    ("Campaign Planning", "Focused campaigns for launches, admission drives, festive offers and more."),
    ("Creative Design", "Posts, carousels, posters and story graphics designed in your brand's style."),
    ("Content Strategy", "A clear plan for what to post, where and how often \u2014 and why it works."),
    ("Copywriting", "Captions, scripts, website pages and brochures written in your brand's voice."),
    ("Digital Marketing Consulting", "Honest advice on where your marketing works, and where it leaks."),
]

WORK_CARDS = [
    ("SUKOON BIRYANI", "Hospitality \u00b7 Chandrapur", "Content Production &amp; Social",
     "Founder-led content that introduced the people behind two outlets with almost the same name.",
     [("2.4x", "local search &amp; DMs"), ("+62%", "repeat dine-in orders"), ("+18K", "local followers")],
     "vf-accent", "FOUNDERS<br>FIRST", "sukoon-biryani", "work.html#sukoon-biryani"),
    ("THE MANGO TREE", "Concept Caf\u00e9 \u00b7 Chandrapur", "Launch Campaign",
     "A one-month organic pre-launch campaign for a 150+ seat cafe \u2014 with zero paid ads.",
     [("600K+", "organic views"), ("250+", "opening-night guests"), ("35\u201340K", "engagements in 1 month")],
     "vf-lav", "10 PM<br>LAUNCH", "mango-tree", "work.html#the-mango-tree"),
    ("CCADD CENTRE", "Healthcare \u00b7 Chandrapur", "Content Production",
     "A complete content shoot capturing compassion, care and awareness \u2014 concept to final edit.",
     [("Full", "production shoot"), ("Concept", "to execution"), ("100%", "client-approved")],
     "vf-dark", "CARE ON<br>CAMERA", None, "work.html#ccadd-centre"),
]

STEPS = [
    ("01", "Understand", "We learn about your business, audience and objectives."),
    ("02", "Strategise", "We identify the right approach and create a clear plan."),
    ("03", "Execute", "We create, launch and manage the work."),
    ("04", "Optimise", "We review performance and improve what comes next."),
]

REASONS = [
    (ICONS["idea"], "Creative Thinking",
     "Ideas that help your brand stand out and connect with the right audience."),
    (ICONS["compass"], "Strategy Before Execution",
     "Every project begins with understanding your business and its goals."),
    (ICONS["link"], "Everything Working Together",
     "Content, advertising and websites can work together to create a stronger digital presence."),
]

TESTIMONIAL_VERIFIED = (
    "Working with Social Paradox has been a truly professional and creative experience. "
    "Their team conducted a complete content shoot for our centre, capturing the essence of "
    "what we stand for \u2014 compassion, care, and awareness. From concept to execution, "
    "everything was handled smoothly and with great attention to detail. The team was punctual, "
    "cooperative, and highly skilled in showcasing our work through visually engaging and "
    "meaningful content. We truly appreciate their efforts in helping us connect with our "
    "audience in such an impactful way. Highly recommended for any healthcare or institutional "
    "branding projects!",
    "CCADD Centre", "Chandrapur")

# ----- hero phone mock (decorative UI, no fabricated metrics) -----------------

PHONE_FEED = """
<div class="phone silk-reveal reveal-scale" style="--d:.2s">
  <div class="screen">
    <div class="notch"></div>
    <video class="phone-reel" data-hero-reel muted loop playsinline preload="metadata" poster="assets/media/showreel.jpg" aria-label="Social Paradox agency production showreel">
      <source src="assets/media/showreel.mp4" type="video/mp4">
    </video>
  </div>
</div>
"""


def _cap_card(icon_num, title, text, delay):
    return f"""
<div class="cap-card reveal" style="--d:{delay}s">
  <b>{title}</b>
  <p>{text}</p>
</div>"""


def body():
    return """
<!-- ================= HERO ================= -->
<section class="hero">
  <div class="hero-bg"></div>
  <div class="hero-grid-bg"></div>
  <div class="container hero-inner">
    <div class="hero-copy">
      <span class="eyebrow reveal">Digital marketing &amp; creative agency</span>
      <h1 class="h-xl reveal" data-follow-text style="--d:.08s">Get noticed. <span class="accent">Build trust.</span> Grow your <span class="hl-lav">business.</span></h1>
      <p class="lead reveal" style="--d:.16s">We help businesses reach more people and grow online through paid advertising, engaging content and professional website development.</p>
      <div class="hero-cta reveal" style="--d:.24s">
        <a class="btn btn-accent btn-lg" href="contact.html">Let's Talk
          <svg class="arr" width="16" height="16" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
        <a class="btn btn-outline btn-lg" href="work.html">Explore Our Work</a>
      </div>
      <p class="pillar-line reveal" data-follow-text style="--d:.32s"><span>ADVERTISE</span> \u00b7 <span>CREATE</span> \u00b7 <span>BUILD</span></p>
    </div>

    <div class="hero-visual">
      {phone}
      <div class="float-card" style="top:8%; left:-2%; animation-delay:.4s; z-index:4">
        <span class="fc-icon"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1"/></svg></span>
        <span><b>Advertise</b><small>Meta ads that get enquiries</small></span>
      </div>
      <div class="float-card" style="top:44%; right:-4%; animation-delay:1.2s; z-index:4">
        <span class="fc-icon lav"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M8 5.5v13l11-6.5z"/></svg></span>
        <span><b>Create</b><small>Reels, films &amp; photo shoots</small></span>
      </div>
      <div class="float-card" style="bottom:6%; left:0%; animation-delay:2s; z-index:4">
        <span class="fc-icon green"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M8 7l-5 5 5 5M16 7l5 5-5 5"/></svg></span>
        <span><b>Build</b><small>Websites that win customers</small></span>
      </div>
      <div class="badge-spin" style="position:absolute; top:-8px; right:0; color:var(--ink)">
        {badge}
      </div>
    </div>
  </div>
  <div class="hero-scroll">Scroll
    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 4v16M6 14l6 6 6-6"/></svg>
  </div>
</section>

<!-- ================= CLIENT / INDUSTRY MARQUEE ================= -->
{marquee_clients}

<!-- ================= TRUST INDICATORS ================= -->
<section class="section" id="results" style="padding-top:56px">
  <div class="container">
    <div class="stats-band">
      <div class="stat reveal">
        <div class="stat-num"><span data-count="30" data-suffix="+">0</span></div>
        <div class="stat-label">Businesses served</div>
        <div class="stat-sub">Across Nagpur, Chandrapur &amp; Vidarbha</div>
      </div>
      <div class="stat reveal" style="--d:.1s">
        <div class="stat-num"><span data-count="600" data-suffix="+">0</span></div>
        <div class="stat-label">Videos created</div>
        <div class="stat-sub">Reels, brand films &amp; product content</div>
      </div>
      <div class="stat reveal" style="--d:.2s">
        <div class="stat-num"><span data-count="99" data-suffix="%">0</span></div>
        <div class="stat-label">Happy customers</div>
        <div class="stat-sub">Measured across completed engagements</div>
      </div>
      <div class="stat reveal" style="--d:.3s">
        <div class="stat-num"><span data-count="100" data-suffix="%">0</span></div>
        <div class="stat-label">Client approval first</div>
        <div class="stat-sub">Nothing goes live without your sign-off</div>
      </div>
    </div>
  </div>
</section>

<!-- ================= CORE SERVICES ================= -->
<section class="section" id="services" style="padding-top:0">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow reveal">What we do</span>
      <h2 class="h-lg reveal" style="--d:.08s">Three ways we<br><span class="accent">grow your business.</span></h2>
      <p class="lead reveal" style="--d:.14s">Three essential ways to help your business grow online \u2014 each with a dedicated team, a clear process and honest reporting.</p>
    </div>
    <div class="grid g-3">
      <a class="service-card reveal" href="paid-advertising.html">
        <div class="sc-visual"><div class="sc-art sc-art-1"><div class="art-grid"></div><span class="art-chip">01 \u00b7 Advertise</span><span class="art-word">Get<br>noticed</span></div></div>
        <div class="sc-body">
          <h3 class="h-sm">Paid Advertising</h3>
          <p>Reach the right people. Generate more enquiries. We create and manage targeted campaigns across Meta platforms.</p>
          <ul class="sc-list"><li>Facebook &amp; Instagram ads</li><li>Lead generation campaigns</li><li>Audience targeting &amp; retargeting</li></ul>
          <span class="link-arrow">Explore the service
            <svg class="arr" width="15" height="15" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
        </div>
      </a>
      <a class="service-card reveal" style="--d:.1s" href="content-production.html">
        <div class="sc-visual"><div class="sc-art sc-art-2"><div class="art-grid"></div><span class="art-chip">02 \u00b7 Create</span><span class="art-word">Worth<br>watching</span></div></div>
        <div class="sc-body">
          <h3 class="h-sm">Content Production</h3>
          <p>Make your brand worth watching. We plan, script, shoot and edit content that makes your business stand out.</p>
          <ul class="sc-list"><li>Reels &amp; short-form video</li><li>Brand films &amp; promotional videos</li><li>Photography &amp; creative design</li></ul>
          <span class="link-arrow">Explore the service
            <svg class="arr" width="15" height="15" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
        </div>
      </a>
      <a class="service-card reveal" style="--d:.2s" href="website-development.html">
        <div class="sc-visual"><div class="sc-art sc-art-3"><div class="art-grid"></div><span class="art-chip">03 \u00b7 Build</span><span class="art-word">Built to<br>convert</span></div></div>
        <div class="sc-body">
          <h3 class="h-sm">Website Development</h3>
          <p>Turn your online presence into an opportunity. Professional websites that build credibility and win customers.</p>
          <ul class="sc-list"><li>Business websites &amp; landing pages</li><li>E-commerce stores</li><li>Redesigns &amp; maintenance</li></ul>
          <span class="link-arrow">Explore the service
            <svg class="arr" width="15" height="15" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
        </div>
      </a>
    </div>
  </div>
</section>

<!-- ================= ADDITIONAL CAPABILITIES ================= -->
<section class="section on-dark" id="capabilities" style="border-radius:clamp(24px,3vw,44px); margin:0 12px;">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow reveal">Beyond the big three</span>
      <h2 class="h-lg reveal" style="--d:.08s">More ways we help<br>your business <span class="accent">grow</span></h2>
      <p class="lead reveal" style="--d:.14s">Beyond our core services, we support your business with additional creative and digital marketing solutions.</p>
    </div>
    <div class="cap-grid">
      {cap_cards}
    </div>
  </div>
</section>

<!-- ================= ABOUT / INTRO ================= -->
<section class="section">
  <div class="container split">
    <div class="split-copy">
      <span class="eyebrow reveal-left">Who we are</span>
      <h2 class="h-md reveal-left" style="--d:.08s">The right creative.<br>The right strategy.<br><span class="accent">One team.</span></h2>
      <p class="lead reveal-left" style="--d:.14s">We're a creative and digital marketing team helping businesses build a stronger presence online.</p>
      <p class="lead reveal-left" style="--d:.18s">From producing engaging content to managing advertising campaigns and developing websites, we bring the right skills together to help businesses move forward.</p>
      <a class="btn btn-ink reveal-left" style="--d:.24s; margin-top:10px" href="about.html">More About Us
        <svg class="arr" width="15" height="15" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
    </div>
    <div class="visual-frame silk-reveal reveal-right" style="--d:.15s">
      <div class="vf-art vf-accent"><div class="vf-grid"></div>
        <div class="vf-ring" style="width:52%; aspect-ratio:1; top:-12%; right:-10%"></div>
        <div class="vf-ring" style="width:30%; aspect-ratio:1; bottom:14%; right:18%; border-color:rgba(244,239,235,0.7)"></div>
        <span class="vf-label" data-follow-text>ADVERTISE<br>CREATE<br>BUILD</span>
      </div>
      <span class="vf-chip">One team \u00b7 based in Nagpur</span>
    </div>
  </div>
</section>

<!-- ================= SELECTED WORK ================= -->
<section class="section" id="work" data-photo-trail="assets/media/sukoon-biryani.jpg,assets/media/mango-tree.jpg,assets/media/santkrupa-foods.jpg,assets/media/hotel-rajwada.jpg,assets/media/fashion-editorial.jpg,assets/media/showreel.jpg" style="padding-top:0">
  <div class="container">
    <div class="section-head row">
      <div>
        <span class="eyebrow reveal">Selected work</span>
        <h2 class="h-lg reveal" style="--d:.08s">Our work speaks<br><span class="accent">for itself.</span></h2>
      </div>
      <a class="link-arrow reveal" style="--d:.16s" href="work.html">View all work
        <svg class="arr" width="15" height="15" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
    </div>
    <p class="lead reveal" style="--d:.12s; margin-bottom:44px">Explore the campaigns, content and digital experiences we've created for businesses \u2014 real projects, real numbers.</p>
    <div class="grid g-3">
      {work_cards}
    </div>
  </div>
</section>

<!-- ================= APPROACH ================= -->
<section class="section" style="padding-top:0">
  <div class="container split" style="align-items:flex-start">
    <div class="split-copy" style="position:sticky; top:120px">
      <span class="eyebrow reveal-left">Our approach</span>
      <h2 class="h-md reveal-left" style="--d:.08s">From idea<br>to <span class="accent">execution.</span></h2>
      <p class="lead reveal-left" style="--d:.14s">The same clear process on every project \u2014 and nothing goes live without your approval.</p>
    </div>
    <div>
      {step_rows}
    </div>
  </div>
</section>

<!-- ================= WHY SOCIAL PARADOX ================= -->
<section class="section" style="padding-top:0">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow reveal">Why Social Paradox</span>
      <h2 class="h-lg reveal" style="--d:.08s">More than just marketing.<br>A team that <span class="accent">understands your business.</span></h2>
    </div>
    <div class="grid g-3">
      {reason_cards}
    </div>
  </div>
</section>

<!-- ================= TESTIMONIAL (verified) ================= -->
<section class="section" id="testimonials" style="padding-top:0">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow reveal">Testimonial</span>
      <h2 class="h-lg reveal" style="--d:.08s">What our<br><span class="accent">clients say.</span></h2>
    </div>
    <div class="quote-block reveal-scale">
      <span class="q-mark">\u201c</span>
      <div>
        <blockquote>{t_quote}</blockquote>
        <p class="q-by">{t_name} \u00b7 {t_place}</p>
      </div>
    </div>
  </div>
</section>

<!-- ================= FINAL CTA ================= -->
{cta}
"""


def work_card(name, industry, cat, text, stats, art, label, video_slug=None, href="work.html", delay=0):
    stats_html = "".join(f"<div><b>{v}</b><small>{l}</small></div>" for v, l in stats)
    if video_slug:
        visual = (
            f'<div class="sc-visual has-video silk-reveal">'
            f'<video class="reel-video" controls playsinline preload="none" '
            f'poster="assets/media/{video_slug}.jpg" aria-label="{name} video">'
            f'<source src="assets/media/{video_slug}.mp4" type="video/mp4">'
            f'</video></div>'
        )
    else:
        visual = (
            f'<div class="sc-visual silk-reveal"><div class="sc-art {art}"><div class="art-grid"></div>'
            f'<span class="vf-label" style="position:absolute; bottom:18px; left:22px; font-size:clamp(22px,2.4vw,30px)">{label}</span>'
            f'</div></div>'
        )
    return f"""
<article class="work-card reveal" style="--d:{delay}s">
  {visual}
  <div class="sc-body">
    <span class="art-chip" style="position:static">{industry}</span>
    <h3 class="h-sm" data-follow-text>{name}</h3>
    <p>{text}</p>
    <div class="story-stats">{stats_html}</div>
    <a class="link-arrow" href="{href}">See the case study
      <svg class="arr" width="15" height="15" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
  </div>
</article>"""


def build(html, phone, badge, marquee_clients, cap_cards, work_cards, step_rows, reason_cards, cta, t_quote, t_name, t_place):
    html = html.replace("{phone}", phone).replace("{badge}", badge)
    html = html.replace("{marquee_clients}", marquee_clients)
    html = html.replace("{cap_cards}", cap_cards)
    html = html.replace("{work_cards}", work_cards)
    html = html.replace("{step_rows}", step_rows)
    html = html.replace("{reason_cards}", reason_cards)
    html = html.replace("{cta}", cta)
    html = html.replace("{t_quote}", t_quote).replace("{t_name}", t_name).replace("{t_place}", t_place)
    return html


def render(partials):
    from sp_partials import badge_svg, marquee, cta_box, CLIENT_ITEMS

    cap_cards = "".join(
        _cap_card(k, t, x, k * 0.05) for k, (t, x) in enumerate(CAPABILITIES)
    )

    work_cards = "".join(
        work_card(name, ind, cat, text, stats, art, label, vslug, href, k * 0.08)
        for k, (name, ind, cat, text, stats, art, label, vslug, href) in enumerate(WORK_CARDS)
    )

    step_rows = "".join(
        f"""
<div class="step-row reveal" style="--d:{k * 0.06}s">
  <div class="step-num">{num}</div>
  <div><h3>{title}</h3><p>{text}</p></div>
</div>"""
        for k, (num, title, text) in enumerate(STEPS)
    )

    reason_cards = "".join(
        f"""
<div class="card reveal" style="--d:{k * 0.08}s">
  <span class="icon-tile">{icon}</span>
  <h3>{title}</h3>
  <p>{text}</p>
</div>"""
        for k, (icon, title, text) in enumerate(REASONS)
    )

    t_quote, t_name, t_place = TESTIMONIAL_VERIFIED

    body_html = build(
        body(),
        PHONE_FEED,
        badge_svg(uid="hbadge"),
        marquee("BRANDS WE'VE WORKED WITH \u00b7 ACROSS VIDARBHA", CLIENT_ITEMS),
        cap_cards,
        work_cards,
        step_rows,
        reason_cards,
        cta_box(kicker="Let's talk", uid="hcta"),
        t_quote, t_name, t_place,
    )
    return body_html
