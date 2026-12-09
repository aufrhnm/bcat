import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://aufrhnm.github.io',
  base: '/bcat',
  // Emit lesson-01.html (not lesson-01/index.html) so the landing's
  // lessons/lesson-01.html links keep working.
  build: { format: 'file' },
});
