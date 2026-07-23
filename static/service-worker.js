const CACHE_NAME = 'crop-advisory-v1';

const STATIC_ASSETS = [
    '/',
    '/static/css/style.css',
    '/static/manifest.json',
    '/static/images/icon.png'
];

// Install: cache all static assets
self.addEventListener('install', function(event) {
    console.log('Service Worker Installing...');
    event.waitUntil(
        caches.open(CACHE_NAME).then(function(cache) {
            console.log('Caching static assets');
            return cache.addAll(STATIC_ASSETS);
        })
    );
    self.skipWaiting();
});

// Activate: delete old caches
self.addEventListener('activate', function(event) {
    console.log('Service Worker Activated');
    event.waitUntil(
        caches.keys().then(function(cacheNames) {
            return Promise.all(
                cacheNames
                    .filter(name => name !== CACHE_NAME)
                    .map(name => caches.delete(name))
            );
        })
    );
    self.clients.claim();
});

// Fetch: serve from cache, fall back to network
self.addEventListener('fetch', function(event) {
    // Only handle GET requests
    if (event.request.method !== 'GET') return;

    event.respondWith(
        caches.match(event.request).then(function(cachedResponse) {
            if (cachedResponse) {
                return cachedResponse; // Serve from cache
            }
            // Not in cache — fetch from network and cache it
            return fetch(event.request).then(function(networkResponse) {
                // Only cache valid responses for static assets
                if (
                    networkResponse &&
                    networkResponse.status === 200 &&
                    networkResponse.type === 'basic'
                ) {
                    const responseClone = networkResponse.clone();
                    caches.open(CACHE_NAME).then(function(cache) {
                        cache.put(event.request, responseClone);
                    });
                }
                return networkResponse;
            }).catch(function() {
                // Network failed and not in cache — show offline page
                if (event.request.destination === 'document') {
                    return caches.match('/');
                }
            });
        })
    );
});