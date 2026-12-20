#!/usr/bin/env python3
"""Split assets/models/*.glb for the web: geometry stays a small GLB (inlined in index.html as MODEL_GEO, base64) whose
texture is an external image, and each texture becomes assets/models-web/<name>-tex<i>.jpg (published as models/...).
Artifacts serve .jpg but not .glb, and cannot review long data: URIs inside .json files. Needs `npx gltf-transform`."""
import base64, json, pathlib, re, shutil, struct, subprocess, tempfile
root = pathlib.Path(__file__).resolve().parent.parent
dst = root / 'assets' / 'models-web'; shutil.rmtree(dst, ignore_errors=True); dst.mkdir()
geo = {}
for glb in sorted((root / 'assets' / 'models').glob('*.glb')):
    k = glb.stem
    with tempfile.TemporaryDirectory() as t:
        out = pathlib.Path(t) / f'{k}.gltf'
        subprocess.run(([shutil.which('gltf-transform')] if shutil.which('gltf-transform') else ['npx', 'gltf-transform']) + ['copy', str(glb), str(out)], check=True, capture_output=True)
        g = json.loads(out.read_text()); assert len(g['buffers']) == 1
        binp = (out.parent / g['buffers'][0]['uri']).read_bytes(); del g['buffers'][0]['uri']
        for i, im in enumerate(g.get('images', [])):
            new = f"{k}-tex{i}{pathlib.Path(im['uri']).suffix.lower()}"; shutil.copy(out.parent / im['uri'], dst / new); im['uri'] = new
        js = json.dumps(g, separators=(',', ':')).encode(); js += b' ' * (-len(js) % 4); binp += b'\0' * (-len(binp) % 4)
        data = struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(binp)) + struct.pack('<II', len(js), 0x4E4F534A) + js + struct.pack('<II', len(binp), 0x004E4942) + binp
        geo[k] = base64.b64encode(data).decode()
html = (root / 'index.html').read_text(encoding='utf-8')
line = 'const MODEL_GEO = { ' + ', '.join(f"'{k}': '{v}'" for k, v in geo.items()) + ' };'
if 'const MODEL_GEO = {' in html: html = re.sub(r"const MODEL_GEO = \{.*?\};", lambda _: line, html, count=1, flags=re.S)
else: html = html.replace('const MODEL_LIST = ', line + '\nconst MODEL_LIST = ', 1)
(root / 'index.html').write_text(html, encoding='utf-8')
print(f"geometry inlined {sum(len(v) for v in geo.values())//1024} KB base64 · textures {sum(p.stat().st_size for p in dst.iterdir())//1024} KB in {dst.name}")
