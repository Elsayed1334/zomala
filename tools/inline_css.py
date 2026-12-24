#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يحقن محتوى ملفات CSS داخل كل صفحة HTML كـ<style> عشان الصفحة ما تظهرش عارية
لو المتصفح فشل في تحميل الملفات الخارجية (Safari على iOS / متصفحات داخل التطبيقات).
اللينكات الخارجية تفضل موجودة كخطة بديلة.
usage: python3 tools/inline_css.py
"""
import os, re, glob, sys, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS_MAP = {
    'site.css': 'site.css',
    'base.css': 'base.css',
    'xnet.css': 'xnet.css',
}
MARK = 'id="inline-css"'

def load_css():
    out = {}
    for k, fn in CSS_MAP.items():
        p = os.path.join(ROOT, fn)
        out[k] = open(p, encoding='utf-8').read() if os.path.exists(p) else ''
    return out

def build_block(css, pages_rel):
    parts = []
    for k in ('base.css', 'xnet.css', 'site.css'):
        c = css.get(k) or ''
        if not c.strip(): continue
        c = re.sub(r'url\((["\']?)(?!https?:|data:|/)', lambda m: 'url(' + m.group(1) + pages_rel, c)
        parts.append('/* ==== %s (inline) ==== */\n%s' % (k, c))
    body = '\n'.join(parts)
    return '<style %s>\n%s\n</style>' % (MARK, body)

def process(path, css):
    rel = os.path.relpath(ROOT, os.path.dirname(path))
    prefix = '' if rel == '.' else rel + '/'
    h = open(path, encoding='utf-8').read()
    if MARK in h:
        h = re.sub(r'<style id="inline-css">.*?</style>', '', h, flags=re.S)
    block = build_block(css, prefix)
    if '</head>' not in h:
        return False
    h = h.replace('</head>', block + '</head>', 1)
    open(path, 'w', encoding='utf-8').write(h)
    return True

def main():
    css = load_css()
    pages = sorted(glob.glob(os.path.join(ROOT, '*.html')))
    for sub in ('explain', 'explain/fin', 'explain/mgr', 'explain/aud', 'explain/zakat', 'explain/law', 'explain/bus'):
        pages += sorted(glob.glob(os.path.join(ROOT, sub, '*.html')))
    n = 0
    for p in pages:
        if process(p, css): n += 1
    print('inlined CSS into %d pages' % n)

if __name__ == '__main__':
    main()
