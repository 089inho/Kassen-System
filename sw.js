// Offline-Speicher der Kassen-App. Version ändert sich bei jedem Update automatisch.
const CACHE = 'kasse-dd318b31f3';
const FILES = ['./', './index.html', './manifest.webmanifest', './icon-192.png', './icon-512.png', './icon-maskable-512.png', './apple-touch-icon.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
// Erst aus dem Speicher antworten (sofort, auch ohne Internet), im Hintergrund aktualisieren.
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  const key = req.mode === 'navigate' ? './index.html' : url.pathname;
  e.respondWith(caches.open(CACHE).then(async cache => {
    const hit = await cache.match(key, {ignoreSearch: true});
    const net = fetch(req).then(async res => {
      if (res && res.ok && res.type === 'basic') {
        const clean = res.redirected ? new Response(await res.clone().blob(), {status: res.status, statusText: res.statusText, headers: res.headers}) : res.clone();
        await cache.put(key, clean);
      }
      return res;
    }).catch(() => null);
    if (hit) { e.waitUntil(net); return hit; }
    const res = await net;
    if (res) return res;
    if (req.mode === 'navigate') { const start = await cache.match('./'); if (start) return start; }
    return new Response('Offline', {status: 503});
  }));
});
