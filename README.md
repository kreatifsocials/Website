# Kreatif — agency website

The Kreatif website, recreated from the original Wix site
(kreatifsocials.wixsite.com/kreatif) as a fast static site built for search engines.
Plain HTML, CSS and JavaScript: no framework, and any static host can serve it.

## Pages

| URL           | File                  |
| ------------- | --------------------- |
| `/`           | `index.html`          |
| `/services/`  | `services/index.html` |
| `/about/`     | `about/index.html`    |
| `/team/`      | `team/index.html`     |
| (missing page)| `404.html`            |

## Editing content

All pages are generated from **`tools/build.py`**, which holds the shared header and footer, the
page text, titles, descriptions and structured data. Edit the text there, then run:

```bash
python3 tools/build.py .
```

Styling lives in `css/style.css`, and the mobile menu and hero video logic in `js/main.js`.

## Domain and hosting

The site is hosted on **GitHub Pages** from the `main` branch at **https://www.kreatifagency.net**.

- `CNAME` tells GitHub Pages which domain to serve. Don't delete it.
- `.nojekyll` tells GitHub to publish the files as they are, without processing them first.
- The domain also appears in `tools/build.py` (`SITE`), `robots.txt` and `sitemap.xml`.

DNS records at the domain registrar:

| Host  | Type  | Value                                                                  |
| ----- | ----- | ---------------------------------------------------------------------- |
| `www` | CNAME | `kreatifsocials.github.io`                                             |
| `@`   | A     | `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153` |

## What was done for SEO

- **Speed** (a Google ranking factor): no Wix runtime, self-hosted fonts, WebP images in
  multiple sizes, and the hero video compressed from 29 MB to about 3 MB. The video only loads
  after the page is ready and is skipped on data-saver connections.
- **Clean URLs** (`/services/` instead of Wix's `/blank-9`).
- **Unique title and meta description** on every page, written around the searches you want to
  rank for (marketing agency, sports marketing, football clubs, personal branding).
- **One `<h1>` per page** and a proper heading hierarchy (the Wix version used styled paragraphs).
- **Structured data (JSON-LD)**: Organization, Services, Person (founder), breadcrumbs. This helps
  Google show rich results and understand who you are.
- **Open Graph / Twitter tags and a share image**, so links look good on social media and WhatsApp.
- **Descriptive alt text** on all images, accessible navigation, a skip link and keyboard focus styles.
- `sitemap.xml`, `robots.txt`, favicon and web manifest.
- Dead links from the Wix footer (Career, Partners) were removed, since broken links hurt SEO.

After launch, submit `sitemap.xml` in Google Search Console.

## Preview locally

```bash
python3 -m http.server 8000
# then open http://localhost:8000
```

## Deploy

Every push to `main` republishes the site automatically, usually within a minute or two.

## Media

Images, the logo and the hero video were taken from the existing Wix site. The three photos on
the Services page appear to be from Wix's free media library, which is licensed for use on Wix
sites. Replace them with your own or properly licensed photos before publishing outside Wix.
