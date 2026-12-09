# -*- coding: utf-8 -*-
"""Assemble the Social Paradox static site from partials + page bodies.

Pages (7):
  index.html               Home
  paid-advertising.html    Service 01: Paid Advertising
  content-production.html  Service 02: Content Production
  website-development.html Service 03: Website Development
  work.html                Selected work (verified projects only)
  about.html               About the agency
  contact.html             Contact + project enquiry form
Plus sitemap.xml and robots.txt.
"""
import datetime
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import sp_partials as P
import sp_home
import sp_services as S
import sp_pages as G

OUT = os.path.join(ROOT, "social-paradox-website") if os.path.isdir(os.path.join(ROOT, "social-paradox-website")) else ROOT

SHARED = {
    "CHECK": P.CHECK_SVG,
    "marquee": P.marquee,
    "cta": P.cta_box,
    "CLIENT_ITEMS": P.CLIENT_ITEMS,
    "ADDRESS_SHORT": P.ADDRESS_SHORT,
}
S.SHARED.clear()
S.SHARED.update(SHARED)
G.SHARED.clear()
G.SHARED.update(SHARED)

SLUGS = {
    "index.html": "",
    "services.html": "services",
    "paid-advertising.html": "paid-advertising",
    "content-production.html": "content-production",
    "website-development.html": "website-development",
    "work.html": "work",
    "about.html": "about",
    "contact.html": "contact",
}

PAGES = [
    ("index.html", P.header("home"),
     "Social Paradox | Creative & Growth Agency in Nagpur",
     ("Social Paradox is a creative and digital growth agency in Nagpur, connecting "
      "content production, social media and performance marketing to drive enquiries."),
     sp_home.render(SHARED)),

    ("services.html", P.header("services"),
     "Services: Content, Social Media, Paid Ads & Websites | Social Paradox",
     ("Explore Social Paradox services in Nagpur: content production, social media management, "
      "paid media performance campaigns and conversion-focused websites."),
     S.services_overview_body()),

    ("paid-advertising.html", P.header("services"),
     "Paid Media & Performance Marketing | Social Paradox Nagpur",
     ("Targeted Meta advertising campaigns built around meaningful reach, messaging "
      "conversations and qualified business enquiries in your own ad account."),
     S.paid_ads_body()),

    ("content-production.html", P.header("services"),
     "Content Production & Social Media | Social Paradox Nagpur",
     ("Short-form 9:16 videos, brand films and campaign creatives built through strategic "
      "planning and purposeful storytelling."),
     S.content_production_body()),

    ("website-development.html", P.header("services"),
     "Website & Ecommerce Development | Social Paradox Nagpur",
     ("Websites, landing pages and ecommerce experiences built to communicate value clearly "
      "and make it easier for customers to explore, trust and enquire."),
     S.website_dev_body()),

    ("work.html", P.header("work"),
     "Work & Case Studies: Verified Campaigns & Builds | Social Paradox",
     ("Selected paid media campaigns and website portfolio projects from Social Paradox "
      "founders, with verified Ads Manager data and clear attribution."),
     G.work_body()),

    ("about.html", P.header("about"),
     "About Social Paradox | Creative & Digital Growth Agency in Nagpur",
     ("Founded in Nagpur by Aditya Rajbhar, Umakant Mishra and Ameen Pathan. Connecting "
      "content production, paid media and websites from attention to action."),
     G.about_body()),

    ("contact.html", P.header("contact"),
     "Contact Social Paradox | Start a Conversation",
     ("Tell us about your business, your goals and where you need support. Contact Social "
      "Paradox via WhatsApp, email or our project enquiry form."),
     G.contact_body()),
]

SITEMAP = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{urls}
</urlset>
"""

ROBOTS = """User-agent: *
Allow: /

Sitemap: https://www.socialparadox.in/sitemap.xml
"""


def write(path, content):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"wrote {path} ({len(content):,} bytes)")


def main():
    # stale pages from the previous draft (removed)
    for stale in ("social-media.html", "web-development.html", "branding.html",
                  "app.html", "case-study.html"):
        stale_path = os.path.join(OUT, stale)
        if os.path.exists(stale_path):
            os.remove(stale_path)
            print(f"removed stale {stale}")

    for fname, header_html, title, desc, body_html in PAGES:
        slug = SLUGS[fname]
        html = (P.head(title, desc, slug=slug)
                + header_html
                + '<main id="main">' + body_html + "</main>"
                + P.footer())
        write(fname, html)

    today = datetime.date.today().isoformat()
    urls = []
    for fname, _, _, _, _ in PAGES:
        loc = f"{P.SITE_URL}/{SLUGS[fname]}" if SLUGS[fname] else f"{P.SITE_URL}/"
        urls.append(f"  <url><loc>{loc}</loc>"
                    f"<lastmod>{today}</lastmod>"
                    f"<priority>{'1.0' if fname == 'index.html' else '0.8'}</priority></url>")
    write("sitemap.xml", SITEMAP.format(urls="\n".join(urls)))
    write("robots.txt", ROBOTS)

    print("\nAll pages written.")


if __name__ == "__main__":
    main()
