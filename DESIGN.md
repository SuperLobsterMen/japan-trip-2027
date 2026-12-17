# Design — Japan Trip 2027 page

## Shape

Static single-file page (`Japan_Trip_Map.html`) + 9-sheet workbook. Same visual
language and list-first UI as the China trip page (`~/projects/china-trip-2026`)
after its map was removed, with Amap deep links replaced by Google Maps.

## Data flow

```
trip_content.py ─┐
                 ├─ build_data.py ── trip_data.json + venues.json + xlsx
sheets_content.py┘
trip_data.json + venues.json + photos/ ── build_map.py ── Japan_Trip_Map.html
Japan_Trip_Map.html + xlsx ── deploy.sh ── funnel-ttpl/japan-trip/index.html
                                            funnel-ttpl/files/Japan_Trip_Itinerary_Dec5-17_2027.xlsx
```

- `trip_data.json` = {sheet: {title, headers, rows[]}}; the page renders every sheet
  from it with a per-sheet field spec (`SHEET_SPEC` in `build_map.py`).
- `venues.json` = venues (name, jp, addr, day, optional imageKey/food) + altVenues
  (isAlt records with altReason/must/hours/note) + days (name, color, route[]).
- Photos are base64 JPEGs inside the HTML so the page works offline and has no
  third-party origin to be blocked.

## Google Maps

- Search: `https://www.google.com/maps/search/?api=1&query=<enc>`
- Directions: `https://www.google.com/maps/dir/?api=1&destination=<enc>&travelmode=driving`
- Day route: Maps URLs with `origin`, `destination`, `waypoints` (pipe-separated) and
  `travelmode=driving`, built from `DAYS[k]["route"]`.
- Query string = Japanese name + address where resolvable; the Japanese name is
  what makes Google land on the exact POI (English-only names often miss small
  restaurants). Non-place rows get no buttons.

## Decisions

- **No car in Tokyo**: five nights in Kichijoji on trains; rental picked up Day 6 at
  a Kichijoji branch (avoids Tokyo hotel parking ~¥1,500–3,500/night and expressway
  tolls for days the car would sit still).
- **Loop, not a base**: Tokyo → Chichibu → Izu → Miura → Boso → Narita uses each
  drive leg to reach the next area, and ends at the departure airport.
- **December specifics**: sunset ~16:27–16:30 shapes every day; Izu is milder than
  Tokyo; Chichibu can ice up; strawberry picking does not exist in early December
  (so Mother Farm is a backup, not a headline); mikan picking does (Izu Fruit Park).
- **Alternatives must resolve**: `altsFor()` only renders suggestions that map to a
  structured `ALT_VENUES` record via `findAltVenue()`; free text that resolves to
  nothing is dropped (same rule as the China page).
- **No server-side state**: the China page's `/api/spend` spend tracker was
  specific to that card list; here `Money & Cards` is a static sheet, so the page
  has no API dependency.

## Map tab

- `renderMap()` builds a Leaflet map in `#mapwrap` (height `clamp(340px, 64dvh, 600px)`),
  tiles from `/tiles/{z}/{x}/{y}.png` (same origin, behind the portal password), pins from
  `venues.json` records that carry `lat`/`lng`.
- Pins: `L.divIcon` teardrop `.mkpin` coloured by `COLORS[day]` and numbered with the day;
  popup = day pill, English name, Japanese name, address, Google Maps + Directions.
- Overlap: `L.markerClusterGroup` with `maxClusterRadius: 44` and a custom
  `iconCreateFunction` (`.clwrap2` bubble, 34/40/46px by count; day colour when a single-day
  chip is active, dark blue for "all").
- Day chips reuse `activeDay`, so the map is filtered to one day by the same control as
  the lists. `renderPanel()` toggles `body.tab-map`, which hides `#navrail` on the map.
- Leaflet + markercluster are read from `vendor/` and inlined into the HTML; no CDN and no
  API key. Tiles are the only network request and they are first-party.

## Alternatives engine and Popular sheet

- `venues.json.altVenues` holds 77 alternative records (aid `aN`); main venues carry
  `aid` `vN` as well, so `openAlt()` can show either.
- `venues.json.altRules` = `[{k:[keywords], a:[place names]}]` (56 rules from
  `extras_content.ALT_RULES`). In JS, `ruleAlts(name)` matches card titles against `k` and
  resolves each `a` entry through `findAnyPlace()` (exact alt name → alt containment →
  exact venue name → venue containment). `altsFor()` unions rule hits with the Food-sheet
  alternative column and category backups, dedupes by `aid`, caps at 14.
- Reference sheets suppress map links (`noMap` for Eat/Snacks/Drive/Money/Book);
  `Most Popular Eats` suppresses alternatives (`noAlts`); logistics rows return an empty
  Maps query in `gmapQuery()` before any name matching.
- New sheet `Most Popular Eats` (tab "Popular", 42 rows) is static data in
  `extras_content.py`, built from Dec 2026 Tabelog area rankings and review counts; it is
  ordered by area along the route.

## Photos

- 26 photos in `photos/`, 760px JPEG q62, embedded as data URIs in `payload.images`.
- `PHOTO_MAP` maps a slug to name fragments; `photo_slug_for()` assigns `imageKey` to
  matching venues and alt venues; `photoFor()` picks the longest matching venue name in a
  card title.
- Sourcing rule: Wikipedia pageimage API (en, then ja) beat Commons free-text search, which
  returned nothing for most Japanese POIs. Each photo was checked on a contact sheet.
- Geocoding: Photon + city-anchor validation, hand-fixed values in `geocode_final.json`.

## Known constraints

- `#navrail` (prev/next paddles) is hidden above 820px because the fixed bottom bar
  overlapped card text on desktop; arrow keys still step. On mobile it stays with a
  100px bottom pad on the panel.
- Prices and December closure calendars are 2026–27 season facts; the README lists
  every one to re-check before booking in 2027.
