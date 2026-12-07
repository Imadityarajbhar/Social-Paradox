# -*- coding: utf-8 -*-
"""Work, About and Contact pages for Social Paradox.

WORK page shows only verified, publicly published projects:
- Sukoon Biryani & The Mango Tree case studies (published with figures on
  socialparadox.in), and the CCADD Centre production shoot + verified testimonial.
No fictional clients, no invented performance numbers.
"""

SHARED = dict()  # populated by build script

from sp_partials import (EMAIL, ADDRESS, MAPS_URL, INSTAGRAM, INSTAGRAM_HANDLE,
                         whatsapp_href, WHATSAPP_DISPLAY, REEL_GALLERY,
                         reel_player, reel_card)

# ----------------------------------------------------------------------------
# WORK
# ----------------------------------------------------------------------------

def work_body():
    marq = SHARED["marquee"]("SELECTED WORK \u00b7 REAL PROJECTS, REAL NUMBERS",
                             SHARED.get("CLIENT_ITEMS"))
    return f"""
<!-- ================= HERO ================= -->
<section class="page-hero">
  <div class="hero-bg"></div>
  <div class="container" style="position:relative">
    <p class="crumb reveal">WORK</p>
    <h1 class="h-xl reveal" data-follow-text style="--d:.08s">SELECTED <span class="accent">WORK.</span></h1>
    <p class="lead reveal" style="--d:.16s; margin-top:26px">Real projects for real businesses across Nagpur, Chandrapur and Vidarbha \u2014 with the outcomes those businesses reported.</p>
    <div class="meta-row reveal" style="--d:.24s">
      <span class="meta-pill">Industries <span>Hospitality \u00b7 Caf\u00e9s \u00b7 Healthcare \u00b7 Education</span></span>
      <span class="meta-pill">Services <span>Content \u00b7 Campaigns \u00b7 Social</span></span>
    </div>
  </div>
</section>

{marq}

<!-- ================= CASE STUDY 01 — SUKOON BIRYANI ================= -->
<section class="section" id="sukoon-biryani">
  <div class="container">
    <div class="case-card reveal-scale">
      <div class="case-with-media">
        <div>
          <div class="case-head">
            <span class="art-chip" style="position:static">Hospitality \u00b7 Chandrapur \u00b7 ~4 months</span>
            <h2 class="h-md" data-follow-text>Meet the people behind <span class="accent">Sukoon Biryani</span></h2>
          </div>
          <div class="case-cols" style="margin-top:var(--spacing-5)">
            <div class="case-col">
              <b class="case-label">The challenge</b>
              <p>Two outlets in the same city, with almost the same name. Customers couldn't tell them apart \u2014 and the people behind the food were invisible online.</p>
            </div>
            <div class="case-col">
              <b class="case-label">Our approach</b>
              <p>Founder-led content production: introducing the people behind Sukoon Biryani, so local customers connected with the originals \u2014 not just a name.</p>
            </div>
            <div class="case-col">
              <b class="case-label">The outcome</b>
              <p>Reported by the business over roughly four months:</p>
              <div class="story-stats">
                <div><b>2.4x</b><small>local search &amp; DMs</small></div>
                <div><b>+62%</b><small>repeat dine-in orders</small></div>
                <div><b>+18K</b><small>local followers</small></div>
              </div>
            </div>
          </div>
        </div>
        <div class="case-media">
          {reel_player("sukoon-biryani", "Sukoon Biryani Dastan'e Sukoon reel")}
          <small class="case-media-cap">Dastan'e Sukoon \u2014 Part 1</small>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ================= CASE STUDY 02 — THE MANGO TREE ================= -->
<section class="section" id="the-mango-tree" style="padding-top:0">
  <div class="container">
    <div class="case-card reveal-scale">
      <div class="case-with-media">
        <div>
          <div class="case-head">
            <span class="art-chip" style="position:static">Concept Caf\u00e9 \u00b7 Chandrapur \u00b7 1-month pre-launch</span>
            <h2 class="h-md" data-follow-text>600K+ organic views and a <span class="accent">250+ guest launch</span> at 10 PM</h2>
          </div>
          <div class="case-cols" style="margin-top:var(--spacing-5)">
            <div class="case-col">
              <b class="case-label">The challenge</b>
              <p>A 150+ seat concept cafe opening soon \u2014 with no customer base yet, and a launch night that needed to be full from day one.</p>
            </div>
            <div class="case-col">
              <b class="case-label">Our approach</b>
              <p>While The Mango Tree was still under construction, we ran a one-month organic hype campaign \u2014 planned content, produced reels and built anticipation with zero paid ads.</p>
            </div>
            <div class="case-col">
              <b class="case-label">The outcome</b>
              <p>Measured across the one-month pre-launch campaign:</p>
              <div class="story-stats">
                <div><b>600K+</b><small>organic views (zero ads)</small></div>
                <div><b>250+</b><small>10 PM launch footfall (150+ seats)</small></div>
                <div><b>35\u201340K</b><small>organic engagements in 1 month</small></div>
              </div>
            </div>
          </div>
        </div>
        <div class="case-media">
          {reel_player("mango-tree", "Mango Matcha at The Mango Tree reel")}
          <small class="case-media-cap">Mango Matcha \u2014 Signature Menu Reel</small>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ================= CCADD CENTRE — PRODUCTION + TESTIMONIAL ================= -->
<section class="section" id="ccadd-centre" style="padding-top:0">
  <div class="container split" style="align-items:flex-start">
    <div class="split-copy">
      <span class="eyebrow reveal-left">Content production \u00b7 Healthcare</span>
      <h2 class="h-md reveal-left" style="--d:.08s">CCADD Centre,<br><span class="accent">Chandrapur</span></h2>
      <p class="lead reveal-left" style="--d:.14s">A complete content shoot for the centre \u2014 from concept to execution \u2014 capturing what they stand for: compassion, care and awareness.</p>
      <ul class="check-list reveal-left" style="--d:.2s">
        <li>{SHARED['CHECK']}Full production shoot on location</li>
        <li>{SHARED['CHECK']}Concept, planning and shot lists approved first</li>
        <li>{SHARED['CHECK']}Visually engaging, meaningful final edits</li>
      </ul>
    </div>
    <div class="quote-block reveal-right" style="--d:.15s">
      <span class="q-mark">\u201c</span>
      <div>
        <blockquote>Working with Social Paradox has been a truly professional and creative experience. Their team conducted a complete content shoot for our centre, capturing the essence of what we stand for \u2014 compassion, care, and awareness. From concept to execution, everything was handled smoothly and with great attention to detail. The team was punctual, cooperative, and highly skilled in showcasing our work through visually engaging and meaningful content. We truly appreciate their efforts in helping us connect with our audience in such an impactful way. Highly recommended for any healthcare or institutional branding projects!</blockquote>
        <p class="q-by">CCADD Centre \u00b7 Chandrapur</p>
      </div>
    </div>
  </div>
</section>

<!-- ================= REELS & PRODUCTIONS ================= -->
<section class="section" id="reels" data-photo-trail="assets/media/showreel.jpg,assets/media/santkrupa-foods.jpg,assets/media/hotel-rajwada.jpg,assets/media/fashion-editorial.jpg,assets/media/roka-glow.jpg,assets/media/konkan-creator.jpg" style="padding-top:0">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow reveal">Video productions</span>
      <h2 class="h-lg reveal" style="--d:.08s">Reels &amp; films <span class="accent">we've shipped.</span></h2>
      <p class="lead reveal" style="--d:.14s">Real vertical reels, brand stories, hospitality showcases, wedding highlights and creator shoots \u2014 ready to watch with sound.</p>
    </div>
    <div class="reel-grid">
      {"".join(reel_card(slug, title, cat, cap, (k % 3) * 0.06) for k, (slug, title, cat, cap) in enumerate(REEL_GALLERY))}
    </div>
  </div>
</section>

<!-- ================= HONEST NOTE ================= -->
<section class="section" style="padding-top:0">
  <div class="container">
    <div class="honest-band reveal-scale">
      <span class="eyebrow" style="border-color:var(--line-light)">Keep it real</span>
      <h2 class="h-md" style="color:var(--cream)">Only work we can show, shown honestly.</h2>
      <p class="lead" style="color:var(--muted-light)">Every project and figure above comes from work we actually delivered. Paid campaign results and website projects are shared privately on request \u2014 ask on the call and we'll walk you through relevant examples.</p>
      <div class="hero-cta" style="justify-content:flex-start; margin-top:18px">
        <a class="btn btn-accent btn-lg" href="contact.html">Request more examples
          <svg class="arr" width="16" height="16" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
      </div>
    </div>
  </div>
</section>

<!-- ================= CTA ================= -->
{SHARED['cta'](
    kicker="Your project next?",
    headline='READY TO GROW<br>YOUR <span class="accent">BUSINESS?</span>',
    sub="Tell us what you're building and what you want to achieve. Let's find the right way to make it happen.",
    uid="workcta")}
"""


# ----------------------------------------------------------------------------
# ABOUT
# ----------------------------------------------------------------------------

def about_body():
    marq = SHARED["marquee"]("ADVERTISE. CREATE. BUILD.")
    pillars = [
        ("01", "Advertise", "Targeted Meta campaigns that reach the right people and generate enquiries for your business."),
        ("02", "Create", "Reels, brand films, photography and design produced end to end \u2014 concept to final edit."),
        ("03", "Build", "Professional websites that establish credibility and turn visitors into customers."),
    ]
    pillar_cards = "".join(
        f"""
<div class="card reveal" style="--d:{k * 0.08}s">
  <span class="card-num">{num}</span>
  <h3 class="h-sm">{title}</h3>
  <p>{text}</p>
</div>"""
        for k, (num, title, text) in enumerate(pillars)
    )
    industries = [
        ("Hotels &amp; hospitality", "Filling tables and rooms with guests who found you online first."),
        ("Restaurants &amp; caf\u00e9s", "Launches, menus and buzz that turn followers into walk-ins."),
        ("Educational institutions", "Admission drives and content that convinces parents and students."),
        ("Manufacturing &amp; factories", "Showing the scale and capability behind your products."),
        ("Healthcare institutions", "Professional, sensitive content that builds community trust."),
        ("Retail &amp; local businesses", "Getting your offers in front of shoppers in your area."),
    ]
    industry_cards = "".join(
        f"""
<div class="cap-card reveal" style="--d:{k * 0.05}s">
  <b>{title}</b>
  <p>{text}</p>
</div>"""
        for k, (title, text) in enumerate(industries)
    )
    steps = [
        ("01", "Understand", "We learn about your business, audience and objectives."),
        ("02", "Strategise", "We identify the right approach and create a clear plan."),
        ("03", "Execute", "We create, launch and manage the work."),
        ("04", "Optimise", "We review performance and improve what comes next."),
    ]
    step_rows = "".join(
        f"""
<div class="step-row reveal" style="--d:{k * 0.06}s">
  <div class="step-num">{num}</div>
  <div><h3>{title}</h3><p>{text}</p></div>
</div>"""
        for k, (num, title, text) in enumerate(steps)
    )
    return f"""
<!-- ================= HERO ================= -->
<section class="page-hero">
  <div class="hero-bg"></div>
  <div class="container" style="position:relative">
    <p class="crumb reveal">ABOUT</p>
    <h1 class="h-xl reveal" data-follow-text style="--d:.08s">THE RIGHT CREATIVE.<br>THE RIGHT STRATEGY.<br><span class="accent">ONE TEAM.</span></h1>
    <p class="lead reveal" style="--d:.16s; margin-top:26px">We're a creative and digital marketing team helping businesses build a stronger presence online \u2014 from producing engaging content to managing advertising campaigns and developing websites.</p>
    <div class="meta-row reveal" style="--d:.24s">
      <span class="meta-pill">Based in <span>{SHARED.get('ADDRESS_SHORT')}</span></span>
      <span class="meta-pill">Working with <span>Businesses across Vidarbha &amp; India</span></span>
    </div>
  </div>
</section>

{marq}

<!-- ================= WHAT WE DO ================= -->
<section class="section">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow reveal">What we do</span>
      <h2 class="h-lg reveal" style="--d:.08s">Three words.<br><span class="accent">Every project.</span></h2>
      <p class="lead reveal" style="--d:.14s">Advertise. Create. Build. Three services that work together \u2014 or stand alone.</p>
    </div>
    <div class="grid g-3">{pillar_cards}</div>
  </div>
</section>

<!-- ================= WHO WE HELP ================= -->
<section class="section on-dark" style="border-radius:clamp(24px,3vw,44px); margin:0 12px;">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow reveal">Who we help</span>
      <h2 class="h-lg reveal" style="--d:.08s">Businesses that want to be<br><span class="accent">found and chosen.</span></h2>
      <p class="lead reveal" style="--d:.14s">From first phone call to signed invoice, our clients are businesses that need marketing to produce real-world results.</p>
    </div>
    <div class="cap-grid">{industry_cards}</div>
  </div>
</section>

<!-- ================= HOW WE WORK ================= -->
<section class="section">
  <div class="container split" style="align-items:flex-start">
    <div class="split-copy" style="position:sticky; top:120px">
      <span class="eyebrow reveal-left">How we work</span>
      <h2 class="h-md reveal-left" style="--d:.08s">Clear process.<br><span class="accent">No surprises.</span></h2>
      <p class="lead reveal-left" style="--d:.14s">The same four steps on every project \u2014 and nothing goes live without your approval.</p>
    </div>
    <div>{step_rows}</div>
  </div>
</section>

<!-- ================= CTA ================= -->
{SHARED['cta'](
    kicker="Let's talk",
    headline='LET\u2019S FIND THE RIGHT WAY<br>TO GROW <span class="accent">YOUR BUSINESS</span>',
    sub="One conversation is all it takes to find out whether we're the right team for your next project.",
    uid="aboutcta")}
"""


# ----------------------------------------------------------------------------
# CONTACT
# ----------------------------------------------------------------------------

def contact_body():
    wa = whatsapp_href()
    return f"""
<!-- ================= HERO ================= -->
<section class="page-hero">
  <div class="hero-bg"></div>
  <div class="container" style="position:relative">
    <p class="crumb reveal">CONTACT</p>
    <h1 class="h-xl reveal" data-follow-text style="--d:.08s">LET'S TALK ABOUT<br><span class="accent">YOUR BUSINESS.</span></h1>
    <p class="lead reveal" style="--d:.16s; margin-top:26px">Tell us what you're building and what you want to achieve. We'll reply with the right way to make it happen.</p>
    <div class="meta-row reveal" style="--d:.24s">
      <span class="meta-pill">WhatsApp <span>{WHATSAPP_DISPLAY}</span></span>
      <span class="meta-pill">Email <span>{EMAIL}</span></span>
      <span class="meta-pill">Location <span>{SHARED.get('ADDRESS_SHORT')}</span></span>
    </div>
  </div>
</section>

<!-- ================= CONTACT METHODS ================= -->
<section class="section">
  <div class="container">
    <div class="contact-grid">
      <a class="contact-card reveal" href="mailto:{EMAIL}?subject=Project%20enquiry">
        <span class="icon-tile"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M3.5 7l8.5 6 8.5-6"/></svg></span>
        <b>Email us</b>
        <p>{EMAIL}</p>
        <span class="link-arrow">Write to us
          <svg class="arr" width="14" height="14" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
      </a>
      <a class="contact-card reveal" style="--d:.04s" href="{wa}" target="_blank" rel="noopener">
        <span class="icon-tile green"><svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2 22l5.25-1.38a9.87 9.87 0 0 0 4.79 1.22h.01c5.46 0 9.9-4.45 9.9-9.91 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0 0 12.04 2zm0 18.15h-.01a8.2 8.2 0 0 1-4.19-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.2 8.2 0 0 1-1.26-4.38c0-4.54 3.7-8.24 8.25-8.24 2.2 0 4.27.86 5.82 2.42a8.18 8.18 0 0 1 2.41 5.83c0 4.54-3.7 8.23-8.23 8.23zm4.52-6.16c-.25-.12-1.47-.72-1.69-.81-.23-.08-.39-.12-.56.13-.17.25-.64.81-.78.97-.14.17-.29.19-.54.06-.25-.12-1.05-.39-2-1.23-.74-.66-1.24-1.47-1.38-1.72-.15-.25-.02-.39.11-.51.11-.11.25-.29.37-.43.12-.14.17-.25.25-.41.08-.17.04-.31-.02-.43-.06-.12-.56-1.34-.76-1.84-.2-.48-.41-.42-.56-.43h-.48c-.17 0-.43.06-.66.31-.22.25-.86.85-.86 2.07 0 1.22.89 2.4 1.01 2.56.12.17 1.75 2.67 4.23 3.74.59.26 1.05.41 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.68-1.18.21-.58.21-1.08.14-1.18-.06-.11-.22-.17-.47-.29z"/></svg></span>
        <b>WhatsApp us</b>
        <p>{WHATSAPP_DISPLAY} &middot; fastest way to reach us</p>
        <span class="link-arrow">Start a chat
          <svg class="arr" width="14" height="14" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
      </a>
      <a class="contact-card reveal" style="--d:.08s" href="{INSTAGRAM}" target="_blank" rel="noopener">
        <span class="icon-tile lav"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1.1" fill="currentColor" stroke="none"/></svg></span>
        <b>Instagram</b>
        <p>{INSTAGRAM_HANDLE} &middot; our latest work, campaigns &amp; behind the scenes</p>
        <span class="link-arrow">Follow our work
          <svg class="arr" width="14" height="14" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
      </a>
      <a class="contact-card reveal" style="--d:.16s" href="{MAPS_URL}" target="_blank" rel="noopener">
        <span class="icon-tile green"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-5.5-7-11a7 7 0 0 1 14 0c0 5.5-7 11-7 11z"/><circle cx="12" cy="10" r="2.6"/></svg></span>
        <b>Find us</b>
        <p>{ADDRESS}</p>
        <span class="link-arrow">Open in Google Maps
          <svg class="arr" width="14" height="14" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
      </a>
    </div>
  </div>
</section>

<!-- ================= FORM ================= -->
<section class="section" style="padding-top:0">
  <div class="container split" style="align-items:flex-start">
    <div class="split-copy">
      <span class="eyebrow reveal-left">Start a project</span>
      <h2 class="h-md reveal-left" style="--d:.08s">Tell us what<br>you're <span class="accent">building.</span></h2>
      <p class="lead reveal-left" style="--d:.14s">Fill this in and your email app will open with your message ready to send to our team \u2014 nothing is stored on this website.</p>
      <p class="lead reveal-left" style="--d:.18s">Prefer email directly? Write to <a href="mailto:{EMAIL}" style="color:var(--accent-dark); font-weight:600; text-decoration:underline">{EMAIL}</a> and we'll get back to you.</p>
    </div>
    <form class="cform reveal-right" style="--d:.15s" id="contact-form" novalidate>
      <div class="form-row">
        <label for="cf-name">Your name<b>*</b></label>
        <input id="cf-name" name="name" type="text" autocomplete="name" required placeholder="e.g. Rahul Sharma">
      </div>
      <div class="form-row">
        <label for="cf-biz">Business name</label>
        <input id="cf-biz" name="business" type="text" autocomplete="organization" placeholder="Your business, cafe, institute...">
      </div>
      <div class="form-row two">
        <div>
          <label for="cf-email">Email<b>*</b></label>
          <input id="cf-email" name="email" type="email" autocomplete="email" required placeholder="you@business.com">
        </div>
        <div>
          <label for="cf-phone">Phone / WhatsApp</label>
          <input id="cf-phone" name="phone" type="tel" autocomplete="tel" placeholder="+91">
        </div>
      </div>
      <div class="form-row">
        <label for="cf-service">What do you need?</label>
        <select id="cf-service" name="service">
          <option value="Paid Advertising">Paid Advertising</option>
          <option value="Content Production">Content Production</option>
          <option value="Website Development">Website Development</option>
          <option value="Not sure yet">Not sure yet \u2014 help me decide</option>
        </select>
      </div>
      <div class="form-row">
        <label for="cf-msg">Your message<b>*</b></label>
        <textarea id="cf-msg" name="message" rows="5" required placeholder="Tell us about your business, your goal, and any timeline you have in mind..."></textarea>
      </div>
      <p class="form-error" id="cf-error" role="alert" aria-live="polite" hidden>Please fill in your name, a valid email, and a short message.</p>
      <button class="btn btn-accent btn-lg" type="submit">Start a Conversation
        <svg class="arr" width="16" height="16" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
      <p class="form-success" id="cf-success" role="status" aria-live="polite" hidden>Your email app should open now with your message ready. If it didn't, write to us directly at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
    </form>
  </div>
</section>

<!-- ================= CTA BAND ================= -->
<section class="section" style="padding-top:0">
  <div class="container">
    <div class="band reveal-scale">
      <div class="band-art"></div>
      <div class="band-inner">
        <span class="eyebrow" style="border-color:var(--line-light)">Prefer to talk first?</span>
        <h2 class="h-md" style="color:var(--cream)">A 30-MINUTE CALL, ZERO PRESSURE</h2>
        <p class="lead" style="color:var(--muted-light); text-align:center">Message us on WhatsApp or email us with a time that suits you and we'll set up a call about your project.</p>
        <div class="hero-cta" style="justify-content:center">
          <a class="btn btn-accent btn-lg" href="{wa}" target="_blank" rel="noopener">Message on WhatsApp
            <svg class="arr" width="16" height="16" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
          <a class="btn btn-outline-light" href="mailto:{EMAIL}?subject=Call%20request%20%E2%80%94%20Social%20Paradox">Request a Call
            <svg class="arr" width="16" height="16" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
        </div>
      </div>
    </div>
  </div>
</section>
"""
