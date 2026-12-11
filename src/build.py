"""Baut index.html und sw.js aus den Vorlagen. Bilder werden eingebettet (offline verfügbar)."""
import base64, hashlib, json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
src = root / 'src'
meta = json.loads((src / 'img' / 'credits.json').read_text(encoding='utf-8'))
html = (src / 'index.template.html').read_text(encoding='utf-8')
for pid in ['hotdog', 'falafel', 'sahlab', 'pommes']:
    b64 = base64.b64encode((src / 'img' / f'{pid}.jpg').read_bytes()).decode()
    html = html.replace(f'%%IMG_{pid}%%', 'data:image/jpeg;base64,' + b64)
    html = html.replace(f'%%POS_{pid}%%', meta['pos'].get(pid, '50% 50%'))
html = html.replace('%%CREDITS%%', json.dumps(meta['credits'], ensure_ascii=False))
h = hashlib.sha256(html.encode()).hexdigest()[:10]
html = html.replace('%%VERSION%%', 'Version ' + h)
assert '%%' not in html, 'Platzhalter übrig'
(root / 'index.html').write_text(html, encoding='utf-8')
(root / 'sw.js').write_text((src / 'sw.template.js').read_text(encoding='utf-8').replace('%%HASH%%', h), encoding='utf-8')
print('index.html', len(html) // 1024, 'KB, Version', h)
