# Talisman — Editorial Atlas

A small, hand-curated atlas of European cities, as an installable web app (PWA).

- `data/cities.json` — the city index; `data/<city>.json` — places for each city
- Cities: Paris (awaiting the Talisman Paris 50 dataset), London, Rome, Lisbon, Copenhagen, Milan, Vienna, Barcelona, Berlin, Amsterdam
- Places researched with Condé Nast Traveller, Wallpaper*, Monocle, Kinfolk, AFAR, Spotted by Locals and others; all notes are original Talisman copy.
- Map: MapLibre GL with OpenFreeMap vector tiles (© OpenMapTiles, © OpenStreetMap contributors), recoloured to the Talisman palette.

Open on a phone and "Add to Home Screen".


## iOS app
The `ios/` folder is an Xcode project that wraps this web app (Capacitor 9).
On a Mac with Xcode and Node 24+:

```
npm install
npm run ios     # copies the web files into the app
npm run open    # opens Xcode
```

In Xcode: choose the App target › Signing & Capabilities › pick your Team, select your iPhone, press Run.
