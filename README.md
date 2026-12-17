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
| `Japan_Trip_Itinerary_Dec5-17_2027.xlsx` | 9-sheet workbook — the master plan |
| `trip_content.py` | Days, day route waypoints, venue/JP-name index, itinerary rows, alt venues |
| `sheets_content.py` | The other 8 sheets as plain tuples |
| `build_data.py` | Writes `trip_data.json`, `venues.json` and the workbook |
| `build_map.py` | Writes the HTML page |
| `deploy.sh` | Atomic copy to the personal Funnel host (`funnel-ttpl`) |
| `photos/` | Wikimedia Commons photos, resized to 1000px JPEG, embedded as data URIs |
| `preview/` | Desktop + mobile screenshots used for layout checks |

### Workbook sheets

1. **Itinerary** — 59 rows, day by day: time, activity, description, highlights, address, drive time + km, booking notes, hours
2. **Kid-Friendly Guide** — every kid stop in the order reached, plus 5 rainy-day / closure backups
3. **Must-See Attractions** — 32 places with highlights, practical notes, opening hours and "In Itinerary?"
4. **Food & Restaurants** — 21 meals, each with a top-ranked alternative
5. **Eat Local** — 27 dishes and local food types, with where to eat them
6. **Snacks & Street Food** — 24 items with where-to-find and price
7. **Drive & Park Guide** — IDP, ETC, tolls, child seats, parking, winter tyres, sunset, onsen etiquette
8. **Money & Cards** — card ranking for Japan spend and cash/IC-card rules (2027 T&Cs to confirm)
9. **Booking Checklist** — 17 items, when to book, cost estimates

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

## Verification done

- `node --check` on the extracted script block.
- Headless Chrome: 59 cards in Plan, 14 day chips, 9 tabs; Food tab alternatives
  resolve (e.g. Little Spice → Rojiura Curry SAMURAI, Maguro Mart → Saigyo no
  Bansan); alt modal opens and carries a Maps link; search filter works.
- Mobile 390×844: `documentElement.scrollWidth === innerWidth` (390), paddles at
  bottom 826 ≤ 844; screenshots in `preview/`.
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
