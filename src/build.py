"""Baut index.html und sw.js aus den Vorlagen. Produktbilder werden eingebettet (offline verfügbar)."""
import base64, hashlib, json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
src = root / 'src'
meta = json.loads((src / 'img' / 'credits.json').read_text(encoding='utf-8'))
html = (src / 'index.template.html').read_text(encoding='utf-8')
imgs = {}
for pid in meta['pos']:
    f = src / 'img' / f'{pid}.jpg'
    if f.exists():
        imgs[pid] = 'data:image/jpeg;base64,' + base64.b64encode(f.read_bytes()).decode()
html = html.replace('%%IMGS%%', json.dumps(imgs))
html = html.replace('%%POS%%', json.dumps(meta['pos']))
html = html.replace('%%CREDITS%%', json.dumps(meta['credits'], ensure_ascii=False))
h = hashlib.sha256(html.encode()).hexdigest()[:10]
html = html.replace('%%VERSION%%', 'Version ' + h)
assert '%%' not in html, 'Platzhalter übrig'
(root / 'index.html').write_text(html, encoding='utf-8')
(root / 'sw.js').write_text((src / 'sw.template.js').read_text(encoding='utf-8').replace('%%HASH%%', h), encoding='utf-8')
print('index.html', len(html) // 1024, 'KB, Bilder:', ', '.join(imgs), '| Version', h)
