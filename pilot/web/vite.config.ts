import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// The built app is served at /app/ next to the old page at /.
export default defineConfig({
  plugins: [react()],
  base: '/app/',
  build: { outDir: '../public/app', emptyOutDir: true },
  server: { port: 5173, proxy: { '/api': 'http://127.0.0.1:8000' } },
});
