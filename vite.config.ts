import { defineConfig } from 'vite';
import { existsSync, readFileSync, statSync, writeFileSync } from 'node:fs';

// Drops small image versions whose original was replaced later, so visitors never see an outdated photo.
const dropStaleThumbs = () => ({
  name: 'drop-stale-thumbs',
  apply: 'build' as const,
  writeBundle(options: { dir?: string }) {
    const list = `${options.dir || 'dist'}/data/thumbs.json`;
    if (!existsSync(list)) return;
    const thumbs = JSON.parse(readFileSync(list, 'utf8'));
    for (const path of Object.keys(thumbs)) {
      const original = `public${path}`;
      if (!existsSync(original) || statSync(original).size !== thumbs[path].bytes) delete thumbs[path];
    }
    writeFileSync(list, JSON.stringify(thumbs));
  },
});

export default defineConfig({
  base: './',
  plugins: [dropStaleThumbs()],
  server: {
    host: '0.0.0.0',
    port: 3000,
    allowedHosts: true,
  },
  preview: {
    host: '0.0.0.0',
    port: 3000,
    allowedHosts: true,
  },
});
