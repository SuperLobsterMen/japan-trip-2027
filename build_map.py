#!/usr/bin/env python3
"""Build Japan_Trip_Map.html — same list UI as the China trip page, with Google Maps deep links."""
import base64
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "Japan_Trip_Map.html"
VENDOR = HERE / "vendor"
LEAFLET_CSS = ((VENDOR / "leaflet.css").read_text(encoding="utf-8")
               + "\n" + (VENDOR / "MarkerCluster.css").read_text(encoding="utf-8")
               + "\n" + (VENDOR / "MarkerCluster.Default.css").read_text(encoding="utf-8"))
LEAFLET_JS = ((VENDOR / "leaflet.js").read_text(encoding="utf-8")
              + "\n" + (VENDOR / "markercluster.js").read_text(encoding="utf-8"))

vd = json.load(open(HERE / "venues.json", encoding="utf-8"))
venues = list(vd["venues"])
days = vd["days"]
sheets = json.load(open(HERE / "trip_data.json", encoding="utf-8"))
ALT_VENUES = list(vd.get("altVenues") or [])
for n, v in enumerate(venues):
    v["id"] = n
    v["aid"] = "v" + str(n)
for n, v in enumerate(ALT_VENUES):
    v["aid"] = "a" + str(n)

PHOTO_MAP = [
    ("inokashira", ["Inokashira"]),
    ("yanaka-ginza", ["Yanaka Ginza"]),
    ("kiyosumi-gardens", ["Kiyosumi Gardens"]),
    ("kawagoe", ["Kawagoe"]),
    ("chichibu-shrine", ["Chichibu Shrine"]),
    ("shuzenji", ["Shuzenji Temple"]),
    ("jogashima", ["Jogashima"]),
    ("kamogawa-seaworld", ["Kamogawa Sea World"]),
    ("naritasan", ["Naritasan"]),
    ("harmonica-yokocho", ["Harmonica Yokocho"]),
    ("shimokitazawa", ["Shimokitazawa"]),
    ("edo-tatemonoen", ["Edo-Tokyo Open Air"]),
    ("ebisu-garden-place", ["Ebisu Garden Place"]),
    ("jogasaki-coast", ["Jogasaki"]),
    ("izu-shaboten", ["Izu Shaboten Zoo"]),
    ("kawazu-falls", ["Kawazu Seven Waterfalls"]),
    ("sawara", ["Sawara"]),
    ("boso-no-mura", ["Boso no Mura"]),
    ("koenji", ["Koenji"]),
    ("monzen-nakacho", ["Monzen-nakacho", "Tomioka"]),
    ("fukagawa-edo-museum", ["Fukagawa Edo Museum"]),
    ("kita-in", ["Kita-in"]),
    ("mother-farm", ["Mother Farm"]),
    ("cupnoodles-museum", ["Cup Noodles Museum", "Cupnoodles"]),
    ("nakano-broadway", ["Nakano Broadway"]),
    ("kichijoji-sunroad", ["Kichijoji"]),
]
IMGDIR = HERE / "photos"
PHOTOS = {}
for slug, frags in PHOTO_MAP:
    f = IMGDIR / (slug + ".jpg")
    if f.exists():
        PHOTOS[slug] = {"data": "data:image/jpeg;base64," + base64.b64encode(f.read_bytes()).decode(), "frags": frags}


def photo_slug_for(name):
    n = (name or "").lower()
    for slug, meta in PHOTOS.items():
        for frag in meta["frags"]:
            if frag.lower() in n:
                return slug
    return ""


for v in venues:
    if not v.get("imageKey"):
        sl = photo_slug_for(v.get("name"))
        if sl:
            v["imageKey"] = sl
for v in ALT_VENUES:
    if not v.get("imageKey"):
        sl = photo_slug_for(v.get("en") or v.get("name"))
        if sl:
            v["imageKey"] = sl


def _split_alts(txt):
    if not txt or not isinstance(txt, str):
        return []
    t = txt.strip()
    if t in ("\u2014", "-", ""):
        return []
    parts = re.split(r"\s*;\s*|\s+OR\s+|\s+or\s+", t)
    return [p.strip() for p in parts if len(p.strip()) > 3]


ALTS = {}
for rec in (sheets.get("Food & Restaurants", {}).get("rows") or []):
    rest = str(rec.get("Restaurant") or "").strip()
    items = _split_alts(rec.get("Alternative (Top-ranked)"))
    if not rest or not items:
        continue
    ALTS[rest] = items
    short = rest.split(" (")[0].strip()
    if short:
        ALTS[short] = items
    jp = str(rec.get("Japanese name") or "").strip()
    if jp:
        ALTS[jp] = items

BACKUPS_BY_CAT = {}
for rec in (sheets.get("Must-See Attractions", {}).get("rows") or []):
    status = str(rec.get("In Itinerary?") or "")
    cat = str(rec.get("Category") or "").strip()
    if status.upper().startswith("NO") and cat:
        BACKUPS_BY_CAT.setdefault(cat, []).append(
            (str(rec.get("Venue") or "").strip(), str(rec.get("Practical notes") or "").strip()))

ORDER = ["Itinerary", "Map", "Kid-Friendly Guide", "Must-See Attractions", "Food & Restaurants",
         "Most Popular Eats", "Eat Local", "Snacks & Street Food", "Drive & Park Guide", "Money & Cards", "Booking Checklist"]
LABELS = {"Itinerary": "Plan", "Map": "Map", "Kid-Friendly Guide": "Kids", "Must-See Attractions": "Places",
          "Food & Restaurants": "Food", "Most Popular Eats": "Popular", "Eat Local": "Eat", "Snacks & Street Food": "Snacks",
          "Drive & Park Guide": "Drive", "Money & Cards": "Money", "Booking Checklist": "Book"}

payload = {
    "venues": venues,
    "days": days,
    "sheets": {k: sheets[k] for k in ORDER if k in sheets},
    "order": list(ORDER),
    "labels": LABELS,
    "alts": ALTS,
    "altRules": vd.get("altRules") or [],
    "altVenues": ALT_VENUES,
    "backupsByCat": BACKUPS_BY_CAT,
    "images": {k: v["data"] for k, v in PHOTOS.items()},
}
DATA_JS = json.dumps(payload, ensure_ascii=False)
print("venues:", len(venues), "| alt venues:", len(ALT_VENUES), "| payload KB:", round(len(DATA_JS) / 1024, 1))

html = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#1a73e8">
<title>Japan Family Trip — 5-17 Dec 2027</title>
<style>__LEAFLET_CSS__</style>
<style>
:root{
  --blue:#1a73e8; --text:#202124; --sub:#5f6368; --line:#dadce0;
  --bg:#fff; --panel:#fff; --hover:#f1f3f4; --mapbg:#e8eaed;
  --shadow:0 1px 2px rgba(60,64,67,.3),0 1px 3px 1px rgba(60,64,67,.15);
}
*{box-sizing:border-box}
html,body{margin:0;height:100%;overscroll-behavior-y:none}
body{
  font-family:Roboto,-apple-system,"Segoe UI","Helvetica Neue",Arial,"PingFang SC","Microsoft YaHei",sans-serif;
  color:var(--text);background:var(--bg);-webkit-font-smoothing:antialiased;
}
button{font-family:inherit;cursor:pointer}

#appbar{
  position:relative;z-index:1200;display:flex;align-items:center;gap:10px;
  padding:10px 14px;background:var(--bg);border-bottom:1px solid var(--line);
  flex-wrap:wrap;
}
#brand{font-size:16px;font-weight:600;white-space:nowrap;display:flex;align-items:center;gap:6px}
#searchwrap{position:relative;flex:1 1 220px;min-width:170px}
#search{
  width:100%;padding:11px 14px 11px 40px;border:1px solid var(--line);border-radius:24px;
  font-size:14px;outline:none;background:var(--bg);color:var(--text);box-shadow:var(--shadow);
}
#search:focus{border-color:var(--blue);box-shadow:0 1px 6px rgba(26,115,232,.35)}
#searchwrap svg{position:absolute;left:13px;top:50%;transform:translateY(-50%);opacity:.55;pointer-events:none}
#searchclear{
  position:absolute;right:8px;top:50%;transform:translateY(-50%);border:0;background:transparent;
  font-size:18px;color:var(--sub);display:none;padding:4px 8px;line-height:1;
}
#searchclear.on{display:block}
#chips{display:flex;gap:6px;flex-wrap:wrap;align-items:center}
.chip{
  border:1px solid var(--line);background:var(--bg);color:var(--text);border-radius:16px;
  padding:7px 13px;font-size:13px;white-space:nowrap;transition:background .12s;
}
.chip:hover{background:var(--hover)}
.chip.active{background:var(--blue);border-color:var(--blue);color:#fff}

#container{display:flex;height:calc(100% - 57px);min-height:0}
#sidebar{
  width:100%;flex:1 1 auto;background:var(--panel);border-right:1px solid var(--line);
  display:flex;flex-direction:column;min-height:0;
}
#tabs{
  display:flex;overflow-x:auto;border-bottom:1px solid var(--line);background:var(--bg);
  scrollbar-width:none;flex:0 0 auto;-ms-overflow-style:none;
}
#tabs::-webkit-scrollbar{display:none}
.tab{
  border:0;background:transparent;padding:13px 15px;font-size:13.5px;color:var(--sub);
  border-bottom:3px solid transparent;white-space:nowrap;font-weight:500;
}
.tab:hover{background:var(--hover);color:var(--text)}
.tab.active{color:var(--blue);border-bottom-color:var(--blue);font-weight:600}
#panel{flex:1 1 auto;overflow-y:auto;padding:14px 14px 104px;min-height:0;-webkit-overflow-scrolling:touch}

.sec-title{font-size:12px;text-transform:uppercase;letter-spacing:.7px;color:var(--sub);font-weight:600;margin:0 0 10px}
.card{
  background:var(--bg);border:1px solid var(--line);border-radius:10px;margin-bottom:9px;
  overflow:hidden;transition:box-shadow .12s;
}
.card:hover{box-shadow:var(--shadow)}
.card-head{padding:11px 13px}
.card.active{border-color:var(--blue);box-shadow:0 0 0 2px rgba(26,115,232,.18)}
.row1{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap;margin-bottom:3px}
.daytag{font-size:11px;font-weight:700;color:#fff;padding:2px 8px;border-radius:10px;white-space:nowrap;flex:0 0 auto}
.tm{font-size:12px;color:var(--blue);font-weight:600;white-space:nowrap}
.cname{font-size:14.5px;font-weight:600;line-height:1.32;flex:1 1 100%}
.cdesc{font-size:13px;line-height:1.52;color:#3c4043;margin:6px 0 0}
.fields{margin-top:8px;display:flex;flex-direction:column;gap:5px}
.f{font-size:12.5px;line-height:1.5;display:flex;gap:7px;align-items:flex-start}
.f .k{color:var(--sub);flex:0 0 96px;font-weight:600}
.f .v{color:#3c4043;flex:1 1 auto;word-break:break-word}
.amaprow{display:flex;gap:7px;flex-wrap:wrap;margin-top:10px}
a.amapbtn{
  display:inline-flex;align-items:center;gap:7px;text-decoration:none;
  font-size:15px;font-weight:700;letter-spacing:.2px;
  padding:12px 19px;border-radius:22px;min-height:44px;
  background:#0b57d0 !important;color:#fff !important;
  border:1.5px solid #0b57d0 !important;
  box-shadow:0 1px 3px rgba(11,87,208,.35);text-shadow:none
}
a.amapbtn:hover{background:#0a4bb5 !important;border-color:#0a4bb5 !important;color:#fff !important}
a.amapbtn:active{background:#083d94 !important}
a.amapbtn.alt{background:#fff !important;color:#0b57d0 !important;border:1.5px solid #0b57d0 !important;box-shadow:none}
a.amapbtn.alt:hover{background:#e8f0fe !important;color:#0b57d0 !important}
a.amapbtn:visited{color:#fff !important}
a.amapbtn.alt:visited{color:#0b57d0 !important}
#dayroute{display:inline-flex;align-items:center;gap:6px;margin:2px 0 8px;padding:8px 12px;border-radius:18px;
  background:#e8f0fe;color:#0b57d0 !important;font-size:12.5px;font-weight:700;text-decoration:none;border:1px solid #c6dafc}
#dayroute:hover{background:#d2e3fc}
#altmodal{display:none;position:fixed;inset:0;z-index:2000}
#altmodal.on{display:block}
.am-bg{position:absolute;inset:0;background:rgba(32,33,36,.5)}
.am-card{
  position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);
  width:min(420px,calc(100vw - 32px));max-height:80dvh;overflow:auto;
  background:#fff;border-radius:14px;padding:16px 16px 18px;
  box-shadow:0 8px 30px rgba(0,0,0,.3)
}
.am-card h3{margin:8px 0 6px;font-size:16.5px;line-height:1.3;padding-right:26px}
.am-cn{font-size:13px;color:#3c4043;margin:0 0 6px}
.am-sub{font-size:12px;color:var(--sub);margin-bottom:8px;font-style:italic}
.am-x{position:absolute;right:10px;top:8px;border:0;background:none;font-size:24px;line-height:1;cursor:pointer;color:#5f6368}
.am-desc{font-size:13px;line-height:1.55;color:#3c4043;margin:6px 0 10px}
.cardimg{width:100%;height:150px;object-fit:cover;display:block;border-bottom:1px solid var(--line)}
.altwrap{margin-top:9px;border-top:1px dashed var(--line);padding-top:8px}
.altbtn{border:1px solid var(--line);background:#fff;color:#1967d2;font-size:12.5px;font-weight:600;
  padding:6px 11px;border-radius:16px;cursor:pointer;display:inline-flex;align-items:center;gap:5px}
.altbtn:hover{background:#e8f0fe;border-color:#c6dafc}
.altbtn span+span{display:none}
.altbtn .lbl{display:inline}
.altlist{display:none;margin-top:8px;gap:6px;flex-direction:column}
.altlist.open{display:flex}
.altitem{background:#f8f9fa;border-left:3px solid #1a73e8;border-radius:0 6px 6px 0;
  padding:7px 10px;font-size:12.5px;line-height:1.45;color:#3c4043}
.altitem .nm{display:block;color:#1967d2;font-weight:600;margin-bottom:2px}
.altitem .cnline{display:block;font-size:11.5px;color:#5f6368}
.altitem .rsn{display:block;margin-top:2px}
.altitem .mo{display:block;font-size:11.5px;color:var(--sub);margin-top:2px}
.altitem.go{cursor:pointer}
.altitem.go:hover{background:#e8f0fe}
.althint{font-size:11.5px;color:var(--sub);margin-top:6px}
@media (min-width:821px){#navrail{display:none}}  /* desktop uses the arrow keys; the bar would cover card text */
#navrail{
  position:fixed;left:0;right:0;bottom:0;z-index:900;
  display:flex;flex-direction:column;align-items:center;gap:8px;
  padding:10px 12px calc(12px + env(safe-area-inset-bottom,0px));
  background:linear-gradient(to top,rgba(255,255,255,.97) 62%,rgba(255,255,255,0));
  pointer-events:none;
}
#navrail > *{pointer-events:auto}
#navpaddles{display:flex;gap:8px}
#navpaddles button{
  width:46px;height:46px;border-radius:50%;border:1px solid var(--line);background:#fff;
  box-shadow:0 2px 8px rgba(0,0,0,.18);cursor:pointer;font-size:19px;color:#3c4043;
  display:flex;align-items:center;justify-content:center;line-height:1
}
#navpaddles button:hover{background:#f1f3f4}
#navpaddles button:disabled{opacity:.35;cursor:default}
#navlabel{
  background:rgba(32,33,36,.86);color:#fff;font-size:12.5px;font-weight:600;
  padding:5px 12px;border-radius:14px;white-space:nowrap;max-width:78vw;overflow:hidden;
  text-overflow:ellipsis;display:none
}
.legend{font-size:12px;color:var(--sub);line-height:1.6;padding:10px 2px 2px;border-top:1px solid var(--line);margin-top:12px}
.legend .sw{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:5px;vertical-align:-1px}

/* ---------------- map tab ---------------- */
#mapwrap{position:relative;height:clamp(340px,64dvh,600px);border:1px solid var(--line);border-radius:12px;overflow:hidden;background:#e8eaed}
body.tab-map #navrail{display:none}
.clwrap2{background:transparent;border:0}
.marker-cluster-small,.marker-cluster-medium,.marker-cluster-large{background:rgba(26,115,232,.25)!important}
.marker-cluster-small div,.marker-cluster-medium div,.marker-cluster-large div{
  background:#1a73e8!important;color:#fff!important;font-weight:800;font-size:12px;
  display:flex;align-items:center;justify-content:center;width:100%;height:100%;border-radius:50%}
#map{position:absolute;inset:0;background:#e8eaed}
.mkpin{display:flex;align-items:center;justify-content:center;width:26px;height:26px;border-radius:50% 50% 50% 6px;
  transform:rotate(-45deg);border:2px solid #fff;box-shadow:0 1px 4px rgba(0,0,0,.4);
  font:800 11px/1 Roboto,Arial,sans-serif;color:#fff}
.mkpin span{transform:rotate(45deg);display:block}
.leaflet-popup-content{width:250px!important;margin:12px 14px;font-size:12.5px;line-height:1.45}
.mappop b{font-size:14px;line-height:1.25}
.mappop .mj{color:var(--sub);font-size:11.5px;margin:2px 0 3px}
.mappop .ma{color:#3c4043;font-size:12px;margin-top:3px}
.mappop .amaprow{margin-top:8px}
.mappop a.amapbtn{font-size:12.5px;padding:8px 12px;min-height:0}
.mapnote{font-size:12px;color:var(--sub);line-height:1.55;margin:9px 2px 0}

@media (max-width:820px){
  .only-d{display:none!important}
  #appbar{padding:8px 10px;gap:7px}
  #brand{font-size:14px}
  #chips{order:3;flex:1 1 100%;overflow-x:auto;flex-wrap:nowrap;padding-bottom:2px}
  .chip{padding:8px 13px;font-size:13px}
  html,body{height:100dvh;overflow:hidden}
  body{display:flex;flex-direction:column}
  #appbar{flex:0 0 auto}
  #container{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
  #sidebar{flex:1 1 auto;min-height:0}
  #panel{padding:11px 11px 100px}
  .f .k{flex:0 0 88px;font-size:12px}
  .f .v{font-size:12.5px}
  #navpaddles{
    position:fixed;left:50%;transform:translateX(-50%);
    bottom:calc(18px + env(safe-area-inset-bottom,0px));
    z-index:1200;
  }
}
@media (max-width:400px){.chip{padding:7px 11px;font-size:12.5px}}
</style>
</head>
<body>
<header id="appbar">
  <div id="brand">&#127471;&#127477; Japan Trip <span class="only-d" style="font-weight:400;color:var(--sub);font-size:13px">5-17 Dec 2027</span></div>
  <div id="searchwrap">
    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#5f6368" stroke-width="2.2">
      <circle cx="11" cy="11" r="7"/><path d="M20 20l-4.2-4.2"/></svg>
    <input id="search" type="search" placeholder="Search places, food, address…" autocomplete="off">
    <button id="searchclear" aria-label="Clear">&times;</button>
  </div>
  <div id="chips"></div>
</header>

<div id="container">
  <aside id="sidebar">
    <nav id="tabs"></nav>
    <div id="panel"></div>
  </aside>
  <div id="navrail">
    <div id="navlabel"></div>
    <div id="navpaddles">
      <button id="navprev" title="Previous location (left arrow)">&#8249;</button>
      <button id="navnext" title="Next location (right arrow)">&#8250;</button>
    </div>
  </div>
</div>

<script>__LEAFLET_JS__</script>
<script>
const DATA = __DATA__;
__APP__
</script>
</body>
</html>
"""

APP_JS = r"""
/* ============================================================
   Japan Trip list app — Google Maps deep links
   ============================================================ */
const V = DATA.venues, D = DATA.days, S = DATA.sheets;
let cardSeq = 0;

const COLORS = {};
Object.keys(D).forEach(k => COLORS[k] = D[k].color);
const DLABEL = {};
Object.keys(D).forEach(k => DLABEL[k] = D[k].name);

let navIdx = -1;

function navOrder(){
  return Array.from(document.querySelectorAll('#panel .card')).filter(el => el.dataset.card !== '');
}
function navTo(delta){
  const list = navOrder();
  if (!list.length) return;
  navIdx = Math.max(0, Math.min(list.length - 1, (navIdx < 0 ? 0 : navIdx) + delta));
  list.forEach(el => el.classList.remove('active'));
  const el = list[navIdx];
  el.classList.add('active');
  try { el.scrollIntoView({ block: 'center', behavior: 'smooth' }); } catch(e){ el.scrollIntoView(); }
  const lbl = document.getElementById('navlabel');
  const nm = el.querySelector('.cname');
  if (lbl && nm) {
    lbl.textContent = `${navIdx + 1}/${list.length} · ${String(nm.textContent || '').trim().slice(0, 46)}`;
    lbl.style.display = 'block';
    clearTimeout(window.__navT);
    window.__navT = setTimeout(() => { lbl.style.display = 'none'; }, 4200);
  }
  const p = document.getElementById('navprev'), n = document.getElementById('navnext');
  if (p) p.disabled = navIdx <= 0;
  if (n) n.disabled = navIdx >= list.length - 1;
}
function navInit(){
  const p = document.getElementById('navprev'), n = document.getElementById('navnext');
  if (p) p.onclick = () => navTo(-1);
  if (n) n.onclick = () => navTo(1);
  document.addEventListener('keydown', e => {
    const tag = (e.target && e.target.tagName) || '';
    if (tag === 'INPUT' || tag === 'TEXTAREA' || e.target.isContentEditable) return;
    if (e.key === 'ArrowLeft')  navTo(-1);
    if (e.key === 'ArrowRight') navTo(1);
  });
}

let activeDay = 'all', activeQuery = '', activeTab = 'Itinerary';

function buildChips(){
  const el = document.getElementById('chips');
  el.innerHTML = '';
  const mk = (label, val, color) => {
    const b = document.createElement('button');
    b.className = 'chip' + (String(activeDay) === String(val) ? ' active' : '');
    b.textContent = label;
    if (color){ b.style.borderLeft = '4px solid ' + color; b.style.paddingLeft = '10px'; }
    b.onclick = () => { activeDay = val; navIdx = -1; buildChips(); renderAll(); };
    el.appendChild(b);
  };
  mk('All', 'all');
  Object.keys(D).forEach(k => mk('Day ' + k, k, D[k].color));
}

function buildTabs(){
  const el = document.getElementById('tabs');
  el.innerHTML = '';
  DATA.order.forEach(k => {
    const label = DATA.labels[k] || k;
    const b = document.createElement('button');
    b.className = 'tab' + (activeTab === k ? ' active' : '');
    b.textContent = label;
    b.onclick = () => { activeTab = k; navIdx = -1; buildTabs(); renderPanel(); document.getElementById('panel').scrollTop = 0; };
    el.appendChild(b);
  });
}

function esc(s){ return String(s==null?'':s)
  .replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }
function isJunk(s){ return !s || s === '—' || s === '-' || s === '–'; }
function dayColor(d){ return COLORS[d] || '#1a73e8'; }
function nrm(x){
  return String(x||'')
    .replace(/^\s*\d+\s*[.)]?\s*/, '')
    .replace(/[\(（\[【][^\)）\]】]*[\)）\]】]/g, ' ')
    .replace(/[\u2014\u2013].*$/, ' ')
    .toLowerCase()
    .replace(/[^a-z0-9\u4e00-\u9fff]+/g, '');
}

/* ---------- Google Maps deep links ---------- */
const NAME2JP = (function(){
  const idx = {};
  const add = (nm, jp) => { if (nm && jp) idx[nrm(nm)] = jp; };
  (DATA.venues || []).forEach(v => { add(v.name, v.jp); add(v.en, v.jp); });
  (DATA.altVenues || []).forEach(v => { add(v.name, v.jp); add(v.en, v.jp); });
  const food = S['Food & Restaurants']; if (food) food.rows.forEach(r => add(r['Restaurant'], r['Japanese name']));
  const ms = S['Must-See Attractions']; if (ms) ms.rows.forEach(r => {
    const m = String(r['Venue'] || '').match(/[（(]([^）)]*[\u4e00-\u9fff][^）)]*)[）)]\s*$/);
    if (m) add(String(r['Venue']).replace(/[（(][^）)]*[）)]\s*$/, ''), m[1]);
  });
  const kd = S['Kid-Friendly Guide']; if (kd) kd.rows.forEach(r => add(r['Activity'], r['Japanese']));
  const sn = S['Snacks & Street Food']; if (sn) sn.rows.forEach(r => add(r['Item'], r['Japanese']));
  return idx;
})();
function findJp(name, sub){
  const k = nrm(name);
  if (k && NAME2JP[k]) return NAME2JP[k];
  let best = '', bl = 0;
  if (k.length >= 4){
    Object.keys(NAME2JP).forEach(key => {
      if (key.length >= 4 && (k.includes(key) || key.includes(k)) && key.length > bl){ best = NAME2JP[key]; bl = key.length; }
    });
  }
  if (best) return best;
  if (sub && /[\u3040-\u30ff\u4e00-\u9fff]/.test(String(sub))) return sub;
  return '';
}
function gmapQuery(name, sub, addr){
  const raw = String(name || '').replace(/^ALT:\s*/, '');
  if (/^(Arrive|Fly home|Check in|Final tank|Drive|Pick up|Dinner at the ryokan|Aqua-Line)/i.test(raw)) return '';
  let jp = findJp(raw, sub);
  if (!jp){
    if (/[:\u2192&]/.test(raw) && addr && addr !== '—') return addr;
    jp = raw;
  }
  let q = jp;
  if (addr && addr !== '—'){
    const ad = String(addr).split(' / ')[0].trim();
    if (ad && !q.includes(ad)) q += ', ' + ad;
  }
  return q;
}
function gmapSearch(name, sub, addr){
  return 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(gmapQuery(name, sub, addr));
}
function gmapDir(name, sub, addr){
  return 'https://www.google.com/maps/dir/?api=1&destination=' + encodeURIComponent(gmapQuery(name, sub, addr)) + '&travelmode=driving';
}
function gmapButtons(name, sub, addr){
  if (!name) return '';
  const q = gmapQuery(name, sub, addr);
  if (!q) return '';
  const s = gmapSearch(name, sub, addr), d = gmapDir(name, sub, addr);
  return `<div class="amaprow">
    <a class="amapbtn" href="${s}" target="_blank" rel="noopener">
      <svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor" aria-hidden="true"><path d="M12 2C8.1 2 5 5.1 5 9c0 5.2 7 13 7 13s7-7.8 7-13c0-3.9-3.1-7-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg> Google Maps</a>
    <a class="amapbtn alt" href="${d}" target="_blank" rel="noopener">
      <svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor" aria-hidden="true"><path d="M21.7 2.3a1 1 0 0 0-1.1-.2l-18 8a1 1 0 0 0 .1 1.9l7.6 2.1 2.1 7.6a1 1 0 0 0 1.9.1l8-18a1 1 0 0 0-.6-1.5z"/></svg> Directions</a>
  </div>`;
}
function dayRouteUrl(day){
  const r = (D[day] && D[day].route) || [];
  const pts = r.filter(Boolean);
  if (pts.length < 2) return '';
  let u = 'https://www.google.com/maps/dir/?api=1&travelmode=driving';
  u += '&origin=' + encodeURIComponent(pts[0]);
  u += '&destination=' + encodeURIComponent(pts[pts.length - 1]);
  if (pts.length > 2) u += '&waypoints=' + encodeURIComponent(pts.slice(1, -1).join('|'));
  return u;
}

/* ---------- alternatives ---------- */
const ALT_INDEX = {};
const ALT_BY_NAME = {};
const VENUE_BY_NAME = {};
function normKeys(x){
  const out = [];
  [x.name, x.en, x.jp].forEach(nm => {
    if (!nm) return;
    const s = String(nm).replace(/^ALT:\s*/, '');
    const k = nrm(s);
    if (k && k.length >= 3) out.push(k);
    const lead = nrm(s.split(/[\u2014\u2013(,、]/)[0]);
    if (lead && lead.length >= 3) out.push(lead);
  });
  return out;
}
(DATA.altVenues || []).forEach(a => {
  normKeys(a).forEach(k => { ALT_INDEX[k] = a; if (!ALT_BY_NAME[k]) ALT_BY_NAME[k] = a; });
});
V.forEach(v => {
  normKeys(v).forEach(k => { if (!VENUE_BY_NAME[k]) VENUE_BY_NAME[k] = v; });
});
function findAltVenue(text){
  const t = nrm(text);
  if (!t) return null;
  if (ALT_BY_NAME[t]) return ALT_BY_NAME[t];
  let best = null, bl = 0;
  Object.keys(ALT_INDEX).forEach(k => {
    if (k.length >= 3 && t.includes(k) && k.length > bl) { best = ALT_INDEX[k]; bl = k.length; }
  });
  return best;
}
function findAnyPlace(text){
  const t = nrm(text);
  if (!t) return null;
  const a = ALT_BY_NAME[t] || findAltVenue(text);
  if (a) return a;
  if (VENUE_BY_NAME[t]) return VENUE_BY_NAME[t];
  let best = null, bl = 0;
  Object.keys(VENUE_BY_NAME).forEach(k => {
    if (k.length >= 4 && (t.includes(k) || k.includes(t)) && k.length > bl) { best = VENUE_BY_NAME[k]; bl = k.length; }
  });
  return best;
}
function ruleAlts(name){
  const hay = String(name || '').toLowerCase();
  const out = [];
  (DATA.altRules || []).forEach(rule => {
    if (!(rule.k || []).some(k => hay.includes(String(k).toLowerCase()))) return;
    (rule.a || []).forEach(n => { const rec = findAnyPlace(n); if (rec) out.push(rec); });
  });
  return out;
}
function altReasonOf(a){
  if (a.altReason) return a.altReason;
  if (a.aid && String(a.aid).charAt(0) === 'v') return 'Already in the plan — use it as the swap for this slot';
  return '';
}
function altsFor(o){
  // 1) explicit per-card rules — cover every place, attraction and kid card
  const recs = ruleAlts(o.name);
  // 2) legacy text-based matching (Food sheet alternative column, category backups)
  const hay = nrm(o.name) + nrm(o.sub);
  const texts = [];
  Object.keys(DATA.alts || {}).forEach(k => {
    const nk = nrm(k);
    if (nk.length > 3 && (hay.includes(nk) || nk.includes(nrm(o.name)))) {
      (DATA.alts[k] || []).forEach(t => texts.push(t));
    }
  });
  const cat = (o.fields || []).find(f => /categor/i.test(f[0]));
  const catVal = cat ? String(cat[1]) : '';
  if (catVal && DATA.backupsByCat) {
    Object.keys(DATA.backupsByCat).forEach(c => {
      if (c.toLowerCase() === catVal.toLowerCase()) {
        (DATA.backupsByCat[c] || []).forEach(([nm]) => texts.push(nm));
      }
    });
  }
  texts.forEach(t => { const av = findAltVenue(t); if (av) recs.push(av); });
  const seen = new Set(), fin = [];
  recs.forEach(av => {
    if (!av || seen.has(av.aid)) return;
    seen.add(av.aid);
    fin.push({rec: av});
  });
  return fin.slice(0, 14);
}
function altRecordHTML(a){
  const av = a.rec;
  if (!av) return '';
  const title = av.en || String(av.name || '').replace('ALT:', '').trim();
  return `<div class="altitem go" onclick="openAlt('${av.aid}')">
    <span class="nm">${esc(title)} &#128205;</span>
    ${av.jp ? `<span class="cnline">${esc(av.jp)}</span>` : ''}
    ${altReasonOf(av) ? `<span class="rsn">${esc(altReasonOf(av))}</span>` : ''}
    ${av.hours ? `<span class="mo">${esc(av.hours)}</span>` : ''}
  </div>`;
}
function altsHTML(o){
  const alts = altsFor(o);
  if (!alts.length) return '';
  const items = alts.map(a => altRecordHTML(a)).join('');
  const uid = 'a' + (cardSeq++);
  return `<div class="altwrap">
    <button class="altbtn" onclick="toggleAlts('${uid}',this)"><span>&#128260;</span><span class="lbl"> Suggest alternatives</span></button>
    <div class="altlist" id="al_${uid}">${items}</div>
    <div class="althint">If a place is shut, full, or the kids have had enough. Tap any one for details and a Google Maps link.</div>
  </div>`;
}
function toggleAlts(uid, btn){
  const el = document.getElementById('al_' + uid);
  if (!el) return;
  el.classList.toggle('open');
  const lbl = btn.querySelector('.lbl');
  if (lbl) lbl.textContent = el.classList.contains('open') ? ' Hide alternatives' : ' Suggest alternatives';
}
function openAlt(aid){
  const a = (DATA.altVenues || []).concat(DATA.venues || []).find(x => x.aid === aid);
  if (!a) return;
  let host = document.getElementById('altmodal');
  if (!host){
    host = document.createElement('div');
    host.id = 'altmodal';
    document.body.appendChild(host);
  }
  const en = a.en || String(a.name || '').replace('ALT:', '').trim();
  const rows = [];
  if (a.time) rows.push(['When', a.time]);
  if (a.must) rows.push(['Must eat', a.must]);
  if (a.hours) rows.push(['Opening hours', a.hours]);
  if (a.addr) rows.push(['Where', a.addr]);
  host.innerHTML = `<div class="am-bg" onclick="closeAlt(event)"></div>
    <div class="am-card" role="dialog">
      <button class="am-x" onclick="closeAlt(event)">&times;</button>
      <div class="row1">
        <span class="daytag" style="background:${COLORS[a.day] || '#5f6368'}">Day ${esc(a.day)}</span>
        <span class="badge b-alt" style="font-size:10.5px;padding:2px 7px;border-radius:9px;background:#e6f4ea;color:#137333;font-weight:600">Alternative</span>
      </div>
      <h3>${esc(en)}</h3>
      ${a.jp ? `<div class="am-cn">${esc(a.jp)}</div>` : ''}
      ${altReasonOf(a) ? `<div class="am-sub">${esc(altReasonOf(a))}</div>` : ''}
      ${a.note ? `<div class="am-desc" style="color:var(--sub)">${esc(a.note)}</div>` : ''}
      <div class="fields">${rows.map(([k, v]) => `<div class="f"><span class="k">${esc(k)}</span><span class="v">${esc(v)}</span></div>`).join('')}</div>
      ${gmapButtons(en, a.jp, a.addr)}
    </div>`;
  host.classList.add('on');
}
function closeAlt(e){
  if (e) e.stopPropagation();
  const h = document.getElementById('altmodal');
  if (h) h.classList.remove('on');
}

/* ---------- photo lookup ---------- */
const PHOTO_INDEX = [];
V.concat(DATA.altVenues || []).forEach(v => {
  if (v.imageKey && DATA.images[v.imageKey]) {
    PHOTO_INDEX.push({name: (v.name || v.en || '').toLowerCase(), key: v.imageKey});
  }
});
function photoFor(name, sub){
  const hay = ((name || '') + ' ' + (sub || '')).toLowerCase();
  if (!hay.trim()) return '';
  let best = null;
  PHOTO_INDEX.forEach(p => {
    const core = p.name.split('\u2014')[0].split('(')[0].trim();
    if (!core) return;
    if (hay.includes(core) || core.includes(hay.split('(')[0].trim())) {
      if (!best || core.length > best.core.length) best = {core, key: p.key};
    }
  });
  return best ? (DATA.images[best.key] || '') : '';
}

/* ---------- one card ---------- */
function card(o){
  const c = o.day != null && o.day !== '' ? dayColor(o.day) : '#5f6368';
  let f = '';
  (o.fields || []).forEach(([k, v]) => {
    if (isJunk(v)) return;
    f += `<div class="f"><span class="k">${esc(k)}</span><span class="v">${esc(v)}</span></div>`;
  });
  const badges = [];
  if (o.day != null && o.day !== '') {
    const dl = /^day/i.test(String(o.day)) ? esc(o.day) : 'Day ' + esc(String(o.day).split(',')[0].trim());
    badges.push(`<span class="daytag" style="background:${c}">${dl}</span>`);
  }
  if (o.time) badges.push(`<span class="tm">${esc(o.time)}</span>`);
  const photo = photoFor(o.name, o.sub);
  const uid = 'c' + (cardSeq++);
  return `<div class="card" data-card="${uid}">
    ${photo ? `<img class="cardimg" src="${photo}" alt="" loading="lazy">` : ''}
    <div class="card-head">
      <div class="row1">${badges.join('')}</div>
      <div class="cname">${esc(o.name)}${o.sub ? ` <span style="color:var(--sub);font-weight:400;font-size:13px">${esc(o.sub)}</span>` : ''}</div>
      ${o.desc && !isJunk(o.desc) ? `<div class="cdesc">${esc(o.desc)}</div>` : ''}
      ${f ? `<div class="fields">${f}</div>` : ''}
    </div>
    <div style="padding:0 13px 12px">${o.noAlts ? '' : altsHTML(o)}${o.noMap ? '' : gmapButtons(o.name, o.sub, o.addr)}</div>
  </div>`;
}

function renderPanel(){
  const P = document.getElementById('panel');
  document.body.classList.toggle('tab-map', activeTab === 'Map');
  if (activeTab === 'Itinerary') return renderItinerary(P);
  if (activeTab === 'Map') return renderMap(P);
  return renderSheet(P, activeTab);
}

/* ---------- Map tab: all stops pinned, coloured by day ---------- */
let JP_MAP = null;
function renderMap(P){
  const vs = V.filter(v => v.lat != null && v.lng != null &&
    (activeDay === 'all' || String(v.day) === String(activeDay)));
  const dayName = activeDay === 'all' ? 'all 13 days' : ((D[activeDay] && D[activeDay].name) || ('Day ' + activeDay));
  P.innerHTML = `
    <div class="sec-title">Map — ${vs.length} stops, ${esc(dayName)}</div>
    <div id="mapwrap"><div id="map"></div></div>
    <div class="mapnote">Pins are coloured and numbered by day. Tap a pin for its name, address, Google Maps and Directions. Numbered circles are clusters of stops — tap to zoom in. The day chips above filter the map to one day.</div>
    ${legendHTML()}`;
  if (typeof L === 'undefined'){
    document.getElementById('mapwrap').innerHTML = '<div style="padding:24px;font-size:13px;color:#5f6368">Map library did not load.</div>';
    return;
  }
  setTimeout(() => {
    const el = document.getElementById('map');
    if (!el) return;
    if (JP_MAP){ try { JP_MAP.remove(); } catch(e){} JP_MAP = null; }
    const map = L.map('map', { scrollWheelZoom: true });
    L.tileLayer('/tiles/{z}/{x}/{y}.png', { maxZoom: 19, attribution: '&copy; OpenStreetMap contributors' }).addTo(map);
    const pts = [];
    const clCol = activeDay !== 'all' ? (COLORS[activeDay] || '#1a73e8') : '#3557b7';
    const grouped = (typeof L.markerClusterGroup === 'function')
      ? L.markerClusterGroup({
          showCoverageOnHover: false, maxClusterRadius: 44, spiderfyOnMaxZoom: true, zoomToBoundsOnClick: true,
          iconCreateFunction: (cluster) => {
            const n = cluster.getChildCount();
            const sz = n < 10 ? 34 : (n < 25 ? 40 : 46);
            return L.divIcon({
              className: 'clwrap2',
              html: `<div style="background:${clCol};color:#fff;border:3px solid rgba(255,255,255,.92);border-radius:50%;width:100%;height:100%;display:flex;align-items:center;justify-content:center;font:800 13px/1 Roboto,Arial,sans-serif;box-shadow:0 2px 7px rgba(0,0,0,.35)">${n}</div>`,
              iconSize: [sz, sz]
            });
          }
        })
      : null;
    vs.forEach(v => {
      const color = COLORS[v.day] || '#1a73e8';
      const dayNum = String(v.day).split(',')[0].trim();
      const icon = L.divIcon({
        className: '',
        html: `<div class="mkpin" style="background:${color}"><span>${esc(dayNum)}</span></div>`,
        iconSize: [26, 26], iconAnchor: [13, 26], popupAnchor: [0, -24]
      });
      const m = L.marker([v.lat, v.lng], { icon, title: v.name });
      m.bindPopup(`<div class="mappop">
        <span class="daytag" style="background:${color}">Day ${esc(dayNum)}</span>
        <b style="display:block;margin-top:5px">${esc(v.name)}</b>
        ${v.jp ? `<div class="mj">${esc(v.jp)}</div>` : ''}
        ${v.addr ? `<div class="ma">${esc(v.addr)}</div>` : ''}
        ${gmapButtons(v.name, v.jp, v.addr)}
      </div>`, { maxWidth: 280 });
      if (grouped) grouped.addLayer(m); else m.addTo(map);
      pts.push([v.lat, v.lng]);
    });
    if (grouped) map.addLayer(grouped);
    if (pts.length === 1) map.setView(pts[0], 13);
    else if (pts.length > 1) map.fitBounds(pts, { padding: [30, 30], maxZoom: 12 });
    else map.setView([35.68, 139.76], 10);
    JP_MAP = map;
    setTimeout(() => { try { map.invalidateSize(); } catch(e){} }, 160);
  }, 0);
}
window.addEventListener('resize', () => { if (JP_MAP){ try { JP_MAP.invalidateSize(); } catch(e){} } });

function renderItinerary(P){
  const rows = S['Itinerary'].rows.filter(r => activeDay === 'all' || String(r['Day']) === String(activeDay));
  let out = '', cur = null;
  rows.forEach(r => {
    if (activeDay !== 'all' && activeQuery && !(`${r['Activity / Venue']} ${r['Description']} ${r['Address']} ${r['Must-see highlights']}`.toLowerCase().includes(activeQuery.toLowerCase()))) return;
    if (r['Day'] !== cur){
      cur = r['Day'];
      const url = dayRouteUrl(cur);
      out += `<div class="sec-title" style="margin:18px 0 6px;border-left:4px solid ${dayColor(cur)};padding-left:9px">
                ${esc(DLABEL[cur] || ('Day ' + cur))}</div>
              <div style="padding-left:13px;margin-bottom:8px">
                ${url ? `<a id="dayroute" href="${url}" target="_blank" rel="noopener">&#128663; Open the day in Google Maps</a>` : ''}
              </div>`;
    }
    out += card({
      day: cur,
      time: r['Time'],
      name: r['Activity / Venue'],
      desc: r['Description'],
      addr: r['Address'],
      fields: [
        ['Highlights', r['Must-see highlights']],
        ['Address', r['Address']],
        ['Transport', r['Transport (drive time + km)']],
        ['Booking', r['Booking / Notes']],
        ['Hours', r['Opening hours']],
      ],
    });
  });
  P.innerHTML = (out || empty('No activities for this filter.')) + legendHTML();
}

/* per-sheet field layout */
const SHEET_SPEC = {
  'Kid-Friendly Guide': {name: 'Activity', sub: 'Japanese', desc: 'What it is',
    fields: ['Slot', 'Type', 'Kids 5 & 8?', 'Why this slot'], addr: ''},
  'Must-See Attractions': {name: 'Venue', sub: '', desc: 'Description',
    fields: ['Category', 'Must-see highlights', 'Practical notes', 'In Itinerary?', 'Opening hours'], addr: ''},
  'Food & Restaurants': {name: 'Restaurant', sub: 'Japanese name', desc: 'Description',
    fields: ['Meal', 'Must-eat', 'Booking / Notes', 'Address', 'In Itinerary?', 'Opening hours'], addr: 'Address'},
  'Most Popular Eats': {name: 'Place', sub: 'Japanese name', desc: 'Why it is well known',
    fields: ['Area', 'What to order', 'In Itinerary?', 'Notes / queue strategy'], addr: ''},
  'Eat Local': {name: 'Dish / Cuisine', sub: 'Japanese', desc: 'What it is',
    fields: ['Where to eat it', 'In Plan?', 'Day', 'Notes'], addr: ''},
  'Snacks & Street Food': {name: 'Item', sub: 'Japanese', desc: 'Description',
    fields: ['Where to find', 'Price (¥)', 'Best for', 'In Itinerary?'], addr: 'Where to find'},
  'Drive & Park Guide': {name: 'Topic', sub: '', desc: 'Detail',
    fields: ['Rule / tip', 'Cost (¥)', 'Where / when it matters'], addr: ''},
  'Money & Cards': {name: 'Card', sub: '', desc: 'Best for in Japan',
    fields: ['RANK', 'Last 4', 'Bonus rate', 'Cap / limit', 'Notes / watch-outs'], addr: ''},
  'Booking Checklist': {name: 'Item', sub: '', desc: 'Notes',
    fields: ['Where to book', 'When to book', 'Status', 'Cost estimate'], addr: ''},
};
function renderSheet(P, key){
  const sh = S[key];
  if (!sh) return void (P.innerHTML = empty('Section unavailable.'));
  const spec = SHEET_SPEC[key] || {name: sh.headers[0], desc: '', fields: sh.headers.slice(1)};
  const rows = sh.rows.filter(r => {
    if (activeDay !== 'all' && r['Day'] && String(r['Day']) !== String(activeDay)) return false;
    if (activeQuery && !Object.values(r).join(' ').toLowerCase().includes(activeQuery.toLowerCase())) return false;
    return true;
  });
  const NO_MAP = ['Eat Local', 'Snacks & Street Food', 'Drive & Park Guide', 'Money & Cards', 'Booking Checklist'];
  const NO_ALT = ['Most Popular Eats'];
  let out = '';
  rows.forEach(r => {
    out += card({
      day: r['Day'] && activeDay === 'all' ? r['Day'] : (r['Day'] || ''),
      time: r['Meal'] || r['Slot'] || r['Best for'] || r['When to book'] || '',
      name: r[spec.name] || Object.values(r)[0] || '',
      sub: spec.sub ? (r[spec.sub] || '') : '',
      desc: spec.desc ? (r[spec.desc] || '') : '',
      addr: spec.addr ? (r[spec.addr] || '') : '',
      fields: (spec.fields || []).map(f => [f, r[f]]),
      noMap: NO_MAP.includes(key),
      noAlts: NO_ALT.includes(key),
    });
  });
  P.innerHTML = ((badgeLegend(key) + out) || empty('Nothing here.')) + legendHTML();
}
function badgeLegend(key){
  if (key === 'Food & Restaurants')
    return `<div class="sec-title">Every restaurant with a bookable or walk-in alternative shown inline</div>`;
  if (key === 'Kid-Friendly Guide')
    return `<div class="sec-title">Every kid stop in the order you will reach it, plus rainy-day backups</div>`;
  if (key === 'Most Popular Eats')
    return `<div class="sec-title">Tabelog area-ranking and review-count leaders along the route — use them as swap-ins for the planned meals</div>`;
  if (key === 'Drive & Park Guide')
    return `<div class="sec-title">Licences, ETC, tolls, parking and winter rules for the road loop</div>`;
  if (key === 'Booking Checklist')
    return `<div class="sec-title">Tick these off before you fly</div>`;
  return '';
}
function empty(msg){ return `<div style="padding:30px 12px;text-align:center;color:var(--sub);font-size:13px">${esc(msg)}</div>`; }

function legendHTML(){
  const daySw = Object.keys(D).map(k =>
    `<span style="display:inline-flex;align-items:center;gap:4px;margin:0 9px 5px 0">
       <span class="sw" style="background:${D[k].color}"></span>${esc(D[k].name.split(' \u2014 ')[0])}</span>`).join('');
  return `<div class="legend">
    <b>Day colours</b><br>
    <div style="margin:6px 0 8px">${daySw}</div>
    &bull; Each card is tagged with the day it belongs to; the chips at the top filter to one day.<br>
    &bull; <b>Google Maps</b> opens the place; <b>Directions</b> opens driving navigation to it.<br>
    &bull; <b>Open the day in Google Maps</b> under each day heading loads the whole day as a driving route.<br>
    &bull; <b>Suggest alternatives</b> lists swap-ins for that meal, stop or kid activity (every place card has at least one); tap one for details.<br>
    &bull; Use the <b>&#8249; &#8250;</b> arrows (or left/right arrow keys) to step through the plan.
  </div>`;
}

/* ---------- search ---------- */
const sEl = document.getElementById('search');
const scEl = document.getElementById('searchclear');
let sTimer = null;
sEl.addEventListener('input', () => {
  scEl.classList.toggle('on', !!sEl.value);
  clearTimeout(sTimer);
  sTimer = setTimeout(() => { activeQuery = sEl.value.trim(); navIdx = -1; renderAll(); }, 200);
});
scEl.onclick = () => { sEl.value = ''; scEl.classList.remove('on'); activeQuery = ''; renderAll(); };

function renderAll(){ renderPanel(); }

buildChips(); buildTabs(); renderAll();
navInit();
"""

html = (html.replace("__LEAFLET_CSS__", LEAFLET_CSS).replace("__LEAFLET_JS__", LEAFLET_JS)
            .replace("__DATA__", DATA_JS).replace("__APP__", APP_JS))
OUT.write_text(html, encoding="utf-8")
print("wrote", OUT.name, "| size KB:", round(len(html) / 1024, 1))
for tok in ("__LEAFLET_CSS__", "__LEAFLET_JS__", "__DATA__", "__APP__"):
    print("  unresolved", tok, ":", tok in html)
