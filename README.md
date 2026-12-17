# Japan Family Trip — 5–17 Dec 2027

13-day road loop for 2 adults + 2 kids (about 5 and 8 in Dec 2027). Fly into
**Haneda**, out of **Narita**. No car for the five Tokyo nights; pick up a rental
in Kichijoji on Day 6, return it at Narita on Day 13.

Route: **Tokyo west side (5 nights) → Kawagoe → Chichibu (1 night) → Shuzenji,
Izu (3 nights) → Misaki tuna port → Aqua-Line → Kujukuri (1 night) → Kamogawa →
Sawara (1 night) → Boso no Mura → Narita (1 night)**.

## Files

| File | What it is |
|---|---|
| `Japan_Trip_Map.html` | Self-contained list page (open in any browser, works offline, ~2 MB with photos inlined) |
| `Japan_Trip_Itinerary_Dec5-17_2027.xlsx` | 10-sheet workbook — the master plan |
| `trip_content.py` | Days, day route waypoints, venue/JP-name index, itinerary rows, alt venues |
| `sheets_content.py` | The other 8 sheets as plain tuples |
| `extras_content.py` | **Most Popular Eats** sheet (42 researched places), 51 extra alt venues, and `ALT_RULES` per-card alternative map |
| `build_data.py` | Writes `trip_data.json`, `venues.json` and the workbook |
| `build_map.py` | Writes the HTML page |
| `deploy.sh` | Atomic copy to the personal Funnel host (`funnel-ttpl`) |
| `photos/` | 26 verified photos (Wikimedia Commons / Wikipedia, © their authors), resized to 760px JPEG q62, embedded as data URIs |
| `vendor/` | Leaflet 1.9.4 + Leaflet.markercluster (inlined into the HTML) |
| `geocode_final.json` | Venue coordinates used by the Map tab (Photon geocoder + manual fixes) |
| `preview/` | Desktop + mobile screenshots used for layout checks |

### Workbook sheets

1. **Itinerary** — 59 rows, day by day: time, activity, description, highlights, address, drive time + km, booking notes, hours
2. **Kid-Friendly Guide** — every kid stop in the order reached, plus 5 rainy-day / closure backups
3. **Must-See Attractions** — 32 places with highlights, practical notes, opening hours and "In Itinerary?"
4. **Food & Restaurants** — 21 meals, each with a top-ranked alternative
5. **Most Popular Eats** — 42 Tabelog-ranking / review-count leaders per area along the route (why known, what to order, queue strategy)
6. **Eat Local** — 27 dishes and local food types, with where to eat them
7. **Snacks & Street Food** — 24 items with where-to-find and price
8. **Drive & Park Guide** — IDP, ETC, tolls, child seats, parking, winter tyres, sunset, onsen etiquette
9. **Money & Cards** — card ranking for Japan spend and cash/IC-card rules (2027 T&Cs to confirm)
10. **Booking Checklist** — 17 items, when to book, cost estimates

## Build

```bash
PY=/home/openclaw/.hermes/tools/python-3.14.9+20261021-linux-x64/bin/python3   # has openpyxl + Pillow
cd ~/projects/japan-trip-2027
$PY build_data.py     # sheets -> trip_data.json, venues.json, xlsx
$PY build_map.py      # -> Japan_Trip_Map.html
./deploy.sh           # atomic publish to funnel-ttpl/japan-trip/index.html + files/xlsx
```

Edit `trip_content.py` / `sheets_content.py`, never the generated HTML or JSON.
There is no map pane: the page is a list, like the Oct 2026 China trip after the
map was removed.

## Google Maps integration

- Every card has **Google Maps** (search) and **Directions** (driving) links.
- Each day heading has **Open the day in Google Maps**, built from `DAYS[k]["route"]`
  waypoints via the Maps URLs API (`dir/?api=1&origin=…&destination=…&waypoints=…|…&travelmode=driving`).
- Link text prefers the **Japanese name** (`jp` on venues, `Japanese name` on food
  rows) plus address: Google resolves Japanese POIs far better from the Japanese
  name than from English. `NAME2JP` in `build_map.py` indexes venues, alt venues
  and the sheet columns; `findJp()` does exact, then longest-contained matching.
- Rows that are not places (arrive / fly / check-in / drive legs) get no buttons;
  sentence-like titles fall back to the address only.

## Map tab and photos

- **Tab order**: Plan, Map, Kids, Places, Food, Eat, Snacks, Drive, Money, Book. The Map
  tab renders Leaflet inline (`vendor/leaflet.js` + `markercluster.js`, no CDN), tiles from
  `/tiles/{z}/{x}/{y}.png` (Caddy already proxies OSM on the ttpl-1 host), and one pin per
  venue in `venues.json` with `lat`/`lng` from `geocode_final.json`.
- **Pins** are day-coloured teardrops numbered with the day. Popups carry name, Japanese
  name, address, Google Maps + Directions. `markercluster` groups them at low zoom (clusters
  take the day colour when a single-day chip is active). The day chips filter the map too.
- **No arrows on the map**: `body.tab-map #navrail{display:none}` — the prev/next paddles
  have no meaning there and covered the map.
- **Geocoding**: Nominatim returns 403 from this host. Photon (`photon.komoot.io`) works,
  but its hit must be validated against a city anchor parsed from the address (≤12 km) or
  it silently returns a same-named shop in another prefecture (Iseya → Fukuoka, Hasegawa →
  Kyoto). A dozen venues were fixed by hand and recorded in `geocode_final.json`.
- **Photos**: sourced via the English or Japanese Wikipedia pageimage API (lead image of
  the article), not free-text Commons search, which returns nothing for many Japanese
  POIs. Every new photo was checked on a contact sheet with vision: rejected the Kujukuri
  sea-only shot, the Kita-in statue close-up, the Misaki office block and a generic
  Shimokitazawa lane, and replaced them from the Japanese Wikipedia lead images.
  `PHOTO_MAP` fragments map photo → venue/card name; alt venues (`Mother Farm`,
  `Cup Noodles Museum`) carry `imageKey` too, so backup cards show their photo.
- Page weight: ~2.6 MB with 26 photos inlined. Tile requests go through the portal
  password (same origin), so nothing third-party is fetched from the user's browser.

## Backups, alternatives and popular eats

- **Every place card has alternatives.** 121 place cards (Plan 45, Kids 23, Places 32,
  Food 21) all render 3-8 swap-ins behind *Suggest alternatives*; the verification script
  asserts zero uncovered cards.
- **Rules engine**: `ALT_RULES` in `extras_content.py` maps card-name keywords to
  alternative names. `ruleAlts()` in `build_map.py` resolves a name to an `altVenue` or, if
  it is a main venue, to that venue record (so a plan stop can be suggested for another
  slot). `altsFor()` unions rule hits with the legacy Food-sheet alternative column and
  category backups, deduped by `aid`, capped at 14.
- **Where alternatives come from**: 77 alt venues (26 existing + 51 added) across 56 rules. Food swaps are
  real restaurants; place swaps are zoos/parks/shrines/museums or neighbouring districts
  (Tama Zoological Park, Zenpukuji Park, Asagaya, Kawagoe Hikawa Shrine, Joren Falls, Izu
  Animal Kingdom, Shirahama & Nojimazaki, Roadside Station Chichibu, etc.).
- **Reference tabs have no map/alt clutter**: Eat, Snacks, Drive, Money, Book suppress the
  Maps buttons; Popular suppresses alternatives (it is itself the alternatives list);
  logistics rows (Arrive, Check in, Drive, Pick up, Final tank, Fly home, Aqua-Line) get
  no Maps button even though a naive name match would resolve them.
- **Most Popular Eats** (42 rows) was built from Tabelog area rankings and review counts
  taken Dec 2026: Kichijoji (a tes souhaits!, Dans Dix ans, Ozasa, Mamezo, Chai Break,
  Tombo, Sakita, Kuguruso, Minmin, Un'yo), Koenji (Kitchen Nankai 4,400+ reviews,
  Agemonya, Shichimencho), Nakano (Menya Hashimoto, Daily Chico, Fukuro Chashu),
  Shimokitazawa (KALPASI, Kyu Yamutei, Hachigatsu), Kiyosumi (Fukagawa Kamasho, il tram,
  Fujimaru Brewery), Ueno/Yanaka (Niku no Suzuki, Izuei Honten), Kawagoe (Ogakiku,
  Ichinoya), Chichibu (Yamaju, Honke Hara, Irifune), Shuzenji (Nanaban, Gomiya, Tokujosoba
  Oto), Ito (Marugen 840 reviews, Gyorakutei), Misaki (Kurobatei 1,095 reviews),
  Kujukuri (Hamachaya Mukoujima, Kyouei), Sawara (Hasegawa, Yamada), Narita (Kawatoyo,
  Surugaya, Kikuya).
- Figures like "No.1 on Tabelog's Kichijoji popular ranking" are as displayed on the
  Dec 2026 ranking pages; rankings rotate monthly, so treat the ordering as a snapshot.

## Verification done

- `node --check` on the extracted script block.
- Headless Chrome: 59 cards in Plan, 14 day chips, 9 tabs; Food tab alternatives
  resolve (e.g. Little Spice → Rojiura Curry SAMURAI, Maguro Mart → Saigyo no
  Bansan); alt modal opens and carries a Maps link; search filter works.
- Mobile 390×844: `documentElement.scrollWidth === innerWidth` (390), paddles at
  bottom 826 ≤ 844; screenshots in `preview/`.
- Map tab (live, behind auth): 18/18 tiles load from `/tiles/`, 45 pins in clusters whose
  numbers sum to 45 (6 clusters + 3 pins on desktop; 42 + 3 on mobile), a cluster tap zooms
  in, Day 8 chip gives exactly 4 pins with the day-teal cluster colour, popup shows the
  Japanese-name Google Maps link, arrows hidden on the tab. Screenshots:
  `preview/live_map_desktop.png`, `live_map_mobile.png`, `live_map_mobile_day8.png`.
- Photos: Plan 23/59 cards and Places 24/32 carry a photo; lazy images load when scrolled
  in; Food cards have none (restaurants have no sourced photos).
- Alternatives coverage (headless Chrome, every tab, every card with a Maps button):
  Plan 45/45, Kids 23/23, Places 32/32, Food 21/21 = 121/121, min 3 and max 8 swaps each;
  alt modal opens from a venue-type swap ("Tama Zoological Park") with reason, address and
  two Maps links. Eat/Snacks/Drive/Money/Book show 0 Maps buttons; Popular shows 42 map
  cards and no alternative button.
- Popular tab renders 42 cards; workbook is 10 sheets / 270 rows.
- Nav paddles hidden on desktop (>820px) because the fixed bar covered card text
  there; arrow keys still step. On mobile the paddles remain, over a 100px pad.

## Date-sensitive claims (re-check before booking, ~Oct 2027)

- **Izu Shaboten Zoo capybara bath**: the 2026–27 season ran 21 Nov – 4 Apr,
  weekday bath 13:30–14:30, weekend 10:30–11:30 + 13:30–14:30. Confirm the
  2027–28 dates on the official site; Day 8 is a Sunday, so the two-bath schedule
  is what the plan assumes.
- **Kamogawa Sea World**: closes several weekdays each December for maintenance
  (its calendar is published monthly). Check the December 2027 calendar before
  locking Day 11; alternates are Mother Farm, Mt Nokogiri + Hota Elementary School.
- **Mother Farm**: closed some weekdays in December in recent years (14–18 Dec
  2026); strawberry picking is mid-Jan to May, NOT December.
- **Izu Fruit Park**: mikan picking Oct–Dec, reception 9:00–15:00 — the Day 7
  drive leaves Chichibu at 12:30 to arrive before 14:45.
- **Restaurant hours**: from Tabelog/guides as of late 2026 (Ogakiku closed Thu;
  Fukagawa Kamasho closed Mon, lunch-only Tue/Thu; Honke Hara closed Tue; Kawatoyo
  until eel sells out). Verify the week of travel on Google Maps.
- **Prices** are 2026–27 figures (Izu Shaboten ¥2,800/3,000 adult; Aqua-Line ETC
  ¥2,320 with a weekend-pricing revision from Apr 2027; Toyota child seat ¥1,650).
- **Cards**: 4-mpd caps and earn blocks in `Money & Cards` are from 2026 terms —
  confirm in each bank app before relying on them in Dec 2027.

## Research trail

Notes and saved page text: `~/research/japan-trip-2027/` (`fetch.log`, `pages/`).
Primary sources used for load-bearing facts: izushaboten.com, izupa.orepa.jp,
kamogawa-seaworld.jp, motherfarm.co.jp, tatemonoen.jp, tokyo-zoo.net, chichibu
tourism (chichibu-omotenashi.com / navi.city.chichibu.lg.jp), japan-guide.com
(Boso no Mura, Nokogiri), suigo-sawara.ne.jp, rent.toyota.co.jp, thestandardjapan
(car rental/IDP/ETC), gotokyo.org (Dec weather), c-nexco / Aqua-Line toll info,
Time Out Tokyo and Tokyo Local Guide (neighbourhood restaurants), tokyolocalguide,
theshimokitazawa.com, thejapanpro.com (Kiyosumi), michi-japan / japan-in-moments
(Jogasaki parking).
