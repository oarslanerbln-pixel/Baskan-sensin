#!/usr/bin/env python3
"""List assets/models/*.glb in index.html as MODEL_LIST. The files are published next to the page as models/<name>.glb
(Artifact `files`), and the game fetches them after the menu appears."""
import json, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
models = sorted((root / 'assets' / 'models').glob('*.glb'))
html = (root / 'index.html').read_text(encoding='utf-8')
new, n = re.subn(r"const MODEL_LIST = \[.*?\];", "const MODEL_LIST = " + json.dumps([m.stem for m in models]) + ";", html, count=1, flags=re.S)
if not n: raise SystemExit('MODEL_LIST not found')
(root / 'index.html').write_text(new, encoding='utf-8')
print(f"listed {len(models)} models ({sum(m.stat().st_size for m in models)//1024} KB as separate files)")
