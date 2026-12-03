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
  homepage contains a short biography, a brief recruitment note, and seven
  representative works. Featured papers are matched by title, so adding new
  publication records does not silently change the homepage selection.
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
| `index.html` | Biography, research focus, recruitment and seven illustrated works |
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
- PRFormer: coauthor `JianboJiao/jianbojiao.github.io`, `img/prformer.png`.
- GF-SAM: the same coauthor site, `img/neurips24_bridge.png`.
- CoinSeg: the same coauthor site, `img/iccv23coinseg.png`.

These are source figures, not synthetic research diagrams. Publication metadata
is retained from the original website; the redesign does not silently change
author attribution or publication claims.

## Profile information

The BIT faculty profile was checked on 2026-12-03:
https://cs.bit.edu.cn/szdw/jsml/bssds/609571a0ed5d4c1ebb0808a0bd7c46b8.htm

Relevant updates include PhD supervision, the IBM visiting appointment, selected
funding, professional service, teaching awards, and contact details. Paper author
lists remain based on the publication records rather than being overwritten
from the Chinese profile. Recruitment uses the owner's latest instructions:
about one PhD student and three to four master's students annually.

The publication archive is one continuous list in descending date order.
Individual venue details retain their years; optional search and year filters
remain available. The corresponding-author legend stays visible after filtering.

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
