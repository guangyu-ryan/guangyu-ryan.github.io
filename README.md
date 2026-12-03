# Guangyu Gao's academic website

Personal academic website: https://guangyu-ryan.github.io/

A responsive, dependency-free static site hosted by GitHub Pages. The website
uses local styles, JavaScript, and existing research assets. No external fonts,
analytics, package installation, or server is required. Main content remains
readable with JavaScript disabled.

## Update content

- Publications: edit `data/publications.json`. Each record contains `title`,
  `authors`, `venue`, `year` and a `links` array.
- Biography, research, honors, courses, projects: edit `tools/build_site.py`.
- Homepage featured works: edit `home()` in `tools/build_site.py`. The current
  homepage deliberately contains only a short biography and four recent works.
- Appearance: edit `assets/site.css`.
- Search, menu and citation-copy interactions: edit `assets/site.js`.

Regenerate the HTML after content updates:

```sh
python3 tools/build_site.py
```

Commit the source and generated HTML together. GitHub Pages serves the root
HTML directly; no custom build workflow is needed.

## Main pages

| URL | Content |
| --- | --- |
| `index.html` | Short biography and four recent representative papers with figures |
| `ABOUT.html` | Background, research interests, honors and contact information |
| `PUBLICATIONS.html` | Publication archive with text and year filters, book |
| `PROJECT.html` | Featured project and research repositories |
| `CoMBO.html` | CVPR 2025 project, results, code and BibTeX |
| `RESEARCH_PLAN.html` | Research opportunities and historical seminar records |
| `TEACHING.html` | Course descriptions and resources; hidden from main navigation |

The historical `PixelProjects/CoMBO/CoMBO.html` URL redirects to `CoMBO.html`.
Existing assets, PDFs and older course resource pages are preserved.

Teaching is intentionally omitted from the homepage and navigation while its
information is out of date. To show it later, update `teaching()` and add a
Teaching entry to `header()` in `tools/build_site.py`, then regenerate pages.

## Paper figure sources

The homepage uses actual figures from the authors' public project resources.
Clicking a thumbnail opens the original figure at full size.

- FlowSeg: `zkzhang98/FlowSeg_page`, `assets/figure_1_motivation.png`.
- SELF1E: `ANDYZAQ/SELF1E`, `figs/SelfReplication.png`.
- ReBac: coauthor `JianboJiao/jianbojiao.github.io`, `img/rebac.png`.
- CoMBO: the existing local figure `template/pc/skin/images/start.png`.

These are source figures, not synthetic research diagrams. Publication metadata
is retained from the original website; the redesign does not silently change
author attribution or publication claims.

Publication search also accepts URLs such as `PUBLICATIONS.html?q=segmentation`
and `PUBLICATIONS.html?year=2026`. The archive is rendered as static HTML, so it
is available without JavaScript; filtering is an optional enhancement.

## Checks

```sh
python3 tools/check_site.py
node --check assets/site.js
```

## Recovery

All source changes are recorded in Git. To restore the previous website, revert
the redesign commit through GitHub or Git and allow GitHub Pages to redeploy.
