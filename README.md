# Paper & Pixel Studio — landing hub

Static landing page for **Paper & Pixel Studio** (printable cozy coloring books, 2027 coloring calendars & planners, and trackers), published with GitHub Pages:

- **Live:** https://khanzyg.github.io/paper-pixel-studio/
- Source: `index.html` (static HTML + one CSS file, no external requests), `assets/img/` (product photos from the studio's own listings), `assets/styles.css`
- `build_site.py` regenerates `index.html`, `404.html`, `sitemap.xml` and `robots.txt`.

## What the page lists

| Type | Product | Price (launch → regular) | Gumroad |
|---|---|---|---|
| Paid | 2027 Coloring Calendar & Weekly Planner | $5.99 → $7.99 | https://paperpixeldesk.gumroad.com/l/2027-cozy-coloring-calendar |
| Paid | 2027 Cozy Coloring Book | $4.99 → $6.99 | https://paperpixeldesk.gumroad.com/l/2027-cozy-coloring-book |
| Paid | The 2027 Cozy Bundle | $9.99 → $12.99 | https://paperpixeldesk.gumroad.com/l/2027-cozy-bundle |
| Paid | Cozy Interiors — Mini Coloring Pack (Mini Pack 01) | $2.99 | https://paperpixeldesk.gumroad.com/l/2027-cozy-mini-coloring-pack-cozy-interiors |
| Paid | Cozy Seasons — Mini Coloring Pack (Mini Pack 02) | $2.99 | https://paperpixeldesk.gumroad.com/l/2027-cozy-mini-coloring-pack-cozy-seasons |
| Paid | 2027 Freelancer & Small Business Money OS | $14.99 → $19.99 | https://paperpixeldesk.gumroad.com/l/2027-money-os |
| Free | Free Sample — Coloring Calendar (2 pages) | $0+ | https://paperpixeldesk.gumroad.com/l/2027-coloring-calendar-free-sample |
| Free | Free Sample — Cozy Coloring Book (2 pages) | $0+ | https://paperpixeldesk.gumroad.com/l/2027-cozy-coloring-book-free-sample |
| Free | Free 2027 Money OS Mini Tracker | $0+ | https://paperpixeldesk.gumroad.com/l/2027-money-os-free-sample |

Launch prices run through January 10, 2027 (KST); regular prices start January 11, 2027.

## Structured data

One JSON-LD block (`<script type="application/ld+json">`) contains a `@graph` of:

- `WebSite` and `Organization` (Paper & Pixel Studio, https://paperpixeldesk.gumroad.com)
- 9 × `Product` with `Offer` (price, USD, InStock, url; `priceValidUntil` 2027-01-10 for launch-priced items)
- 1 × `FAQPage` matching the on-page FAQ

No ratings, reviews or testimonials are published — only facts from the live Gumroad listings (as of 2026-12-22).

## Notes

- Every page and listing discloses that the illustrations are AI-assisted original artwork.
- This repository is the public storefront only. Internal production files live in the private studio repository.
