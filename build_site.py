#!/usr/bin/env python3
"""Builds the static landing hub for Paper & Pixel Studio (GitHub Pages).

Output: index.html, 404.html, sitemap.xml, robots.txt, .nojekyll in this folder.
All product facts, prices and URLs reflect the live Gumroad listings as of
2026-12-22 (launch prices through 2027-01-10; regular prices from 2027-01-11).
No reviews, ratings or testimonials are published — only verified facts.
"""
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = "https://khanzyg.github.io/paper-pixel-studio/"
UPDATED = "2026-12-22"
PROFILE = "https://paperpixeldesk.gumroad.com"

# ---------------------------------------------------------------- products
PRODUCTS = [
    {
        "id": "calendar",
        "badge": "Planner + coloring",
        "name": "2027 Coloring Calendar & Weekly Planner",
        "desc": "A 50-page printable pack you color as you plan the year: 12 monthly 2027 coloring calendars, "
                "12 weekly planner pages, 8 trackers, 12 bonus coloring pages and a year-at-a-glance page.",
        "facts": ["50 pages", "3 PDFs: A4 (Korean) · US Letter (English) · GoodNotes (iPad)", "300+ DPI line art"],
        "price": "5.99", "regular": "7.99", "price_note": "Launch price $5.99 through Jan 10, 2027 · regular $7.99 from Jan 11, 2027",
        "url": "https://paperpixeldesk.gumroad.com/l/2027-cozy-coloring-calendar",
        "img": "assets/img/calendar.jpg", "img_alt": "2027 Coloring Calendar & Weekly Planner — printed cover mockup on a wooden desk",
        "category": "Coloring Calendar & Planner",
    },
    {
        "id": "coloring-book",
        "badge": "Coloring book",
        "name": "2027 Cozy Coloring Book",
        "desc": "A 40-page printable coloring book with 30 original cozy line-art scenes in four chapters — "
                "Home &amp; Hearth, Kitchen &amp; Table, Garden &amp; Outdoors, Slow Days &amp; Seasons.",
        "facts": ["40 pages · 30 coloring designs", "2 PDFs: US Letter + A4 (English)", "300+ DPI line art"],
        "price": "4.99", "regular": "6.99", "price_note": "Launch price $4.99 through Jan 10, 2027 · regular $6.99 from Jan 11, 2027",
        "url": "https://paperpixeldesk.gumroad.com/l/2027-cozy-coloring-book",
        "img": "assets/img/coloring-book.jpg", "img_alt": "2027 Cozy Coloring Book — printed cover mockup",
        "category": "Coloring Book",
    },
    {
        "id": "bundle",
        "badge": "Best value",
        "name": "The 2027 Cozy Bundle",
        "desc": "Both 2027 packs in one purchase — the 50-page Coloring Calendar &amp; Weekly Planner plus the "
                "40-page Cozy Coloring Book. 5 PDFs · 90 pages.",
        "facts": ["5 PDFs · 90 pages", "A4 · US Letter · GoodNotes", "300+ DPI line art"],
        "price": "9.99", "regular": "12.99", "price_note": "Launch bundle $9.99 through Jan 10, 2027 · regular $12.99 from Jan 11, 2027 (regular $14.98 for both) · code SAMPLE2BUNDLE takes $2 off",
        "url": "https://paperpixeldesk.gumroad.com/l/2027-cozy-bundle",
        "img": "assets/img/bundle.jpg", "img_alt": "The 2027 Cozy Bundle — overview of the calendar and coloring book pages",
        "category": "Printable Bundle",
    },
    {
        "id": "mini-pack-01",
        "badge": "New mini pack",
        "name": "Cozy Interiors — Mini Coloring Pack (Mini Pack 01)",
        "desc": "10 single-sided coloring pages selected from the 30 coloring designs in the full 40-page "
                "2027 Cozy Coloring Book — quiet rooms, windows and cafés. If you own the full book, you already have all 10.",
        "facts": ["10 pages · 2 PDFs: US Letter + A4 (English)", "PDF pp. 06–37 of the 40-page book", "300+ DPI line art"],
        "price": "2.99", "regular": None, "price_note": "$2.99 · instant download",
        "url": "https://paperpixeldesk.gumroad.com/l/2027-cozy-mini-coloring-pack-cozy-interiors",
        "img": "assets/img/mini-pack-01.jpg", "img_alt": "Cozy Interiors — Mini Coloring Pack 01 cover with three sample pages",
        "category": "Mini Coloring Pack",
    },
    {
        "id": "mini-pack-02",
        "badge": "Mini pack 02",
        "name": "Cozy Seasons — Mini Coloring Pack (Mini Pack 02)",
        "desc": "10 single-sided coloring pages selected from the 30 coloring designs in the full 40-page "
                "2027 Cozy Coloring Book — a year of cozy seasons, from spring gardens to a winter knitting basket. "
                "If you own the full book, you already have all 10.",
        "facts": ["10 pages · 2 PDFs: US Letter + A4 (English)", "PDF pp. 11–35 of the 40-page book", "300+ DPI line art"],
        "price": "2.99", "regular": None, "price_note": "$2.99 · instant download",
        "url": "https://paperpixeldesk.gumroad.com/l/2027-cozy-mini-coloring-pack-cozy-seasons",
        "img": "assets/img/mini-pack-02.jpg", "img_alt": "Cozy Seasons — Mini Coloring Pack 02 cover with three seasonal sample pages",
        "category": "Mini Coloring Pack",
    },
    {
        "id": "money-os",
        "badge": "Workbook",
        "name": "2027 Freelancer &amp; Small Business Money OS",
        "desc": "One Excel + Google Sheets workbook for income, expenses, invoices, clients and quarterly numbers — "
                "6 tabs and 777 live formulas, plus a Google Sheets import guide and 20 invoice reminder scripts.",
        "facts": ["Excel (.xlsx) + Google Sheets", "6 tabs · 777 live formulas", "3 files: XLSX + 2 PDFs"],
        "price": "14.99", "regular": "19.99", "price_note": "Launch price $14.99 through Jan 10, 2027 · regular $19.99 from Jan 11, 2027",
        "url": "https://paperpixeldesk.gumroad.com/l/2027-money-os",
        "img": "assets/img/money-os.jpg", "img_alt": "2027 Freelancer & Small Business Money OS — hero cover",
        "category": "Bookkeeping Workbook",
    },
]

FREE = [
    {
        "id": "free-calendar",
        "name": "Free Sample — Coloring Calendar (2 pages)",
        "desc": "January 2027 coloring calendar + January weekly planner. US Letter (English), 300+ DPI PDF.",
        "url": "https://paperpixeldesk.gumroad.com/l/2027-coloring-calendar-free-sample",
        "img": "assets/img/free-calendar.jpg", "img_alt": "Free sample cover — January 2027 coloring calendar",
        "price": "0", "category": "Free Sample",
    },
    {
        "id": "free-coloring",
        "name": "Free Sample — Cozy Coloring Book (2 pages)",
        "desc": "Two full-page illustrations to print and color right now: “A Letter by Candlelight” and “Cherry Blossom Picnic”. US Letter (English), 300+ DPI PDF.",
        "url": "https://paperpixeldesk.gumroad.com/l/2027-cozy-coloring-book-free-sample",
        "img": "assets/img/free-coloring.jpg", "img_alt": "Free sample cover — A Letter by Candlelight coloring page",
        "price": "0", "category": "Free Sample",
    },
    {
        "id": "free-money-os",
        "name": "Free 2027 Money OS Mini Tracker",
        "desc": "A 1-tab income &amp; expense log (Excel .xlsx + Google Sheets) that shows how the full Money OS works. Totals update on their own.",
        "url": "https://paperpixeldesk.gumroad.com/l/2027-money-os-free-sample",
        "img": "assets/img/free-money-os.jpg", "img_alt": "Free 2027 Money OS Mini Tracker — sample spreadsheet page",
        "price": "0", "category": "Free Sample",
    },
]

FAQ = [
    ("How do I receive the files?",
     "Immediately after checkout on Gumroad — every product is an instant digital download. No physical item is shipped."),
    ("Which paper sizes are included?",
     "The Cozy Coloring Book and the mini coloring packs include US Letter and A4 PDFs (English). The 2027 Coloring Calendar &amp; Weekly Planner includes three editions: A4 (Korean), US Letter (English) and GoodNotes (iPad). Each Gumroad listing shows exactly which files are included."),
    ("Do the mini coloring packs overlap with the full coloring book?",
     "Yes — Mini Pack 01 (Cozy Interiors) and Mini Pack 02 (Cozy Seasons) are each a themed selection of 10 designs from the 30 coloring designs in the full 40-page 2027 Cozy Coloring Book. If you own the full book, you already have those designs."),
    ("Can I color these on an iPad?",
     "Yes. The PDFs open in GoodNotes and similar apps, and the coloring calendar includes a dedicated GoodNotes file with clickable month tabs. The coloring book and mini packs are print-ready PDFs that also work on a tablet."),
    ("What license do I get?",
     "A personal-use license: print, reprint and color the pages for yourself, your family and your classroom. Reselling, sharing or transferring the files, selling prints and commercial use of the artwork are not allowed."),
    ("Are the illustrations AI-generated?",
     "The illustrations are AI-assisted original artwork. They were created from the studio&rsquo;s own prompts on December 18, 2026, then cleaned, vector-traced and rendered at 300+ DPI. This is disclosed on every page and on every Gumroad listing."),
    ("What happens to the price after the launch?",
     "Launch prices run through January 10, 2027. From January 11, 2027 the regular prices are: Coloring Calendar &amp; Weekly Planner $7.99, Cozy Coloring Book $6.99, The 2027 Cozy Bundle $12.99 and Money OS $19.99. Mini coloring packs are $2.99. All prices are in USD."),
    ("Are sales final?",
     "This is a digital product, so all sales are final once downloaded. If a file is missing or won&rsquo;t open, contact the studio through the Gumroad receipt email and it will be fixed — or refunded if it can&rsquo;t be fixed."),
]


def esc_attr(s: str) -> str:
    return s.replace('"', "&quot;")


def product_card(p: dict) -> str:
    facts = "".join(f"<li>{f}</li>" for f in p["facts"])
    regular = ""
    if p["regular"]:
        regular = f' <span class="price-old">${p["regular"]}</span>'
    return f'''      <article class="card product" id="{p["id"]}">
        <a class="card-media" href="{p["url"]}" target="_blank" rel="noopener">
          <img src="{p["img"]}" width="1200" height="675" loading="lazy" decoding="async" alt="{esc_attr(p["img_alt"])}">
        </a>
        <div class="card-body">
          <p class="badge">{p["badge"]}</p>
          <h3><a href="{p["url"]}" target="_blank" rel="noopener">{p["name"]}</a></h3>
          <p class="desc">{p["desc"]}</p>
          <ul class="facts">{facts}</ul>
          <p class="price"><strong>${p["price"]}</strong>{regular}</p>
          <p class="price-note">{p["price_note"]}</p>
          <a class="btn btn-primary" href="{p["url"]}" target="_blank" rel="noopener">View on Gumroad <span aria-hidden="true">→</span></a>
        </div>
      </article>'''


def free_card(f: dict) -> str:
    return f'''      <article class="card free" id="{f["id"]}">
        <a class="card-media" href="{f["url"]}" target="_blank" rel="noopener">
          <img src="{f["img"]}" width="1200" height="675" loading="lazy" decoding="async" alt="{esc_attr(f["img_alt"])}">
        </a>
        <div class="card-body">
          <p class="badge badge-free">Free · $0+</p>
          <h3><a href="{f["url"]}" target="_blank" rel="noopener">{f["name"]}</a></h3>
          <p class="desc">{f["desc"]}</p>
          <a class="btn btn-secondary" href="{f["url"]}" target="_blank" rel="noopener">Download free on Gumroad <span aria-hidden="true">→</span></a>
        </div>
      </article>'''


def jsonld() -> str:
    graph = [
        {
            "@type": "WebSite",
            "@id": SITE + "#website",
            "url": SITE,
            "name": "Paper & Pixel Studio",
            "description": "Printable cozy coloring books, 2027 coloring calendars and planners.",
            "inLanguage": "en",
        },
        {
            "@type": "Organization",
            "@id": SITE + "#organization",
            "name": "Paper & Pixel Studio",
            "url": PROFILE,
            "sameAs": [PROFILE],
        },
    ]
    for p in PRODUCTS:
        offer = {
            "@type": "Offer",
            "url": p["url"],
            "price": p["price"],
            "priceCurrency": "USD",
            "availability": "https://schema.org/InStock",
            "seller": {"@id": SITE + "#organization"},
        }
        if p["regular"]:
            offer["priceValidUntil"] = "2027-01-10"
        graph.append({
            "@type": "Product",
            "name": p["name"].replace("&amp;", "&"),
            "description": p["desc"].replace("&amp;", "&").replace("&rsquo;", "'"),
            "url": p["url"],
            "image": SITE + p["img"],
            "brand": {"@type": "Brand", "name": "Paper & Pixel Studio"},
            "category": p["category"],
            "offers": offer,
        })
    for f in FREE:
        graph.append({
            "@type": "Product",
            "name": f["name"],
            "description": f["desc"].replace("&amp;", "&"),
            "url": f["url"],
            "image": SITE + f["img"],
            "brand": {"@type": "Brand", "name": "Paper & Pixel Studio"},
            "offers": {
                "@type": "Offer",
                "url": f["url"],
                "price": "0",
                "priceCurrency": "USD",
                "availability": "https://schema.org/InStock",
                "seller": {"@id": SITE + "#organization"},
            },
        })
    qa = []
    for q, a in FAQ:
        qa.append({
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a.replace("&amp;", "&").replace("&rsquo;", "'")},
        })
    graph.append({
        "@type": "FAQPage",
        "@id": SITE + "#faq",
        "mainEntity": qa,
    })
    doc = {"@context": "https://schema.org", "@graph": graph}
    return json.dumps(doc, ensure_ascii=False, indent=2)


def main():
    faq_html = "\n".join(
        f'''      <details>
        <summary>{q}</summary>
        <p>{a}</p>
      </details>''' for q, a in FAQ
    )
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Paper &amp; Pixel Studio — Printable Cozy Coloring Books, Planners &amp; Free Samples</title>
<meta name="description" content="Printable 300+ DPI cozy coloring books, 2027 coloring calendars and planners. US Letter + A4 PDFs, instant download on Gumroad — plus free 2-page samples.">
<link rel="canonical" href="{SITE}">
<meta name="theme-color" content="#F7F2E9">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Paper &amp; Pixel Studio">
<meta property="og:title" content="Paper &amp; Pixel Studio — Printable Cozy Coloring Books, Planners &amp; Free Samples">
<meta property="og:description" content="Printable 300+ DPI cozy coloring books, 2027 coloring calendars and planners. Free 2-page samples. Instant download on Gumroad.">
<meta property="og:url" content="{SITE}">
<meta property="og:image" content="{SITE}assets/img/calendar.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%239C3F2C'/%3E%3Ctext x='32' y='44' font-family='Georgia,serif' font-size='34' font-weight='700' text-anchor='middle' fill='%23F7F2E9'%3EP%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="assets/styles.css">
<script type="application/ld+json">
{jsonld()}
</script>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="./" aria-label="Paper &amp; Pixel Studio — home">
      <span class="brand-mark" aria-hidden="true">P</span>
      <span class="brand-name">Paper &amp; Pixel Studio</span>
    </a>
    <nav class="nav" aria-label="Main">
      <a href="#free">Free samples</a>
      <a href="#shop">Printable packs</a>
      <a href="#how">How it works</a>
      <a href="#faq">FAQ</a>
    </nav>
  </div>
</header>

<main id="main">
  <section class="hero">
    <div class="wrap hero-inner">
      <p class="eyebrow">Printable coloring books · planners · trackers</p>
      <h1>Cozy printable coloring books &amp; planners for 2027</h1>
      <p class="lede">Color as you plan the year. Print-ready PDFs at 300+ DPI in US Letter and A4 — with free 2-page samples to try before you buy.</p>
      <div class="cta-row">
        <a class="btn btn-primary btn-lg" href="#shop">Browse printable packs</a>
        <a class="btn btn-secondary btn-lg" href="#free">Get the free samples</a>
      </div>
      <ul class="hero-points">
        <li>Instant digital download on Gumroad</li>
        <li>Print at home or color on your iPad</li>
        <li>Personal-use license · AI-assisted artwork disclosed</li>
      </ul>
    </div>
  </section>

  <section id="free" class="section">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">Free · $0+</p>
        <h2>Try before you buy — free printable samples</h2>
        <p>Three free downloads from the studio. No subscription, no account needed — just Gumroad checkout at $0.</p>
      </div>
      <div class="grid grid-3">
{chr(10).join(free_card(f) for f in FREE)}
      </div>
    </div>
  </section>

  <section id="shop" class="section section-alt">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">Printable PDF packs</p>
        <h2>Coloring books, planners &amp; workbooks</h2>
        <p>Every pack is a digital download on Gumroad. Launch prices run through January 10, 2027 — regular prices start January 11, 2027.</p>
      </div>
      <div class="grid grid-2">
{chr(10).join(product_card(p) for p in PRODUCTS)}
      </div>
      <p class="fineprint">Prices in USD. PDFs are English editions unless noted; the coloring calendar includes a Korean A4 edition. Digital products — no physical item is shipped.</p>
    </div>
  </section>

  <section id="how" class="section">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">How it works</p>
        <h2>From checkout to coloring in three steps</h2>
      </div>
      <ol class="steps">
        <li>
          <h3>Download instantly</h3>
          <p>The PDF files arrive right after checkout on Gumroad. Nothing is shipped — it is a digital download.</p>
        </li>
        <li>
          <h3>Print at home or open on your iPad</h3>
          <p>Print at 100% on US Letter or A4, single-sided for coloring pages, or open the PDF in GoodNotes and similar apps. Every illustration is vector-traced and rendered at 300+ DPI.</p>
        </li>
        <li>
          <h3>Color at your own pace</h3>
          <p>Made for quiet evenings, slow Sundays and a whole year of coloring. Personal-use license: print and color for yourself, your family and your classroom.</p>
        </li>
      </ol>
      <p class="disclosure">Artwork disclosure: the illustrations are AI-assisted original artwork, created from the studio&rsquo;s own prompts on December 18, 2026, then cleaned, vector-traced and rendered at 300+ DPI. This is disclosed on every page footer and on every Gumroad listing.</p>
    </div>
  </section>

  <section id="faq" class="section section-alt">
    <div class="wrap wrap-narrow">
      <div class="section-head">
        <p class="eyebrow">FAQ</p>
        <h2>Questions, answered</h2>
      </div>
      <div class="faq">
{faq_html}
      </div>
    </div>
  </section>
</main>

<footer class="site-footer">
  <div class="wrap footer-inner">
    <div>
      <p class="footer-brand">Paper &amp; Pixel Studio</p>
      <p>Printable cozy coloring books, planners and trackers. Sold through Gumroad at <a href="{PROFILE}" target="_blank" rel="noopener">paperpixeldesk.gumroad.com</a>.</p>
    </div>
    <div>
      <p class="footer-links">
        <a href="https://paperpixeldesk.gumroad.com/l/2027-cozy-coloring-calendar" target="_blank" rel="noopener">Coloring Calendar</a> ·
        <a href="https://paperpixeldesk.gumroad.com/l/2027-cozy-coloring-book" target="_blank" rel="noopener">Cozy Coloring Book</a> ·
        <a href="https://paperpixeldesk.gumroad.com/l/2027-cozy-bundle" target="_blank" rel="noopener">Cozy Bundle</a> ·
        <a href="https://paperpixeldesk.gumroad.com/l/2027-money-os" target="_blank" rel="noopener">Money OS</a>
      </p>
      <p class="footer-meta">Page updated <time datetime="{UPDATED}">{UPDATED}</time> · Prices and contents as listed on Gumroad on this date.</p>
    </div>
  </div>
</footer>
</body>
</html>
'''
    (ROOT / "index.html").write_text(html, encoding="utf-8")

    (ROOT / "404.html").write_text(
        '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        '<title>Page not found — Paper &amp; Pixel Studio</title><link rel="stylesheet" href="/paper-pixel-studio/assets/styles.css"></head>'
        '<body><main class="section"><div class="wrap wrap-narrow"><h1>Page not found</h1>'
        '<p>That page does not exist. <a href="/paper-pixel-studio/">Go to the Paper &amp; Pixel Studio home page</a>.</p></div></main></body></html>\n',
        encoding="utf-8",
    )
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f'  <url>\n    <loc>{SITE}</loc>\n    <lastmod>{UPDATED}</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>1.0</priority>\n  </url>\n'
        '</urlset>\n',
        encoding="utf-8",
    )
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    print("built", ROOT / "index.html", (ROOT / "index.html").stat().st_size, "bytes")


if __name__ == "__main__":
    main()
