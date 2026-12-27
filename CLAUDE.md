# Talisman — project brief for Claude

Talisman is William Hedley's editorial travel atlas: a small, hand-curated set of places per city, written in an original voice. Installable web app (PWA) on GitHub Pages: https://williamh2000.github.io/talisman/

## Working method
- Plan in small, verifiable steps, each with a clear "done" condition.
- Verify, don't assume: run `tools/stress_test.py` (Playwright, local server on :8766) before every publish; all tests must pass.
- Record every change in `CHANGELOG.md`.
- Keep usage lean.

## Structure
- `index.html`, `styles.css`, `app.js` — the app (vanilla JS, MapLibre GL in `vendor/`).
- `sw.js` — offline cache. Bump `VERSION` and the `?v=` query in `index.html` on every release.
- `ios/` — native iOS shell (Capacitor 9, Swift Package Manager). Web files are copied to `www/` by `npm run build`; `npm run ios` builds and syncs. Needs Node 24+. Never edit `ios/App/App/public/` (generated).
- `data/cities.json` — city index; `data/<slug>.json` — places (`id, name, category, area, address, lat, lng, note, maps, photo?`).

## Rules
- Coordinates come from OpenStreetMap (Nominatim), never guessed.
- Photos only from Wikimedia Commons with a free licence, credited on the place page.
- Notes are original Talisman copy, never copied from sources.
- Paris awaits William's own 50-place dataset.

## Design
Grey/white ground (#F3F3F1 / #FFFFFF), ink #111214, one blue accent #2347D6. Instrument Serif for names, Inter for UI. Refined, timeless, quietly modern.
