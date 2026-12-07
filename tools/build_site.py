#!/usr/bin/env python3
"""Build the static academic website using only the Python standard library.

Run `python3 tools/build_site.py` from the repository root. Edit publication
records in data/publications.json; edit other page content below. GitHub Pages
serves the generated HTML directly and requires no build action or dependency.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLICATIONS = json.loads((ROOT / 'data/publications.json').read_text(encoding='utf-8'))
E = html.escape
IMAGE = 'template/pc/skin/images/'
EMAIL = 'guangyugao@bit.edu.cn'
FACULTY = 'https://cs.bit.edu.cn/szdw/jsml/bssds/609571a0ed5d4c1ebb0808a0bd7c46b8.htm'
MAIL_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 6 9 7 9-7"/></svg>'


def link(url, label, cls=''):
    return f'<a href="{E(url, quote=True)}"' + (f' class="{cls}"' if cls else '') + f'>{label}</a>'


def header(active='home'):
    entries = [('home', 'index.html', 'Home'),
               ('publications', 'PUBLICATIONS.html', 'Publications'), ('projects', 'PROJECT.html', 'Projects'),
               ('research', 'RESEARCH_PLAN.html', 'Students'), ('about', 'ABOUT.html', 'About')]
    nav = ''.join(f'<a href="{url}"' + (' aria-current="page"' if key == active else '') + f'>{label}</a>' for key, url, label in entries)
    return f'''<a class="skip" href="#main">Skip to content</a>
    <header class="site-header"><div class="wrap header-inner">
      <a class="brand" href="index.html" aria-label="Guangyu Gao — Home">Guangyu Gao</a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-navigation">Menu</button>
      <nav id="main-navigation" class="main-nav" aria-label="Main navigation">{nav}</nav>
    </div></header>'''


def footer():
    return f'''<footer id="contact" class="compact-footer"><div class="wrap"><span>Guangyu Gao · Beijing Institute of Technology</span><div>{link('mailto:' + EMAIL, EMAIL)} &nbsp;·&nbsp; {link('ABOUT.html', 'Contact &amp; background')}</div></div></footer>'''


def page(title, description, body, active='home', path='index.html'):
    canonical = 'https://guangyu-ryan.github.io/' + path
    return f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light"><meta name="theme-color" content="#152b46">
<title>{E(title)} | Guangyu Gao · BIT</title><meta name="description" content="{E(description, quote=True)}">
<meta property="og:title" content="{E(title, quote=True)} | Guangyu Gao">
<meta property="og:description" content="{E(description, quote=True)}"><meta property="og:type" content="website"><meta property="og:url" content="{canonical}">
<meta property="og:image" content="https://guangyu-ryan.github.io/template/pc/skin/images/teacher6.jpg">
<link rel="canonical" href="{canonical}"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/site.css"><script src="assets/site.js" defer></script>
</head><body>{header(active)}<main id="main" class="wrap">{body}</main>{footer()}</body></html>
'''


def venue_tag(p):
    text = p['venue']
    for pattern, label in [('Machine Learning', 'ICML'), ('International Journal of Computer Vision', 'IJCV'),
                           ('Pattern Recognition', 'CVPR'), ('Circuits and Systems', 'TCSVT'),
                           ('Pattern Analysis', 'TPAMI'), ('Neural Information', 'NeurIPS'),
                           ('European Conference', 'ECCV'), ('International Conference on Computer Vision', 'ICCV'),
                           ('Neural Networks and Learning', 'TNNLS'), ('Image Processing', 'TIP'),
                           ('Neural Networks', 'Neural Networks'), ('ICME', 'ICME'),
                           ('Multimedia Modeling', 'MMM'), ('MultiMedia Modeling', 'MMM')]:
        if pattern in text:
            return label
    return 'Publication'


def pub_row(p, archive=False):
    authors = re.sub(r'Guangyu Gao(?:\s*\*)?', lambda m: '<strong>' + m.group(0).replace(' *', '*') + '</strong>', E(p['authors']))
    links = []
    for url in p['links']:
        label = 'Code' if 'github.com/' in url else ('Paper' if url.endswith('.pdf') or 'ieeexplore.ieee.org/' in url or 'doi.org/' in url else 'Project')
        links.append(link(url, label))
    title = link(p['links'][0], E(p['title'])) if p['links'] else E(p['title'])
    attrs = f' data-publication data-year="{p["year"]}"' if archive else ''
    venue = re.sub(r'[（(](?:CCF|SCI|Top 3)[^）)]*[）)]', '', p['venue']).strip()
    return f'''<article class="pub-row"{attrs}><h3 class="pub-title">{title}</h3><p class="pub-authors">{authors}</p><p class="pub-venue">{E(venue)}</p>{'<div class="pub-links">' + ''.join(links) + '</div>' if links else ''}</article>'''

def section_head(title, url='', label=''):
    return f'<div class="section-head"><h2>{title}</h2>{link(url, label) if url else ""}</div>'


def research_items():
    icons = [
        '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h7v7h-7zM17.5 11v3M11 17.5h3"/>',
        '<path d="M4 5h16v11H9l-5 4V5Z"/><path d="M8 9h8M8 12h5"/>',
        '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/><path d="M12 1v4M12 19v4M1 12h4M19 12h4"/>'
    ]
    contents = [
        ('Learning with limited supervision', 'Few-shot, weakly supervised and class-incremental segmentation: learning new visual concepts from limited annotations while retaining prior knowledge.', 'PUBLICATIONS.html?q=segmentation', 'Related publications'),
        ('Multimodal understanding & reasoning', 'Connecting visual evidence with language to support semantic understanding and segmentation, from cross-modal representations to multimodal large models.', 'PUBLICATIONS.html?q=LLM', 'Related publications'),
        ('Embodied intelligence & collaborative perception', 'Perception and multimodal reasoning for embodied agents, including scene understanding from partial observations and collaboration across viewpoints.', 'ABOUT.html#research-interests', 'Research interests')
    ]
    return '<div class="research-grid">' + ''.join(f'<article class="research-item"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true">{icon}</svg><h3>{title}</h3><p>{desc}</p>{link(url, label, "text-link")}</article>' for icon, (title, desc, url, label) in zip(icons, contents)) + '</div>'


def feature():
    return f'''<article class="project-feature"><a href="CoMBO.html" class="project-visual" aria-label="View the CoMBO project"><img src="{IMAGE}start.png" width="834" height="983" loading="lazy" alt="CoMBO: branched learning and distillation reduce conflicting updates for incremental segmentation"></a>
    <div class="project-copy"><span class="project-kicker">CVPR 2025 · Class-incremental segmentation</span><h3>CoMBO</h3><p>Conflict Mitigation via Branched Optimization for Class Incremental Segmentation</p><p>A branched approach that coordinates learning new categories with preserving old knowledge, for both semantic and panoptic segmentation.</p><div class="actions">{link('CoMBO.html', 'Project page', 'button primary')}{link('https://github.com/KaiXu47/CoMBO', 'Code', 'button')}{link('CVPR2025_CISS.pdf', 'Paper', 'button')}</div></div></article>'''


def selected_work(p, image, summary, links):
    authors = re.sub(r'Guangyu Gao(?:\s*\*)?', lambda m: '<strong>' + m.group(0) + '</strong>', E(p['authors']))
    name = Path(image).stem if image.startswith('assets/papers/') else 'combo'
    thumbnail = f'assets/papers/{name}.webp'
    originals = {
        'flowseg': 'https://raw.githubusercontent.com/zkzhang98/FlowSeg_page/main/assets/figure_1_motivation.png',
        'self1e': 'https://raw.githubusercontent.com/ANDYZAQ/SELF1E/master/figs/SelfReplication.png',
        'rebac': 'https://raw.githubusercontent.com/JianboJiao/jianbojiao.github.io/master/img/rebac.png',
        'prformer': 'https://raw.githubusercontent.com/JianboJiao/jianbojiao.github.io/master/img/prformer.png',
        'gfsam': 'https://raw.githubusercontent.com/JianboJiao/jianbojiao.github.io/master/img/neurips24_bridge.png',
        'coinseg': 'https://raw.githubusercontent.com/JianboJiao/jianbojiao.github.io/master/img/iccv23coinseg.png',
        'combo': IMAGE + 'start.png'
    }
    # Keep the existing paper title and author record; figures come from the authors' public resources.
    return f'''<article class="selected-work"><a class="work-image" href="{originals[name]}" aria-label="Enlarge figure for {E(p['title'], quote=True)}"><img src="{thumbnail}" alt="Representative figure from {E(p['title'], quote=True)}" loading="lazy"></a><div class="work-details"><p class="work-venue">{venue_tag(p)} {p['year']}{' · Spotlight' if 'Spotlight' in p['venue'] else ''}</p><h3>{link(p['links'][0], E(p['title']))}</h3><p class="work-authors">{authors}</p><p class="work-summary">{summary}</p><div class="work-links">{''.join(link(url, label) for url, label in links)}</div></div></article>'''


def recruitment_text():
    return "I recruit about <strong>1 PhD student and 3–4 master's students</strong> annually. I welcome enthusiastic, hands-on students with bold ideas and the persistence to experiment, iterate, and learn through trial and error."


def paper(prefix):
    return next(p for p in PUBLICATIONS if p['title'].startswith(prefix))


def home():
    selected = [
        (paper('FlowSeg:'), 'assets/papers/flowseg.png', 'Bidirectional semantic guidance connects language conditions with iterative mask refinement.', [('https://zkzhang98.github.io/FlowSeg_page/', 'Project')]),
        (paper('Rethinking MLLM'), 'assets/papers/self1e.png', 'Text-guided segmentation inside the multimodal model, using a single segmentation token.', [('https://arxiv.org/abs/2603.19026', 'Paper'), ('https://github.com/ANDYZAQ/SELF1E', 'Code')]),
        (paper('ReBac:'), 'assets/papers/rebac.png', 'Residual background correction addresses background shift in class-incremental semantic segmentation.', [('https://doi.org/10.1007/s11263-026-02827-x', 'Paper'), ('https://github.com/ANDYZAQ/ReBac', 'Code')]),
        (paper('CoMBO:'), IMAGE + 'start.png', 'Branched optimization coordinates new-class learning and old-knowledge preservation.', [('CoMBO.html', 'Project'), ('CVPR2025_CISS.pdf', 'Paper'), ('https://github.com/KaiXu47/CoMBO', 'Code')]),
        (paper('PRFormer:'), 'assets/papers/prformer.png', 'Few-shot semantic segmentation through semantic and spatial matching of proposal and reference masks.', [('https://github.com/ANDYZAQ/PRFormer', 'Code')]),
        (paper('Bridge the Points:'), 'assets/papers/gfsam.png', 'Graph-based few-shot semantic segmentation with the Segment Anything Model.', [('https://arxiv.org/abs/2410.06964', 'Paper'), ('https://github.com/ANDYZAQ/GF-SAM', 'Code')]),
        (paper('CoinSeg:'), 'assets/papers/coinseg.png', 'Inter-class and intra-class contrastive representations for incremental segmentation.', [('https://github.com/guangyu-ryan/CoinSeg', 'Code')])
    ]
    return f'''<div class="academic-home"><section class="academic-intro" aria-labelledby="profile-name"><div class="academic-bio"><h1 id="profile-name">Guangyu Gao <span class="ryan">(Ryan)</span><span lang="zh-CN" class="chinese-name">高广宇</span></h1><p class="academic-role"><strong>Tenured Professor · PhD Supervisor</strong><br>{link('https://cs.bit.edu.cn/', 'School of Computer Science and Technology')}, Beijing Institute of Technology</p><p>I work on <strong>computer vision, multimodal reasoning, and embodied intelligence</strong>. My current interests include semantic segmentation and continual scene understanding under limited supervision, as well as embodied and collaborative perception.</p><p>I joined BIT in 2013 and am a member of the Lab of Intelligent Computing. I also serve as Deputy Director of the Institute of Data Science and Knowledge Engineering.</p><div class="academic-links">{link('mailto:' + EMAIL, 'Email')}{link('https://scholar.google.com/citations?user=snmRfqMAAAAJ', 'Google Scholar')}{link('https://github.com/guangyu-ryan', 'GitHub')}{link(FACULTY, 'BIT profile')}{link('ABOUT.html', 'More about me')}</div></div><img class="academic-portrait" src="{IMAGE}teacher6.jpg" width="266" height="341" alt="Guangyu Gao" fetchpriority="high"></section><aside class="recruitment-note" aria-label="Prospective students"><p><strong>Prospective students.</strong> {recruitment_text()} {link('RESEARCH_PLAN.html', 'Get in touch')}.</p></aside><section class="recent-work" aria-labelledby="selected-title"><div class="work-heading"><h2 id="selected-title">Selected work</h2>{link('PUBLICATIONS.html', 'All publications')}</div><div class="selected-work-list">{''.join(selected_work(*args) for args in selected)}</div></section></div>'''

def about():
    return f'''<div class="page-intro"><h1>About</h1><p>Guangyu (Ryan) Gao · <span lang="zh-CN">高广宇</span></p></div><div class="reading"><section><h2>Background</h2><p>I am a tenured professor at the School of Computer Science and Technology, Beijing Institute of Technology. I joined BIT in October 2013 and work in the Lab of Intelligent Computing with {link('https://cs.bit.edu.cn/szdw/jsml2/sjkxyzsgcyjs2/e99eddb6f93f4c1f9388bea0b4f9979e.htm', 'Chi Harold Liu')}. Since 2018, I have served as Deputy Director of the Institute of Data Science and Knowledge Engineering.</p><p>I received my Ph.D. in Computer Science and Technology from Beijing University of Posts and Telecommunications in 2013, supervised by {link('https://kyy.bupt.edu.cn/info/1010/3322.htm', 'Huadong Ma')}. From 2012 to 2013, I was a government-sponsored joint Ph.D. student at the National University of Singapore, supervised by {link('https://yanshuicheng.info/', 'Shuicheng Yan')}.</p><p>In 2016, I was an IBM visiting scholar, researching big-data intelligence at IBM's systems development center in China.</p><p>From January 2019 to February 2020, I served as Guest Assistant Director of the Bureau of Economy and Information, Shunyi District, Beijing.</p></section><section id="research-interests"><h2>Research interests</h2><p>My work covers class-incremental, few-shot and weakly supervised semantic segmentation, language-guided segmentation, multimedia analysis, small-object detection, person search and video understanding. Current interests include multimodal large-model reasoning and embodied intelligence, especially embodied and collaborative perception.</p><p>{link('PUBLICATIONS.html', 'Publications')} &nbsp;·&nbsp; {link('PROJECT.html', 'Research projects')} &nbsp;·&nbsp; {link('RESEARCH_PLAN.html', 'Student opportunities')}</p></section><section><h2>Selected research funding</h2><ul class="funding-list"><li><strong>NSFC General Program, 2025–2028.</strong> Semantic segmentation with limited supervision for continual understanding of unknown scenes. Principal Investigator.</li><li><strong>NSFC General Program, 2020–2023.</strong> Pedestrian understanding in low-quality surveillance videos. Principal Investigator.</li><li><strong>NSFC Young Scientists Fund, 2015–2017.</strong> Evolutionary learning for celebrity identification and dataset construction. Principal Investigator.</li></ul></section><section><h2>Professional service</h2><ul class="service-list"><li>Executive Committee Member, CCF Technical Committee on Multimedia Technology.</li><li>Member, CSIG Technical Committee on Multimedia.</li><li>Reviewer for the National Natural Science Foundation of China.</li></ul></section><section><h2>Honors &amp; awards</h2><ul class="honors"><li><time>2026</time><span>Gold Medal, 51st International Exhibition of Inventions of Geneva.</span></li><li><time>2026</time><span>Gold Medal and INNOPA Special Award, Bangkok IPITEX International Invention Expo.</span></li><li><time>2025</time><span>First Prize, BIT Teaching Achievement Award (project lead); First Prize in the Chinese Institute of Electronics’ teaching achievement competition (contributor).</span></li><li><time>2025</time><span>Silver Medal, 77th International Exhibition of Inventions Nuremberg.</span></li><li><time>2024</time><span>Grand Prize, BIT Teaching Achievement Award (contributor).</span></li><li><time>2019</time><span>Honorable Mention (2nd Place), VisDrone Challenge at ICCV.</span></li><li><time>2015–19</time><span>IBM Faculty Awards: 2015, 2016, 2017 and 2019.</span></li><li><time>2017</time><span>Third Prize, Science and Technology Progress Award, China National Light Industry Council (contributor).</span></li><li><time>2015</time><span>IEEE Nominate Video Award, UIC 2015.</span></li></ul></section><section class="section"><h2>Contact</h2><p>{link('mailto:' + EMAIL, EMAIL)}<br>Room 1102, Central Teaching Building<br>Beijing Institute of Technology<br>5 Zhongguancun South Street, Haidian District, Beijing, China<br>{link('tel:+861068915682', '+86 10 6891 5682')}</p><p>{link(FACULTY, 'BIT faculty profile')}</p></section></div>'''


def publications():
    years = sorted({p['year'] for p in PUBLICATIONS}, reverse=True)
    records = ''.join(pub_row(p, True) for p in sorted(PUBLICATIONS, key=lambda p: -p['year']))
    return f'''<div class="page-intro"><h1>Publications</h1><p>Selected publications in computer vision, visual learning and multimedia computing.</p></div><div class="filter-bar" hidden role="search" aria-label="Filter publications"><div class="field"><label for="publication-search">Search publications</label><input id="publication-search" type="search" placeholder="Title, author, venue or keyword…" autocomplete="off"></div><div class="field year"><label for="publication-year">Year</label><select id="publication-year"><option value="">All years</option>{''.join(f'<option value="{y}">{y}</option>' for y in years)}</select></div><button class="button" type="button" id="clear-filters">Clear filters</button></div><noscript><p class="noscript-note">All publications are listed below. Enable JavaScript to use the filters.</p></noscript><p class="result-count" id="result-count" role="status" aria-live="polite">{len(PUBLICATIONS)} publications</p><p class="author-note">* Corresponding author</p><div id="empty-state" class="empty-state" hidden>No publications match your search. Try another keyword or clear the filters.</div><div id="publication-archive" class="pub-list publication-flat">{records}</div><section id="books" class="section books-section">{section_head('Books')}<article class="book"><img src="{IMAGE}book.jpg" loading="lazy" alt="Cover of Video Summarization: Structure Parsing and Content Extraction"><div><h3>Video Summarization: Structure Parsing and Content Extraction</h3><p>G. Gao and C. H. Liu<br>CRC Press, Taylor &amp; Francis Group · 2015<br>ISBN: 978-1482235777 · English</p>{link('https://www.amazon.com/dp/1482235773', 'Book information', 'text-link')}</div></article></section>'''

def projects():
    resources = [
        ('FlowSeg', 'ICML 2026', 'Dynamic Semantic Guidance for LLM-Conditioned Segmentation', 'https://zkzhang98.github.io/FlowSeg_page/'),
        ('SELF1E', 'CVPR 2026', 'Rethinking MLLM Itself as a Segmenter with a Single Segmentation Token', 'https://github.com/ANDYZAQ/SELF1E'),
        ('ReBac', 'IJCV 2026', 'Current-to-Past Residual Background Correction for Class-Incremental Semantic Segmentation', 'https://github.com/ANDYZAQ/ReBac'),
        ('PRFormer', 'TCSVT 2025', 'Matching Proposal and Reference Masks by Semantic and Spatial Similarity for Few-Shot Semantic Segmentation', 'https://github.com/ANDYZAQ/PRFormer'),
        ('GF-SAM', 'NeurIPS 2024 · Spotlight', 'Bridge the Points: Graph-based Few-shot Segment Anything Semantically', 'https://github.com/ANDYZAQ/GF-SAM'),
        ('CoinSeg', 'ICCV 2023', 'Contrast Inter- and Intra-Class Representations for Incremental Segmentation', 'https://github.com/guangyu-ryan/CoinSeg')
    ]
    cards = ''.join(f'<article class="resource"><p class="project-kicker">{venue}</p><h2>{title}</h2><p>{desc}</p>{link(url, "Project &amp; resources", "text-link")}</article>' for title, venue, desc, url in resources)
    return f'<div class="page-intro"><p class="eyebrow">Methods &amp; open research</p><h1>Projects</h1><p>Selected research projects, with papers, code and project resources.</p></div><section class="section" aria-label="Featured project">{feature()}</section><section class="section">{section_head("More research projects")}<div class="project-grid">{cards}</div></section>'


BIBTEX = '''@inproceedings{fang2025combo,
  title={CoMBO: Conflict Mitigation via Branched Optimization for Class Incremental Segmentation},
  author={Fang, Kai and Zhang, Anqi and Gao, Guangyu and Jiao, Jianbo and Liu, Chi Harold and Wei, Yunchao},
  booktitle={Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition},
  pages={25667--25676},
  year={2025}
}'''


def combo():
    return f'''<div class="project-page-intro"><p class="project-kicker">CVPR 2025</p><h1>CoMBO: Conflict Mitigation via Branched Optimization for Class Incremental Segmentation</h1><p class="authors">Kai Fang<sup>1</sup>, Anqi Zhang<sup>1</sup>, {link('index.html', 'Guangyu Gao')}<sup>1</sup>, {link('https://jianbojiao.com/', 'Jianbo Jiao')}<sup>2</sup>, Chi Harold Liu<sup>1</sup>, {link('https://weiyc.github.io/', 'Yunchao Wei')}<sup>3</sup></p><p class="affiliations"><sup>1</sup> Beijing Institute of Technology &nbsp; <sup>2</sup> University of Birmingham &nbsp; <sup>3</sup> Beijing Jiaotong University</p><div class="actions">{link('CVPR2025_CISS.pdf', 'Read paper', 'button primary')}{link('https://github.com/KaiXu47/CoMBO', 'Code', 'button')}{link('https://arxiv.org/abs/2504.04156', 'arXiv', 'button')}</div></div>
    <div class="reading"><figure class="overview"><img src="{IMAGE}start.png" width="834" height="983" alt="CoMBO comparison: branched distillation and learning with query conflict reduction and importance weighting"><figcaption>Coordinating old-knowledge preservation and new-class learning through branched optimization.</figcaption></figure>
    <section><h2>Abstract</h2><p>Effective Class Incremental Segmentation (CIS) requires simultaneously mitigating catastrophic forgetting and ensuring sufficient plasticity to integrate new classes. The inherent conflict above often leads to a back-and-forth, which turns the objective into finding the balance between the performance of previous (old) and incremental (new) classes. To address this conflict, we introduce a novel approach, Conflict Mitigation via Branched Optimization (CoMBO). Within this approach, we present the Query Conflict Reduction module, designed to explicitly refine queries for new classes through lightweight, class-specific adapters. This module provides an additional branch for acquisition of new classes while preserving the original queries for distillation. Moreover, we develop two strategies to further mitigate the conflict following the branched structure, i.e., Half-Learning Half-Distillation (HDHL) over classification probabilities, and Importance-Based Knowledge Distillation (IKD) over query features. HDHL selectively engages in learning for classification probabilities of queries that match the ground truth of new classes, while aligning unmatched ones to the corresponding old probabilities, thus ensuring retention of old knowledge while absorbing new classes via learning negative samples. Meanwhile, IKD assesses the importance of queries based on their matching degree to old classes, prioritizing the distillation of important features and allowing less critical features to evolve. Extensive experiments in Class Incremental Panoptic and Semantic Segmentation settings have demonstrated the superior performance of CoMBO.</p></section>
    <section><h2>Method highlights</h2><ul><li><strong>Query Conflict Reduction.</strong> Lightweight, class-specific adapters refine queries for learning new classes, while the original queries remain available for distillation.</li><li><strong>Half-Learning Half-Distillation.</strong> Query-specific supervision coordinates new-class learning with the preservation of old predictions.</li><li><strong>Importance-Based Knowledge Distillation.</strong> Query importance weights feature preservation, allowing less critical features to adapt.</li></ul></section>
    <section><h2>Experimental results</h2><h3>Class-incremental panoptic segmentation</h3><figure><img src="{IMAGE}CIPS.png" loading="lazy" alt="CoMBO panoptic segmentation results on ADE20K across incremental protocols"><figcaption>Panoptic segmentation results reported in the CVPR 2025 paper.</figcaption></figure><h3>Class-incremental semantic segmentation</h3><figure><img src="{IMAGE}CISS.png" loading="lazy" alt="CoMBO semantic segmentation results on ADE20K across incremental protocols"><figcaption>Semantic segmentation results reported in the CVPR 2025 paper.</figcaption></figure></section>
    <section><h2>Qualitative results</h2><figure><img src="{IMAGE}qualitative.png" loading="lazy" alt="Qualitative comparison of class-incremental panoptic segmentation predictions"><figcaption>Class-incremental panoptic segmentation.</figcaption></figure><figure><img src="{IMAGE}sem_qual.png" loading="lazy" alt="Qualitative comparison of class-incremental semantic segmentation predictions"><figcaption>Class-incremental semantic segmentation.</figcaption></figure></section>
    <section><h2>Acknowledgments</h2><p>This work was supported by the National Key R&amp;D Program of China (Grant 2022YFC3310200), the National Natural Science Foundation of China (Grants 62472033, 92470203), the Beijing Natural Science Foundation (Grant L242022), the Royal Society grants (SIF\\R1\\231009, IES\\R3\\223050) and an Amazon Research Award.</p></section>
    <section class="section"><div class="bibtex-head"><h2>Citation</h2><button class="button" id="copy-citation" type="button" aria-live="polite">Copy BibTeX</button></div><pre class="bibtex"><code id="citation">{E(BIBTEX)}</code></pre></section></div>'''


def teaching():
    courses = [
        ('Software Theory and Engineering', 'Graduate', '软件理论与工程', 'Software design, engineering methods, project planning and emerging software technologies. Course learning combines theoretical study with project practice.'),
        ('Programming Methodology Practice', 'Undergraduate', '程序设计方法实践', 'Programming methodology and practical problem solving through software development exercises.'),
        ('Software Requirements Engineering and Modeling', 'Undergraduate', '软件需求工程与建模', 'Requirements engineering, software modeling and analysis.'),
        ('Software Service Engineering', 'International graduate', '软件服务工程', 'Service engineering methodology, service modeling, system construction and operation, and the creation of service value.')
    ]
    cards = ''.join(f'<article class="resource"><p class="project-kicker">{level}</p><h2>{title}</h2><p lang="zh-CN">{cn}</p><p>{desc}</p></article>' for title, level, cn, desc in courses)
    return f'''<div class="page-intro"><p class="eyebrow">Education</p><h1>Teaching</h1><p>Courses in software engineering, programming methodology and software services.</p></div><section class="section" aria-label="Courses"><div class="project-grid">{cards}</div></section>
    <section class="section">{section_head('Course resources')}<p>For current course arrangements and assignments, please refer to the announcements provided in class.</p><div class="actions">{link('download.html', 'Software engineering resource archive', 'button')}{link('mailto:' + EMAIL, 'Course enquiries', 'button')}</div><details class="details"><summary>Archived course information · 2024</summary><ul class="archive-list"><li>Software Theory and Engineering: Autumn 2024, graduate students.</li><li>Programming Methodology Practice: Autumn 2024, undergraduate students.</li><li>Software Requirements Engineering and Modeling: Spring 2024, undergraduate students.</li><li>Software Service Engineering: Spring 2024, international graduate students.</li></ul><p class="archive-note">These terms are retained as historical teaching records, not current timetables.</p></details></section>'''


def research_plan():
    return f'''<div class="page-intro"><p class="eyebrow">Research &amp; student opportunities</p><h1>Prospective students</h1><p>{recruitment_text()}</p><p>Research areas include computer vision, multimodal reasoning and embodied intelligence. Undergraduate students interested in research are also welcome to get in touch.</p></div><section class="section">{section_head('Areas of interest')}{research_items()}</section><section class="recruit"><div><h2>Start a conversation</h2><p>Please introduce your academic background, research interests and relevant project experience in your email.</p><p lang="zh-CN">欢迎对计算机视觉、多模态推理和具身智能感兴趣的同学联系交流。</p></div>{link('mailto:' + EMAIL, 'Email Guangyu Gao', 'button primary')}</section><section class="section">{section_head('Research resources')}<div class="actions">{link('PUBLICATIONS.html', 'Read our publications', 'button')}{link('PROJECT.html', 'Explore research projects', 'button')}{link(FACULTY, 'BIT faculty profile', 'button')}</div></section><section class="section"><details class="details"><summary>Group seminar archive · January 2026</summary><p class="archive-note">Historical seminar records from the previous website.</p><div class="table-scroll"><table><caption>January 2026 group seminars</caption><thead><tr><th scope="col">Date</th><th scope="col">Speaker</th><th scope="col">Topic</th><th scope="col">Venue</th></tr></thead><tbody><tr><td>2026-01-05</td><td>Zhang, Zekang</td><td>Class-Incremental Semantic Segmentation</td><td>Room 102</td></tr><tr><td>2026-01-12</td><td>Zhang, Yuzi</td><td>Weakly Supervised Semantic Segmentation</td><td>Room 102</td></tr><tr><td>2026-01-17</td><td>Lv, Zhuocheng</td><td>Adversarial Example</td><td>Room 102</td></tr><tr><td>2026-01-22</td><td>Song, Pengpeng</td><td>Multi-Label Classification</td><td>Room 102</td></tr></tbody></table></div></details></section>'''


def build():
    pages = [
        ('index.html', 'Computer Vision, Multimodal Reasoning & Embodied Intelligence', 'Guangyu (Ryan) Gao, tenured professor at Beijing Institute of Technology. Research in visual learning, multimodal reasoning and embodied intelligence.', home(), 'home'),
        ('PUBLICATIONS.html', 'Publications', 'Publications by Guangyu Gao and collaborators. Browse work on computer vision, segmentation, multimedia computing and visual understanding.', publications(), 'publications'),
        ('PROJECT.html', 'Research projects', 'Explore CoMBO, FlowSeg, SELF1E, ReBac, PRFormer and other research projects, with papers and code.', projects(), 'projects'),
        ('CoMBO.html', 'CoMBO · CVPR 2025', 'Conflict Mitigation via Branched Optimization for Class Incremental Segmentation. CVPR 2025 paper, code, results and citation.', combo(), 'projects'),
        ('ABOUT.html', 'About', 'Academic background, research interests, honors and contact information for Guangyu Gao.', about(), 'about'),
        ('TEACHING.html', 'Teaching', 'Courses and resources in software theory and engineering, programming methodology, requirements engineering and software services.', teaching(), 'teaching'),
        ('RESEARCH_PLAN.html', 'Student opportunities', 'Research areas, graduate and undergraduate student enquiries, and group seminar archives.', research_plan(), 'research')
    ]
    for filename, title, description, content, active in pages:
        (ROOT / filename).write_text(page(title, description, content, active, filename), encoding='utf-8')
    # Preserve the historical project URL cited by the paper's arXiv page.
    alias = ROOT / 'PixelProjects/CoMBO/CoMBO.html'
    alias.parent.mkdir(parents=True, exist_ok=True)
    alias.write_text('''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>CoMBO · CVPR 2025</title><meta http-equiv="refresh" content="0;url=../../CoMBO.html"><link rel="canonical" href="https://guangyu-ryan.github.io/CoMBO.html"></head><body><p>The project page is at <a href="../../CoMBO.html">CoMBO: Conflict Mitigation via Branched Optimization</a>.</p></body></html>''', encoding='utf-8')
    print(f'Built {len(pages)} pages and the historical CoMBO URL. {len(PUBLICATIONS)} publication records preserved.')


if __name__ == '__main__':
    build()
