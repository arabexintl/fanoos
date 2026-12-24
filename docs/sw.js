/* Offline copy of the game. Written by tools/sync-web.py */
const CACHE = 'fanoos-dc2822d0b5';
const FILES = ['./', 'cannon.min.js', 'fonts-2.css', 'three.min.js', 'voice-2.mp3', 'manifest.webmanifest', 'icon.png'];
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, { cache: 'reload' })))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('fanoos-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  const page = e.request.mode === 'navigate';
  if (page && !/\/(index\.html)?$/.test(new URL(e.request.url).pathname)) return;
  e.respondWith(page
    ? fetch(e.request).catch(() => caches.match('./'))
    : caches.open(CACHE).then(c => c.match(e.request, { ignoreSearch: true })).then(r => r || fetch(e.request)));
});
