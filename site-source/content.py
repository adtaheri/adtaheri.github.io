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
        "data": {"PDB 9ZP7": "https://www.rcsb.org/structure/9ZP7", "EMD-74518": "https://www.ebi.ac.uk/emdb/EMD-74518", "EMD-74517": "https://www.ebi.ac.uk/emdb/EMD-74517"},
    },
    "kif21b": {
        "title": "Microtubule Engagement by the WD40-Containing Tail of Kinesin-4 KIF21B",
        "authors": "Aryan Taheri, Benjamin LaFrance, Julia Peukes, Ankit Rai, Anna Akhmanova, and Eva Nogales",
        "venue": "bioRxiv", "year": 2026, "type": "Preprint",
        "doi": "10.64898/2026.07.29.741364",
        "summary": "Cryo-EM and cryo-ET show how a kinesin tail engages successive tubulin dimers and adopts different configurations on the lattice.",
        "data": {},
    },
    "cycle": {
        "title": "A unified mechanism for tubulin cofactors catalyzing α/β-tubulin biogenesis and degradation",
        "authors": "Aryan Taheri, Md Ashaduzzaman, Vishv Gill, Julian A. Eskin, and Jawdat Al-Bassam",
        "venue": "Science Advances", "year": 2026, "type": "Article",
        "doi": "10.1126/sciadv.aee2303",
        "summary": "Structures of human tubulin cofactors capture multiple states along a cycle of tubulin assembly and disassembly.",
        "data": {"PDB 9ZNV": "https://www.rcsb.org/structure/9ZNV", "EMD-74458": "https://www.ebi.ac.uk/emdb/EMD-74458"},
    },
    "paclitaxel": {
        "title": "Resolving paclitaxel efficacy",
        "authors": "Jawdat Al-Bassam and Aryan Taheri",
        "venue": "Nature Chemical Biology", "year": 2026, "type": "Commentary",
        "doi": "10.1038/s41589-026-02208-y",
        "summary": "A News & Views article on how a cancer-associated β3-tubulin mutation changes microtubule stabilization by paclitaxel.",
        "data": {},
    },
    "biogenesis": {
        "title": "Cryo-EM structures of the tubulin cofactors reveal the molecular basis of alpha/beta-tubulin biogenesis",
        "authors": "Aryan Taheri, Zhoaqian Wang, Bharti Singal, Fei Guo, and Jawdat Al-Bassam",
        "venue": "Nature Communications", "year": 2026, "type": "Article",
        "doi": "10.1038/s41467-025-68142-0",
        "summary": "A series of cryo-EM structures shows how tubulin cofactors and Arl2 engage the αβ-tubulin heterodimer.",
        "data": {"PDB 9EDT": "https://www.rcsb.org/structure/9EDT", "EMD-47949": "https://www.ebi.ac.uk/emdb/EMD-47949"},
    },
}

RESEARCH = [
    {
        "id": "tubulin-biogenesis", "area": "Tubulin biogenesis", "title": "How cells assemble tubulin",
        "intro": "Microtubules are built from αβ-tubulin dimers. I use cryo-EM and biochemistry to study how tubulin cofactors assemble and disassemble those building blocks.",
        "detail": "Our structures capture αβ-tubulin inside a complex of TBCD, TBCE, and the GTPase Arl2. Structures along the cofactor cycle show how additional factors act on the interface between the two tubulin subunits.",
        "image": "tubulin-cofactors.webp", "alt": "Surface rendering of a tubulin heterodimer and its bound cofactors, with chains colored separately",
        "credit": ("Tubulin cofactor complex · PDB 9EDT", "https://www.rcsb.org/structure/9EDT"),
        "papers": ["biogenesis", "cycle"],
    },
    {
        "id": "tubulin-code", "area": "Microtubule regulation", "title": "How proteins read the tubulin code",
        "intro": "Chemical modifications change the surface of a microtubule. I study how EML proteins recognize these changes and how that recognition affects microtubule dynamics.",
        "detail": "My doctoral work combines cryo-EM and reconstituted microtubule dynamics to ask how EML proteins recognize the α-tubulin tail and distinguish between lattice states.",
        "image": "microtubule-lattice.webp", "alt": "A close surface view of three neighboring protofilaments in a microtubule lattice",
        "credit": ("Microtubule lattice · PDB 6DPU", "https://www.rcsb.org/structure/6DPU"),
        "papers": [], "talk": ("Cell Bio 2025 presentation", "https://www.ascb.org/cellbio2025/program/schedule/"),
    },
    {
        "id": "intracellular-transport", "area": "Intracellular transport", "title": "How microtubules regulate their motors",
        "intro": "Microtubules are tracks for kinesin and dynein. I study how proteins on the lattice shape motor movement and how kinesin tails engage the track.",
        "detail": "Our MAP9 work connects a binding mode that spans adjacent protofilaments to selective regulation of kinesin motility. Our KIF21B work uses cryo-EM and cryo-ET to visualize how a kinesin tail anchors to tubulin and how the full-length motor can engage neighboring microtubules.",
        "image": "microtubule.webp", "alt": "Model of the tubular microtubule wall assembled from alternating colored tubulin subunits",
        "credit": ("Illustrative assembly based on PDB 6DPU", "https://www.rcsb.org/structure/6DPU"),
        "papers": ["map9", "kif21b"],
    },
]

TALKS = [
    ("September 3, 2026", "2026-09-03", "High-resolution visualization of the microtubule life cycle",
     "Invited seminar · San Francisco State University, Department of Biology",
     "https://biology.sfsu.edu/fall-2026-biology-870-department-seminar"),
    ("2025", "2025", "Structural Basis of Tubulin Post Translational Modification Recognition by EML Proteins",
     "Oral presentation · Cell Bio 2025, ASCB | EMBO",
     "https://www.ascb.org/cellbio2025/program/schedule/"),
    ("2024", "2024", "Cell Bio 2024",
     "Oral presentation · ASCB | EMBO", None),
]
