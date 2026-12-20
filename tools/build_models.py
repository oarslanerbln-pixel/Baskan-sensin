#!/usr/bin/env python3
"""Inline assets/models/*.glb into index.html as MODEL_GLB (base64). Run after adding or replacing a model."""
import base64, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
models = sorted((root / 'assets' / 'models').glob('*.glb'))
line = 'const MODEL_GLB = { ' + ', '.join(f"'{m.stem}': '{base64.b64encode(m.read_bytes()).decode()}'" for m in models) + ' };'
html = (root / 'index.html').read_text(encoding='utf-8')
new, n = re.subn(r"const MODEL_GLB = \{.*?\};", lambda _: line, html, count=1, flags=re.S)
if not n: raise SystemExit('MODEL_GLB not found')
(root / 'index.html').write_text(new, encoding='utf-8')
print(f"inlined {len(models)} models: {', '.join(m.stem for m in models)} ({sum(m.stat().st_size for m in models)//1024} KB)")
