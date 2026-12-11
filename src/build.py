"""Baut index.html und sw.js aus den Vorlagen. Produktbilder werden eingebettet (offline verfügbar).

Bilder liegen in src/img/<id>.webp (freigestellt, mit Transparenz), .png oder .jpg (Foto)."""
import base64, hashlib, json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
src = root / 'src'
meta = json.loads((src / 'img' / 'images.json').read_text(encoding='utf-8'))
html = (src / 'index.template.html').read_text(encoding='utf-8')
MIME = {'.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg'}
imgs = {}
for pid in meta['ids']:
    for ext, mime in MIME.items():
        f = src / 'img' / f'{pid}{ext}'
        if f.exists():
            imgs[pid] = f'data:{mime};base64,' + base64.b64encode(f.read_bytes()).decode()
            break
html = html.replace('%%IMGS%%', json.dumps(imgs))
h = hashlib.sha256(html.encode()).hexdigest()[:10]
html = html.replace('%%VERSION%%', 'Version ' + h)
assert '%%' not in html, 'Platzhalter übrig'
(root / 'index.html').write_text(html, encoding='utf-8')
(root / 'sw.js').write_text((src / 'sw.template.js').read_text(encoding='utf-8').replace('%%HASH%%', h), encoding='utf-8')
print('index.html', len(html) // 1024, 'KB, Bilder:', ', '.join(imgs), '| Version', h)
