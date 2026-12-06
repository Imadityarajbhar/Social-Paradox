# Social Paradox — Agency Website

Official website of **Social Paradox**, a digital marketing & creative agency based in Nagpur, India.

Positioning: **Get noticed. Build trust. Grow your business.** — built around three core services:

1. **Paid Advertising** — targeted Meta (Facebook & Instagram) campaigns that generate enquiries
2. **Content Production** — reels, brand films, promotional videos and photography, concept to final edit
3. **Website Development** — professional, responsive websites that turn visitors into customers

## Pages

| File | Page |
|---|---|
| `index.html` | Home — hero, verified stats, core services, additional capabilities, selected work, approach, testimonial, CTA |
| `paid-advertising.html` | Service 01 — Paid Advertising |
| `content-production.html` | Service 02 — Content Production |
| `website-development.html` | Service 03 — Website Development |
| `work.html` | Selected work — published case studies only |
| `about.html` | About the agency |
| `contact.html` | Contact — verified details + enquiry form |

Plus `sitemap.xml` and `robots.txt` (canonical base: `https://www.socialparadox.in`).

## Verified content policy

- Address, email, Facebook and LinkedIn were verified against the agency's live
  website (`socialparadox.in`); statistics (30+ businesses, 600+ videos, 99%
  happy customers), case studies (Sukoon Biryani, The Mango Tree, CCADD Centre)
  and the client testimonial come from that same site.
- **WhatsApp: +91 90285 19217** — verified directly by the owner (December 2026).
  Configured as `WHATSAPP_NUMBER = "919028519217"` in `scripts/sp_partials.py`.
- **Instagram: [@social.paradox_](https://www.instagram.com/social.paradox_/) —
  the official agency account** confirmed by the owner. Never use a personal
  profile as the agency account.
- No fictional clients, invented testimonials or unverified performance claims.
- The contact form composes an email to `contact@socialparadox.in` via `mailto:` —
  it is explicitly labelled as opening your email app; nothing is stored and no
  backend is involved.

## Build

The site is generated from Python partials (keeps header/footer/CTA identical across pages):

```bash
python3 scripts/build_site.py     # regenerates all pages into social-paradox-website/
```

To preview:

```bash
cd social-paradox-website
python3 -m http.server 3000
# open http://localhost:3000
```

## Structure

```
social-paradox-website/
  assets/
    css/styles.css   # full design system (layout, components, animations, responsive)
    js/main.js       # sticky header, mobile menu, reveals, counters, sliders, FAQ, form
  *.html             # seven pages sharing the same header / footer partials
  sitemap.xml, robots.txt
scripts/
  build_site.py      # assembles the 7 pages from shared partials
  sp_partials.py     # verified business data, head/header/footer/CTA/marquee partials
  sp_home.py         # home page body
  sp_services.py     # the three core service pages
  sp_pages.py        # work, about and contact pages
  sp_preview_server.py    # local preview server (no-cache HTML)
  sp_link_audit.py, sp_resp_audit.sh   # QA scripts
```

## Tech

- Plain HTML + CSS + vanilla JavaScript (zero dependencies)
- Google Fonts: Anton (display) · Archivo (body)
- Canonical URLs, Open Graph tags and LocalBusiness JSON-LD included
- `prefers-reduced-motion` supported; `<noscript>` fallback keeps all content visible
- All copy, graphics and code are original work — © Social Paradox
