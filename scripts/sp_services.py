# -*- coding: utf-8 -*-
"""Three primary service pages for Social Paradox:
01 Paid Advertising  (/paid-advertising)
02 Content Production (/content-production)  — replaces the old Social Media page
03 Website Development (/website-development) — replaces the old Web & App page

Copy rules enforced here:
- Only verified claims (Meta advertising, content production, website development).
- No guaranteed leads / ROAS / Lighthouse scores / delivery dates.
- No fake case studies, apps, portals or platform claims.
"""

from sp_partials import REEL_GALLERY, reel_card, reel_player

SHARED = dict()  # populated by build script


# ----------------------------------------------------------------------------
# Shared building blocks
# ----------------------------------------------------------------------------

def _hero(crumb, h1, sub, pills="", cta_label="Start a Project", cta_href="contact.html", uid="pbadge"):
    return f"""
<section class="page-hero">
  <div class="hero-bg"></div>
  <div class="container" style="position:relative">
    <p class="crumb reveal">SERVICES <span style="color:var(--accent)">/</span> <b>{crumb}</b></p>
    <h1 class="h-xl reveal" data-follow-text style="--d:.08s">{h1}</h1>
    <p class="lead reveal" style="--d:.16s; margin-top:26px">{sub}</p>
    <div class="hero-cta reveal" style="--d:.24s; margin-top:36px">
      <a class="btn btn-accent btn-lg" href="{cta_href}">{cta_label}
        <svg class="arr" width="16" height="16" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
      <a class="btn btn-outline btn-lg" href="work.html">Explore Our Work</a>
    </div>
    <div class="meta-row reveal" style="--d:.3s">{pills}</div>
  </div>
</section>
"""


def _split_right(title_html, text, bullets, art, chip, label, link_label="Start a project", link_href="contact.html", spotlight=False):
    checks = "".join(f"<li>{SHARED['CHECK']}{b}</li>" for b in bullets)
    spot_attr = " data-spotlight" if spotlight else ""
    return f"""
<section class="section">
  <div class="container split">
    <div class="split-copy">
      <span class="eyebrow reveal-left">The approach</span>
      <h2 class="h-md reveal-left" style="--d:.08s">{title_html}</h2>
      <p class="lead reveal-left" style="--d:.14s">{text}</p>
      <ul class="check-list reveal-left" style="--d:.2s">{checks}</ul>
      <a class="link-arrow reveal-left" style="--d:.26s" href="{link_href}">{link_label}
        <svg class="arr" width="15" height="15" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
    </div>
    <div class="visual-frame silk-reveal reveal-right"{spot_attr} style="--d:.15s">
      <div class="vf-art {art}"><div class="vf-grid"></div>
        <div class="vf-ring" style="width:52%; aspect-ratio:1; top:-12%; right:-10%"></div>
        <div class="vf-ring" style="width:30%; aspect-ratio:1; bottom:14%; right:18%; border-color:rgba(244,239,235,0.7)"></div>
        <span class="vf-label">{label}</span>
      </div>
      <span class="vf-chip">{chip}</span>
    </div>
  </div>
</section>
"""


def _dark_slider(kicker, headline, lead, cards, spotlight=False):
    spot_attr = " data-spotlight" if spotlight else ""
    card_html = "".join(
        f"""
<div class="plat-card reveal"{spot_attr} style="--d:{k * 0.06}s">
  <span class="p-mark">{mark}</span>
  <h3>{title}</h3>
  <p>{text}</p>
</div>"""
        for k, (mark, title, text) in enumerate(cards)
    )
    return f"""
<section class="section on-dark" style="border-radius:clamp(24px,3vw,44px); margin:0 12px;">
  <div class="container">
    <div class="section-head row">
      <div>
        <span class="eyebrow reveal">{kicker}</span>
        <h2 class="h-lg reveal" style="--d:.08s">{headline}</h2>
      </div>
      <div class="t-nav reveal" style="--d:.14s">
        <button class="t-btn" data-prev aria-label="Previous"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M19 12H5M11 19l-7-7 7-7"/></svg></button>
        <button class="t-btn" data-next aria-label="Next"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M5 12h14M13 5l7 7-7 7"/></svg></button>
      </div>
    </div>
    <p class="lead reveal" style="--d:.12s; margin-bottom:44px">{lead}</p>
  </div>
  <div class="container" data-slider>
    <div class="tslider" style="padding-bottom:10px">{card_html}</div>
  </div>
</section>
"""


def _process(kicker, headline, lead, steps):
    rows = "".join(
        f"""
<div class="step-row reveal" style="--d:{k * 0.06}s">
  <div class="step-num">{num}</div>
  <div><h3>{title}</h3><p>{text}</p></div>
</div>"""
        for k, (num, title, text) in enumerate(steps)
    )
    return f"""
<section class="section">
  <div class="container split" style="align-items:flex-start">
    <div class="split-copy" style="position:sticky; top:120px">
      <span class="eyebrow reveal-left">{kicker}</span>
      <h2 class="h-md reveal-left" style="--d:.08s">{headline}</h2>
      <p class="lead reveal-left" style="--d:.14s">{lead}</p>
    </div>
    <div>{rows}</div>
  </div>
</section>
"""


def _who(kicker, headline, lead, cards):
    card_html = "".join(
        f"""
<div class="card reveal" style="--d:{k * 0.08}s">
  <span class="card-num">{num}</span>
  <h3>{title}</h3>
  <p>{text}</p>
</div>"""
        for k, (num, title, text) in enumerate(cards)
    )
    return f"""
<section class="section" style="padding-top:0">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow reveal">{kicker}</span>
      <h2 class="h-lg reveal" style="--d:.08s">{headline}</h2>
      <p class="lead reveal" style="--d:.14s">{lead}</p>
    </div>
    <div class="grid g-3">{card_html}</div>
  </div>
</section>
"""


def _honest(title, lead, points):
    checks = "".join(f"<li>{SHARED['CHECK']}{b}</li>" for b in points)
    return f"""
<section class="section" style="padding-top:0">
  <div class="container">
    <div class="honest-band reveal-scale">
      <span class="eyebrow" style="border-color:var(--line-light)">Honest by default</span>
      <h2 class="h-md" style="color:var(--cream)">{title}</h2>
      <p class="lead" style="color:var(--muted-light)">{lead}</p>
      <ul class="check-list on-dark" style="margin-top:18px">{checks}</ul>
    </div>
  </div>
</section>
"""


def _faq(items, intro="The things every new client asks in week one. Anything missing? Bring it to the call."):
    rows = "".join(
        f"""
<details{" open" if k == 0 else ""}>
  <summary>{q}<span class="faq-x"></span></summary>
  <div class="faq-a">{a}</div>
</details>"""
        for k, (q, a) in enumerate(items)
    )
    return f"""
<section class="section" id="faq" style="padding-top:0">
  <div class="container split" style="align-items:flex-start">
    <div class="split-copy" style="position:sticky; top:120px">
      <span class="eyebrow reveal-left">FAQ</span>
      <h2 class="h-md reveal-left" style="--d:.08s">Fair<br>questions</h2>
      <p class="lead reveal-left" style="--d:.14s">{intro}</p>
    </div>
    <div class="faq">{rows}</div>
  </div>
</section>
"""


def _band(cta_label, band_headline, band_sub):
    return f"""
<section class="section" style="padding-top:0">
  <div class="container">
    <div class="band reveal-scale">
      <div class="band-art"></div>
      <div class="band-inner">
        <span class="eyebrow" style="border-color:var(--line-light)">Free, 30 minutes</span>
        <h2 class="h-md" style="color:var(--cream)">{band_headline}</h2>
        <p class="lead" style="color:var(--muted-light); text-align:center">{band_sub}</p>
        <a class="btn btn-accent btn-lg" href="contact.html">{cta_label}
          <svg class="arr" width="16" height="16" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
      </div>
    </div>
  </div>
</section>
"""


def _marq(label):
    return SHARED["marquee"](label)


# ----------------------------------------------------------------------------
# PAGE 01 — PAID ADVERTISING
# ----------------------------------------------------------------------------

def paid_ads_body():
    hero = _hero(
        "Paid advertising",
        'REACH THE RIGHT PEOPLE.<br><span class="accent">GET MORE ENQUIRIES.</span>',
        "We help businesses attract potential customers through targeted advertising campaigns across relevant digital platforms.",
        '<span class="meta-pill">Platforms <span>Meta \u00b7 Facebook &amp; Instagram</span></span>'
        '<span class="meta-pill">Focus <span>Enquiries &amp; leads</span></span>'
        '<span class="meta-pill">Reporting <span>Plain language, every month</span></span>',
        cta_label="Let's Plan Your Campaign",
    )
    split1 = _split_right(
        'Put your business in front of <span class="accent">the right people</span>',
        "Great products don't sell themselves \u2014 people have to hear about them. Paid advertising puts your offer in front of the customers who are actually looking for what you do, instead of waiting for them to stumble across your page.",
        [
            "Meta campaigns on Facebook &amp; Instagram",
            "Lead-generation objectives built around enquiries, not vanity metrics",
            "Audience targeting and retargeting of interested visitors",
            "Monthly reporting in plain language you can act on",
        ],
        "vf-accent", "Campaigns \u00b7 Meta", "RIGHT PEOPLE,<br>RIGHT TIME",
        spotlight=True,
    )
    slider = _dark_slider(
        "What we run",
        'Campaigns built around <span class="accent">real business goals</span>',
        "Every campaign starts with one question: what should a stranger do after seeing your ad? Then we build backwards from that action.",
        [
            ("01", "Meta advertising", "Facebook and Instagram campaigns \u2014 the platforms where your customers already spend their time."),
            ("02", "Lead generation", "Campaigns designed to bring in enquiries and messages your team can actually follow up."),
            ("03", "Campaign strategy", "The right objective, budget split and campaign structure before a single rupee is spent."),
            ("04", "Ad creative production", "Scroll-stopping images, videos and copy produced for the campaign \u2014 not recycled."),
            ("05", "Audience targeting", "Reaching people by location, interest and behaviour \u2014 and retargeting the ones who engaged."),
            ("06", "Performance optimisation", "Ongoing monitoring and improvement, with results reported honestly in plain language."),
        ],
        spotlight=True,
    )
    process = _process(
        "How campaigns work",
        'Four steps.<br>Every <span class="accent">campaign.</span>',
        "A clear process from the first conversation to the monthly report \u2014 and you see the real numbers from your own ad account, not a curated story.",
        [
            ("01", "Understand", "We learn your business, customers and goals \u2014 and what an enquiry is actually worth to you."),
            ("02", "Strategise", "We set the objective, audiences, budget plan and creative approach. You approve the plan before launch."),
            ("03", "Execute", "We build, launch and monitor the campaigns \u2014 creative, targeting and budget all handled by us."),
            ("04", "Optimise", "We review performance, cut what's wasting money, scale what's working, and report it plainly."),
        ],
    )
    honest = _honest(
        "What we don't promise",
        "Plenty of agencies guarantee miracles. We won't. Nobody can honestly promise a fixed number of leads or sales \u2014 anyone who does is guessing.",
        [
            "No guaranteed leads, sales or ROAS \u2014 performance depends on your market, offer and budget",
            "No sample dashboards presented as results \u2014 you see data from your own ad accounts",
            "Ad management fee and media spend are always explained separately, in writing",
            "You keep full ownership and access of your ad account, always",
        ],
    )
    who = _who(
        "Who it's for",
        'Built for businesses that need <span class="accent">enquiries, not applause</span>',
        "Paid advertising works hardest when there's something concrete to promote. Typical fits:",
        [
            ("01", "Restaurants &amp; cafes", "Offers, new menus and events put in front of people nearby who decide where to eat."),
            ("02", "Educational institutes", "Admission-season campaigns that reach parents and students at the right moment."),
            ("03", "Retail &amp; local businesses", "Products, launches and festive offers shown to shoppers in your area."),
        ],
    )
    faq = _faq([
        ("How much should I budget for ads?", "It depends on your market, competition and goals. Media spend (what platforms charge) is separate from our management fee \u2014 we'll explain both clearly and suggest a starting budget on the call."),
        ("Which platforms do you advertise on?", "We run campaigns on Meta \u2014 Facebook and Instagram. If another platform genuinely suits your business, we'll say so honestly rather than selling you everything."),
        ("How soon will I see results?", "Campaigns usually pass their learning phase in the first weeks, and useful patterns emerge over the first month or two. We won't promise a fixed number of leads \u2014 we promise honest reporting and constant optimisation."),
        ("Do I own the ad account?", "Yes. We recommend the account is created in your business's name with you as the owner. You keep every asset, audience and insight even if we part ways."),
        ("What do you need from us to start?", "A conversation about your business and goals, approval on the plan and budget, and access to your page or ad account. We handle the rest."),
    ])
    band = _band(
        "Let's Plan Your Campaign",
        "TELL US WHAT YOU WANT TO PROMOTE",
        "Bring one goal \u2014 more enquiries, admissions, footfall, launch buzz. We'll bring the plan, the creative and the honest math.",
    )
    cta = SHARED["cta"](
        kicker="Paid advertising",
        headline='LET\u2019S PLAN YOUR<br><span class="accent">CAMPAIGN</span>',
        sub="One conversation about your goals and budget. We'll come back with a clear plan \u2014 and an honest view of what it can achieve.",
        uid="adscta",
    )
    return hero + _marq("ADVERTISE \u00b7 REACH THE RIGHT PEOPLE") + split1 + slider + process + honest + who + faq + band + cta


# ----------------------------------------------------------------------------
# PAGE 02 — CONTENT PRODUCTION
# ----------------------------------------------------------------------------

def _project_card(name, industry, text, stats, art, label, video_slug=None, delay=0):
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
  </div>
</article>"""


def content_production_body():
    hero = _hero(
        "Content production",
        'MAKE YOUR BRAND<br><span class="accent">WORTH WATCHING.</span>',
        "From the first concept to the final edit, we produce creative content that gives your business a stronger visual presence.",
        '<span class="meta-pill">Video <span>Reels, films &amp; promotions</span></span>'
        '<span class="meta-pill">Photo <span>Product &amp; business shoots</span></span>'
        '<span class="meta-pill">Track record <span>600+ videos produced</span></span>',
        cta_label="Let's Create Something",
    )
    split1 = f"""
<section class="section">
  <div class="container split">
    <div class="split-copy">
      <span class="eyebrow reveal-left">The approach</span>
      <h2 class="h-md reveal-left" style="--d:.08s">Content people <span class="accent">actually watch</span></h2>
      <p class="lead reveal-left" style="--d:.14s">Most business content gets scrolled past in half a second. We plan, script, shoot and edit videos and photos that give people a reason to stop \u2014 built around what makes your business genuinely worth watching.</p>
      <ul class="check-list reveal-left" style="--d:.2s">
        <li>{SHARED['CHECK']}Short-form video and Instagram reels, planned around hooks that hold attention</li>
        <li>{SHARED['CHECK']}Brand films and promotional videos that tell your story properly</li>
        <li>{SHARED['CHECK']}Product, food and business photography shot on location</li>
        <li>{SHARED['CHECK']}Scripts, captions and creative concepts \u2014 not just footage</li>
      </ul>
      <a class="link-arrow reveal-left" style="--d:.26s" href="contact.html">Start a project
        <svg class="arr" width="15" height="15" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
    </div>
    <div class="showreel-wrap reveal-right" style="--d:.15s">
      {reel_player("showreel", "Social Paradox production showreel", preload="metadata")}
      <span class="vf-chip">Showreel \u00b7 Concept to final edit</span>
    </div>
  </div>
</section>
"""
    slider = _dark_slider(
        "What we produce",
        'One team, <span class="accent">every format</span>',
        "From a single product shoot to a full campaign \u2014 planned, filmed and edited by the same team that plans your strategy.",
        [
            ("01", "Reels &amp; short-form video", "Hook-first short videos for Instagram and beyond \u2014 the format your audience actually watches."),
            ("02", "Brand films", "Longer storytelling pieces that show who you are, what you stand for and why it matters."),
            ("03", "Promotional videos", "Offers, launches, events and seasonal campaigns \u2014 produced to drive a specific action."),
            ("04", "Product photography", "Clean, appetising, professional photos of your products, dishes or premises."),
            ("05", "Commercial shoots", "Full on-location shoot days covering everything your business needs for months of content."),
            ("06", "Graphic &amp; social creatives", "Posts, carousels and campaign visuals designed in your brand's style."),
        ],
    )
    process = _process(
        "Production process",
        'Approved first.<br>Filmed <span class="accent">properly.</span>',
        "Nothing goes live without your approval \u2014 and every shoot is planned before anyone picks up a camera.",
        [
            ("01", "Understand", "We learn your business, audience and what your content needs to achieve."),
            ("02", "Plan", "Concepts, scripts and a shot list \u2014 approved by you before the shoot day."),
            ("03", "Shoot", "On-location filming and photography at your outlet, campus or facility."),
            ("04", "Deliver", "Edited, captioned, sound-designed and delivered ready to post \u2014 with your sign-off."),
        ],
    )
    projects_head = """
<section class="section" style="padding-top:0">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow reveal">Selected production projects</span>
      <h2 class="h-lg reveal" style="--d:.08s">Work we've <span class="accent">already shipped.</span></h2>
      <p class="lead reveal" style="--d:.14s">Real shoots for real businesses \u2014 with the outcomes those businesses reported.</p>
    </div>
    <div class="grid g-3">"""
    projects = "".join([
        _project_card(
            "SUKOON BIRYANI", "Hospitality \u00b7 Chandrapur",
            "Founder-led films that introduced the people behind the brand \u2014 and helped Chandrapur tell two almost-identical outlets apart.",
            [("2.4x", "local search &amp; DMs"), ("+62%", "repeat dine-in orders"), ("+18K", "local followers")],
            "vf-accent", "FOUNDERS<br>FIRST", "sukoon-biryani", 0.05),
        _project_card(
            "THE MANGO TREE", "Concept Caf\u00e9 \u00b7 Chandrapur",
            "A one-month pre-launch content campaign \u2014 shot and produced while the cafe was still under construction.",
            [("600K+", "organic views, zero ads"), ("250+", "opening-night guests"), ("35\u201340K", "engagements in 1 month")],
            "vf-lav", "10 PM<br>LAUNCH", "mango-tree", 0.13),
        _project_card(
            "CCADD CENTRE", "Healthcare \u00b7 Chandrapur",
            "A complete content shoot for the centre \u2014 from concept to execution, capturing compassion, care and awareness.",
            [("Full", "production shoot"), ("Concept", "to final edit"), ("100%", "client-approved")],
            "vf-dark", "CARE ON<br>CAMERA", None, 0.21),
    ])
    featured_reels = "".join(
        reel_card(slug, title, cat, cap, (k % 3) * 0.06)
        for k, (slug, title, cat, cap) in enumerate(REEL_GALLERY[1:4])
    )
    projects_tail = f"""
      <a class="work-card reveal" style="--d:.28s; display:flex; align-items:center; justify-content:center; text-align:center" href="work.html#reels">
        <div class="sc-body" style="padding:40px 30px; align-items:center">
          <h3 class="h-sm">Want to watch all 11 reels?</h3>
          <p style="margin:8px 0 18px">Hospitality, food, fashion, weddings, narrative films and creator shoots live on the Work page.</p>
          <span class="btn btn-ink" style="display:inline-flex">View all reels
            <svg class="arr" width="15" height="15" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
        </div>
      </a>
    </div>
    <div class="reel-grid" style="margin-top:var(--spacing-8)">
      {featured_reels}
    </div>
  </div>
</section>"""
    faq = _faq([
        ("Do you also manage our social media accounts?", "Account management (scheduling, replies, reporting) is a separate capability from production. Many clients take both, some only need shoots \u2014 we scope it whichever way serves you."),
        ("Where do you shoot?", "On location \u2014 your restaurant, campus, factory or centre. We work across Nagpur, Chandrapur and wider Vidarbha; further travel is planned case by case."),
        ("How many videos do we get from one shoot?", "It depends on the plan we agree \u2014 shoot days are designed around a target set of finished videos, reels and photos. We've produced 600+ videos for clients so far."),
        ("Who approves the content?", "You do. Concepts and scripts are approved before filming, and edited videos are approved before delivery. Nothing goes live without your sign-off."),
        ("What does content production cost?", "It's scoped per shoot or as a monthly production plan based on volume. You'll get exact, written pricing on the first call."),
    ])
    band = _band(
        "Let's Create Something",
        "TELL US WHAT YOUR BRAND NEEDS TO SHOW",
        "A new menu, a launch, a campus tour, your factory floor \u2014 bring the subject, we'll bring the crew, the plan and the edit.",
    )
    cta = SHARED["cta"](
        kicker="Content production",
        headline='LET\u2019S MAKE YOUR BRAND<br><span class="accent">WORTH WATCHING</span>',
        sub="One call about your business and what makes it interesting. We'll show you exactly how we'd capture it.",
        uid="cpcta",
    )
    return (hero + _marq("CREATE \u00b7 MAKE YOUR BRAND WORTH WATCHING") + split1 + slider
            + process + projects_head + projects + projects_tail + faq + band + cta)


# ----------------------------------------------------------------------------
# PAGE 03 — WEBSITE DEVELOPMENT
# ----------------------------------------------------------------------------

def website_dev_body():
    hero = _hero(
        "Website development",
        'YOUR BUSINESS DESERVES<br><span class="accent">A BETTER WEBSITE.</span>',
        "We design and develop responsive websites that help businesses communicate clearly, build credibility and turn visitors into customers.",
        '<span class="meta-pill">Websites <span>Business, landing &amp; e-commerce</span></span>'
        '<span class="meta-pill">Built <span>Responsive \u00b7 every device</span></span>'
        '<span class="meta-pill">Goal <span>Visitors into enquiries</span></span>',
        cta_label="Build Your Website",
    )
    split1 = _split_right(
        'Your website is your <span class="accent">hardest-working asset</span>',
        "Before anyone calls, visits or walks in, they check you online. A professional website answers their questions, builds trust in seconds and makes taking action easy \u2014 at any hour, on any device.",
        [
            "Clear messaging that explains what you do and why it matters",
            "Fast, responsive design that works on phones, tablets and desktops",
            "Pages built to turn visitors into enquiries \u2014 calls, messages, orders",
            "Easy for your team to update after handover",
        ],
        "vf-dark", "Build standard", "CLEAR,<br>FAST, CREDIBLE",
    )
    slider = _dark_slider(
        "What we build",
        'The right website for <span class="accent">your business</span>',
        "No template pushing, no feature lists you don't need. We scope the website your business actually requires \u2014 and build it properly.",
        [
            ("01", "Business websites", "A professional multi-page website that explains your services and wins trust."),
            ("02", "Landing pages", "Single-purpose pages built around one action \u2014 ideal for campaigns and offers."),
            ("03", "E-commerce websites", "Online stores that display products well and make checkout straightforward."),
            ("04", "WordPress development", "Familiar, easy-to-manage WordPress builds your team can update themselves."),
            ("05", "Website redesign", "An outdated site quietly costs you customers. We rebuild it around clarity and speed."),
            ("06", "Maintenance &amp; support", "Updates, backups and small improvements \u2014 so your site stays healthy after launch."),
        ],
    )
    process = _process(
        "Our process",
        'Scoped first.<br>Built <span class="accent">properly.</span>',
        "A clear, staged process \u2014 you know what you're getting, when, and what it costs before we begin.",
        [
            ("01", "Understand", "We learn your business, customers and what the website must achieve."),
            ("02", "Plan", "Sitemap, structure and content plan \u2014 agreed in writing with a clear scope and quote."),
            ("03", "Build", "Design and development, checked on real phones, tablets and desktops before you see it."),
            ("04", "Launch &amp; support", "We go live, hand over cleanly, and stay available for maintenance and improvements."),
        ],
    )
    honest = _honest(
        "What we don't promise",
        "We'd rather under-promise and over-deliver. Here's what you won't hear from us:",
        [
            "No guaranteed Lighthouse scores or speed figures \u2014 we optimise hard and measure honestly",
            "No guaranteed delivery dates before scope \u2014 you get a realistic timeline with the written quote",
            "No claims of proprietary apps or client portals \u2014 we build websites, and build them well",
            "Every build delivered in your name \u2014 your domain, your hosting, your content",
        ],
    )
    ask_band = f"""
<section class="section" style="padding-top:0">
  <div class="container">
    <div class="band reveal-scale">
      <div class="band-art"></div>
      <div class="band-inner">
        <span class="eyebrow" style="border-color:var(--line-light)">See for yourself</span>
        <h2 class="h-md" style="color:var(--cream)">WANT TO SEE WEBSITES WE'VE BUILT?</h2>
        <p class="lead" style="color:var(--muted-light); text-align:center">Ask us on the call and we'll share live examples relevant to your industry \u2014 real sites, running right now.</p>
        <a class="btn btn-accent btn-lg" href="contact.html">Request examples
          <svg class="arr" width="16" height="16" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
      </div>
    </div>
  </div>
</section>"""
    faq = _faq([
        ("How long does a website take?", "It depends on scope \u2014 a focused business site is typically a matter of weeks, larger builds take longer. You get a realistic timeline in the written quote before we start."),
        ("Can we update the website ourselves?", "Yes \u2014 where it suits your business we build on WordPress or a simple CMS and hand over with a walkthrough, so your team can edit content without a developer."),
        ("Do you also write the website content?", "Copywriting is one of our additional capabilities. We can write your pages in your brand's voice, or work with content you already have."),
        ("Who owns the website and domain?", "You do. Domain, hosting and every file are registered in your business's name. You can take them anywhere, anytime."),
        ("What does a website cost?", "Every project is scoped and quoted upfront \u2014 no hourly surprises. Bring your requirements to the call and you'll leave with a written estimate."),
    ])
    band = _band(
        "Build Your Website",
        "TELL US ABOUT YOUR BUSINESS",
        "What you do, who it's for, what the site must achieve \u2014 that's all we need to scope a website that works.",
    )
    cta = SHARED["cta"](
        kicker="Website development",
        headline='LET\u2019S BUILD YOUR<br><span class="accent">WEBSITE</span>',
        sub="One conversation about your business and goals. We'll come back with a clear scope, timeline and quote.",
        uid="wdcta",
    )
    return hero + _marq("BUILD \u00b7 WEBSITES THAT WIN CUSTOMERS") + split1 + slider + process + honest + ask_band + faq + band + cta
