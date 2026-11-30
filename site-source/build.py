"""Build the versioned static pages served by GitHub Pages."""
import json
import re
from html import escape
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

from content import CO_FIRST_AUTHORS, CORRESPONDING_AUTHORS, EMAIL, PROFILES, PUBLICATIONS, RESEARCH, TALKS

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
      <figcaption>{link(source, caption)} · {link("https://creativecommons.org/licenses/by/4.0/", "CC BY 4.0")}</figcaption>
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
    authors = escape(p["authors"]).replace(NAME, f"<strong>{NAME}</strong>")
    return f'''<li class="publication" id="{key}" data-publication-type="{p["type"]}">
      <div class="pub-meta"><span class="pub-venue">{venue}</span>{category}</div>
      <div><h2>{link(paper_link(p), p["title"])}</h2>
      <p class="authors">{authors}</p><p>{escape(p["summary"])}</p>
      <div class="text-links">{link(paper_link(p), "Preprint" if p["type"] == "Preprint" else "DOI")}</div></div>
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
        <figcaption><span>αβ-tubulin lattice</span><span>Structural illustration</span></figcaption>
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
        if p.get("video"):
            sections.append(cofactor_movie())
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


def cofactor_movie():
    return '''<figure class="cofactor-movie" aria-labelledby="movie-title">
      <h3 id="movie-title">The tubulin cofactor cycle</h3>
      <video controls playsinline preload="none" poster="/site-assets/research/cofactor-movie-poster.webp"
             aria-label="Animation of the tubulin cofactor cycle, presented at twice the original speed">
        <source src="/site-assets/research/tubulin-cofactor-cycle-2x.mp4" type="video/mp4">
      </video>
      <figcaption>
        Taheri et al., <a href="https://doi.org/10.1126/sciadv.aee2303">Science Advances</a>,
        Movie S1. This version runs at 2× the original speed.
        <a href="https://creativecommons.org/licenses/by-nc/4.0/">CC BY-NC 4.0</a>.
      </figcaption>
    </figure>'''


def talk_list(heading="h2", compact=False):
    items = []
    for talk in TALKS:
        anchor = talk["id"]
        title = escape(talk["title"])
        if compact:
            title = link("/talks/#" + anchor, talk["title"])
        links = "".join(link(url, label) for label, url in talk["links"])
        detail = "" if compact else f'<p>{escape(talk["summary"])}</p><div class="text-links">{links}</div>'
        items.append(f'''<li class="timeline-item" id="{anchor}">
        <div class="talk-meta"><time datetime="{talk["date"]}">{talk["display_date"]}</time>
        <span class="category">{talk["type"]}</span></div>
        <div><{heading}>{title}</{heading}><p class="talk-event">{escape(talk["event"])}</p>{detail}</div>
        </li>''')
    return "".join(items)


def talks():
    return intro("", "Talks &amp; posters", "Presentations on tubulin assembly, microtubule regulation, and motor transport.") + (
        f'<ul class="wrap body-width timeline section-end">{talk_list()}</ul>'
    )


def annotated_byline(key):
    names = re.split(r", (?:and )?| and ", PUBLICATIONS[key]["authors"])
    shared = CO_FIRST_AUTHORS.get(key, ())
    corresponding = CORRESPONDING_AUTHORS[key]
    assert set(corresponding) <= set(names), key
    assert all(0 <= position < len(names) for position in shared), key
    authors = []
    for position, name in enumerate(names):
        roles = []
        if position in shared:
            roles.append(("†", "Co-first author"))
        elif not shared and position == 0:
            roles.append(("1", "First author"))
        if name in corresponding:
            roles.append(("*", "Corresponding author"))
        markers = "".join(f'<span aria-label="{role}" title="{role}">{symbol}</span>' for symbol, role in roles)
        label = f"<strong>{escape(name)}</strong>" if name == NAME else escape(name)
        authors.append(label + (f'<span class="author-marks">{markers}</span>' if markers else ""))
    return ", ".join(authors)


def cv():
    selected = "".join(
        f'<li>{link(paper_link(p), p["title"])} <span class="muted">· {p["venue"]}, {p["year"]}</span><p class="cv-byline">{annotated_byline(key)}</p></li>'
        for key, p in PUBLICATIONS.items()
    )
    return intro("", "Curriculum vitae", "Aryan Taheri · PhD candidate in Molecular and Cell Biology, UC Berkeley",
                 '<div class="cv-actions"><a class="button primary" href="/site-assets/Aryan_Taheri_CV.pdf">Original CV (PDF)</a>'
                 '<button class="button secondary print-button" type="button" data-print hidden>Print / Save as PDF</button></div>') + f'''
    <div class="wrap body-width cv section-end">
      <section><h2>Education</h2><dl>
        <dt>University of California, Berkeley</dt><dd>PhD candidate, Molecular and Cell Biology · 2022–present</dd>
        <dd>Graduate research with Eva Nogales and Ahmet Yildiz</dd>
        <dt>University of California, Davis</dt><dd>BSc, Molecular and Cellular Biology · 2017–2020</dd>
      </dl></section>
      <section><h2>Research experience</h2><dl>
        <dt>Graduate Student Researcher · UC Berkeley · 2022–present</dt><dd>Structural and biochemical studies of how microtubule-associated proteins read tubulin modifications, regulate motors, and affect microtubule dynamics.</dd>
        <dt>Undergraduate Researcher and Junior Specialist · Al-Bassam Lab, UC Davis · 2019–2022</dt><dd>Cryo-EM and biochemical reconstitution of tubulin biogenesis, the plant Augmin complex, and kinesin-2 activation.</dd>
      </dl></section>
      <section><h2>Honors and awards</h2><ul>
        <li>NSF Graduate Research Fellowship · 2022</li>
        <li>Department Citation, Molecular and Cellular Biology · 2020</li>
        <li>College of Biological Sciences Distinguished Scholar Award · 2020</li>
        <li>Ronald and Lydia Baskin Research Award · 2020</li>
      </ul></section>
      <section><h2>Teaching</h2><dl><dt>Graduate Student Instructor, BIO 1A · UC Berkeley</dt><dd>Fall 2023 and Summer 2025</dd></dl></section>
      <section><h2>Selected publications</h2><div>
        <p class="author-legend">¹ First author · † Co-first author (equal contribution) · * Corresponding author</p>
        <ul class="cv-publications">{selected}</ul>{link("/publications/", "Publication details", "quiet-link")}
      </div></section>
      <section><h2>Presentations</h2><ul class="timeline">{talk_list("h3", compact=True)}</ul></section>
      <section><h2>Mentorship</h2><p>Mentored student researchers at UC Berkeley and UC Davis.</p></section>
      <section><h2>Technical skills</h2><dl>
        <dt>Structural biology</dt><dd>Single-particle cryo-EM, cryo-ET, microtubule image processing, and atomic model building and refinement.</dd>
        <dt>Biochemistry and microscopy</dt><dd>Protein purification and complex assembly, single-molecule TIRF and wide-field microscopy, and reconstituted microtubule dynamics, motility, binding, and damage assays.</dd>
        <dt>Software</dt><dd>RELION, cryoSPARC, ImageJ/Fiji, Coot, ISOLDE, and Phenix.</dd>
      </dl></section>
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
