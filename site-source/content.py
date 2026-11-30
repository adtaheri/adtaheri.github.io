EMAIL = "aryan_taheri@berkeley.edu"
SCHOLAR = "https://scholar.google.com/citations?user=5-dakVAAAAAJ&hl=en"
PROFILES = {
    "Google Scholar": SCHOLAR,
    "ORCID": "https://orcid.org/0000-0001-8050-8709",
    "GitHub": "https://github.com/adtaheri",
    "LinkedIn": "https://www.linkedin.com/in/aryandtaheri/",
    "Bluesky": "https://bsky.app/profile/aryantaheri.bsky.social",
    "X": "https://x.com/aryandtaheri",
}

PUBLICATIONS = {
    "map9": {
        "title": "Structure and mechanism of microtubule stabilization and motor regulation by MAP9",
        "authors": "Burak Cetin, Aryan Taheri, Mert Golcuk, Brigette Y. Monroy, Jonathan Fernandes, Kassandra M. Ori-McKenney, Mert Gur, Eva Nogales, and Ahmet Yildiz",
        "venue": "Nature Chemical Biology", "year": 2026, "type": "Article",
        "doi": "10.1038/s41589-026-02403-x",
        "summary": "MAP9 bridges neighboring protofilaments and changes which motors can move along the microtubule lattice.",
    },
    "kif21b": {
        "title": "Microtubule Engagement by the WD40-Containing Tail of Kinesin-4 KIF21B",
        "authors": "Aryan Taheri, Benjamin LaFrance, Julia Peukes, Ankit Rai, Anna Akhmanova, and Eva Nogales",
        "venue": "bioRxiv", "year": 2026, "type": "Preprint",
        "doi": "10.64898/2026.07.29.741364",
        "summary": "Cryo-EM and cryo-ET show how a kinesin tail engages successive tubulin dimers and adopts different configurations on the lattice.",
    },
    "cycle": {
        "title": "A unified mechanism for tubulin cofactors catalyzing α/β-tubulin biogenesis and degradation",
        "authors": "Aryan Taheri, Md Ashaduzzaman, Vishv Gill, Julian A. Eskin, and Jawdat Al-Bassam",
        "venue": "Science Advances", "year": 2026, "type": "Article",
        "doi": "10.1126/sciadv.aee2303",
        "summary": "Structures of human tubulin cofactors capture multiple states along a cycle of tubulin assembly and disassembly.",
    },
    "dynein-numa": {
        "title": "Activation and regulation of the dynein–dynactin–NuMA complex",
        "authors": "Merve Aslan, Ennio A. d’Amico, Nathan H. Cho, Aryan Taheri, Juan M. Perez-Bertoldi, Yuanchang Zhao, Xinyue Zhong, Madeline Blaauw, Andrew P. Carter, Sophie Dumont, and Ahmet Yildiz",
        "venue": "Nature Chemical Biology", "year": 2026, "type": "Article",
        "doi": "10.1038/s41589-026-02156-7",
        "summary": "Biochemical reconstitution and structural analysis explain how NuMA activates dynein–dynactin and how this activity is regulated.",
    },
    "paclitaxel": {
        "title": "Resolving paclitaxel efficacy",
        "authors": "Jawdat Al-Bassam and Aryan Taheri",
        "venue": "Nature Chemical Biology", "year": 2026, "type": "Commentary",
        "doi": "10.1038/s41589-026-02208-y",
        "summary": "A News & Views article on how a cancer-associated β3-tubulin mutation changes microtubule stabilization by paclitaxel.",
    },
    "biogenesis": {
        "title": "Cryo-EM structures of the tubulin cofactors reveal the molecular basis of alpha/beta-tubulin biogenesis",
        "authors": "Aryan Taheri, Zhaoqian Wang, Bharti Singal, Fei Guo, and Jawdat Al-Bassam",
        "venue": "Nature Communications", "year": 2026, "type": "Article",
        "doi": "10.1038/s41467-025-68142-0",
        "summary": "A series of cryo-EM structures shows how tubulin cofactors and Arl2 engage the αβ-tubulin heterodimer.",
    },
    "numa-spindle": {
        "title": "NuMA mechanically reinforces the spindle independently of its partner dynein",
        "authors": "Nathan H. Cho, Merve Aslan, Aryan Taheri, Ahmet Yildiz, and Sophie Dumont",
        "venue": "Current Biology", "year": 2025, "type": "Article",
        "doi": "10.1016/j.cub.2025.07.028",
        "summary": "NuMA reinforces the spindle through a structural role that can be separated from its partnership with dynein.",
    },
    "augmin": {
        "title": "Cryo-EM structures of plant Augmin reveal coiled-coil assembly, antiparallel dimerization, and NEDD1 binding",
        "authors": "Md Ashaduzzaman, Aryan Taheri, Yuh-Ru Julie Lee, Yuqi Tang, Shubham Mittal, Fei Guo, Faruck Morcos, Stephen D. Fried, Bo Liu, and Jawdat Al-Bassam",
        "venue": "Nature Communications", "year": 2025, "type": "Article",
        "doi": "10.1038/s41467-025-66332-4",
        "summary": "Cryo-EM reveals how the plant Augmin complex assembles and engages the microtubule nucleation factor NEDD1.",
    },
}

RESEARCH = [
    {
        "id": "tubulin-biogenesis", "area": "Tubulin biogenesis", "title": "How cells assemble tubulin",
        "intro": "Microtubules are built from αβ-tubulin dimers. I use cryo-EM and biochemistry to study how tubulin cofactors assemble and disassemble those building blocks.",
        "detail": "Our structures capture αβ-tubulin inside a complex of TBCD, TBCE, and the GTPase Arl2. Structures along the cofactor cycle show how additional factors act on the interface between the two tubulin subunits.",
        "image": "research/tubulin-cofactor-cycle.gif", "alt": "Animation of tubulin assembly and disassembly by tubulin cofactors",
        "still": "research/cofactor-movie-poster.webp",
        "credit": ("Tubulin cofactor cycle · Taheri et al., Science Advances", "https://doi.org/10.1126/sciadv.aee2303"),
        "papers": ["biogenesis", "cycle"],
        "related_heading": "Tubulin cofactor related research",
        "related_research": (
            ("Seong et al. (Science, 2025)", "https://doi.org/10.1126/science.ady2708",
             "used cryo-EM to examine how human tubulin-specific chaperones assemble and disassemble αβ-tubulin heterodimers."),
        ),
    },
    {
        "id": "tubulin-code", "area": "Microtubule regulation", "title": "How proteins read the tubulin code",
        "intro": "Chemical modifications change the surface of a microtubule. I study how EML proteins recognize these changes and how that recognition affects microtubule dynamics.",
        "detail": "My doctoral work combines cryo-EM and reconstituted microtubule dynamics to ask how EML proteins recognize the α-tubulin tail and distinguish between lattice states.",
        "papers": [], "talk": ("Cell Bio 2025 talk summary", "/talks/#ascb-2025"),
    },
    {
        "id": "intracellular-transport", "area": "Intracellular transport", "title": "How microtubules regulate their motors",
        "intro": "Microtubules are tracks for kinesin and dynein. I study how proteins on the lattice shape motor movement and how kinesin tails engage the track.",
        "sections": [
            {
                "id": "kif21b-research",
                "title": "KIF21B",
                "detail": "Our cryo-EM and cryo-ET studies show how the KIF21B tail anchors to tubulin and how the full-length motor can engage neighboring microtubules.",
                "image": "research/kif21b-figure-clean.webp",
                "alt": "Cryo-EM views of the KIF21B tail bound along a microtubule protofilament",
                "credit": ("KIF21B tail on the microtubule · Taheri et al., bioRxiv", "https://doi.org/10.64898/2026.07.29.741364"),
                "papers": ["kif21b"],
            },
            {
                "id": "map9-research",
                "title": "MAP9",
                "detail": "Our MAP9 work connects its binding across adjacent protofilaments to selective regulation of kinesin motility.",
                "image": "research/map9-repeat-architecture-clean.webp",
                "alt": "Five MAP9 repeats bridge neighboring microtubule protofilaments",
                "credit": ("MAP9 on the microtubule · Cetin and Taheri et al., Nature Chemical Biology", "https://doi.org/10.1038/s41589-026-02403-x"),
                "papers": ["map9"],
                "related_heading": "MAP9 related research",
                "related_research": (
                    ("Haixia Zhou and colleagues (Science)", "https://doi.org/10.1126/science.aei5957",
                     "used our MAP9 structure to help identify MAP9 on the B-tubule at the transition zone of human airway cilia."),
                    ("Bin Cai and colleagues (bioRxiv preprint)", "https://www.biorxiv.org/content/10.64898/2026.06.11.731632v1",
                     "identified MAP9 in bovine tracheal cilia and proposed that it could help regulate transport through the transition zone."),
                ),
            },
        ],
    },
]

TALKS = [
    {
        "id": "sfsu-2026", "date": "2026-09-03", "display_date": "September 3, 2026",
        "title": "High-resolution visualization of the microtubule life cycle",
        "event": "San Francisco State University · Department of Biology",
        "type": "Invited seminar",
        "summary": "A look at three stages of the microtubule life cycle: how tubulin cofactors assemble the αβ dimer, how EML proteins read tubulin modifications, and how lattice-bound MAPs influence motor traffic.",
        "links": [("Explore the research", "/portfolio/")],
    },
    {
        "id": "bps-2026", "date": "2026", "display_date": "2026",
        "title": "Structural basis of tubulin PTM recognition by EML family proteins",
        "event": "Biophysical Society Annual Meeting", "type": "Oral presentation",
        "summary": "How do microtubule-associated proteins distinguish tyrosinated from detyrosinated tubulin? This talk connects cryo-EM structures of EML–tubulin complexes with biochemical and single-molecule experiments on microtubule dynamics.",
        "links": [("Related research", "/portfolio/#tubulin-code")],
    },
    {
        "id": "ascb-2025", "date": "2025", "display_date": "2025",
        "title": "Structural basis of tubulin PTM recognition by EML family proteins",
        "event": "Cell Bio 2025 · ASCB | EMBO", "type": "Oral presentation",
        "summary": "This talk examines how EML family proteins read a modification at the end of the α-tubulin tail, and what that recognition means for the behavior of the microtubule lattice.",
        "links": [("Related research", "/portfolio/#tubulin-code")],
    },
    {
        "id": "ascb-2024", "date": "2024", "display_date": "2024",
        "title": "Mechanism of microtubule stabilization and motor regulation by MAP9",
        "event": "Cell Bio 2024 · ASCB | EMBO", "type": "Oral presentation",
        "summary": "MAP9 bridges protofilaments and changes motor access to the lattice. Cryo-EM and single-molecule assays connect that binding mode to stabilization and selective regulation of transport.",
        "links": [("Read the MAP9 paper", "https://doi.org/10.1038/s41589-026-02403-x")],
    },
    {
        "id": "grc-2024", "date": "2024", "display_date": "2024",
        "title": "Mechanism of microtubule stabilization and motor regulation by MAP9",
        "event": "Microtubule Motors Gordon Research Conference", "type": "Poster",
        "summary": "This poster traces how MAP9 contacts several neighboring protofilaments and relates that architecture to differences in kinesin motility.",
        "links": [("Read the MAP9 paper", "https://doi.org/10.1038/s41589-026-02403-x")],
    },
]

# Positions in the version-of-record byline (or the current preprint byline).
# Keys omitted from CO_FIRST_AUTHORS have one first author, listed first.
CO_FIRST_AUTHORS = {
    "map9": (0, 1),
    "dynein-numa": (0, 1, 2),
    "augmin": (0, 1),
}

CORRESPONDING_AUTHORS = {
    "map9": ("Eva Nogales", "Ahmet Yildiz"),
    "kif21b": ("Eva Nogales",),
    "cycle": ("Jawdat Al-Bassam",),
    "dynein-numa": ("Andrew P. Carter", "Sophie Dumont", "Ahmet Yildiz"),
    "paclitaxel": ("Jawdat Al-Bassam",),
    "biogenesis": ("Jawdat Al-Bassam",),
    "numa-spindle": ("Nathan H. Cho", "Sophie Dumont"),
    "augmin": ("Md Ashaduzzaman", "Jawdat Al-Bassam"),
}

NEWS = [
    {
        "id": "map9-news-and-views",
        "date": "2026-11-27",
        "topic": "MAP9",
        "kind": "News & Views",
        "outlet": "Nature Chemical Biology",
        "title": "MAPing the motor track",
        "url": "https://www.nature.com/articles/s41589-026-02392-x",
        "summary": "Jingyi Luo and Shih-Chieh Ti discuss how MAP9 stabilizes microtubules and allows some motors to travel along the lattice while restricting others.",
        "papers": ["map9"],
        "more": [
            ("JoVE Visualize · MAP9 visual summary", "https://visualize.jove.com/43104117-structure-and-mechanism-of-microtubule-stabilization-and-motor-regulation-by-map9"),
        ],
    },
    {
        "id": "kif21b-roundup",
        "date": "2026-07",
        "topic": "KIF21B",
        "kind": "Publication roundup",
        "outlet": "SBGrid Consortium",
        "title": "KIF21B tail study in SBGrid’s July research roundup",
        "url": "https://sbgrid.org/about/publications/2026/07/",
        "summary": "SBGrid’s member publication roundup lists our preprint on how the KIF21B tail attaches to the microtubule lattice.",
        "papers": ["kif21b"],
        "more": [
            ("JoVE Visualize · KIF21B visual summary", "https://visualize.jove.com/42619876-microtubule-engagement-by-the-wd40-containing-tail-of-kinesin-4-kif21b"),
        ],
    },
    {
        "id": "tubulin-cofactor-coverage",
        "date": "2026-05-08",
        "topic": "Tubulin cofactors",
        "kind": "University feature",
        "outlet": "UC Davis",
        "title": "Children with Rare, Debilitating Brain Diseases Suffer From Mutations in a Little-Known Protein Complex",
        "url": "https://www.ucdavis.edu/news/children-rare-debilitating-brain-diseases-suffer-mutations-little-known-protein-complex",
        "summary": "Douglas Fox covers both cofactor studies and explains how the structures can help researchers investigate chaperone tubulinopathies.",
        "papers": ["biogenesis", "cycle"],
        "more": [
            ("UC Davis College of Biological Sciences", "https://biology.ucdavis.edu/news/children-rare-debilitating-brain-diseases-suffer-mutations-little-known-protein-complex"),
            ("UC Davis Molecular and Cellular Biology", "https://www.mcb.ucdavis.edu/news/children-rare-debilitating-brain-diseases-suffer-mutations-little-known-protein-complex"),
            ("UC Davis Health", "https://health.ucdavis.edu/awards/about/uncovering-the-root-cause-of-some-severe-brain-diseases-in-children/2026/05"),
            ("EurekAlert! · Story", "https://www.eurekalert.org/news-releases/1127119"),
            ("EurekAlert! · Video", "https://www.eurekalert.org/multimedia/1129353"),
            ("Medical Xpress", "https://medicalxpress.com/news/2026-05-children-rare-debilitating-brain-diseases.html"),
            ("Scientific Frontline", "https://www.sflorg.com/2026/05/mbio05102601.html"),
        ],
    },
    {
        "id": "tubulin-cofactor-cycle",
        "date": "2026-05-08",
        "topic": "Tubulin cofactors",
        "kind": "Lab announcement",
        "outlet": "Al-Bassam Lab",
        "title": "How tubulin cofactors assemble and disassemble αβ-tubulin",
        "url": "https://microtubule.ucdavis.edu/news/unified-mechanism-tubulin-cofactors-catalyzing-ab-tubulin-biogenesis-and-degradation",
        "summary": "The lab explains the assembly and disassembly mechanism reported in Science Advances.",
        "papers": ["cycle"],
        "more": [
            ("JoVE Visualize · Cofactor cycle visual summary", "https://visualize.jove.com/42102195-a-unified-mechanism-for-tubulin-cofactors-catalyzing-%CE%B1%CE%B2-tubulin-biogenesis-and-degradation"),
        ],
    },
    {
        "id": "plant-augmin-coverage",
        "date": "2026-03-05",
        "topic": "Plant Augmin",
        "kind": "University feature",
        "outlet": "UC Davis",
        "title": "Plant Cell Structure Could Hold Key to Cancer Therapies and Improved Crops",
        "url": "https://www.ucdavis.edu/news/plant-cell-structure-could-hold-key-cancer-therapies-and-improved-crops",
        "summary": "Douglas Fox covers the cryo-EM structure of plant Augmin and how the complex helps nucleate new microtubules from existing ones.",
        "papers": ["augmin"],
        "more": [
            ("UC Davis College of Biological Sciences", "https://biology.ucdavis.edu/news/plant-cell-structure-could-hold-key-cancer-therapies-and-improved-crops"),
            ("UC Davis Molecular and Cellular Biology", "https://www.mcb.ucdavis.edu/news/plant-cell-structure-could-hold-key-cancer-therapies-and-improved-crops"),
            ("UC Davis College Highlights · 2026 annual report", "https://biology.ucdavis.edu/news-events/annual-report/2026"),
            ("EurekAlert!", "https://www.eurekalert.org/news-releases/1118998"),
            ("Phys.org", "https://phys.org/news/2026-03-cell-key-cancer-therapies-crops.html"),
            ("BrightSurf", "https://www.brightsurf.com/news/8Y4RX3OL/plant-cell-structure-could-hold-key-to-cancer-therapies-and-improved-crops.html"),
        ],
    },
    {
        "id": "tubulin-cofactor-structures",
        "date": "2025-12-27",
        "topic": "Tubulin cofactors",
        "kind": "Lab announcement",
        "outlet": "Al-Bassam Lab",
        "title": "Cryo-EM structures of the tubulin cofactors",
        "url": "https://microtubule.ucdavis.edu/news/cryo-em-structures-tubulin-cofactors-reveal-molecular-basis-alphabeta-tubulin-biogenesis",
        "summary": "The lab describes the cofactor cage and its role in αβ-tubulin assembly, reported in Nature Communications.",
        "papers": ["biogenesis"],
        "more": [
            ("JoVE Visualize · Tubulin biogenesis visual summary", "https://visualize.jove.com/41461644-cryo-em-structures-of-the-tubulin-cofactors-reveal-the-molecular-basis-of-alphabeta-tubulin-biogenesis"),
        ],
    },
    {
        "id": "plant-augmin-structures",
        "date": "2025-12-12",
        "topic": "Plant Augmin",
        "kind": "Lab announcement",
        "outlet": "Al-Bassam Lab",
        "title": "Cryo-EM structures of plant Augmin",
        "url": "https://microtubule.ucdavis.edu/news/cryo-em-structures-plant-augmin-reveal-coiled-coil-assembly-antiparallel-dimerization-and",
        "summary": "The lab introduces the plant Augmin structure and explains how it engages NEDD1.",
        "papers": ["augmin"],
        "more": [
            ("JoVE Visualize · Plant Augmin preprint visual summary", "https://visualize.jove.com/40034650-cryo-em-structures-of-the-plant-augmin-reveal-its-intertwined-coiled-coil-assembly-antiparallel-dimerization-and-nedd1-binding-mechanisms"),
        ],
    },
]
