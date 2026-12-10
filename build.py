#!/usr/bin/env python3
"""Builds index.js = src/head.part (logos, CORS) + index.html (embedded) + src/worker.part (backend).
Run:  python3 build.py   (edit index.html / src/worker.part, never index.js directly)"""
import pathlib
r = pathlib.Path(__file__).parent
esc = lambda t: t.replace('\\', '\\\\').replace('`', '\\`').replace('${', '\\${')
html = (r / 'index.html').read_text(encoding='utf8')
out = (r / 'src/head.part').read_text(encoding='utf8') + 'const INDEX_HTML = `' + esc(html) + '`;\n' + (r / 'src/worker.part').read_text(encoding='utf8')
(r / 'index.js').write_text(out, encoding='utf8')
print('index.js', len(out), 'bytes')
