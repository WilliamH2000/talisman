# Talisman changelog

## 1.2 — 60 new places — 29 Dec 2026
**Paris, London and Rome: 20 more each** (Paris 54, London 51, Rome 52; 373 places in total)
- Paris: Musée de la Chasse et de la Nature, Gustave Moreau, Cernuschi, Cité de l'architecture, Arts Décoratifs, Saint-Étienne-du-Mont, Bibliothèque Sainte-Geneviève, Grandes Serres, Square du Vert-Galant, Parc Monceau, Ten Belles, Little Red Door, Clown Bar, Le Baratin, Yvon Lambert, E. Dehillerin, Astier de Villatte, Pavillon Suisse, Marmottan Monet, Cluny.
- London: Courtauld, Dulwich Picture Gallery, Estorick Collection, Whitechapel Gallery, Wellcome Collection, Chelsea Physic Garden, Phoenix Garden, Hampstead Pergola, Christ Church Spitalfields, Brunswick Centre, Wilton's Music Hall, London Review Bookshop, Heywood Hill, Quality Chop House, E. Pellicci, Maison Bertaux, Gordon's Wine Bar, Ye Olde Mitre, James Smith & Sons, Labour and Wait.
- Rome: Museo Andersen, Museo Mario Praz, Galleria Spada, Palazzo Barberini, Santa Prassede, Santo Stefano Rotondo, Santi Quattro Coronati, Roseto Comunale, Orto Botanico, Parco degli Acquedotti, Villa Torlonia, Jubilee Church, Biblioteca Vallicelliana, Da Cesare al Casaletto, Da Remo, Pasticceria Regoli, Il Goccetto, Freni e Frizioni, Santa Sabina, Antica Erboristeria Romana.
- Every coordinate from OpenStreetMap (Nominatim). Santa Costanza and Ai Monasteri were dropped because OSM had no usable point; Santa Sabina and Antica Erboristeria Romana took their places.
- 43 of the 60 have a freely licensed Wikimedia Commons photo, matched by location and checked by eye. Logos, a coat of arms, a non-free painting and neighbouring buildings were rejected. The other 17 (mostly bars, cafés and shops) use the hand-drawn sketch.
- All notes are original Talisman copy. Web release v22.

## 1.1 — iOS app shell — 27 Dec 2026
**Native iPhone app (Capacitor 9)**
- New `ios/` Xcode project wraps the same web app, bundled on the phone (no website load), app ID `com.williamhedley.talisman`, iOS 16+.
- Native share sheet (shares the public web link), haptic taps on pins and on save/visited, light status bar over the imagery.
- App icon from the needle mark; launch screen in the grey ground with the needle (lower half in ink so it reads on grey).
- Location permission text added; export-compliance flag set (no custom encryption).
- Inside the app: no service worker, no "Add to Home Screen" prompts.
- `npm run ios` rebuilds `www/` from the web files and syncs it into Xcode.
- Web release bumped to v21. Stress suite 15/15, plus a simulated-native check (haptics, share, no SW, no install prompt, no errors).

## 1.0 beta — 29 Nov 2026
**Photography first**
- 142 more places now have openly licensed Wikimedia Commons photographs (218 of 313 in total). Every match was checked by location, and about 45 wrong-subject results (neighbouring buildings, streets, maps, unrelated paintings) were rejected by hand.
- Hand-drawn sketches now appear only for the 95 places with no usable licensed photo.

**High-production interface**
- Opening screen: a full-screen, slowly crossfading photograph of each city behind the wordmark, with a white call to action.
- Place view: opens full-screen over the map with a large hero photograph, the title set over the image, a frosted mini header that appears as you scroll, a facts panel, and the round action row.
- Each city opens with a "Highlights" rail of large photo cards; list rows use larger imagery.
- Status bar now sits over the imagery on iPhone (translucent).

Stress suite: 15/15 (new test: highlights rail and full-screen place view open, scroll and close).

## 0.9 — 29 Nov 2026
- **Hand-drawn sketches** for places without a photo: 15 faint pencil drawings (church, tower, colonnade, palazzo, arcade, tree, cemetery, viewpoint, book, cup, place setting, glass, awning, bed, frame), each doubled and given a slight hand-made wobble with an SVG displacement filter.
- Each place gets the sketch that represents it, chosen from its name (e.g. churches, towers, gardens, markets, viewpoints) and falling back to its category.
- Shown in list thumbnails, the nearby carousel, and as a soft hero at the top of the place page, where it draws itself in.
- Stress suite 14/14.

## 0.8 — 29 Nov 2026
Reference points: Apple Maps place cards (circular action row), Airbnb (image-led cards and carousels), editorial city guides (photographic covers).
- **Logo:** reduced to a single needle on black, blue to the north. Nothing else.
- **City cards** are now full-bleed photographs (Wikimedia Commons, credited on the card) with the city name set in serif over a soft shade.
- **Places sheet** opens with an editorial city title.
- **Place pages:** edge-to-edge rounded photo with the credit laid over it, larger title, the note set as a serif pull quote, and a circular action row: Walk, Save, Been, Share (native share sheet, or copies the link) and Maps.
- **Nearby, on foot** is now a swipeable carousel of six picture cards; places without a photo get a typographic tile (large serif initial) instead of an empty grey square.
- Stress suite 14/14; verified live with no page errors.

## 0.7 — 29 Nov 2026
- **New logo:** a black tile with one thin white ring crossed by a single needle, blue to the north. A compass reduced to one gesture.
- **Motion:** opening screen settles in a staggered sequence; city lists cascade in; place pages slide in from the right and the list slides back; the city name crossfades when it changes.
- **Photos:** soft shimmer while loading, then a slow drift-in; list thumbnails fade in.
- **Micro-interactions:** springy sheet snapping, press states on buttons, chips and tabs, a pop on Save/Been (plus a tiny vibration on Android); saving no longer re-flies the map.
- City overviews frame the closest ~75% of places, so dense centres fill the screen.
- All motion is switched off for people who set "reduce motion". Stress suite 14/14.

## 0.6 — 29 Nov 2026
- **Pin lag fixed:** pins are now drawn by the map itself on the GPU (a symbol layer) instead of as separate page elements, so they move in lockstep while panning and zooming, including on iPhone.
- Pins are drawn at 3x resolution for sharp Retina rendering, and scale smoothly with zoom (smaller when zoomed out).
- The selected place shows its name under the pin.
- Your location dot is also drawn by the map, so it no longer lags either.
- Verified live: pins render, tapping a pin opens that place, no page errors. Stress suite 14/14.

## 0.5 — 29 Nov 2026
**Design**
- New palette: grey and white ground, near-black text, a single refined blue for actions and selection.
- Type: Instrument Serif for names and headings, Inter for interface text.
- Frosted-glass header and locate button, segmented Atlas/Saved control, filled chips (black when active), larger rounded cards and pill buttons.
- Map recoloured to cool greys with white streets; seals in white with black rings, blue when selected; seals shrink when zoomed out so dense centres stay legible.
- New app icon: black tile, white bezel, blue north needle.

**Robustness (found by stress testing, see `tools/stress_test.py`)**
- Malformed share links no longer crash the app (URI decoding is now safe).
- A city file that fails to load shows a message and keeps you where you were, instead of leaving an empty map.
- Rapid city switching can no longer leave a half-loaded city (the last tap wins).
- On wide screens the city cards no longer overflow off the left edge.
- If the map cannot start (no WebGL, blocked script) the guide falls back to a full-screen list.
- Returning from a place keeps your place in the list; Escape closes dialogs and places.
- Map markers are announced by place name to screen readers (MapLibre had labelled them all "Map marker").
- Respects "reduce motion".

Stress suite: 14/14 passing (storage blocked, index 500, broken city, malformed links, location denied, rapid switching, hostile search input, rapid open/close, 320px and 1440px overflow, no WebGL, offline reload, broken photo).

## 0.4 — 26 Nov 2026
- 202 new places (313 total, 30–34 per city); city overview frames the centre.

## 0.3 — 26 Nov 2026
- Milan, Vienna, Barcelona, Berlin, Amsterdam; NAMI Hi-Fi; Wikimedia Commons photos with credits; Google Maps link on every place.

## 0.2 — 26 Nov 2026
- London, Rome, Lisbon, Copenhagen; vector map; compass-seal icon; city picker, search, nearby-on-foot.

## 0.1 — 17 Nov 2026
- First Paris beta as an installable PWA.
