// Offline keeper: precache every page, then network-first so a
// connected reader always gets the newest build; the cache only
// answers when the network cannot.
var CACHE = 'bcat-v1';
var PAGES = [".", "index.html", "404.html", "logo.png", "icon-192.png", "icon-512.png", "apple-touch-icon.png", "manifest.webmanifest", "lessons/lesson-01.html", "lessons/lesson-02.html", "lessons/lesson-03.html", "lessons/lesson-04.html", "lessons/lesson-05.html", "lessons/lesson-06.html", "lessons/lesson-07.html", "lessons/lesson-08.html", "lessons/lesson-09.html", "lessons/lesson-10.html", "lessons/lesson-11.html", "lessons/lesson-12.html", "lessons/lesson-13.html", "lessons/lesson-14.html", "lessons/lesson-15.html", "lessons/lesson-16.html", "lessons/lesson-17.html", "lessons/lesson-18.html", "lessons/lesson-19.html", "lessons/lesson-20.html", "lessons/lesson-21.html", "lessons/lesson-22.html", "lessons/lesson-23.html", "lessons/lesson-24.html", "lessons/lesson-25.html", "lessons/lesson-26.html", "lessons/lesson-27.html", "lessons/lesson-28.html", "lessons/lesson-29.html", "lessons/lesson-30.html", "lessons/lesson-31.html", "lessons/lesson-32.html", "lessons/lesson-33.html", "lessons/lesson-34.html", "lessons/lesson-35.html", "lessons/lesson-36.html", "lessons/lesson-37.html", "lessons/lesson-38.html", "lessons/lesson-39.html", "appendices/appendix-1.html", "appendices/appendix-2.html", "appendices/appendix-3.html", "appendices/appendix-4.html"];
self.addEventListener('install', function (event) {
  event.waitUntil(
    caches.open(CACHE).then(function (cache) { return cache.addAll(PAGES); })
      .then(function () { return self.skipWaiting(); })
  );
});
self.addEventListener('activate', function (event) {
  event.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(keys.map(function (key) {
        return key === CACHE ? null : caches.delete(key);
      }));
    }).then(function () { return self.clients.claim(); })
  );
});
self.addEventListener('fetch', function (event) {
  if (event.request.method !== 'GET') { return; }
  event.respondWith(
    fetch(event.request).then(function (response) {
      if (response && response.ok && new URL(event.request.url).origin === self.location.origin) {
        var copy = response.clone();
        caches.open(CACHE).then(function (cache) { cache.put(event.request, copy); });
      }
      return response;
    }).catch(function () {
      return caches.match(event.request, { ignoreSearch: true });
    })
  );
});
