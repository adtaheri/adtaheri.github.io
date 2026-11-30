"""Build the versioned static pages served by GitHub Pages."""
import json
from html import escape
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

from content import EMAIL, PROFILES, PUBLICATIONS, RESEARCH, SCHOLAR, TALKS

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = "https://aryan-taheri.com"
NAV = {"Home": "/", "Research": "/portfolio/", "Publications": "/publications/", "Talks": "/talks/", "CV": "/cv/"}
NAME = "Aryan Taheri"


def link(url, label, css=""):
    return f'<a class="{css}" href="{escape(url, quote=True)}">{escape(label)}</a>'


def profile_links(names):
    return "".join(link(PROFILES[name], name) for name in names)


def figure(project):
    caption, source = project["credit"]
    return f'''<figure class="research-figure">
      <img src="/site-assets/{project["image"]}" alt="{escape(project["alt"])}" loading="lazy" decoding="async">
      <figcaption>{link(source, caption)}</figcaption>
    </figure>'''


def page(title, route, description, body, *, noindex=False):
    full_title = f"{NAME} | Microtubule Structural Biology" if route == "/" else f"{title} | {NAME}"
    current = ' aria-current="page"'
    navigation = "\n".join(
        f'<a href="{url}"{current if url == route else ""}>{label}</a>'
        for label, url in NAV.items() if label != "Home"
    )
    brand_current = ' aria-current="page"' if route == "/" else ""
    metadata = '<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{DOMAIN}{route}">'
    schema = json.dumps({
        "@context": "https://schema.org", "@type": "Person", "name": NAME, "url": DOMAIN,
        "image": DOMAIN + "/site-assets/aryan-taheri.webp", "jobTitle": "PhD Candidate",
        "affiliation": {"@type": "CollegeOrUniversity", "name": "University of California, Berkeley"},
        "sameAs": [PROFILES[k] for k in ("ORCID", "Google Scholar", "GitHub", "LinkedIn")],
    }, ensure_ascii=False)
    person_schema = f'<script type="application/ld+json">{schema}</script>' if route == "/" else ""
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="theme-color" content="#f7f5ee">
  <title>{escape(full_title)}</title>
  <meta name="description" content="{escape(description, quote=True)}">
  {metadata}
  <meta property="og:type" content="website">
  <meta property="og:title" content="{escape(full_title, quote=True)}">
  <meta property="og:description" content="{escape(description, quote=True)}">
  <meta property="og:url" content="{DOMAIN}{route}">
  <meta property="og:image" content="{DOMAIN}/site-assets/social-card.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/site-assets/favicon.png" type="image/png">
  <link rel="stylesheet" href="/site-assets/site.css">
  <script src="/site-assets/site.js" defer></script>
{person_schema}
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="/"{brand_current}><span class="brand-mark" aria-hidden="true">AT</span><span>{NAME}</span></a>
      <nav aria-label="Main navigation">{navigation}</nav>
      <a class="header-contact" href="mailto:{EMAIL}">Email</a>
    </div>
  </header>
  <main id="main">{body}</main>
  <footer class="site-footer">
    <div class="wrap footer-inner">
      <div><p class="footer-name">{NAME}</p><p>Structural biology · UC Berkeley</p></div>
      <div class="footer-links">{profile_links(("Google Scholar", "ORCID", "GitHub", "LinkedIn", "Bluesky", "X"))}</div>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
    </div>
  </footer>
</body>
</html>
'''


def intro(label, heading, description, actions=""):
    kicker = f'<p class="eyebrow">{label}</p>' if label else ""
    return f'''<header class="page-intro wrap">
      {kicker}<h1>{heading}</h1><p class="lede">{description}</p>{actions}
    </header>'''


def paper_link(paper):
    return f'https://doi.org/{paper["doi"]}'


def pub_row(key, compact=False):
    p = PUBLICATIONS[key]
    venue = f'{p["venue"]} · {p["year"]}'
    category = f'<span class="category">{p["type"]}</span>' if p["type"] != "Article" else ""
    if compact:
        return f'''<li class="pub-brief"><span class="pub-venue">{venue}</span>
          <h3>{link(paper_link(p), p["title"])}</h3>{category}</li>'''
    data = "".join(link(url, label) for label, url in p["data"].items())
    authors = escape(p["authors"]).replace(NAME, f"<strong>{NAME}</strong>")
    return f'''<li class="publication" id="{key}" data-publication-type="{p["type"]}">
      <div class="pub-meta"><span class="pub-venue">{venue}</span>{category}</div>
      <div><h2>{link(paper_link(p), p["title"])}</h2>
      <p class="authors">{authors}</p><p>{escape(p["summary"])}</p>
      <div class="text-links">{link(paper_link(p), "Preprint" if p["type"] == "Preprint" else "DOI")}{data}</div></div>
    </li>'''


def home():
    cards = "".join(f'''<article class="theme">
      <p class="eyebrow">{p["area"]}</p>
      <h3>{link("/portfolio/#" + p["id"], p["title"])}</h3>
      <p>{p["intro"]}</p>
    </article>''' for p in RESEARCH)
    recent = "".join(pub_row(key, compact=True) for key in ("map9", "kif21b", "cycle"))
    return f'''
    <section class="hero wrap" aria-labelledby="home-title">
      <div class="hero-copy">
        <p class="eyebrow hero-role"><span></span> Structural biologist · UC Berkeley</p>
        <h1 id="home-title">The molecular life<br class="hero-break"> of <em>microtubules.</em></h1>
        <p class="lede">I’m Aryan Taheri, a PhD candidate studying how cells build, remodel, and use their microtubule networks.</p>
        <div class="hero-actions">
          {link("/portfolio/", "Explore research", "button primary")}
          {link("/publications/", "View publications", "button secondary")}
        </div>
      </div>
      <figure class="hero-visual">
        <img src="/site-assets/microtubule.webp" width="1220" height="1300"
             alt="Oblique view into a hollow microtubule built from alternating α- and β-tubulin subunits" fetchpriority="high">
        <figcaption><span>αβ-tubulin lattice</span>{link("https://www.rcsb.org/structure/6DPU", "Based on PDB 6DPU")}</figcaption>
      </figure>
    </section>
    <section class="theme-band">
      <div class="wrap">
        <div class="section-heading"><h2>Research</h2>{link("/portfolio/", "All research", "quiet-link")}</div>
        <div class="theme-grid">{cards}</div>
      </div>
    </section>
    <section class="wrap home-work">
      <div class="selected-work">
        <div class="section-heading"><h2>Selected publications</h2>{link("/publications/", "All publications", "quiet-link")}</div>
        <ul class="pub-list">{recent}</ul>
      </div>
      <aside class="profile-card">
        <img src="/site-assets/aryan-taheri.webp" width="700" height="875" loading="lazy" decoding="async" alt="Portrait of Aryan Taheri">
        <div><h2>{NAME}</h2><p>PhD candidate in the Nogales and Yildiz labs at UC Berkeley. NSF Graduate Research Fellow.</p>
          <div class="text-links">{link("/cv/", "CV")}{link("mailto:" + EMAIL, "Get in touch")}</div>
        </div>
      </aside>
    </section>'''


def research():
    sections = []
    for p in RESEARCH:
        sources = "".join(f'<li>{link("/publications/#" + key, PUBLICATIONS[key]["title"])}</li>' for key in p["papers"])
        if "talk" in p:
            label, url = p["talk"]
            sources += f'<li>{link(url, label)}</li>'
        sections.append(f'''<article class="project" id="{p["id"]}">
          {figure(p)}
          <div><p class="eyebrow">{p["area"]}</p><h2>{p["title"]}</h2>
          <p>{p["intro"]}</p><p>{p["detail"]}</p>
          <ul class="project-links">{sources}</ul></div>
        </article>''')
    return (
        intro("", "Research", "I combine cryo-electron microscopy, biochemistry, and single-molecule assays to understand microtubules, from the assembly of individual tubulin dimers to the movement of motors along the lattice.")
        + f'<div class="wrap projects">{"".join(sections)}</div>'
    )


def publications():
    filters = "".join(
        f'<button type="button" data-filter="{kind}" aria-pressed="{str(kind == "All").lower()}">{label}</button>'
        for kind, label in (("All", "All"), ("Article", "Articles"), ("Preprint", "Preprints"), ("Commentary", "Commentary"))
    )
    return (
        intro("", "Publications", "Research articles, preprints, and commentary on tubulin, microtubules, and molecular motors.",
              f'<div class="text-links">{profile_links(("Google Scholar", "ORCID"))}</div>')
        + f'''<div class="wrap body-width section-end">
          <div class="publication-controls" data-publication-filter hidden>
            <div class="filters" role="group" aria-label="Filter by publication type">{filters}</div>
            <p class="result-count" data-publication-count role="status">{len(PUBLICATIONS)} publications</p>
          </div>
          <ol class="pub-list">{"".join(pub_row(key) for key in PUBLICATIONS)}</ol>
        </div>'''
    )


def talk_list(heading="h2"):
    return "".join(
        f'''<li class="timeline-item">
        <time datetime="{date}">{readable}</time><div><{heading}>{title}</{heading}><p>{venue}</p>
        {link(url, "Event program", "quiet-link") if url else ""}</div>
        </li>'''
        for readable, date, title, venue, url in TALKS
    )


def talks():
    return intro("", "Talks", "Selected seminars and conference presentations.") + (
        f'<ul class="wrap body-width timeline section-end">{talk_list()}</ul>'
    )


def cv():
    selected = "".join(
        f'<li>{link(paper_link(p), p["title"])} <span class="muted">· {p["venue"]}, {p["year"]}</span></li>'
        for p in PUBLICATIONS.values()
    )
    return intro("", "Curriculum vitae", "Aryan Taheri · PhD candidate in Molecular and Cell Biology, UC Berkeley",
                 '<button class="button secondary print-button" type="button" data-print hidden>Print / Save as PDF</button>') + f'''
    <div class="wrap body-width cv section-end">
      <section><h2>Education</h2><dl>
        <dt>University of California, Berkeley</dt><dd>PhD candidate, Molecular and Cell Biology · 2022–present</dd>
        <dd>Graduate research with Eva Nogales and Ahmet Yildiz</dd>
        <dt>University of California, Davis</dt><dd>BSc, Biochemistry and Molecular Biology · 2020</dd>
      </dl></section>
      <section><h2>Research experience</h2><dl>
        <dt>Graduate researcher · UC Berkeley</dt><dd>Microtubule regulation, tubulin modifications, and kinesin–microtubule interactions</dd>
        <dt>Junior Specialist · Al-Bassam Lab, UC Davis</dt><dd>Tubulin biogenesis and structural biochemistry</dd>
      </dl></section>
      <section><h2>Fellowship</h2><p>National Science Foundation Graduate Research Fellowship</p></section>
      <section><h2>Teaching</h2><dl><dt>BIO 1A discussion instructor · UC Berkeley</dt><dd>Fall 2023 and Summer 2025</dd></dl></section>
      <section><h2>Selected publications</h2><ul>{selected}</ul>{link("/publications/", "Publication details", "quiet-link")}</section>
      <section><h2>Presentations</h2><ul class="timeline">{talk_list("h3")}</ul></section>
      <section><h2>Methods</h2><p>Single-particle cryo-EM, cryo-electron tomography, protein purification, reconstituted microtubule dynamics, and single-molecule TIRF microscopy.</p></section>
    </div>'''


def write(path, text):
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


def redirect(path, target):
    destination = escape(target, quote=True)
    write(path, f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Page moved</title>
<meta http-equiv="refresh" content="0; url={destination}"><meta name="robots" content="noindex">
<link rel="canonical" href="{DOMAIN}{destination}"></head>
<body><p>This page has moved. <a href="{destination}">Continue to the new page</a>.</p></body></html>
''')


if __name__ == "__main__":
    renderers = [
        ("Home", "index.html", "Aryan Taheri is a structural biologist at UC Berkeley studying tubulin, microtubule regulation, and intracellular transport.", home),
        ("Research", "portfolio/index.html", "Research on tubulin biogenesis, the tubulin code, and how microtubules regulate molecular motors.", research),
        ("Publications", "publications/index.html", "Selected peer-reviewed articles, preprints, and commentary by Aryan Taheri.", publications),
        ("Talks", "talks/index.html", "Selected invited seminars and conference talks by Aryan Taheri.", talks),
        ("CV", "cv/index.html", "Academic CV for Aryan Taheri, PhD candidate and NSF Graduate Research Fellow at UC Berkeley.", cv),
    ]
    for title, path, description, render in renderers:
        write(path, page(title, NAV[title], description, render()))
    for path, target in {"about/index.html": "/", "about.html": "/", "research/index.html": "/portfolio/", "cv-json/index.html": "/cv/"}.items():
        redirect(path, target)
    write("404.html", page("Page not found", "/404.html", "The requested page could not be found.",
                          intro("", "Page not found", "The page may have moved.", link("/", "Back to home", "button primary")), noindex=True))
    urls = "".join(f"  <url><loc>{xml_escape(DOMAIN + route)}</loc></url>\n" for route in NAV.values())
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
