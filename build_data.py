#!/usr/bin/env python3
"""Generate trip_data.json, venues.json and the Excel workbook from one content source."""
import json
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

import trip_content as tc
import sheets_content as sc
import extras_content as ec

HERE = Path(__file__).resolve().parent
XLSX = HERE / "Japan_Trip_Itinerary_Dec5-17_2027.xlsx"

SHEET_ORDER = ["Itinerary", "Kid-Friendly Guide", "Must-See Attractions", "Food & Restaurants",
               "Most Popular Eats", "Eat Local", "Snacks & Street Food", "Drive & Park Guide",
               "Money & Cards", "Booking Checklist"]


def main():
    sheets = sc.build_sheets(tc)
    sheets["Most Popular Eats"] = {
        "title": "Most Popular Eats", "headers": ec.POPULAR_HEADERS,
        "rows": [{"Area": r[0], "Place": r[1], "Japanese name": r[2], "Why it is well known": r[3],
                  "What to order": r[4], "In Itinerary?": r[5], "Notes / queue strategy": r[6]} for r in ec.POPULAR],
    }
    ordered = {k: sheets[k] for k in SHEET_ORDER if k in sheets}
    (HERE / "trip_data.json").write_text(json.dumps(ordered, ensure_ascii=False, indent=1), encoding="utf-8")
    venues = {"venues": tc.VENUES, "altVenues": tc.ALT_VENUES + ec.EXTRA_ALTS, "days": tc.DAYS,
              "altRules": ec.ALT_RULES, "aliases": {}, "locate": [], "tabDefaults": {}}
    geo = json.loads((HERE / "geocode_final.json").read_text(encoding="utf-8"))
    for v in venues["venues"] + venues["altVenues"]:
        g = geo.get(v["name"])
        if g and g.get("lat") is not None:
            v["lat"], v["lng"] = g["lat"], g["lng"]
    (HERE / "venues.json").write_text(json.dumps(venues, ensure_ascii=False, indent=1), encoding="utf-8")

    # ---------- workbook ----------
    wb = Workbook()
    wb.remove(wb.active)
    hfill = PatternFill("solid", fgColor="1F4E78")
    hfont = Font(bold=True, color="FFFFFF", size=11)
    tfont = Font(bold=True, size=14, color="1F4E78")
    dfill = PatternFill("solid", fgColor="E8F0FE")
    dfont = Font(bold=True, size=12, color="1F4E78")
    wrap = Alignment(vertical="top", wrap_text=True)
    thin = Side(border_style="thin", color="BFBFBF")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    for name in SHEET_ORDER:
        sh = sheets[name]
        ws = wb.create_sheet(name[:31])
        ws["A1"] = f"Japan Family Trip — 5-17 Dec 2027 — {name}"
        ws["A1"].font = tfont
        ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=max(1, len(sh["headers"])))
        ws.append([])
        ws.append(sh["headers"])
        for c in range(1, len(sh["headers"]) + 1):
            cell = ws.cell(row=3, column=c)
            cell.fill = hfill
            cell.font = hfont
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            cell.border = border
        last_day = None
        for row in sh["rows"]:
            ws.append([row.get(h, "") for h in sh["headers"]])
            r = ws.max_row
            for c in range(1, len(sh["headers"]) + 1):
                ws.cell(row=r, column=c).alignment = wrap
                ws.cell(row=r, column=c).border = border
            if name == "Itinerary":
                d = row.get("Day")
                if d != last_day:
                    last_day = d
                    for c in range(1, len(sh["headers"]) + 1):
                        ws.cell(row=r, column=c).fill = dfill
                        ws.cell(row=r, column=c).font = dfont
        widths = {
            "Itinerary": [5, 12, 6, 12, 34, 60, 30, 30, 32, 34, 28],
            "Kid-Friendly Guide": [4, 16, 28, 26, 16, 48, 26, 48],
            "Must-See Attractions": [7, 34, 18, 40, 40, 46, 18, 30],
            "Food & Restaurants": [5, 10, 26, 24, 28, 28, 34, 44, 38, 20, 28],
            "Most Popular Eats": [18, 28, 26, 46, 34, 18, 44],
            "Eat Local": [22, 20, 42, 34, 14, 10, 28],
            "Snacks & Street Food": [4, 26, 24, 28, 16, 44, 14, 24],
            "Drive & Park Guide": [22, 40, 56, 24, 24],
            "Money & Cards": [6, 24, 8, 10, 40, 28, 44],
            "Booking Checklist": [4, 36, 28, 24, 14, 26, 44],
        }[name]
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = w
        ws.freeze_panes = "A4"
    wb.save(XLSX)
    print("wrote", XLSX.name, f"({len(SHEET_ORDER)} sheets, {sum(len(s['rows']) for s in sheets.values())} rows)")
    for k in SHEET_ORDER:
        print(f"  {k}: {len(sheets[k]['rows'])} rows")


if __name__ == "__main__":
    main()
