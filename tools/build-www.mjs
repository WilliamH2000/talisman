// Copies the web app into www/ for the iOS shell. The web app itself stays at the repo root (GitHub Pages).
import { cpSync, rmSync, mkdirSync } from 'node:fs';
const files = ['index.html', 'app.js', 'styles.css', 'manifest.webmanifest', 'sw.js'];
const dirs = ['data', 'icons', 'vendor'];
rmSync('www', { recursive: true, force: true });
mkdirSync('www');
for (const f of files) cpSync(f, `www/${f}`);
for (const d of dirs) cpSync(d, `www/${d}`, { recursive: true });
console.log('www/ built');
