#!/usr/bin/env python3
"""Build a print-ready PDF for every chapter of the الأنظمة subject.

Each PDF is the chapter body only: no site nav, no menu, no quiz buttons —
what a student downloads and prints. Styling comes from the site's own
site.css so the PDF matches the pages, plus a small print block that sets
A4 margins, keeps the Arabic font and avoids cutting boxes across pages.

Run:  python3 gen_law_pdfs.py [N ...]     (no args = chapters 1..10)
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
LAW = os.path.join(ROOT, 'explain', 'law')
OUT = os.path.join(ROOT, 'pdfs', 'law')

PRINT_CSS = """
@page { size: A4; margin: 14mm 12mm; }
body { background: #fff !important; }
.wrap, main { max-width: 100% !important; padding: 0 !important; margin: 0 !important; }
.card, .card.chaptercard { box-shadow: none !important; border: 0 !important; padding: 0 !important; background: #fff !important; }
h2 { font-size: 20pt !important; margin: 0 0 4pt !important; }
h3 { font-size: 13pt !important; margin: 12pt 0 5pt !important; page-break-after: avoid; }
p, li, div { font-size: 10.5pt !important; line-height: 1.75 !important; }
div[style*="border"] { page-break-inside: auto; }
h2, h3 { page-break-after: avoid; }
.printfoot { display: none !important; }
.pdfhead { border-bottom: 2pt solid #0e7c7b; margin: 0 0 10pt; padding: 0 0 6pt; }
.pdfhead h1 { font-size: 17pt; margin: 0; color: #0e7c7b; }
.pdfhead small { display: block; color: #555; font-size: 9.5pt; margin-top: 3pt; }
.pdffoot { margin-top: 12pt; padding-top: 6pt; border-top: 1px solid #bbb;
           font-size: 8.5pt; color: #555; }
"""


def build_html(n):
    page = open(os.path.join(LAW, 'ch%02d.html' % n), encoding='utf-8').read()
    start = page.find('<div class="card chaptercard"')
    end = page.find('</main>')
    if start < 0 or end < 0:
        raise SystemExit('chapter region not found in ch%02d.html' % n)
    body = page[start:end]
    # drop the print-only credit line; the PDF gets its own footer
    body = re.sub(r'<div class="printfoot".*?</div>', '', body, flags=re.S)
    title = re.search(r'<h2[^>]*>(.*?)</h2>', body, re.S)
    title = re.sub(r'<[^>]+>', '', title.group(1)) if title else 'ch%02d' % n
    return ('<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'
            '<link rel="stylesheet" href="file://%s/site.css">'
            '<style>%s</style></head><body><main>'
            '<div class="pdfhead"><small>شرح مادة الأنظمة — زمالة الهيئة السعودية للمراجعين والمحاسبين (SOCPA)</small></div>'
            '%s'
            '<div class="pdffoot">من إعداد شبكة إتقان — المحاسب: السيد إبراهيم · '
            'zomala.itqan-ifrs.com · المحتوى شرح مبسط من تأليفنا ولا يغني عن كتب الهيئة المعتمدة.</div>'
            '</main></body></html>') % (ROOT, PRINT_CSS, body)


def main():
    os.makedirs(OUT, exist_ok=True)
    chapters = [int(a) for a in sys.argv[1:]] or list(range(1, 11))
    for n in chapters:
        html_path = '/tmp/law-ch%02d.html' % n
        pdf_path = os.path.join(OUT, 'ch%02d.pdf' % n)
        open(html_path, 'w', encoding='utf-8').write(build_html(n))
        subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--no-sandbox',
                        '--no-pdf-header-footer',
                        '--print-to-pdf=' + pdf_path, 'file://' + html_path],
                       check=True, capture_output=True, timeout=120)
        print('pdfs/law/ch%02d.pdf %d bytes' % (n, os.path.getsize(pdf_path)))


if __name__ == '__main__':
    main()
