#!/usr/bin/env python3
"""Write sitemap.xml from the pages that actually exist.

One writer, no hand edits: every .html file in the repo is listed except the
404 page, the PDF listing helpers and anything under a hidden directory.
Run after adding pages:  python3 build_sitemap.py
"""
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = 'https://zomala.itqan-ifrs.com/'
SKIP_FILES = {'404.html'}
SKIP_DIRS = {'.git', '.github', 'node_modules', '__pycache__'}


def main():
    urls = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith('.')]
        for fn in sorted(filenames):
            if not fn.endswith('.html') or fn in SKIP_FILES:
                continue
            rel = os.path.relpath(os.path.join(dirpath, fn), ROOT).replace(os.sep, '/')
            urls.append(rel)
    urls.sort()
    body = '\n'.join('  <url><loc>%s%s</loc></url>' % (BASE, u) for u in urls)
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + body + '\n</urlset>\n')
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(xml)
    print('sitemap.xml: %d urls' % len(urls))


if __name__ == '__main__':
    main()
