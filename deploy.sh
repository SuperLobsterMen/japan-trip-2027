#!/bin/bash
# Publish the Japan trip page + workbook to the personal Funnel host (funnel-ttpl).
# Atomic rename inside the target dir: a request never sees a half-written file.
set -e
SRC=/home/openclaw/projects/japan-trip-2027
DST=/home/openclaw/funnel-ttpl/japan-trip
FILES=/home/openclaw/funnel-ttpl/files

mkdir -p "$DST"
TMP="$DST/.index.new.$$"
cp "$SRC/Japan_Trip_Map.html" "$TMP"
chmod 644 "$TMP"
mv -f "$TMP" "$DST/index.html"

WTMP="$FILES/.wb.new.$$"
cp "$SRC/Japan_Trip_Itinerary_Dec5-17_2027.xlsx" "$WTMP"
chmod 644 "$WTMP"
mv -f "$WTMP" "$FILES/Japan_Trip_Itinerary_Dec5-17_2027.xlsx"

echo "deployed: $DST/index.html ($(wc -c < "$DST/index.html") bytes)"
echo "deployed: $FILES/Japan_Trip_Itinerary_Dec5-17_2027.xlsx ($(wc -c < "$FILES/Japan_Trip_Itinerary_Dec5-17_2027.xlsx") bytes)"
