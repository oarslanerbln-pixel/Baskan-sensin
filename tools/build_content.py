#!/usr/bin/env python3
"""Inline content/*.js into index.html between /*@content:<name>*/ ... /*@end*/ markers."""
import re, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
html = (root / 'index.html').read_text(encoding='utf-8')
def fill(m):
    name = m.group(1)
    src = (root / 'content' / f'{name}.js').read_text(encoding='utf-8')
    body = '\n'.join(l for l in src.split('\n') if l.strip() and not l.lstrip().startswith('//'))
    return f'/*@content:{name}*/\n{body}\n    /*@end*/'
new, n = re.subn(r'/\*@content:(\w+)\*/.*?/\*@end\*/', fill, html, flags=re.S)
if not n: sys.exit('no content markers found')
(root / 'index.html').write_text(new, encoding='utf-8')
print(f'inlined {n} content block(s)')
