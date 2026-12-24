import { createHash } from 'node:crypto'
import { readdirSync, readFileSync, statSync, writeFileSync } from 'node:fs'
import { join, relative } from 'node:path'
import { defineConfig, type Plugin } from 'vite'
import react from '@vitejs/plugin-react'

const BASE = '/family-roots-archive/'

function walkFiles(dir: string): string[] {
  return readdirSync(dir).flatMap((entry) => {
    const full = join(dir, entry)
    return statSync(full).isDirectory() ? walkFiles(full) : [full]
  })
}

function pwaServiceWorker(): Plugin {
  return {
    name: 'family-roots-pwa-sw',
    apply: 'build',
    closeBundle() {
      const dist = join(process.cwd(), 'dist')
      const files = walkFiles(dist)
        .map((file) => relative(dist, file).replaceAll('\\', '/'))
        .filter((file) => file !== 'sw.js' && file !== '.nojekyll')

      const precache = [...new Set([
        BASE,
        `${BASE}index.html`,
        ...files.map((file) => `${BASE}${file}`),
      ])]
      const hash = createHash('sha1')
      hash.update(BASE)
      for (const file of files) {
        hash.update(file)
        hash.update(readFileSync(join(dist, file)))
      }
      const version = hash.digest('hex').slice(0, 10)
      const source = `/* משפחת סגל — service worker */
const CACHE = 'family-roots-${version}';
const PRECACHE = ${JSON.stringify(precache, null, 2)};
const DATA_PATH = '${BASE}data/family-tree.json';

self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE);
    await Promise.all(PRECACHE.map(async (url) => {
      const response = await fetch(url);
      if (!response.ok) throw new Error('Precache failed: ' + url);
      await cache.put(url, response);
    }));
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((key) => key.startsWith('family-roots-') && key !== CACHE).map((key) => caches.delete(key))))
      .then(() => self.clients.claim()),
  );
});

self.addEventListener('fetch', (event) => {
  const request = event.request;
  if (request.method !== 'GET') return;

  const url = new URL(request.url);
  if (url.hostname === 'api.github.com') return;

  if (url.pathname === DATA_PATH || url.pathname.endsWith('/data/family-tree.json')) {
    event.respondWith(networkFirst(request));
    return;
  }

  if (request.mode === 'navigate') {
    event.respondWith(networkFirst(request, '${BASE}index.html'));
    return;
  }

  if (url.origin === self.location.origin) {
    event.respondWith(cacheFirst(request));
    return;
  }

  event.respondWith(networkFirst(request));
});

async function networkFirst(request, fallbackUrl) {
  const cache = await caches.open(CACHE);
  try {
    const fresh = await fetch(request);
    if (fresh && fresh.ok) cache.put(request, fresh.clone());
    return fresh;
  } catch (error) {
    const cached = await cache.match(request);
    if (cached) return cached;
    if (fallbackUrl) {
      const fallback = await cache.match(fallbackUrl);
      if (fallback) return fallback;
    }
    throw error;
  }
}

async function cacheFirst(request) {
  const cache = await caches.open(CACHE);
  const cached = await cache.match(request);
  if (cached) return cached;
  const fresh = await fetch(request);
  if (fresh && fresh.ok) cache.put(request, fresh.clone());
  return fresh;
}
`
      writeFileSync(join(dist, 'sw.js'), source)
    },
  }
}

export default defineConfig({
  plugins: [react(), pwaServiceWorker()],
  base: BASE,
})
