#!/usr/bin/env python3
"""Assembles the static pages so header/footer stay identical everywhere."""
import os
import json
import datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://gousmeera.vercel.app"
TITLE = "Junior Accountant"
TODAY = datetime.date.today().isoformat()

NAME = "Sayyed Gous Meera"
EMAIL = "gousmeerasayyed2003@gmail.com"
PHONE_DISPLAY = "+91 78010 66239"
PHONE_TEL = "+917801066239"


def icon(name, cls=""):
    paths = {
        "arrow": '<path d="M5 12h14M12 5l7 7-7 7"/>',
        "download": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4M7 10l5 5 5-5M12 15V3"/>',
        "mail": '<path d="M4 4h16a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/><path d="M22 6l-10 7L2 6"/>',
        "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.8 19.8 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.8 19.8 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
        "pin": '<path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
        "book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>',
        "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M16 13H8M16 17H8M10 9H8"/>',
        "refresh": '<path d="M23 4v6h-6"/><path d="M1 20v-6h6"/><path d="M3.5 9a9 9 0 0 1 14.9-3.4L23 10M1 14l4.6 4.4A9 9 0 0 0 20.5 15"/>',
        "users": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
        "up": '<path d="M12 19V5M5 12l7-7 7 7"/>',
        "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
        "moon": '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>',
    }
    return (
        f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        f'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths[name]}</svg>'
    )


PERSON = {
    "@type": "Person",
    "@id": SITE + "/#person",
    "name": NAME,
    "jobTitle": TITLE,
    "url": SITE + "/",
    "image": SITE + "/assets/images/og-image.png",
    "email": "mailto:" + EMAIL,
    "address": {"@type": "PostalAddress", "addressLocality": "Hyderabad", "addressRegion": "Telangana", "addressCountry": "IN"},
    "worksFor": {"@type": "Organization", "name": "Ontop Pharmaceutical Pvt Ltd"},
    "alumniOf": [
        {"@type": "CollegeOrUniversity", "name": "Krishna University"},
        {"@type": "EducationalOrganization", "name": "A.N.R College (Autonomous), Gudivada"},
    ],
    "knowsAbout": ["Bookkeeping", "GST", "TDS and TCS", "Bank reconciliation", "Accounts payable",
                   "Month-end closing", "Trial balance", "Tally Prime", "MS Excel"],
    "knowsLanguage": ["English", "Telugu", "Hindi"],
}


def jsonld(page):
    graph = [
        {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": NAME + " | " + TITLE,
         "inLanguage": "en-IN", "publisher": {"@id": SITE + "/#person"}},
        PERSON,
    ]
    if page:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": page.capitalize(), "item": SITE + "/" + page},
        ]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)


def head(title, desc, page, noindex=False):
    url = f"{SITE}/{page}"
    if noindex:
        robots = '<meta name="robots" content="noindex, follow">'
        canon = ""
        ld = ""
    else:
        robots = '<meta name="robots" content="index, follow, max-image-preview:large">'
        canon = f'<link rel="canonical" href="{url}">\n  <meta property="og:url" content="{url}">'
        ld = f'<script type="application/ld+json">{jsonld(page)}</script>'
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="author" content="{NAME}">
  {robots}
  <meta name="theme-color" content="#0b1426">
  {canon}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{NAME}">
  <meta property="og:locale" content="en_IN">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="{SITE}/assets/images/og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{NAME}, {TITLE} in Hyderabad">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="{SITE}/assets/images/og-image.png">
  <link rel="icon" href="/assets/icons/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="/assets/icons/favicon-32.png" sizes="32x32" type="image/png">
  <link rel="apple-touch-icon" href="/assets/icons/apple-touch-icon.png">
  {ld}

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;1,9..144,400;1,9..144,500&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">

  <!-- Set theme + js flag before paint to avoid a flash -->
  <script>
    document.documentElement.className = "js";
    try {{ var t = localStorage.getItem("theme"); if (t) document.documentElement.setAttribute("data-theme", t); }} catch (e) {{}}
  </script>

  <link rel="stylesheet" href="/css/reset.css">
  <link rel="stylesheet" href="/css/variables.css">
  <link rel="stylesheet" href="/css/base.css">
  <link rel="stylesheet" href="/css/layout.css">
  <link rel="stylesheet" href="/css/components/navbar.css">
  <link rel="stylesheet" href="/css/components/hero.css">
  <link rel="stylesheet" href="/css/components/project-card.css">
  <link rel="stylesheet" href="/css/components/contact-form.css">
  <link rel="stylesheet" href="/css/components/footer.css">
  <link rel="stylesheet" href="/css/responsive.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<div class="progress" aria-hidden="true"></div>
"""


def header(active):
    links = [("index", "Home", "/"), ("about", "About", "/about"), ("projects", "Projects", "/projects"), ("contact", "Contact", "/contact")]
    items = "\n      ".join(
        f'<a href="{u}"{" class=\"active\"" if k == active else ""}>{v}</a>' for k, v, u in links
    )
    return f"""
<header class="navbar" id="navbar">
  <div class="container navbar__inner">
    <a class="brand" href="/" aria-label="{NAME} - home">
      <img src="/assets/icons/logo.svg" alt="" width="38" height="38">
      <span>{NAME}</span>
    </a>
    <nav class="nav" id="nav" aria-label="Primary">
      {items}
    </nav>
    <div class="navbar__actions">
      <button class="theme-toggle" type="button" aria-label="Switch to dark theme">
        {icon("moon", "icon-moon")}{icon("sun", "icon-sun")}
      </button>
      <a class="btn btn--primary btn--sm" href="/contact">Let&rsquo;s talk</a>
      <button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav">
        <span></span><span></span><span></span>
      </button>
    </div>
  </div>
</header>
"""


def footer(extra_scripts=""):
    return f"""
<footer class="footer">
  <div class="container">
    <div class="footer__grid">
      <div class="footer__about">
        <a class="brand" href="/">
          <img src="/assets/icons/logo.svg" alt="" width="38" height="38"><span>{NAME}</span>
        </a>
        <p>Junior accountant and MBA graduate (Finance &amp; Marketing), based in Hyderabad.</p>
      </div>
      <div>
        <h4>Pages</h4>
        <ul>
          <li><a href="/">Home</a></li>
          <li><a href="/about">About</a></li>
          <li><a href="/projects">Projects</a></li>
          <li><a href="/contact">Contact</a></li>
        </ul>
      </div>
      <div>
        <h4>Get in touch</h4>
        <ul>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
          <li><span style="color:var(--text-soft);font-size:.95rem">Hyderabad, Telangana</span></li>
        </ul>
      </div>
    </div>
    <div class="footer__bottom">
      <span>&copy; <span id="year">2026</span> {NAME}. All rights reserved.</span>
      <a class="to-top" href="#top">Back to top {icon("up")}</a>
    </div>
  </div>
</footer>

<script src="/js/data/projects.js" defer></script>
<script src="/js/main.js" defer></script>
<script src="/js/animations.js" defer></script>
<script src="/js/theme-toggle.js" defer></script>
{extra_scripts}
</body>
</html>
"""


def cta(title="Let&rsquo;s work together.", text="Open to junior accountant and finance roles in Hyderabad. Send a message and I&rsquo;ll get back to you."):
    return f"""
<section class="section" style="padding-top:0">
  <div class="container">
    <div class="cta reveal">
      <span class="eyebrow">Open to opportunities</span>
      <h2>{title}</h2>
      <p>{text}</p>
      <a class="btn btn--gold" href="/contact">Get in touch {icon("arrow")}</a>
    </div>
  </div>
</section>
"""


def write(name, html):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
        f.write(html)


# ---------------------------------------------------------------- HOME
skills = ["Bookkeeping", "GST", "TDS &amp; TCS", "Bank Reconciliation", "Accounts Payable", "Month-End Close",
          "Trial Balance", "Fixed Assets", "Vendor Management", "Tally Prime", "CBO ERP", "MS Excel"]
marquee = "".join(f'<span class="marquee__item">{s}</span>' for s in skills)

services = [
    ("book", "Bookkeeping &amp; Ledgers",
     "Accurate ledger entries, purchase and sales registers and daily records, kept in Tally and CBO ERP."),
    ("file", "GST, TDS &amp; TCS",
     "Support with statutory compliance, credit and debit notes and tax preparation, so filings stay clean."),
    ("refresh", "Reconciliation &amp; Month-End",
     "Bank reconciliations, trial balance, fixed asset records and month-end closing with basic financial reports."),
    ("users", "Payables &amp; Receivables",
     "Invoice checking and processing, vendor queries and payment status, and follow-up on customer dues."),
]
service_cards = "\n".join(
    f"""      <article class="card reveal" style="--d:{i*0.1}s">
        <span class="card__num">0{i+1}</span>
        <div class="card__icon">{icon(ic)}</div>
        <h3>{t}</h3>
        <p>{d}</p>
      </article>"""
    for i, (ic, t, d) in enumerate(services)
)

index = head(
    f"{NAME} | Junior Accountant in Hyderabad",
    "Portfolio of Sayyed Gous Meera: junior accountant and MBA (Finance & Marketing) graduate in Hyderabad. Bookkeeping, GST, TDS & TCS, bank reconciliation, Tally Prime and month-end reporting.",
    "",
) + header("index") + f"""
<main id="main">

  <section class="hero" id="top">
    <div class="hero__bg" aria-hidden="true"></div>
    <div class="container hero__grid">
      <div class="hero__copy">
        <span class="eyebrow">Junior Accountant &middot; Hyderabad</span>
        <h1 class="hero__title">
          <span class="line"><span style="--i:0">Precision in</span></span>
          <span class="line"><span style="--i:1">every ledger.</span></span>
          <span class="line"><span style="--i:2"><em>Clarity</em> in every</span></span>
          <span class="line"><span style="--i:3">number.</span></span>
        </h1>
        <p class="hero__lead reveal" style="--d:.5s">
          I&rsquo;m <strong>{NAME}</strong>, an MBA graduate in Finance &amp; Marketing. I handle bookkeeping,
          GST and TDS support, reconciliations and month-end reporting for a pharmaceutical company in Hyderabad.
        </p>
        <div class="hero__cta reveal" style="--d:.65s">
          <a class="btn btn--primary" href="/projects">View my work {icon("arrow")}</a>
          <a class="btn btn--ghost" href="/assets/resume/Sayyed-Gous-Meera-Resume.pdf" download>Download r&eacute;sum&eacute; {icon("download")}</a>
        </div>
        <div class="hero__meta reveal" style="--d:.8s">
          <span><b>Tools</b> &nbsp;Tally Prime &middot; CBO ERP &middot; MS Excel</span>
          <span><b>Languages</b> &nbsp;English &middot; Telugu &middot; Hindi</span>
        </div>
      </div>

      <div class="portrait-wrap reveal reveal--right" style="--d:.3s">
        <div class="portrait">
          <div class="portrait__mono" aria-hidden="true">SG</div>
          <!-- Add a professional photo at assets/images/profile.jpg -->
          <img src="/assets/images/profile.jpg" alt="Portrait of {NAME}" onerror="this.remove()">
        </div>
        <div class="badge badge--a"><span class="badge__dot"></span><div><b>Junior Accountant</b><span>Ontop Pharmaceutical</span></div></div>
        <div class="badge badge--b"><div><b>MBA &middot; 81%</b><span>Finance &amp; Marketing</span></div></div>
      </div>
    </div>
    <div class="scroll-hint" aria-hidden="true"></div>
  </section>

  <div class="marquee" aria-hidden="true"><div class="marquee__track">{marquee}</div></div>

  <section class="section">
    <div class="container">
      <div class="stats reveal">
        <div class="stat"><div class="stat__num"><span data-count="1">0</span><span>+</span></div><div class="stat__label">Year in accounts</div></div>
        <div class="stat"><div class="stat__num"><span data-count="81">0</span><span>%</span></div><div class="stat__label">MBA score</div></div>
        <div class="stat"><div class="stat__num"><span data-count="3">0</span></div><div class="stat__label">Accounting systems used</div></div>
        <div class="stat"><div class="stat__num"><span data-count="3">0</span></div><div class="stat__label">Languages spoken</div></div>
      </div>
    </div>
  </section>

  <section class="section section--alt">
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">What I do</span>
        <h2>Day-to-day accounting, done carefully.</h2>
        <p>The core of a finance team&rsquo;s routine work, handled accurately and on time.</p>
      </div>
      <div class="grid grid--4">
{service_cards}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head section-head--row reveal">
        <div>
          <span class="eyebrow">Selected work</span>
          <h2>Projects</h2>
        </div>
        <a class="link-arrow" href="/projects">All projects {icon("arrow")}</a>
      </div>
      <div class="grid grid--2" data-projects="featured"></div>
    </div>
  </section>

{cta()}
</main>
""" + footer()
write("index.html", index)

# ---------------------------------------------------------------- ABOUT
exp = [
    "Maintained ledger entries and financial records in CBO ERP, along with purchase and sales registers.",
    "Processed and verified invoices accurately and on time, and performed bank reconciliations.",
    "Assisted with GST, TDS and TCS, credit and debit notes, and tax preparation.",
    "Monitored daily transactions and cash flow; prepared trial balance and basic financial reports.",
    "Primary contact for vendors on invoicing queries and payment status; followed up on outstanding customer payments.",
    "Supported month-end closing, fixed asset records and standard operating procedures.",
]
exp_li = "\n".join(f"            <li>{x}</li>" for x in exp)

edu = [
    ("2024", "MBA, Finance &amp; Marketing", "A.N.R College (Autonomous), Gudivada &middot; Krishna University", "81%"),
    ("2022", "B.Com (General)", "Vidyanjali Degree College &middot; Krishna University", "67%"),
    ("2019", "Intermediate (CEC)", "Vikas Junior College, Mudinepalli", "62%"),
    ("2017", "SSC", "Z.P.H. Govt. High School, Vinnakota", "65%"),
]
edu_items = "\n".join(
    f"""        <div class="timeline__item reveal" style="--d:{i*0.08}s">
          <div class="timeline__date">{y} &middot; {p}</div>
          <h3 class="timeline__title">{t}</h3>
          <div class="timeline__org">{o}</div>
        </div>"""
    for i, (y, t, o, p) in enumerate(edu)
)


def chips(items):
    return "".join(f'<span class="tag">{i}</span>' for i in items)


about = head(
    f"About {NAME} | Junior Accountant, Hyderabad",
    "Experience, education and skills of Sayyed Gous Meera, junior accountant at Ontop Pharmaceutical in Hyderabad with an MBA in Finance & Marketing.",
    "about",
) + header("about") + f"""
<main id="main">
  <section class="page-hero" id="top">
    <div class="container">
      <span class="eyebrow">About</span>
      <h1>Numbers, handled with care.</h1>
      <p>MBA graduate in Finance &amp; Marketing, now working in accounts at a pharmaceutical company in Hyderabad and building real-world experience in compliance, reconciliation and reporting.</p>
    </div>
  </section>

  <section class="section">
    <div class="container split">
      <div class="reveal">
        <span class="eyebrow">Experience</span>
        <h2 class="mt-2">Where I work now.</h2>
        <p class="mt-3">Over a year in a hands-on accounts role, covering the full cycle from invoice to month-end close.</p>
        <a class="btn btn--ghost mt-4" href="/assets/resume/Sayyed-Gous-Meera-Resume.pdf" download>R&eacute;sum&eacute; (PDF) {icon("download")}</a>
      </div>
      <div class="timeline">
        <div class="timeline__item reveal">
          <div class="timeline__date">July 2025 &ndash; Present</div>
          <h3 class="timeline__title">Junior Accountant</h3>
          <div class="timeline__org">Ontop Pharmaceutical Pvt Ltd &middot; Bollaram, Hyderabad</div>
          <ul class="timeline__list">
{exp_li}
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--alt">
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">Skills</span>
        <h2>Tools and strengths.</h2>
      </div>
      <div class="grid grid--3">
        <div class="card skill-group reveal"><h3>Accounting software</h3><div class="chips">{chips(["Tally Prime", "Tally ERP 9", "CBO ERP"])}</div></div>
        <div class="card skill-group reveal" style="--d:.1s"><h3>Office tools</h3><div class="chips">{chips(["MS Excel", "MS Word", "MS PowerPoint"])}</div></div>
        <div class="card skill-group reveal" style="--d:.2s"><h3>Languages</h3><div class="chips">{chips(["English", "Telugu", "Hindi"])}</div></div>
        <div class="card skill-group reveal" style="grid-column:1/-1"><h3>Accounting practice</h3><div class="chips">{chips(["Bookkeeping", "Accounts Payable", "Invoice Processing", "Bank Reconciliation", "GST", "TDS &amp; TCS", "Tax Preparation", "Trial Balance", "Fixed Assets", "Month-End Closing", "Vendor Communication", "Ledger Maintenance"])}</div></div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container split">
      <div class="reveal">
        <span class="eyebrow">Education</span>
        <h2 class="mt-2">Finance and marketing foundation.</h2>
        <p class="mt-3">Postgraduate studies in Finance &amp; Marketing, with a project on working capital management. Event planning and coordination during school and college built my organisation and communication skills.</p>
      </div>
      <div class="timeline">
{edu_items}
      </div>
    </div>
  </section>

  <section class="section section--alt">
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">Working style</span>
        <h2>How I work.</h2>
      </div>
      <div class="grid grid--4">
        <div class="card reveal"><h3>Quick learner</h3><p>I pick up new systems and processes fast and keep improving.</p></div>
        <div class="card reveal" style="--d:.1s"><h3>Organised</h3><p>Strong at multitasking and keeping records tidy and traceable.</p></div>
        <div class="card reveal" style="--d:.2s"><h3>Problem solver</h3><p>I look for the cause of a mismatch rather than just the fix.</p></div>
        <div class="card reveal" style="--d:.3s"><h3>Dependable</h3><p>Punctual, committed, and accountable for the accuracy of my work.</p></div>
      </div>
    </div>
  </section>

{cta()}
</main>
""" + footer()
write("about.html", about)

# ---------------------------------------------------------------- PROJECTS
projects = head(
    f"Projects | {NAME}, Junior Accountant",
    "Projects by Sayyed Gous Meera, including a working capital management study at Reliance Retail Ltd, Vijayawada.",
    "projects",
) + header("projects") + f"""
<main id="main">
  <section class="page-hero" id="top">
    <div class="container">
      <span class="eyebrow">Projects</span>
      <h1>Selected work.</h1>
      <p>Academic and professional work in finance and accounting.</p>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <article class="card case reveal">
        <div class="project__media"><span class="project__art" aria-hidden="true">WC</span></div>
        <div class="case__body">
          <span class="project__meta">Featured &middot; MBA project</span>
          <h2 style="font-size:var(--fs-700)">Working Capital Management at Reliance Retail Ltd</h2>
          <p>An in-depth study analysing cash flow and working capital practices at Reliance Retail Ltd, Vijayawada: how the business funds its day-to-day operations and where cash is tied up.</p>
          <div class="case__facts">
            <div><b>Company</b><span>Reliance Retail Ltd</span></div>
            <div><b>Location</b><span>Vijayawada</span></div>
            <div><b>Focus</b><span>Cash flow</span></div>
          </div>
          <div class="chips">{chips(["Working Capital", "Cash Flow Analysis", "Financial Analysis"])}</div>
        </div>
      </article>
    </div>
  </section>

  <section class="section section--alt">
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">All projects</span>
        <h2>Portfolio.</h2>
      </div>
      <div class="grid grid--2" data-projects="all"></div>
    </div>
  </section>

{cta("Want to see more?", "Detailed findings and sample work are available on request.")}
</main>
""" + footer()
write("projects.html", projects)

# ---------------------------------------------------------------- CONTACT
contact = head(
    f"Contact {NAME} | Junior Accountant, Hyderabad",
    "Contact Sayyed Gous Meera, junior accountant in Hyderabad, for accounting, bookkeeping and finance job opportunities.",
    "contact",
) + header("contact") + f"""
<main id="main">
  <section class="page-hero" id="top">
    <div class="container">
      <span class="eyebrow">Contact</span>
      <h1>Let&rsquo;s talk.</h1>
      <p>Hiring for an accounts or finance role, or have a question? I&rsquo;d be glad to hear from you.</p>
    </div>
  </section>

  <section class="section">
    <div class="container split">
      <div class="contact-list reveal">
        <a class="contact-item" href="mailto:{EMAIL}">
          <span class="contact-item__icon">{icon("mail")}</span>
          <div><small>Email</small><span>{EMAIL}</span></div>
        </a>
        <a class="contact-item" href="tel:{PHONE_TEL}">
          <span class="contact-item__icon">{icon("phone")}</span>
          <div><small>Phone</small><span>{PHONE_DISPLAY}</span></div>
        </a>
        <div class="contact-item">
          <span class="contact-item__icon">{icon("pin")}</span>
          <div><small>Location</small><span>Hyderabad, Telangana, India</span></div>
        </div>
      </div>

      <form class="form reveal" id="contactForm" novalidate style="--d:.15s">
        <div class="form__row">
          <div class="field">
            <label for="name">Name</label>
            <input id="name" name="name" type="text" autocomplete="name" placeholder="Your name">
            <span class="field__error" role="alert"></span>
          </div>
          <div class="field">
            <label for="email">Email</label>
            <input id="email" name="email" type="email" autocomplete="email" placeholder="you@company.com">
            <span class="field__error" role="alert"></span>
          </div>
        </div>
        <div class="field">
          <label for="subject">Subject <span style="font-weight:500;color:var(--text-soft)">(optional)</span></label>
          <input id="subject" name="subject" type="text" placeholder="Job opportunity">
          <span class="field__error"></span>
        </div>
        <div class="field">
          <label for="message">Message</label>
          <textarea id="message" name="message" placeholder="Tell me a little about the role or question."></textarea>
          <span class="field__error" role="alert"></span>
        </div>
        <button class="btn btn--primary" type="submit">Send message {icon("arrow")}</button>
        <p class="form__note">This opens your email app with the message ready to send.</p>
        <div class="form__success" role="status">Thanks! Your email app should open with the message ready to send.</div>
      </form>
    </div>
  </section>
</main>
""" + footer('<script src="/js/form-validation.js" defer></script>')
write("contact.html", contact)

# ---------------------------------------------------------------- 404
notfound = head("Page not found | " + NAME, "This page could not be found.", "404", noindex=True) + header("") + f"""
<main id="main">
  <section class="page-hero" id="top" style="min-height:80svh;display:flex;align-items:center">
    <div class="container">
      <span class="eyebrow">Error 404</span>
      <h1>This entry doesn&rsquo;t balance.</h1>
      <p>The page you&rsquo;re looking for doesn&rsquo;t exist or has moved.</p>
      <a class="btn btn--primary mt-4" href="/">Back to home {icon("arrow")}</a>
    </div>
  </section>
</main>
""" + footer()
write("404.html", notfound)

# ---------------------------------------------------------------- misc files
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
urls = "".join(f"  <url><loc>{SITE}/{p}</loc><lastmod>{TODAY}</lastmod></url>\n" for p in ["", "about", "projects", "contact"])
write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
write("vercel.json", """{
  "cleanUrls": true,
  "trailingSlash": false,
  "headers": [
    {
      "source": "/assets/(.*)",
      "headers": [{ "key": "Cache-Control", "value": "public, max-age=31536000, immutable" }]
    },
    {
      "source": "/(css|js)/(.*)",
      "headers": [{ "key": "Cache-Control", "value": "public, max-age=86400, must-revalidate" }]
    },
    {
      "source": "/(.*)",
      "headers": [
        { "key": "X-Content-Type-Options", "value": "nosniff" },
        { "key": "Referrer-Policy", "value": "strict-origin-when-cross-origin" },
        { "key": "X-Frame-Options", "value": "SAMEORIGIN" }
      ]
    }
  ]
}
""")
write(".gitignore", ".DS_Store\nThumbs.db\nnode_modules/\n.vercel\n*.log\n")
write("README.md", f"""# {NAME} | Portfolio

Static multi-page portfolio (HTML, CSS, vanilla JS). `build.py` only generates the pages; Vercel needs no build step.

## Before launch checklist
- [ ] Add a professional photo: `assets/images/profile.jpg` (portrait, about 800x1000)
- [ ] Add a clean r&eacute;sum&eacute; PDF (no home address / DOB): `assets/resume/Sayyed-Gous-Meera-Resume.pdf`
- [ ] Add `assets/images/og-image.png` (1200x630) for link previews
- [ ] If you add a custom domain, change `SITE` at the top of `build.py` and run `python build.py`
- [ ] Add project cover images in `assets/images/projects/` and reference them in `js/data/projects.js`
- [ ] Add LinkedIn link (footer + contact page) once available

## Edit content
- Projects: `js/data/projects.js`
- Colours / fonts / spacing: `css/variables.css`
- Dark mode palette: `[data-theme="dark"]` block in `css/variables.css`

## Run locally
Paths are root-relative (`/css/...`, `/about`), so do not double-click the HTML files. Run `npx serve .` in this folder (it supports clean URLs) and open the address it prints.

## Rebuild pages
`python build.py` regenerates the HTML, `sitemap.xml`, `robots.txt`, `vercel.json` and this README. Edit text and SEO in `build.py`, not in the HTML files.

## Deploy
Drag the folder to Netlify, or push to GitHub and import into Vercel / GitHub Pages.
""")
print("built")
