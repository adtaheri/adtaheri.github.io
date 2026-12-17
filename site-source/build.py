"""Build the versioned static pages served by GitHub Pages."""
import json
import re
from datetime import date
from hashlib import sha256
from html import escape
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

from content import CO_FIRST_AUTHORS, CORRESPONDING_AUTHORS, EMAIL, FEATURED_PAPERS, NEWS, PROFILES, PUBLICATIONS, RESEARCH, TALKS

ROOT = Path(__file__).resolve().parents[1]
STYLE_VERSION = sha256((ROOT / "site-assets/site.css").read_bytes()).hexdigest()[:12]
SCRIPT_VERSION = sha256((ROOT / "site-assets/site.js").read_bytes()).hexdigest()[:12]
DOMAIN = "https://aryan-taheri.com"
NAV = {"Home": "/", "Research": "/portfolio/", "Publications": "/publications/", "Talks": "/talks/", "News": "/news/", "About": "/about/", "CV": "/cv/"}
NAME = "Aryan Taheri"
AUTHOR_LEGEND = '<p class="author-legend">† Co-first author (equal contribution) · * Corresponding author</p>'


def link(url, label, css=""):
    return f'<a class="{css}" href="{escape(url, quote=True)}">{escape(label)}</a>'


def profile_links(names):
    return "".join(link(PROFILES[name], name) for name in names)


def figure(project):
    caption, source = project["credit"]
    image = f'<img src="/site-assets/{project["image"]}" alt="{escape(project["alt"])}" loading="lazy" decoding="async">'
    if "still" in project:
        image = f'''<picture>
        <source media="(prefers-reduced-motion: reduce)" srcset="/site-assets/{project["still"]}">
        {image}
      </picture>'''
    if project["id"] == "map9-research":
        image += """<picture class="map9-loop">
          <source media="(prefers-reduced-motion: reduce)" srcset="/site-assets/map9-still.webp">
          <img loading="lazy" width="384" height="288" alt="Rotating microtubule with five MAP9 repeats in blue" src="/site-assets/map9.gif">
        </picture>"""
    credit = link(source, caption)
    if project.get("still"):
        paper = PUBLICATIONS["biogenesis"]
        credit += " &amp; " + link(paper_link(paper), f'Taheri et al. ({paper["venue"]}, {paper["year"]})')
    return f'<figure class="research-figure">{image}<figcaption>{credit}</figcaption></figure>'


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
  <link rel="icon" href="/site-assets/microtubule-full-rim-curls.png" type="image/png" sizes="360x360">
  <link rel="stylesheet" href="/site-assets/site.css?v={STYLE_VERSION}">
  <script src="/site-assets/site.js?v={SCRIPT_VERSION}" defer></script>
{person_schema}
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="/"{brand_current}><img class="brand-mark" src="/site-assets/microtubule-full-rim-curls.png" alt="" width="35" height="35"><span>{NAME}</span></a>
      <nav aria-label="Main navigation">{navigation}</nav>
      <a class="header-contact" href="mailto:{EMAIL}">Email</a>
    </div>
  </header>
  <main id="main">{body}</main>
  <dialog aria-label="Figure viewer"><div class="view-tools"><button type="button" class="magnify" aria-pressed="false">Zoom in</button><button type="button" class="dismiss">Close ×</button></div><div class="viewport" tabindex="0"><img alt=""></div><p></p></dialog>
  <footer class="site-footer">
    <div class="wrap footer-inner">
      <div><p class="footer-name">{NAME}</p><p>Structural biology · UC Berkeley</p></div>
      <div class="footer-links">{profile_links(("Google Scholar", "ORCID", "LinkedIn", "Bluesky", "X"))}</div>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
    </div>
  </footer>
</body>
</html>
'''


def intro(label, heading, description, actions=""):
    kicker = f'<p class="eyebrow">{label}</p>' if label else ""
    art = {
        "Research": ("kif-morph.webp", "KIF21B-tilted.webp"),
        "Publications": ("tbc-morph.webp", "TBC-dimer.webp"),
        "Research highlights &amp; coverage": ("MAP9.webp", "MAP9.webp"),
        "Talks &amp; posters": ("lattice.webp", "lattice-still.webp"),
        "Curriculum vitae": ("augmin.webp", "augmin-still.webp"),
    }.get(heading)
    illustration = ""
    if art:
        motion, still = art
        illustration = f'<picture><source media="(prefers-reduced-motion: reduce)" srcset="/site-assets/{still}"><img class="chapter" src="/site-assets/{motion}" alt=""></picture>'
    return f'''<header class="page-intro wrap">{illustration}
      {kicker}<h1>{heading}</h1><p class="lede">{description}</p>{actions}
    </header>'''


def paper_link(paper):
    return f'https://doi.org/{paper["doi"]}'


PAPER_IMAGES = {
    **{item["paper"]: item["image"] for item in FEATURED_PAPERS},
    "dynein-numa": "research/dynein-dynactin-numa-figure-2b.webp",
    "lattice-spacing": "research/lattice-spacing-6c.webp",
    "numa-spindle": "research/numa-spindle.webp",
    "paclitaxel": "research/paclitaxel-fig1.webp",
}


def pub_row(key, compact=False):
    p = PUBLICATIONS[key]
    venue = f'{p["venue"]} · {p["year"]}'
    category = f'<span class="category">{p["type"]}</span>' if p["type"] != "Article" else ""
    if compact:
        return f'''<li class="pub-brief"><span class="pub-venue">{venue}</span>
          <h3>{link(paper_link(p), p["title"])}</h3>{category}</li>'''
    authors = annotated_byline(key)
    names = re.split(r", (?:and )?| and ", p["authors"])
    lead = names.index(NAME) in CO_FIRST_AUTHORS.get(key, (0,))
    thumbnail = ""
    if key in PAPER_IMAGES:
        thumbnail = f'<button class="zoom manuscript" aria-label="Enlarge figure from {escape(p["title"])}"><img class="pub-image" src="/site-assets/{PAPER_IMAGES[key]}" loading="lazy" alt="{escape(p["title"])}"></button>'

    return f'''<li class="publication" id="{key}" data-publication-type="{p["type"]}" data-lead="{str(lead).lower()}">
      <div class="pub-meta">{thumbnail}<span class="pub-venue">{venue}</span>{category}</div>
      <div><h3>{link(paper_link(p), p["title"])}</h3>
      <p class="authors">{authors}</p><p>{escape(p["summary"])}</p></div>
    </li>'''


def home_paper_carousel():
    slides = []
    renders = {
        "map9": ("MAP9", "MAP9 on tubulin"),
        "cycle": ("TBC-beta", "Cofactors bound to beta tubulin"),
        "kif21b": ("KIF21B-tilted", "Tilted KIF21B tail on tubulin"),
        "biogenesis": ("TBC-dimer", "Cofactors around a tubulin dimer"),
    }
    total = len(FEATURED_PAPERS)
    for index, item in enumerate(FEATURED_PAPERS):
        paper = PUBLICATIONS[item["paper"]]
        if item["paper"] in renders:
            name, alt = renders[item["paper"]]
            item = dict(item, image=name + ".webp", alt=alt)
        state = ' data-current' if index == 0 else ' hidden inert'
        image_loading = 'fetchpriority="high"' if index == 0 else 'loading="lazy"'
        slides.append(f'''<div class="paper-slide" data-paper-slide{state} role="group"
             aria-roledescription="slide" aria-label="{index + 1} of {total}">
          <a class="paper-slide-link" href="{paper_link(paper)}" aria-labelledby="featured-paper-{index} featured-citation-{index}"
             aria-describedby="featured-finding-{index}">
            <div class="paper-slide-image">
              <img src="/site-assets/{escape(item["image"], quote=True)}" alt="{escape(item["alt"], quote=True)}" width="1200" height="850" {image_loading}>
            </div>
            <div class="paper-slide-caption">
              <p class="paper-slide-finding" id="featured-finding-{index}">{escape(item["finding"])}</p>
              <p class="paper-slide-citation" id="featured-citation-{index}">{escape(item["citation_authors"])} · {escape(paper["venue"])} · {paper["year"]}</p>
            </div>
            <span class="sr-only" id="featured-paper-{index}" data-paper-title>{escape(paper["title"])}</span>
          </a>
        </div>''')
    dots = "".join(
        f'<button type="button" aria-label="Show {escape(PUBLICATIONS[item["paper"]]["title"], quote=True)}" aria-pressed="{str(i == 0).lower()}"></button>'
        for i, item in enumerate(FEATURED_PAPERS)
    )
    return f'''<section class="paper-carousel" data-paper-carousel aria-label="Featured publications"
             aria-roledescription="carousel">
        <button class="paper-carousel-toggle" type="button" data-paper-toggle hidden>Pause rotation</button>
        <div class="paper-deck" data-paper-deck>{"".join(slides)}</div>
        <div class="paper-dots" hidden>{dots}</div>
      </section>'''


def home():
    labels = [
        ("Soluble αβ-tubulin", "tubulin-biogenesis", 7, 16, 245),
        ("Tubulin cofactors", "tubulin-biogenesis", 7, 758, 240),
        ("KIF21B", "kif21b-research", 180, 275, 105),
        ("KIF21B", "kif21b-research", 756, 12, 105),
        ("MAP9", "map9-research", 881, 292, 115),
        ("KIF1A", "kif1a", 861, 157, 130),
    ]
    layers = ["free", "tbc", "flat", "tilted", "map9", "kif1a"]
    hotspots = "".join(
        f'<a href="/portfolio/#{target}" data-protein="{target}" aria-label="{name}" style="left:{x/10}%;top:{y/8.5:.2f}%;width:{w/10}%"></a>'
        f'<img class="surface" src="/site-assets/mask-{layer}.png" alt="">'
        for (name,target,x,y,w),layer in zip(labels,layers)
    )
    return f'''
    <section class="hero wrap" aria-labelledby="home-title">
      <div class="hero-copy">
        <p class="eyebrow hero-role"><span></span> Aryan Taheri · Structural biologist · UC Berkeley</p>
        <h1 id="home-title">The molecular basis&nbsp;of <em>microtubule</em> regulation</h1>
        <p class="lede">I study how cells build and remodel microtubules, and how molecular motors navigate the tracks they form.</p>
        <p class="approach">I combine cryo-EM, biochemical reconstitution, and single-molecule imaging to connect molecular structure with mechanism.</p>
        <div class="hero-actions">
          {link("/portfolio/", "Explore research", "button primary")}
          {link("/publications/", "View publications", "button secondary")}
        </div>
      </div>
      <figure class="hero-art">
        <div class="molecule-view">
          <button class="zoom" aria-label="Enlarge molecular illustration"><img fetchpriority="high" width="1850" height="1573" src="/site-assets/hero-kif21b.webp" alt="Two MAP9 molecules, flat and tilted KIF21B tails and KIF1A motors on a microtubule beside soluble tubulin and its cofactors"></button>
          {hotspots}
        </div>

      </figure>
    </section>
      <aside class="profile-card wrap">
        <img src="/site-assets/aryan-taheri.webp" width="700" height="875" loading="lazy" decoding="async" alt="Portrait of Aryan Taheri">
        <div><h2>{NAME}</h2><p>PhD candidate in the Nogales and Yildiz labs at UC Berkeley. NSF Graduate Research Fellow.</p>
          <div class="text-links">{link("/about/", "About me")}{link("/cv/", "CV")}{link("mailto:" + EMAIL, "Get in touch")}</div>
        </div>
      </aside>
'''


def cites(p):
 names={'cycle':'Taheri','biogenesis':'Taheri','kif21b':'Taheri','map9':'Cetin & Taheri','lattice-spacing':'Fernandes','dynein-numa':'Aslan, d’Amico, Cho','numa-spindle':'Cho','augmin':'Ashaduzzaman & Taheri'}
 out=''
 for k in p['papers']:
  s=PUBLICATIONS[k]
  out+=f"""<a class="paper" href="{paper_link(s)}" title="{escape(s['title'])}" aria-label="{escape(s['title'])}"><span>{names[k]} et al. · <i>{s['venue']}</i> · {s['year']}</span><b>↗</b></a>"""
 if not out:return '<a class="paper" href="/talks/#ascb-2025">EML recognition of tubulin modifications · Cell Bio 2025 <b>↗</b></a>'
 return '<div class="citations">'+out+'</div>'
def related(p):
 if not p.get('related_research'):return ''
 items=''.join(f'<li><a href="{url}">{name}</a> {desc}</li>' for name,url,desc in p['related_research'])
 return f'<aside class="more"><h4>{escape(p["related_heading"])}</h4><ul>{items}</ul></aside>'
def stage(key,views,legend=''):
 controls='';panels=''
 for i,(title,file,caption,*still) in enumerate(views):
  on=i==0
  controls+=f'<button type="button" aria-pressed="{str(on).lower()}" data-choice="{i}">{title}</button>'
  image=f'<img src="/site-assets/{file}" alt="{escape(caption)}">'
  if still and key in ('tbc','code','kinesin'):
   image=f'<picture><img decoding="async" data-frames="/site-assets/{file}" src="/site-assets/{still[0]}" alt="{escape(caption)}"></picture>'
  elif still:image=f'<picture><source media="(prefers-reduced-motion: reduce)" srcset="/site-assets/{still[0]}">{image}</picture>'
  if key=='map' and i==1:
   panels+=f'<figure data-slide="1" hidden><video controls playsinline muted loop preload="none" poster="/site-assets/map9-poster.webp?v=greek" aria-label="{caption}" src="/site-assets/{file}"></video><figcaption>{caption}</figcaption></figure>'
   continue
  if key=='map' and i==2:
   panels+=f'''<figure data-slide="2" hidden><video controls playsinline muted preload="none" poster="/site-assets/kif1a-start.webp" aria-label="Zoom from MAP9 and KIF1A on the microtubule to the loop 8 interface" src="/site-assets/kif1a-interface.mp4"></video><button class="zoom" aria-label="Enlarge KIF1A interface" hidden>{image}<span aria-hidden="true">⤢</span></button><button type="button" class="replay" hidden>↻ Replay zoom</button><figcaption>{caption}</figcaption></figure>'''
   continue
  if key=='branch' and i==1:
   chains=zip('BCEFGHI',['AUG2','AUG3','AUG5','AUG6','AUG7','AUG8','NEDD1'],'38858a 5573bc a86799 75ac7a 9a83ca b75a47 e9a328'.split())
   caption+=' · <a href="https://www.rcsb.org/structure/9PZM">PDB 9PZM</a><div class="legend">'+''.join(f'<button type="button" data-view="fork-{k}" aria-pressed="false"><i style="background:#{col}"></i>{name}</button>' for k,name,col in chains)+'</div>'
  panels+=f'''<figure data-slide="{i}" {'' if on else 'hidden'}><button class="zoom" aria-label="Enlarge {escape(title)}">{image}<span aria-hidden="true">⤢</span></button><figcaption>{caption}</figcaption></figure>'''
 if len(views)<2:controls=''
 return f'''<div class="exhibit {key}"><div class="canvas">{panels}</div><div class="chooser">{controls}</div>{legend}</div>'''
def legend(data):
 return '<div class="legend">'+''.join(f'<button data-hue="{h}" aria-pressed="false"><i style="background:#{color}"></i>{name}</button>' for name,h,color in data)+'</div>'
def research():
    tub=legend([('α-tubulin','green','73af85'),('β-tubulin','blue','81bedf')])
    tbc=stage('tbc',[('Morph','tbc-morph.webp','Human and yeast cofactor complexes · illustrative morph','aligned-tbcc.webp'),('β capture','aligned-beta.webp','Human TBC-DEG bound to β-tubulin'),('Dimer','aligned-dimer.webp','Yeast TBC-DEG holding an αβ-tubulin dimer'),('TBCC','aligned-tbcc.webp','TBCC engages the yeast cofactor complex')],legend([('TBCD','red','a54c5d'),('TBCE','gold','dfaa41'),('Arl2','teal','399c98'),('TBCC','coral','df806b')]))
    eml=stage('code',[('Lattice','lattice.webp','A section of the GDP microtubule lattice','lattice-still.webp'),('Tyrosinated','tyr.svg','Schematic · tyrosine at the end of the α-tubulin tail'),('Detyrosinated','detyr.svg','Schematic · removing tyrosine exposes glutamate')],tub)
    branch=stage('branch',[('Augmin','augmin.webp','Dimer of the lower region of plant augmin','augmin-still.webp'),('NEDD1 fork','fork-0.webp?v=up','Plant augmin fork bound to the WD domain of NEDD1'),('Binding models','research/augmin-figure-8a-clean.webp','Plant augmin binding models · Ashaduzzaman, Taheri et al., 2025')])
    motors=[
     stage('kinesin',[('Morph','kif-morph.webp','KIF21B tail · interpolated between two cryo-EM structures','KIF21B-flat.webp'),('Flat','KIF21B-flat.webp','Flat conformation of the KIF21B tail'),('Tilted','KIF21B-tilted.webp','Tilted conformation of the KIF21B tail')],legend([('KIF21B','violet','9673b7'),('α-tubulin','green','73af85'),('β-tubulin','blue','81bedf')])),
     stage('map',[('Track','transport.webp','MAP9 and KIF1A · composite model with five repeats per MAP9 molecule'),('Walkthrough','map9-walkthrough.mp4?v=sticks-blue-28s','Five MAP9 repeats span five protofilaments. The final views show R1 and R2 contacting β-tubulin Phe389 and Glu412. R3–R5 are illustrated using R2 geometry.'),('KIF1A interface','loop8.webp','KIF1A loop 8 (gold) and MAP9 R1 (blue)')],legend([('MAP9','navy','284799'),('KIF1A','gold','db9925')])),
     stage('numa',[('NuMA','research/dynein-dynactin-numa-figure-2b.webp','Dynein–dynactin–NuMA · Aslan, d’Amico, Cho et al., 2026')])]
    def chapter(i,title,media,text):
     p=RESEARCH[i]
     return f'''<article class="part p{i}" id="{p['id']}"><div class="wrap spread"><div class="words"><div class="tag">0{i+1} &nbsp; / &nbsp; {p['area']}</div><h2>{title}</h2><div class="story">{text}</div>{cites(p)}</div>{media}</div><div class="wrap">{related(p)}</div></article>'''
    tabs='';panels=''
    studies=list(zip(RESEARCH[2]['sections'],motors,['Kinesin tails','MAPs','Cargo adaptors'],['Microtubule engagement poses of the KIF21B tail','A selective track for motors','Activating dynein at spindle poles'],[
    'The KIF21B tail grips the microtubule through a short linker and a WD40 β-propeller. The propeller can lie flat or tilt away while the linker stays anchored.</p><p>Our cryo-electron tomography shows how full-length KIF21B can engage neighboring microtubules.',
    'Five MAP9 repeats bridge adjacent protofilaments. The resulting track supports movement by the kinesin-3 motor KIF1A while restricting kinesin-1.</p><p>We combined structural work with motility measurements to understand how motors respond differently to the same protein on their track.',
    'I contributed to two studies of how NuMA organizes the mitotic spindle. One showed how NuMA activates dynein–dynactin. The other revealed a separate way that NuMA reinforces spindle poles independently of dynein.']))
    studies.sort(key=lambda study: study[0]['id']!='map9-research')
    for i,(s,view,topic,title,text) in enumerate(studies):
     key=s['id']
     tabs+=f'''<button role="tab" aria-controls="{key}" id="tab{i}" aria-selected="{str(i==0).lower()}" tabindex="{0 if i==0 else -1}">{topic}<span>{s['protein']}</span></button>'''
     panels+=f'''<section role="tabpanel" id="{key}" aria-labelledby="tab{i}" {'' if i==0 else 'hidden'}><div class="spread"><div class="words"><div class="tag">{s['protein']}</div><h3>{title}</h3><div class="story"><p>{text}</p></div>{cites(s)}</div>{view}</div>{related(s)}</section>'''
    nav=''.join(f'<a class="p{i}" href="#{p["id"]}"><span>0{i+1}</span>{name}</a>' for i,(p,name) in enumerate(zip(RESEARCH,['Biogenesis','Dynamics','Transport','Networking'])))
    scenes = """<div class="caption">
      <button type="button" aria-label="Previous view">←</button><button type="button" aria-label="Next view">→</button>
      <span>Microtubule growth</span><button type="button" class="pause" aria-label="Pause molecular motion">Ⅱ</button></div>
      <a class="details" href="#tubulin-code">Explore microtubule dynamics →</a></div>
      <div class="molecular">
        <div><video muted loop playsinline preload="none" poster="/site-assets/life-four-start.webp" src="/site-assets/life-four.mp4?v=tbce-sync" aria-label="Illustrative cycles of TBCD, TBCE and Arl2. Two complexes on the left exchange dimers as TBCC binds and releases. Two on the right release alpha-tubulin and retain beta-tubulin."></video></div>
        <div class="show"><video autoplay muted loop playsinline preload="auto" poster="/site-assets/life-growth.webp" src="/site-assets/life-dynamics.mp4" aria-label="Illustration of microtubule growth, catastrophe, shrinkage and rescue"></video></div>
        <div><video muted loop playsinline preload="none" src="/site-assets/life-transport.mp4" poster="/site-assets/life-traffic.webp" aria-label="KIF1A in gold and MAP9 in blue on the microtubule lattice"></video></div>
        <div><video muted loop playsinline preload="none" src="/site-assets/life-network.mp4" poster="/site-assets/life-network.webp" aria-label="Schematic branch with augmin and NEDD1"></video></div>
      </div>"""
    body=f'''<div class="atlas"><header class="overture"><div class="wrap"><div class="opening"><div class="tag">Research</div><h1>The life cycle of a<br><em>microtubule</em></h1><p>I study how cells assemble tubulin, change the properties of microtubules, and direct traffic along them.</p>{scenes}</div></header>
    <nav aria-label="Research topics" class="index"><div class="wrap">{nav}</div></nav>'''
    body+=chapter(0,'How do cells assemble <em>tubulin?</em>',tbc,'''<p>Every microtubule starts with a pair of proteins. How does a cell bring α- and β-tubulin together, and how does it take them apart again?</p><p>We captured tubulin cofactors at successive stages of this cycle. Our cryo-EM structures show how a cage of cofactors holds β-tubulin and accommodates its α-tubulin partner.</p>''')
    body+=chapter(1,'How do proteins read the <em>tubulin code?</em>',eml,'''<p>Removing a single tyrosine from the tail of α-tubulin changes the signal displayed on a microtubule’s surface.</p><p>I study how EML proteins recognize this signal and distinguish free tubulin from the assembled lattice. By pairing cryo-EM with measurements of growth and shortening, I ask how recognition changes microtubule dynamics.</p>''')
    body+=f'''<article class="part p2" id="intracellular-transport"><div class="wrap"><div class="tag">03 &nbsp; / &nbsp; Intracellular transport</div><h2>How are microtubule motors <em>regulated?</em></h2><div class="switch" role="tablist" aria-label="Motor regulation">{tabs}</div>{panels}</div></article>'''
    body+=chapter(3,'How do microtubules <em>branch?</em>',branch,'''<p>A cell can build a dense network by growing new microtubules from the sides of existing ones. Augmin connects the mother microtubule to the machinery that starts a new branch.</p><p>Our structures reveal how eight plant augmin subunits form a fork, how two complexes pair, and where NEDD1 binds inside the fork.</p>''')
    body+='''<div class="endnote wrap"><a href="/publications/">All publications ↗</a><a href="#main">Back to top ↑</a></div></div>'''
    return body


def publications():
    years = {}
    for key, paper in PUBLICATIONS.items():
        years.setdefault(paper["year"], []).append(pub_row(key))
    archive = "".join(
        f'<section class="pub-year"><h2>{year}</h2><ol class="pub-list">{"".join(years[year])}</ol></section>'
        for year in sorted(years, reverse=True)
    )
    filters = "".join(
        f'<button type="button" data-filter="{kind}" aria-pressed="{str(kind == "All").lower()}">{label}</button>'
        for kind, label in (("All", "All"), ("Article", "Articles"), ("Preprint", "Preprints"), ("Commentary", "Commentary"), ("Lead", "First and co-first author"))
    )
    return (
        intro("", "Publications", "Research articles, preprints, and commentary on tubulin, microtubules, and molecular motors.",
              f'<div class="text-links">{profile_links(("Google Scholar", "ORCID"))}</div>')
        + f'''<div class="wrap body-width section-end">
          <div class="publication-controls" data-publication-filter hidden>
            <div class="filters" role="group" aria-label="Filter publications">{filters}</div>
            <p class="result-count" data-publication-count role="status">{len(PUBLICATIONS)} publications</p>
          </div>
          {AUTHOR_LEGEND}
          {archive}
        </div>'''
    )



def about():
    return f'''<section class="wrap about">
      <img src="/site-assets/aryan-taheri.webp" width="700" height="875" alt="Portrait of Aryan Taheri">
      <div>
        <p class="eyebrow">About</p>
        <h1>Aryan Taheri</h1>
        <p>I’m a PhD candidate in Molecular and Cell Biology at UC Berkeley, where I work with Eva Nogales and Ahmet Yildiz as an NSF Graduate Research Fellow.</p>
        <p>My interest in the cytoskeleton began at UC Davis, where I worked with Jawdat Al-Bassam to understand how cells assemble tubulin, the building block of microtubules.</p>
        <p>At Berkeley, I began asking how proteins change the way microtubules grow and shrink, and how they control the motors that travel along them. I’m particularly interested in how molecular interactions give rise to the organization of the cytoskeleton inside cells.</p>
        <div class="text-links">{link("/portfolio/", "Research")}{link("/cv/", "CV")}{link("mailto:" + EMAIL, "Get in touch")}</div>
      </div>
    </section>
    <section class="wrap lab-stories" aria-label="In the lab">
      <figure><img loading="lazy" width="1280" height="720" src="/site-assets/davis-lab.webp" alt="Jawdat Al-Bassam and Aryan Taheri pipetting together at UC Davis">
        <figcaption><a href="{next(n['url'] for n in NEWS if n['id']=='tubulin-cofactor-coverage')}">Studying tubulin assembly with Jawdat Al-Bassam at UC Davis</a><br>Photo by Joaquin Benitez, UC Davis</figcaption></figure>
      <section class="berkeley-labs" aria-labelledby="lab-life">
        <h2 id="lab-life">Lab life at Berkeley</h2>
        <div class="lab-pair">
          <figure><img loading="lazy" src="/site-assets/nogales-halloween.webp" alt="Members of the Nogales lab in Halloween costumes outdoors at Berkeley">
            <figcaption>Nogales lab Halloween · 2025</figcaption></figure>
          <figure><img loading="lazy" src="/site-assets/yildiz-dinner.webp" alt="The Yildiz lab gathered around a dinner table">
            <figcaption>Yildiz lab dinner · 2026</figcaption></figure>
        </div>
      </section>
      <figure><h2>Inside Cal-Cryo</h2><iframe loading="lazy" title="Aryan Taheri introduces Cal-Cryo" src="https://www.youtube-nocookie.com/embed/tw_7I6tPRuM?start=5" allowfullscreen></iframe>
        <figcaption><a href="https://www.youtube.com/watch?v=tw_7I6tPRuM&amp;t=5s">My introduction to Cal-Cryo at UC Berkeley</a></figcaption></figure>
    </section>'''


def news_entry(item):
    published = item["date"]
    full_date = len(published) == 10
    calendar_date = date.fromisoformat(published if full_date else published + "-01")
    label = f"{calendar_date:%B} {calendar_date.day}" if full_date else f"{calendar_date:%B}"
    more = ""
    if item.get("more"):
        links = " · ".join(link(url, label) for label, url in item["more"])
        more = f'<p class="news-sources">Also covered by {links}</p>'
    research = " · ".join(link("/publications/#" + key, PUBLICATIONS[key]["venue"]) for key in item["papers"])
    image = ""
    if "feature_image" in item:
        image = f'<a class="news-art" href="{item["url"]}" aria-label="{escape(item["title"])}"><img src="/site-assets/{item["feature_image"]}" alt=""></a>'
        label += f", {calendar_date.year}"
    return f'''<li id="{item["id"]}" class="news-item" data-news-topic="{escape(item["topic"], quote=True)}">
      {image}<time datetime="{published}">{label}</time>
      <article>
        <p class="news-meta"><strong>{escape(item["outlet"])}</strong> · {escape(item["kind"])} · {escape(item["topic"])}</p>
        <h3>{link(item["url"], item["title"])}</h3>
        <p>{escape(item["summary"])}</p>
        <p class="news-related">Related work · {research}</p>{more}
      </article>
    </li>'''


def news():
    years = {}
    featured = []
    for item in sorted(NEWS, key=lambda item: item["date"], reverse=True):
        if "feature_image" in item:
            featured.append(news_entry(item))
            continue
        years.setdefault(item["date"][:4], []).append(item)
    sections = []
    year_links = []
    for year, items in years.items():
        year_links.append(f'<li>{link("#year-" + year, year)}</li>')
        sections.append(f'''<section id="year-{year}" class="news-year" aria-labelledby="heading-{year}" data-news-year>
          <h2 id="heading-{year}">{year}</h2>
          <ol class="news-entries" role="list">{"".join(map(news_entry, items))}</ol>
        </section>''')

    topics = "".join(f'<option>{escape(topic)}</option>' for topic in sorted({item["topic"] for item in NEWS}))
    return (intro("", "Research highlights &amp; coverage", "Press coverage, journal commentary, and research announcements.")
            + f'''<div class="wrap body-width section-end">
          <div class="news-toolbar">
            <nav class="news-jump" aria-label="Jump to a year">
              <span>Jump to year</span><ul role="list">{"".join(year_links)}</ul>
            </nav>
            <div class="news-filter" data-news-filter hidden>
              <label for="news-topic">Filter by topic</label>
              <select id="news-topic"><option value="">All topics</option>{topics}</select>
              <span class="news-result-count" role="status" data-news-count></span>
            </div>
          </div>
          <section class="featured-news" data-news-year>
            <h2>Featured coverage</h2>
            <ul class="news-entries" role="list">{"".join(featured)}</ul>
          </section>
          <h2 id="additional-news">Additional coverage</h2>
          {"".join(sections)}
        </div>''')


def talk_list(heading="h2", compact=False):
    items = []
    for talk in TALKS:
        anchor = talk["id"]
        title = escape(talk["title"])
        if compact:
            title = link("/talks/#" + anchor, talk["title"])
        links = "".join(link(url, label) for label, url in talk["links"])
        detail = "" if compact else f'<p>{escape(talk["summary"])}</p><div class="text-links">{links}</div>'
        photos = {"sfsu-2026": ("sfsu","Presenting the microtubule life cycle at San Francisco State University"), "ascb-2024": ("ascb24","Presenting MAP9 at Cell Bio 2024"), "ascb-2025": ("ascb25","Presenting EML structures at Cell Bio 2025")}
        photo = ""
        if not compact and anchor in photos:
            name, description = photos[anchor]
            photo = f'<button type="button" class="zoom talk-photo {name}" aria-label="Enlarge photo: {description}"><img src="/site-assets/{name}.webp" alt="{description}" loading="lazy"></button>'
        items.append(f'''<li class="timeline-item" id="{anchor}">
        <div class="talk-meta"><time datetime="{talk["date"]}">{talk["display_date"]}</time>
        <span class="category">{talk["type"]}</span></div>
        <div><{heading}>{title}</{heading}><p class="talk-event">{escape(talk["event"])}</p>{detail}</div>{photo}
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
                 '<div class="cv-actions"><a class="button primary" href="/site-assets/Aryan_Taheri_CV.pdf">Original CV (PDF)</a></div>') + f'''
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
        {AUTHOR_LEGEND}
        <ul class="cv-publications">{selected}</ul>{link("/publications/", "Publication details", "quiet-link")}
      </div></section>
      <section><h2>Presentations</h2><ul class="timeline">{talk_list("h3", compact=True)}</ul></section>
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
        ("Research", "portfolio/index.html", "Research on tubulin biogenesis, microtubule branching, the tubulin code, and molecular motor regulation.", research),
        ("Publications", "publications/index.html", "Selected peer-reviewed articles, preprints, and commentary by Aryan Taheri.", publications),
        ("Talks", "talks/index.html", "Selected invited seminars and conference talks by Aryan Taheri.", talks),
        ("News", "news/index.html", "Coverage and commentary on research by Aryan Taheri and collaborators.", news),
        ("About", "about/index.html", "Aryan Taheri’s research and training at UC Davis and UC Berkeley.", about),
        ("CV", "cv/index.html", "Academic CV for Aryan Taheri, PhD candidate and NSF Graduate Research Fellow at UC Berkeley.", cv),
    ]
    for title, path, description, render in renderers:
        write(path, page(title, NAV[title], description, render()))
    for path, target in {"about.html": "/about/", "research/index.html": "/portfolio/", "cv-json/index.html": "/cv/"}.items():
        redirect(path, target)
    write("404.html", page("Page not found", "/404.html", "The requested page could not be found.",
                          intro("", "Page not found", "The page may have moved.", link("/", "Back to home", "button primary")), noindex=True))
    urls = "".join(f"  <url><loc>{xml_escape(DOMAIN + route)}</loc></url>\n" for route in NAV.values())
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
