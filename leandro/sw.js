const CACHE_NAME = 'sicorp-card-leandro-v1';
const ASSETS = [
  '/leandro/',
  '/leandro/index.html',
  '/leandro/manifest.webmanifest',
  '/leandro/leandro-moisello.vcf',
  '/leandro/assets/logo-sicorp.png',
  '/leandro/assets/icon-180.png',
  '/leandro/assets/icon-192.png',
  '/leandro/assets/icon-512.png',
  '/leandro/qr/qr-web.png',
  '/leandro/qr/qr-offline-vcard.png'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(ASSETS)).then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    ).then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;
  event.respondWith(
    fetch(event.request)
      .then((res) => {
        if (res && res.status === 200) {
          const clone = res.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(event.request, clone));
        }
        return res;
      })
      .catch(() => caches.match(event.request))
  );
});
