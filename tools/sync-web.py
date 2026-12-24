"""Copy the game from the Android app into docs/ (the website). Run after changing app/src/main/assets."""
import hashlib, pathlib, shutil
root = pathlib.Path(__file__).resolve().parent.parent
app, web = root / 'app/src/main/assets', root / 'docs'
for f in app.iterdir():
    shutil.copy(f, web / f.name)
page = web / 'index.html'
html = page.read_text()
tag = '<title>Fanoos</title>'
assert tag in html
html = html.replace(tag, tag + '''
<meta name="description" content="A free game for learning Arabic letters, words, numbers and good character, in English and Arabic.">
<link rel="canonical" href="https://arabexinternational.com/fanoos/">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon.png"><link rel="apple-touch-icon" href="icon.png"><meta name="theme-color" content="#031d24">
<meta property="og:title" content="Fanoos: Learn Arabic by Play"><meta property="og:description" content="Aim, hit and hear Arabic letters, words, numbers and good character."><meta property="og:image" content="https://arabexinternational.com/fanoos/share.png"><meta property="og:url" content="https://arabexinternational.com/fanoos/">''', 1)
page.write_text(html)
files = sorted(p.name for p in app.iterdir()) + ['manifest.webmanifest', 'icon.png']
stamp = hashlib.sha256(b''.join((web / n).read_bytes() for n in files)).hexdigest()[:10]
(web / 'sw.js').write_text('''/* Offline copy of the game. Written by tools/sync-web.py */
const CACHE = 'fanoos-%s';
const FILES = ['./', %s];
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, { cache: 'reload' })))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('fanoos-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  const page = e.request.mode === 'navigate';
  if (page && !/\\/(index\\.html)?$/.test(new URL(e.request.url).pathname)) return;
  e.respondWith(page
    ? fetch(e.request).catch(() => caches.match('./'))
    : caches.open(CACHE).then(c => c.match(e.request, { ignoreSearch: true })).then(r => r || fetch(e.request)));
});
''' % (stamp, ', '.join("'%s'" % n for n in files if n != 'index.html')))
print('docs updated', stamp)
