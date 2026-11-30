# Aryan Taheri | Academic website

Static site for [aryan-taheri.com](https://aryan-taheri.com/), served from the repository root through GitHub Pages.

## Edit and preview

- Edit the publication list, research summaries, talk listings, and profile links in `site-source/content.py`.
- Edit page structure and CV content in `site-source/build.py`.
- Edit styles and small browser interactions in `site-assets/`.

Use Python 3.10 or later. No package installation is required.

```sh
python3 site-source/build.py
python3 -m http.server 8000
```

Open http://localhost:8000 and commit the edited source alongside the regenerated HTML and sitemap. The committed static files are ready to host. GitHub Pages can serve them from the root of the publishing branch, with `CNAME` retaining the custom domain and `.nojekyll` enabling direct static hosting.

The original `/portfolio/`, `/publications/`, `/talks/`, and `/cv/` URLs are the main pages. `/research/` and the legacy About and CV JSON paths redirect to their current pages.

## Visual credits

- The homepage microtubule is an illustrative assembly of α- and β-tubulin surfaces from PDB 6DPU. It extends the deposited model for display.
- The microtubule lattice and cofactor images are surface renderings of selected chains from PDB 6DPU and PDB 9EDT.
- The headshot was supplied in the existing repository. DM Sans and Instrument Serif are distributed under the SIL Open Font License. The licenses accompany the typefaces in `site-assets/`.
- The Research page animation is adapted from Taheri et al., Science Advances, Movie S1 (2× playback speed), [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
- The smaller MAP9 image on the Research page is cropped from [Cetin and Taheri et al., Nature Chemical Biology, Fig. 2a](https://www.nature.com/articles/s41589-026-02403-x/figures/2).

### Featured paper images

- MAP9: cropped [Figure 6a](https://www.nature.com/articles/s41589-026-02403-x/figures/6) from Cetin, Taheri et al., *Nature Chemical Biology* (2026).
- Tubulin cofactor cycle: cropped still from Movie S1 in [Taheri et al., *Science Advances* (2026)](https://doi.org/10.1126/sciadv.aee2303), [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
- KIF21B: figure detail from [Taheri et al., bioRxiv (2026)](https://doi.org/10.64898/2026.07.29.741364).
- Tubulin biogenesis: cropped [Figure 2](https://www.nature.com/articles/s41467-025-68142-0/figures/2) from Taheri et al., *Nature Communications* (2025), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Plant Augmin: cropped [Figure 2E](https://www.nature.com/articles/s41467-025-66332-4/figures/2) from Ashaduzzaman, Taheri et al., *Nature Communications* (2025), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
