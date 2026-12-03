#!/usr/bin/env python3
"""Check generated pages, publication preservation, local links and anchors."""
import argparse
import html
import json
import posixpath
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAGES = ['ABOUT.html', 'index.html', 'PUBLICATIONS.html', 'PROJECT.html', 'CoMBO.html',
         'TEACHING.html', 'RESEARCH_PLAN.html', 'PixelProjects/CoMBO/CoMBO.html']


class Document(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.duplicates = []
        self.refs = []
        self.h1 = 0
        self.publications = 0
        self.errors = []
        self.feed(source)

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if attrs.get('id'):
            key = attrs['id']
            if key in self.ids:
                self.duplicates.append(key)
            self.ids.add(key)
        self.h1 += tag == 'h1'
        self.publications += 'data-publication' in attrs
        if tag == 'img' and not attrs.get('alt'):
            self.errors.append('Image has no alternative text')
        for attr in ('href', 'src'):
            if attrs.get(attr):
                self.refs.append(attrs[attr])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--existing-paths', help='Optional JSON list of paths in the remote repository, for a partial checkout')
    args = parser.parse_args()
    existing = set(json.loads(Path(args.existing_paths).read_text())) if args.existing_paths else set()
    existing.update(p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file())
    sources = {name: (ROOT / name).read_text(encoding='utf-8') for name in PAGES}
    documents = {name: Document(source) for name, source in sources.items()}
    errors = []
    references = 0
    for name, doc in documents.items():
        errors.extend(f'{name}: {error}' for error in doc.errors)
        errors.extend(f'{name}: duplicate ID {key}' for key in doc.duplicates)
        if name != PAGES[-1] and doc.h1 != 1:
            errors.append(f'{name}: expected one main heading, found {doc.h1}')
        for ref in doc.refs:
            url = urlsplit(ref)
            if url.scheme or url.netloc:
                if url.scheme == 'javascript':
                    errors.append(f'{name}: JavaScript URL')
                continue
            references += 1
            target = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(url.path))) if url.path else name
            if target not in existing:
                errors.append(f'{name}: missing local resource {ref}')
            if url.fragment and target in documents and url.fragment not in documents[target].ids:
                errors.append(f'{name}: missing anchor {ref}')
    publications = json.loads((ROOT / 'data/publications.json').read_text(encoding='utf-8'))
    archive = html.unescape(sources['PUBLICATIONS.html'])
    if documents['PUBLICATIONS.html'].publications != len(publications):
        errors.append('Publication record count differs from rendered archive')
    for p in publications:
        if p['title'] not in archive:
            errors.append(f'Publication missing: {p["title"]}')
    if 'data-year-group' in archive or 'class="year-heading"' in archive:
        errors.append('Publication archive must remain a continuous list, without year sections')
    home = sources['index.html']
    if home.count('class="selected-work"') < 7:
        errors.append('Homepage must include at least seven representative works')
    for name in ['index.html', 'RESEARCH_PLAN.html']:
        if '1 PhD student' not in sources[name] or "3–4 master's students" not in sources[name]:
            errors.append(f'{name}: missing current recruitment information')
    for name in ['index.html', 'ABOUT.html', 'RESEARCH_PLAN.html']:
        if 'embodied' not in sources[name].lower():
            errors.append(f'{name}: embodied intelligence research is missing')
    combo = sources['CoMBO.html']
    if 'ru2022learning' in combo or 'xxx-xxx' in combo or '2407.09838' in combo:
        errors.append('Incorrect legacy CoMBO citation or paper URL remains')
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'PASS: {len(PAGES)} pages, {len(publications)} publication records, {references} local references, all generated anchors and image alternatives.')


if __name__ == '__main__':
    main()
