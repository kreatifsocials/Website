"""Generates the Kreatif static pages. Run from the repository root: python3 tools/build.py ."""
import json, sys, pathlib

ROOT = pathlib.Path(sys.argv[1])
SITE = "https://www.kreatifagency.net"  # if the domain changes, also update robots.txt, sitemap.xml and CNAME
EMAIL = "kreatif.socials@gmail.com"
PHONE = "+420 724 855 455"
PHONE_LINK = "+420724855455"
IG = "https://www.instagram.com/kreatif_agency/"

IG_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="#00167a" stroke-width="2.2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="#00167a" stroke="none"/></svg>'

NAV = [("", "Home"), ("services/", "Services &amp; Solutions"), ("about/", "About us"), ("team/", "Our team")]

ORG_ID = f"{SITE}/#organization"
ORG = {
    "@type": ["Organization", "ProfessionalService"],
    "@id": ORG_ID,
    "name": "Kreatif",
    "alternateName": "Kreatif Agency",
    "url": f"{SITE}/",
    "logo": f"{SITE}/assets/img/icon-512.png",
    "image": f"{SITE}/assets/img/og-image.jpg",
    "description": "Kreatif is a Czech marketing agency for businesses, sports clubs and individuals: brand building, social media management, websites, event promotion and sponsor acquisition.",
    "email": EMAIL,
    "telephone": PHONE,
    "foundingDate": "2026",
    "founder": {"@id": f"{SITE}/team/#ondrej-damasek"},
    "address": {"@type": "PostalAddress", "addressCountry": "CZ"},
    "areaServed": {"@type": "Country", "name": "Czech Republic"},
    "knowsAbout": ["Marketing", "Sports marketing", "Football club marketing", "Social media management", "Personal branding", "Sponsorship acquisition", "Website development"],
    "sameAs": [IG],
}


def page(path, title, description, body, *, active, schema, body_class="", preload="", og_type="website", out=None):
    depth = path.count("/")
    rel = "../" * depth
    url = f"{SITE}/{path}"
    nav = "\n".join(
        f'          <li><a href="{rel}{href}"{" aria-current=\"page\"" if href == active else ""}>{label}</a></li>'
        for href, label in NAV
    )
    ld = json.dumps({"@context": "https://schema.org", "@graph": schema}, ensure_ascii=False, indent=2)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{url}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="theme-color" content="#000000">

  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="Kreatif">
  <meta property="og:locale" content="en_GB">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}/assets/img/og-image.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Kreatif marketing agency logo">
  <meta name="twitter:card" content="summary_large_image">

  <link rel="icon" href="{rel}assets/favicon-32.png" sizes="32x32" type="image/png">
  <link rel="apple-touch-icon" href="{rel}assets/apple-touch-icon.png">
  <link rel="manifest" href="{rel}site.webmanifest">

  <link rel="preload" href="{rel}assets/fonts/anton-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="{rel}assets/fonts/open-sauce-sans-latin-400-normal.woff" as="font" type="font/woff" crossorigin>
{preload}  <link rel="stylesheet" href="{rel}css/style.css">

  <script type="application/ld+json">
{ld}
  </script>
</head>
<body class="{body_class}">
  <a class="skip-link" href="#main">Skip to main content</a>

  <header class="site-header">
    <div class="header-bar">
      <a href="{rel}" class="logo" aria-label="Kreatif – home">
        <img src="{rel}assets/img/logo-black.png" alt="Kreatif" width="240" height="226">
      </a>
      <button class="nav-toggle" aria-expanded="false" aria-controls="main-nav" aria-label="Open menu">
        <span></span><span></span><span></span>
      </button>
      <nav id="main-nav" class="main-nav" aria-label="Main">
        <ul>
{nav}
        </ul>
      </nav>
    </div>
  </header>

  <main id="main">
{body.format(rel=rel, email=EMAIL, phone=PHONE, phone_link=PHONE_LINK)}
  </main>

  <footer class="site-footer">
    <a href="{rel}" class="logo" aria-label="Kreatif – home">
      <img src="{rel}assets/img/logo-white.png" alt="Kreatif" width="240" height="226" loading="lazy">
    </a>
    <a class="social" href="{IG}" rel="noopener" target="_blank">
      <span class="social-icon">{IG_ICON}</span>
      <span>@kreatif_agency</span><span class="visually-hidden"> on Instagram (opens in a new tab)</span>
    </a>
    <p class="copyright">© 2026 Kreatif. All rights reserved.</p>
  </footer>

  <script src="{rel}js/main.js" defer></script>
</body>
</html>
"""
    out = out or (ROOT / path / "index.html" if path else ROOT / "index.html")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    print("wrote", out.relative_to(ROOT))


CONTACT = """
    <section class="section-blue contact-band" id="contact" aria-labelledby="contact-title">
      <div class="container">
        <h2 class="section-title" id="contact-title">Get in touch with us!</h2>
        <address>
          E-mail: <a href="mailto:{email}">{email}</a><br>
          Phone: <a href="tel:{phone_link}">{phone}</a>
        </address>
      </div>
    </section>"""


def crumbs(name, path):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": name, "item": f"{SITE}/{path}"},
        ],
    }


def webpage(path, name, typ="WebPage"):
    return {"@type": typ, "@id": f"{SITE}/{path}#webpage", "url": f"{SITE}/{path}", "name": name,
            "isPartOf": {"@id": f"{SITE}/#website"}, "about": {"@id": ORG_ID}, "inLanguage": "en"}


# ---------------------------------------------------------------- HOME
home_body = """    <section class="hero" aria-labelledby="hero-title">
      <div class="hero-media" aria-hidden="true">
        <img src="{rel}assets/img/hero-poster-1600.webp"
             srcset="{rel}assets/img/hero-poster-768.webp 768w, {rel}assets/img/hero-poster-1600.webp 1600w"
             sizes="100vw" alt="" width="1600" height="773" fetchpriority="high">
        <video muted loop playsinline preload="none"
               poster="{rel}assets/img/hero-poster-1600.webp"
               data-src-large="{rel}assets/video/hero-1280.mp4"
               data-src-small="{rel}assets/video/hero-640.mp4"></video>
      </div>
      <div class="hero-content">
        <h1 id="hero-title"><span>Growing your business.</span> <span>Together.</span></h1>
        <p>We know what modern marketing demands. With us, you'll gain strong commercial partners, build a loyal fan base, and transform your business into a respected and recognizable brand.</p>
        <a href="{rel}services/" class="btn btn-hero">Explore our services</a>
      </div>
    </section>

    <section class="section" aria-labelledby="services-title">
      <div class="container">
        <h2 class="section-title" id="services-title">Our services</h2>
        <ul class="service-cards">
          <li><a class="service-card" href="{rel}services/#business">
            <h3>Business</h3>
            <p>Marketing for small and medium-sized businesses</p>
          </a></li>
          <li><a class="service-card is-featured" href="{rel}services/#sports">
            <h3>Sports</h3>
            <p>Sports marketing for football clubs and sports organizations</p>
          </a></li>
          <li><a class="service-card" href="{rel}services/#personal">
            <h3>Personal</h3>
            <p>Personal branding for athletes, creators and professionals</p>
          </a></li>
        </ul>
      </div>
    </section>

    <section class="section section-white why-us center" aria-labelledby="why-title">
      <div class="container">
        <h2 class="section-title" id="why-title">Why us?</h2>
        <p>We specialize in building strong and prestigious brands for businesses of every size and field. By combining a deep understanding of the football industry with modern marketing strategies, we help clubs attract valuable sponsors, engage loyal supporters, and strengthen their position both on and off the pitch. Through a strategic and results-driven approach, we transform your club into an attractive brand and a trusted partner that delivers measurable long-term success.</p>
      </div>
    </section>
""" + CONTACT + """

    <nav class="quick-links center" aria-labelledby="quick-title">
      <div class="container">
        <h2 class="section-title" id="quick-title">Quick links</h2>
        <ul>
          <li><a href="{rel}team/">Team</a></li>
          <li><a href="{rel}services/">Services</a></li>
          <li><a href="{rel}about/">About us</a></li>
          <li><a href="#contact">Contacts</a></li>
        </ul>
      </div>
    </nav>"""

page(
    "",
    "Kreatif | Marketing Agency for Business, Sports &amp; Personal Brands",
    "Czech marketing agency building strong brands for businesses, football clubs and individuals: social media, websites, campaigns and sponsor acquisition.",
    home_body,
    active="",
    body_class="page-home",
    preload='  <link rel="preload" as="image" href="assets/img/hero-poster-1600.webp" imagesrcset="assets/img/hero-poster-768.webp 768w, assets/img/hero-poster-1600.webp 1600w" imagesizes="100vw">\n',
    schema=[
        ORG,
        {"@type": "WebSite", "@id": f"{SITE}/#website", "url": f"{SITE}/", "name": "Kreatif",
         "publisher": {"@id": ORG_ID}, "inLanguage": "en"},
        webpage("", "Kreatif | Marketing Agency for Business, Sports & Personal Brands"),
    ],
)

# ---------------------------------------------------------------- SERVICES
services = [
    ("business", "Business", "Business marketing",
     "We help businesses build strong brands that stand out in competitive markets. Through strategic marketing, creative communication, and modern digital solutions, we increase brand visibility, attract new customers, and support sustainable business growth.",
     "Our business marketing services include targeted marketing campaigns, social media management, website development and event promotion tailored to your company's goals. We create strategies that increase brand awareness, attract new customers, strengthen your market position, and drive sustainable business growth.",
     "business-marketing", "Megaphone icon representing business marketing campaigns"),
    ("sports", "Sports marketing", "Sports marketing",
     "We recognize that sports marketing is a highly specialized field with its own unique challenges, audience, and opportunities. That's why we treat it as a dedicated area of expertise rather than just another marketing service. By combining industry knowledge with strategic marketing, we help football clubs and sports organizations attract sponsors, strengthen fan engagement, and build brands that succeed both on and off the pitch.",
     "Our sports marketing services include talent recruitment campaigns, event promotion, social media management, website development, and sponsor acquisition tailored specifically for football clubs and sports organizations. We create strategies that strengthen your club's visibility, attract valuable partners, engage supporters, and support long-term sustainable growth.",
     "sports-marketing", "Trophy icon representing sports marketing for football clubs"),
    ("personal", "Individuals", "Individuals",
     "Every personal brand deserves a unique story. Whether you're an entrepreneur, athlete, or content creator, we help you build a professional image, strengthen your online presence, and create a brand that reflects who you are and what you stand for.",
     "Our services for individuals are designed to help athletes, creators, and professionals build a strong personal brand and unlock new opportunities. From sponsorship acquisition and professional consulting to website development, technical equipment guidance, and much more, we provide tailored solutions that support your personal and professional growth.",
     "personal-branding", "Person icon with a star representing personal branding"),
]

areas = "\n".join(f"""          <article id="{sid}">
            <h3><span>0{i}</span>{name}</h3>
            <p>{area}</p>
          </article>""" for i, (sid, name, _, area, *_r) in enumerate(services, 1))

solutions = "\n".join(f"""          <li class="solution">
            <div>
              <p class="solution-num">0{i}</p>
              <h3>{sol}</h3>
              <a href="#contact" class="btn btn-small">Contact us<span class="visually-hidden"> about {sol.lower()}</span></a>
            </div>
            <p>{text}</p>
            <img src="{{rel}}assets/img/{img}-960.webp" srcset="{{rel}}assets/img/{img}-480.webp 480w, {{rel}}assets/img/{img}-960.webp 960w"
                 sizes="(max-width: 1000px) 90vw, 330px" alt="{alt}" width="960" height="640" loading="lazy" decoding="async">
          </li>""" for i, (_, _, sol, _, text, img, alt) in enumerate(services, 1))

services_body = f"""    <div class="container">
      <section class="page-hero" aria-labelledby="page-title">
        <h1 id="page-title">Services &amp; Solutions</h1>
      </section>

      <section aria-labelledby="areas-title">
        <p class="eyebrow">Practice Areas</p>
        <h2 class="subhead" id="areas-title">Specialized areas</h2>
        <div class="areas">
{areas}
        </div>
      </section>

      <section class="section" aria-labelledby="solutions-title">
        <p class="eyebrow">Our Solutions</p>
        <h2 class="subhead" id="solutions-title">Tailored for Your Needs</h2>
        <ol class="solutions">
{solutions}
        </ol>
      </section>
    </div>
""" + CONTACT

page(
    "services/",
    "Marketing Services: Business, Sports &amp; Personal Branding | Kreatif",
    "Business marketing, sports marketing for football clubs and personal branding for athletes and creators: campaigns, social media, websites and sponsorship.",
    services_body,
    active="services/",
    schema=[
        ORG,
        webpage("services/", "Marketing Services | Kreatif"),
        crumbs("Services & Solutions", "services/"),
        *[{"@type": "Service", "@id": f"{SITE}/services/#{sid}", "name": sol, "serviceType": sol,
           "description": text, "provider": {"@id": ORG_ID},
           "areaServed": {"@type": "Country", "name": "Czech Republic"},
           "url": f"{SITE}/services/#{sid}"} for sid, _, sol, _, text, _, _ in services],
    ],
)

# ---------------------------------------------------------------- ABOUT
about_body = """    <section class="about container" aria-labelledby="page-title">
      <h1 id="page-title">About us</h1>
      <p>We believe that every brand has its own unique story. Our goal is not to create one-size-fits-all solutions, but to build a strong and authentic identity that truly reflects the character of each client. We value a personal approach, creativity, and attention to detail. Every project is developed with respect for the values, vision, and people behind the brand. We don't chase shortcuts or passing trends—we create meaningful solutions that deliver lasting value. Authenticity, originality, and trust are the foundation of every successful partnership we build.</p>
      <p>Founded in 2026, our agency was established with a clear vision: to make professional marketing accessible to small and medium-sized businesses. Behind our brand are people united not only by years of experience in marketing and business but, above all, by genuine passion for helping businesses grow. We understand that your company is more than just a business—it's an important part of its local community. That's why we see every client as a long-term partner whose success has a positive impact not only on the business itself but also on the people and communities around it.</p>
      <p>Our mission is to help businesses grow—both organizationally and financially. We believe that effective marketing, strategic communication, and strong business partnerships are the foundations of long-term success. If you share the same vision and are looking for a partner who is genuinely committed to growing your business, we'd be delighted to <a href="{rel}#contact">work with you</a>. Together, we'll develop a strategy that delivers measurable results and helps your business reach its full potential.</p>
    </section>"""

page(
    "about/",
    "About Kreatif | Marketing Agency for Small &amp; Medium Businesses",
    "Founded in 2026, Kreatif makes professional marketing accessible to small and medium-sized businesses, with a personal approach and long-term partnership.",
    about_body,
    active="about/",
    schema=[ORG, webpage("about/", "About Kreatif", "AboutPage"), crumbs("About us", "about/")],
)

# ---------------------------------------------------------------- TEAM
team_body = """    <div class="team container">
      <section class="panel" aria-labelledby="page-title">
        <h1 id="page-title">Our team</h1>
        <p>Behind KREATIF is currently a one-person team. We are at the beginning of our journey and believe that high-quality work, personal approach, and satisfied clients are the strongest foundation for sustainable growth. Our goal is not to build a large agency at any cost, but to build trust, long-term partnerships, and deliver results that speak for themselves.</p>
      </section>
      <section class="panel" aria-label="Team members">
        <article class="member" id="ondrej-damasek">
          <h2>Ondřej Damašek</h2>
          <p class="role">Founder</p>
          <div class="member-photo">
            <img src="{rel}assets/img/ondrej-damasek-founder-880.webp"
                 srcset="{rel}assets/img/ondrej-damasek-founder-440.webp 440w, {rel}assets/img/ondrej-damasek-founder-880.webp 880w"
                 sizes="(max-width: 820px) 90vw, 414px"
                 alt="Ondřej Damašek, founder of Kreatif marketing agency" width="880" height="1232" loading="lazy" decoding="async">
            <a class="member-social" href="https://www.instagram.com/o_damasek/" rel="noopener" target="_blank">@o_damasek<span class="visually-hidden"> on Instagram (opens in a new tab)</span></a>
          </div>
        </article>
      </section>
    </div>"""

page(
    "team/",
    "Our Team | Ondřej Damašek, Founder of Kreatif",
    "Meet the team behind Kreatif. Founded by Ondřej Damašek, we focus on high-quality work, a personal approach and long-term partnerships with our clients.",
    team_body,
    active="team/",
    og_type="profile",
    schema=[
        ORG,
        webpage("team/", "Our Team | Kreatif"),
        crumbs("Our team", "team/"),
        {"@type": "Person", "@id": f"{SITE}/team/#ondrej-damasek", "name": "Ondřej Damašek",
         "jobTitle": "Founder", "worksFor": {"@id": ORG_ID},
         "image": f"{SITE}/assets/img/ondrej-damasek-founder-880.webp",
         "sameAs": ["https://www.instagram.com/o_damasek/"]},
    ],
)

# ---------------------------------------------------------------- 404
# Hosts serve 404.html for missing pages from any URL depth, so it uses root-absolute paths.
nf = (ROOT / "404.html")
page("", "Page not found | Kreatif", "The page you are looking for doesn't exist.", """    <section class="not-found container">
      <div>
        <h1>404</h1>
        <p>Sorry, this page doesn't exist.</p>
        <a class="btn" href="/">Back to homepage</a>
      </div>
    </section>""", active=None, schema=[ORG], out=nf)
src = nf.read_text()
(ROOT / "404.html").write_text(
    src.replace('href="assets/', 'href="/assets/').replace('src="assets/', 'src="/assets/')
       .replace('href="css/', 'href="/css/').replace('src="js/', 'src="/js/').replace('href="site.webmanifest', 'href="/site.webmanifest')
       .replace('href="services/', 'href="/services/').replace('href="about/', 'href="/about/').replace('href="team/', 'href="/team/')
       .replace('<a href="" ', '<a href="/" ').replace('href=""', 'href="/"')
       .replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">')
       .replace(f'  <link rel="canonical" href="{SITE}/">\n', ''))
print("wrote 404.html")
