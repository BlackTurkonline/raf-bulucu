// Sayfayı telefonda önbelleğe alır: sunucu kapalıyken de açılır.
const C = 'raf-v5';
self.addEventListener('install', e => { e.waitUntil(caches.open(C).then(c => c.addAll(['./', 'index.html', 'app.html', 'zxing.min.js', 'logo.png', 'data.json', 'icon-192.png', 'manifest.webmanifest']))); self.skipWaiting(); });
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || e.request.url.includes('/api/')) return;
  e.respondWith(fetch(e.request).then(r => { const k = r.clone(); caches.open(C).then(c => c.put(e.request, k)); return r; })
    .catch(() => caches.match(e.request).then(r => r || caches.match('index.html'))));
});
