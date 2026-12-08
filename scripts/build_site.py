# -*- coding: utf-8 -*-
"""Assemble the Social Paradox static site from partials + page bodies.

Pages (7):
  index.html               Home
  paid-advertising.html    Service 01 — Paid Advertising
  content-production.html  Service 02 — Content Production
  website-development.html Service 03 — Website Development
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
     "Social Paradox \u2014 Digital Marketing & Creative Agency in Nagpur, India",
     ("Social Paradox helps businesses grow through paid advertising, engaging content "
      "and professional website development. Get noticed. Build trust. Grow your business."),
     sp_home.render(SHARED)),

    ("services.html", P.header("services"),
     "Services \u2014 Content Marketing, Paid Media & Conversion Websites | Social Paradox",
     ("Explore Social Paradox services: 9:16 content marketing, Meta and Google paid media "
      "campaigns, and conversion websites built together to bring your business clients."),
     S.services_overview_body()),

    ("paid-advertising.html", P.header("services"),
     "Paid Advertising Services \u2014 Meta Ads Management | Social Paradox",
     ("Reach the right people and generate more enquiries. Social Paradox plans, creates and "
      "manages targeted Meta advertising campaigns for businesses in India."),
     S.paid_ads_body()),

    ("content-production.html", P.header("services"),
     "Content Production Agency \u2014 Video, Reels & Photography | Social Paradox",
     ("Make your brand worth watching. Social Paradox plans, scripts, shoots and edits reels, "
      "brand films, promotional videos and photography for businesses across India."),
     S.content_production_body()),

    ("website-development.html", P.header("services"),
     "Website Development Services for Businesses | Social Paradox",
     ("Your business deserves a better website. Social Paradox designs and develops responsive "
      "business websites, landing pages and e-commerce stores that turn visitors into customers."),
     S.website_dev_body()),

    ("work.html", P.header("work"),
     "Our Work \u2014 Case Studies & Projects | Social Paradox",
     ("Selected work from Social Paradox: real content production and campaign projects for "
      "businesses across Nagpur, Chandrapur and Vidarbha \u2014 with verified outcomes."),
     G.work_body()),

    ("about.html", P.header("about"),
     "About Social Paradox \u2014 Creative & Digital Marketing Team in Nagpur",
     ("Social Paradox is a digital marketing and creative agency in Nagpur helping businesses "
      "grow through paid advertising, content production and website development."),
     G.about_body()),

    ("contact.html", P.header("contact"),
     "Contact Social Paradox \u2014 Start a Project",
     ("Tell us what you're building and what you want to achieve. Email Social Paradox to start "
      "a conversation about paid advertising, content production or website development."),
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
    # stale pages from the previous draft — removed entirely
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
