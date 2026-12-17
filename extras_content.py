"""Most-popular eats sheet, extra alternative venues and per-card ALT_RULES.

Researched Dec 2026 from Tabelog area rankings (Kichijoji, Koenji, Nakano, Shimokitazawa,
Kiyosumi, Kawagoe, Chichibu, Shuzenji, Ito, Misaki, Katori, Narita), Tabelog magazine and
prefecture guides. "Reviews" figures are Tabelog follower counts shown on search results.
"""

POPULAR_HEADERS = ["Area", "Place", "Japanese name", "Why it is well known", "What to order",
                   "In Itinerary?", "Notes / queue strategy"]
POPULAR = [
    ("Kichijoji", "a tes souhaits!", "アテスウェイ", "No.1 on Tabelog's Kichijoji popular ranking and a long-time top Tokyo patisserie", "Mont Blanc (¥1,166), takeaway cakes", "Yes — Day 5 tea",
     "Takeaway only; go before noon on a weekday. 18 min walk from the station."),
    ("Kichijoji", "Dans Dix ans", "ダンディゾン", "Tabelog Bread Tokyo top-100; Kichijoji bakery since 2003", "BE20 loaf, anpan, seasonal bread", "No — swap-in",
     "Basement shop 5-6 min from the station. Join the queue, tell staff what you want. Sells out by afternoon."),
    ("Kichijoji", "Ozasa", "小ざさ", "Founded 1951; only two items and a famous dawn queue for its yōkan", "Monaka ¥67 each, yōkan (limited daily)", "No — swap-in",
     "In Sun Road arcade. Yōkan sells out early morning; monaka is easy to buy any time."),
    ("Kichijoji", "Mamezo", "まめ蔵", "Kichijoji curry since 1978; one of the town's 'three great curries'", "Chicken curry, vegetable curry", "No — swap-in",
     "North exit 6 min, open daily 11:00-21:00 (LO 20:30); 24 seats, wait at peak."),
    ("Kichijoji", "Chai Break", "チャイブレイク", "Chai and Indian snacks on the edge of Inokashira Park, in Tabelog's Kichijoji lunch ranking", "Spiced chai, samosa, paratha", "No — swap-in",
     "Gotenyama 1-3-2; 9:00-19:00 (weekends from 8:00), closed Tue. Child-friendly."),
    ("Kichijoji", "Tombo", "とんぼ", "TRY (Tokyo Ramen of the Year) shoyu ramen prize winner; Tabelog's top ramen in Kichijoji", "Shoyu soba, tsukemen", "No — swap-in",
     "Kichijoji Minamicho 4-16-12, 13 min walk from the south exit; closed Fri."),
    ("Kichijoji", "Sakita", "さき田", "Ginza Kyubey-trained sushi counter; No.3 on Tabelog's Kichijoji popular ranking", "Omakase sushi", "No — swap-in",
     "Reservation-only and a 25 min walk past the park — adults' dinner, not a drop-in."),
    ("Kichijoji", "Kuguruso", "COFFEE HALL くぐつ草", "Old-school coffee hall on Tabelog's Kichijoji lunch ranking", "Curry lunch, siphon coffee", "No — swap-in",
     "Kichijoji Honcho; small room in a basement, no reservations."),
    ("Koenji", "Kitchen Nankai", "キッチン 南海 高円寺店", "Koenji's neighbourhood diner; 4,400+ Tabelog reviews", "Croquette, curry, fried cutlet set", "No — swap-in",
     "South exit; counter seats, fast service, cheap."),
    ("Koenji", "Agemonya", "あげもんや", "Tabelog Teishoku Hyakumeiten (2021); fried-food specialist", "Katsudon, fried chicken set, scallop fly", "No — swap-in",
     "2 min from Koenji south exit, basement; big portions."),
    ("Koenji", "Shichimencho", "中華料理 七面鳥", "No.1 on Tabelog's Koenji lunch ranking", "Chinese set plates, gyoza", "No — swap-in",
     "Near Koenji Station; lunch queue."),
    ("Nakano", "Menya Hashimoto", "麺屋 はし本", "No.1 on Tabelog's Nakano popular ranking", "Ramen, tsukemen", "No — swap-in",
     "Nakano / Araiyakushi-mae; expect a queue at lunch."),
    ("Nakano", "Daily Chico", "デイリーチコ", "Nakano Broadway basement institution famous for its 8-tier soft serve", "Giant soft serve (milk, matcha, mix)", "No — swap-in",
     "Nakano Broadway B1F, 10:00-20:30. One cup is enough for four kids — share."),
    ("Nakano", "Fukuro Chashu", "福籠叉焼", "Popular Nakano char-siu specialist on Tabelog's lunch ranking", "Char siu bowl, wonton", "No — swap-in",
     "Nakano; quick lunch before Broadway."),
    ("Shimokitazawa", "Curry Spice Gelateria KALPASI", "カリースパイスジェラテリア カルパシ", "Tabelog Curry Tokyo Hyakumeiten (2024, 2025, 2026); No.1 in Shimokitazawa curry ranking", "Spice curry plate + house gelato", "No — swap-in",
     "105 m from Shimokitazawa Station; queue before opening."),
    ("Shimokitazawa", "Kyu Yamutei Shimokita-so", "旧ヤム邸 シモキタ荘", "Tabelog Curry Hyakumeiten regular; No.2 in Shimokitazawa", "Aigake curry (two curries on one plate)", "No — swap-in",
     "Close to the station; buy the ticket at the door."),
    ("Shimokitazawa", "Hachigatsu", "カレーの店 八月", "Shimokitazawa curry institution, No.4 on Tabelog's local curry ranking", "Keema curry, chicken curry", "No — swap-in",
     "228 m from the station; small, counter-heavy."),
    ("Kiyosumi-Shirakawa", "Fukagawa Kamasho", "深川釜匠", "The reference shop for Fukagawa-meshi; in Tabelog's Kiyosumi lunch lists", "Fukagawa-meshi set", "Yes — Day 3 lunch",
     "Closed Mon; Tue & Thu 11:00-15:00 only."),
    ("Kiyosumi-Shirakawa", "il tram", "イルトラム", "Kiyosumi-Shirakawa Italian lunch on Tabelog's local list", "Seasonal lunch course", "No — swap-in",
     "Between Kiyosumi and Monzen-nakacho; 1-2 diners sit at the counter."),
    ("Kiyosumi-Shirakawa", "Fujimaru Brewery", "清澄白河 フジマル醸造所", "Urban winery and restaurant in Kiyosumi-Shirakawa", "Winery pasta lunch, house wine", "No — swap-in",
     "Closed Mon; book or queue — popular weekend lunch."),
    ("Yanaka / Ueno", "Niku no Suzuki", "肉のすずき", "Yanaka Ginza butcher counter, long queues for menchi-katsu and croquettes", "Menchi-katsu, croquette", "Yes — Day 4",
     "Cash; eat while walking. Shops 10:00-18:00."),
    ("Yanaka / Ueno", "Izuei Honten", "鰻割烹 伊豆栄 本店", "Edo-period unagi house by Shinobazu Pond (Kyobashi-Ueno area)", "Unaju, umaki, unagi course", "No — swap-in",
     "Near Keisei-Ueno; reservation possible — the east-Tokyo unagi alternative."),
    ("Ebisu", "Ebisu Yokocho", "恵比寿横丁", "About 20 tiny stalls under one roof; local favourite rather than a coach stop", "Oden, yakisoba, sashimi, horse-meat nigiri", "Yes — Day 5 dinner",
     "Easy with kids at 19:00; fills after 20:00."),
    ("Kawagoe", "Ogakiku", "小川菊", "Kawagoe unagi house since 1807; 200+ years of tare", "Unaju, umaki (eel omelette)", "Yes — Day 6 lunch",
     "Closed Thu; queue before 11:30 or arrive after 14:00."),
    ("Kawagoe", "Ichinoya", "いちのや", "Large historic Kawagoe unagi house; several dining rooms", "Unaju, unagi course", "No — swap-in",
     "Matstucho, 8 min walk from Hon-Kawagoe Station; online booking possible."),
    ("Chichibu", "Yamaju", "元祖 秩父肉汁そば 山寿", "Home of Chichibu's nikujiru soba and a local veteran", "Nikujiru soba (pork-dipping), tororo soba", "No — swap-in",
     "Kumaki-chō 14-11 near Chichibu Station; 10:30-16:00."),
    ("Chichibu", "Honke Hara", "本格手打そば 本家 原", "Hand-cut Chichibu soba in a 150-year-old farmhouse", "Soba set", "Yes — Day 7 lunch",
     "Closed Tue; arrive by 11:30."),
    ("Chichibu", "Irifune", "そば処 入船", "Old-house soba near Chichibu Shrine known for walnut dipping sauce", "Kurumi-tsuyu soba", "No — swap-in",
     "371 m from Chichibu Shrine; evening izakaya too."),
    ("Shuzenji", "Zenpuutei Nanaban", "善風亭 なゝ番", "Shuzenji's best-known soba shop; fresh wasabi on the tray", "Zenji soba, wasabi", "Yes — Day 9 lunch",
     "Queue by 11:00; cash."),
    ("Shuzenji", "Gomiya", "味の店 五味屋", "Shuzenji seafood and wasabi dishes; local lunch favourite", "Wasabi-don, sashimi set, kinmedai", "No — swap-in",
     "Lunch 11:30-14:00, dinner 18:00-21:30; closed 3rd Wed."),
    ("Shuzenji", "Tokujosoba Oto", "独鈷そば大戸", "Soba shop on the stone steps beside Shuzenji Temple", "Tokujo soba, mushroom soba", "No — swap-in",
     "Right by the temple; pairs with the Day 9 afternoon."),
    ("Ito", "Marugen", "楽味家まるげん", "Ito Station seafood izakaya with 840 Tabelog reviews", "Sashimi, namero, fried fish", "No — swap-in",
     "5 min from Ito Station; no reservations — arrive at opening."),
    ("Ito", "Gyorakutei", "魚楽亭", "No.1 seafood lunch on Tabelog's Ito ranking", "Seafood teishoku, sashimi", "No — swap-in",
     "Ito town; lunch only, closes when fish runs out."),
    ("Misaki", "Kurobatei", "くろば亭", "Misaki's best-known tuna specialist; 1,095 Tabelog reviews, 47,000+ saves", "Rare tuna cuts, sashimi platter, maguro kama", "No — swap-in",
     "Misaki 1-9-11; queue at lunch, closed Wed."),
    ("Misaki", "Shichibeimaru", "まぐろ食堂 七兵衛丸", "Runs on a 90-year-old Misaki fish shop; top-ranked local maguro canteen", "Maguro donburi, sashimi, kama", "Yes — Day 10 lunch",
     "9:00-17:00; arrive before noon."),
    ("Kujukuri", "Hamachaya Mukoujima", "浜茶屋 向島", "Said to be the originator of grilled hamaguri on Kujukuri beach", "Grilled clams, iwashi, hamayaki", "No — swap-in",
     "On Kujukuri beach; seasonal hours — check before driving."),
    ("Kujukuri", "Hamachaya Kyouei", "浜茶屋 協栄", "Seaside hamaguri and net-grilled seafood on Kujukuri", "Grilled hamaguri, seafood nets", "No — swap-in",
     "Shirako coast; open seasonally, book ahead on weekends."),
    ("Sawara", "Hasegawa", "長谷川", "One of Sawara's two unagi houses; queues and TV features", "Unaju, eel liver soup", "Yes — Day 12 lunch",
     "Go before noon; closed in the evening."),
    ("Sawara", "Yamada", "うなぎ割烹 山田", "300-year-old Sawara unagi house on the main street", "Unaju", "No — swap-in",
     "Main street; shorter queue than Hasegawa."),
    ("Narita", "Kawatoyo", "川豊", "Narita's most famous eel house, grilling at the frontage", "Unaju, eel liver soup", "Yes — Day 12 dinner",
     "Eel sells out; 10:00-17:00."),
    ("Narita", "Surugaya", "駿河屋", "Narita unagi house often named alongside Kawatoyo", "Unaju (special grade), bun-jū", "No — swap-in",
     "Temple approach; queue at midday."),
    ("Narita", "Kikuya", "菊屋", "Long-standing Narita unagi house on the shopping street", "Unaju", "No — swap-in",
     "200 m from the temple gate; open earlier than Kawatoyo."),
]

# Extra alternatives (same shape as ALT_VENUES in trip_content.py).
EXTRA_ALTS = [
    # --- Tokyo west: Kichijoji ---
    {"name": "ALT: Tombo", "en": "Tombo", "jp": "とんぼ", "addr": "4-16-12 Kichijoji Minamicho, Musashino, Tokyo", "day": "1",
     "altReason": "TRY shoyu-ramen prize winner — Tabelog's top ramen in Kichijoji", "must": "Shoyu soba, tsukemen", "hours": "Check hours; closed Fri", "note": "13 min walk from the south exit."},
    {"name": "ALT: Mamezo", "en": "Mamezo", "jp": "まめ蔵", "addr": "2-18-15 Kichijoji Honcho, Musashino, Tokyo", "day": "1",
     "altReason": "Kichijoji curry since 1978, one of the town's classic curry shops", "must": "Chicken curry", "hours": "11:00-21:00 (LO 20:30), open daily", "note": "24 seats; 6 min north exit."},
    {"name": "ALT: Chai Break", "en": "Chai Break", "jp": "チャイブレイク", "addr": "1-3-2 Gotenyama, Musashino, Tokyo", "day": "1",
     "altReason": "Chai and Indian snacks by Inokashira Park", "must": "Spiced chai, samosa", "hours": "9:00-19:00 (weekends from 8:00), closed Tue", "note": "Child-friendly; near the park."},
    {"name": "ALT: Dans Dix ans", "en": "Dans Dix ans", "jp": "ダンディゾン", "addr": "Kichijoji Honcho, Musashino, Tokyo", "day": "1",
     "altReason": "Tabelog Bread Tokyo top-100 bakery in a basement near the station", "must": "BE20 loaf, anpan", "hours": "Check hours; sells out by afternoon", "note": "Queue, tell staff what you want."},
    {"name": "ALT: Ozasa", "en": "Ozasa", "jp": "小ざさ", "addr": "Sun Road, Kichijoji Honcho, Musashino, Tokyo", "day": "1",
     "altReason": "Wagashi shop since 1951 selling only monaka and yōkan", "must": "Monaka ¥67 each", "hours": "Check hours; yōkan sells out early", "note": "In Sun Road arcade."},
    {"name": "ALT: Kuguruso", "en": "COFFEE HALL Kuguruso", "jp": "COFFEE HALL くぐつ草", "addr": "Kichijoji Honcho, Musashino, Tokyo", "day": "1",
     "altReason": "Old-school coffee hall for curry lunch and siphon coffee", "must": "Curry lunch", "hours": "Check hours", "note": "Basement room; no reservations."},
    {"name": "ALT: Minmin", "en": "Minmin", "jp": "ミンミン", "addr": "Kichijoji Station, Musashino, Tokyo", "day": "1",
     "altReason": "Dumpling and ramen shop 1 min from the station — quick fix with kids", "must": "Gyoza, ramen", "hours": "Check hours", "note": "Very central; busy at meal times."},
    {"name": "ALT: Un'yo", "en": "Chinese Ryori Un'yo", "jp": "中國菜 雲蓉", "addr": "Kichijoji, Musashino, Tokyo", "day": "1",
     "altReason": "No.2 on Tabelog's Kichijoji lunch ranking", "must": "Chinese lunch plates", "hours": "Check hours", "note": "Small; go early."},
    {"name": "ALT: Sakita", "en": "Sakita", "jp": "さき田", "addr": "Mitaka, Tokyo", "day": "1",
     "altReason": "Kyubey-trained sushi counter, No.3 on Tabelog's Kichijoji popular ranking", "must": "Omakase sushi", "hours": "Reservation only", "note": "Adults' dinner; book well ahead."},
    {"name": "ALT: Zenpukuji Park", "en": "Zenpukuji Park", "jp": "善福寺公園", "addr": "Zenpukujiminamicho, Suginami, Tokyo", "day": "1",
     "altReason": "Quiet pond park with swan boats — the local backup when Inokashira is packed", "must": "Pond loop, boats", "hours": "24h", "note": "20 min walk from Kichijoji."},
    {"name": "ALT: Tama Zoological Park", "en": "Tama Zoological Park", "jp": "多摩動物公園", "addr": "7-1-1 Hodokubo, Hino, Tokyo", "day": "5",
     "altReason": "Big hilltop zoo with lions, koalas and a mono-rail station — upgrade on Inokashira Zoo", "must": "Lion bus view, insect house", "hours": "9:30-17:00, closed Wed", "note": "Train to Tama-Dobutsu-koen, 30 min from Kichijoji."},

    # --- Koenji ---
    {"name": "ALT: Kitchen Nankai", "en": "Kitchen Nankai (Koenji)", "jp": "キッチン 南海 高円寺店", "addr": "Koenji, Suginami, Tokyo", "day": "2",
     "altReason": "Koenji's classic diner — 4,400+ Tabelog reviews", "must": "Croquette, curry, cutlet set", "hours": "Check hours", "note": "Counter seats; fast and cheap."},
    {"name": "ALT: Agemonya", "en": "Agemonya", "jp": "あげもんや", "addr": "4-29-9 Koenji Minami, Suginami, Tokyo", "day": "2",
     "altReason": "Tabelog Teishoku Hyakumeiten; fried-food specialist", "must": "Katsudon, fried chicken set", "hours": "Lunch from 11:30; check hours", "note": "2 min from Koenji south exit, B1."},
    {"name": "ALT: Shichimencho", "en": "Shichimencho", "jp": "中華料理 七面鳥", "addr": "Koenji, Suginami, Tokyo", "day": "2",
     "altReason": "No.1 on Tabelog's Koenji lunch ranking", "must": "Chinese plates, gyoza", "hours": "Check hours", "note": "Lunch queue."},
    {"name": "ALT: Asagaya shotengai", "en": "Asagaya Shopping Street", "jp": "阿佐ヶ谷パール商店街", "addr": "Asagaya, Suginami, Tokyo", "day": "2",
     "altReason": "Next-stop neighbourhood arcade if Koenji feels too busy", "must": "Pearl Centre arcade, coffee", "hours": "Shops ~10:00-20:00", "note": "1 stop from Koenji on the Chuo Line."},

    # --- Nakano ---
    {"name": "ALT: Menya Hashimoto", "en": "Menya Hashimoto", "jp": "麺屋 はし本", "addr": "Nakano, Tokyo", "day": "2",
     "altReason": "No.1 on Tabelog's Nakano popular ranking", "must": "Ramen, tsukemen", "hours": "Check hours", "note": "Queue at lunch."},
    {"name": "ALT: Daily Chico", "en": "Daily Chico", "jp": "デイリーチコ", "addr": "Nakano Broadway B1F, 5-52-15 Nakano, Tokyo", "day": "2",
     "altReason": "Famous 8-tier soft serve in Nakano Broadway's basement — share one cup", "must": "Giant soft serve", "hours": "10:00-20:30", "note": "Kid highlight; cold hands."},
    {"name": "ALT: Fukuro Chashu", "en": "Fukuro Chashu", "jp": "福籠叉焼", "addr": "Nakano, Tokyo", "day": "2",
     "altReason": "Popular char-siu bowl on Tabelog's Nakano lunch ranking", "must": "Char siu bowl", "hours": "Check hours", "note": "Quick lunch before Broadway."},

    # --- Shimokitazawa ---
    {"name": "ALT: KALPASI", "en": "Curry Spice Gelateria KALPASI", "jp": "カリースパイスジェラテリア カルパシ", "addr": "Shimokitazawa, Setagaya, Tokyo", "day": "4",
     "altReason": "Tabelog Curry Tokyo Hyakumeiten 2024-2026; No.1 Shimokitazawa curry", "must": "Spice curry plate + gelato", "hours": "Lunch from 11:30; check hours", "note": "105 m from the station; queue."},
    {"name": "ALT: Kyu Yamutei", "en": "Kyu Yamutei Shimokita-so", "jp": "旧ヤム邸 シモキタ荘", "addr": "Shimokitazawa, Setagaya, Tokyo", "day": "4",
     "altReason": "Curry Hyakumeiten regular; aigake two-curry plates", "must": "Aigake curry", "hours": "Check hours", "note": "Ticket at the door."},
    {"name": "ALT: Hachigatsu", "en": "Curry no Mise Hachigatsu", "jp": "カレーの店 八月", "addr": "Shimokitazawa, Setagaya, Tokyo", "day": "4",
     "altReason": "Shimokitazawa curry institution, No.4 local ranking", "must": "Keema curry", "hours": "Check hours", "note": "228 m from the station."},

    # --- Kiyosumi ---
    {"name": "ALT: il tram", "en": "il tram", "jp": "イルトラム", "addr": "Kiyosumi, Koto, Tokyo", "day": "3",
     "altReason": "Neighbourhood Italian lunch between Kiyosumi and Monzen-nakacho", "must": "Lunch course", "hours": "Check hours", "note": "1-2 diners sit at the counter."},
    {"name": "ALT: Fujimaru Brewery", "en": "Fujimaru Brewery", "jp": "清澄白河 フジマル醸造所", "addr": "Kiyosumi, Koto, Tokyo", "day": "3",
     "altReason": "Urban winery and restaurant in Kiyosumi-Shirakawa", "must": "Winery lunch", "hours": "Closed Mon", "note": "Book for weekends."},
    {"name": "ALT: Togoshi Ginza", "en": "Togoshi Ginza Shopping Street", "jp": "戸越銀座商店街", "addr": "Togoshi, Shinagawa, Tokyo", "day": "3",
     "altReason": "Tokyo's longest shotengai — the swap if Sunamachi shops are shutting", "must": "Oden at Goto Kamaboko, croquettes", "hours": "Shops ~10:00-20:00", "note": "On the Toei Asakusa Line."},
    {"name": "ALT: Sarue Onshi Park", "en": "Sarue Onshi Park", "jp": "猿江恩賜公園", "addr": "Sarue, Koto, Tokyo", "day": "3",
     "altReason": "Big former-garden park with playground — Kiyosumi swap for restless kids", "must": "Playground, pond", "hours": "24h", "note": "15 min walk from Kiyosumi-Shirakawa."},

    # --- Yanaka / east ---
    {"name": "ALT: Izuei Honten", "en": "Unagi Kappo Izuei Honten", "jp": "鰻割烹 伊豆栄 本店", "addr": "Ueno, Taito, Tokyo", "day": "4",
     "altReason": "Edo-period unagi house by Shinobazu Pond — east-Tokyo unagi alternative", "must": "Unaju, umaki", "hours": "Check hours", "note": "Reservations possible; near Keisei-Ueno."},
    {"name": "ALT: Kayaba Bakery", "en": "Kayaba Bakery", "jp": "カヤバベーカリー", "addr": "Yanaka, Taito, Tokyo", "day": "4",
     "altReason": "Tiny Yanaka bakery; bread for the walk", "must": "Shokupan, curry pan", "hours": "Mornings; closes when sold out", "note": "Cash."},

    # --- Ebisu ---
    {"name": "ALT: Museum of Yebisu Beer", "en": "Museum of Yebisu Beer", "jp": "ヱビスビール記念館", "addr": "Ebisu Garden Place, Shibuya, Tokyo", "day": "5",
     "altReason": "Indoor beer museum and tasting at Ebisu Garden Place — warm-up if the lights are rained off", "must": "Tasting flight", "hours": "10:00-18:00, closed Mon", "note": "Kids allowed in the museum, not the tasting."},

    # --- Kawagoe ---
    {"name": "ALT: Ichinoya", "en": "Ichinoya", "jp": "いちのや", "addr": "Matsuecho, Kawagoe, Saitama", "day": "6",
     "altReason": "Large historic unagi house, several dining rooms, good for a family", "must": "Unaju", "hours": "11:00-15:00, 16:30-20:30 (check)", "note": "8 min from Hon-Kawagoe; online booking."},
    {"name": "ALT: Kawagoe Hikawa Shrine", "en": "Kawagoe Hikawa Shrine", "jp": "川越氷川神社", "addr": "2-11-3 Miyashitacho, Kawagoe, Saitama", "day": "6",
     "altReason": "Shrine famous for the wooden fish omikuji — the kids' swap if Kita-in is full", "must": "Fish omikuji, torii lane", "hours": "Grounds 24h", "note": "10 min walk from Kurazukuri street."},

    # --- Chichibu ---
    {"name": "ALT: Yamaju", "en": "Yamaju", "jp": "元祖 秩父肉汁そば 山寿", "addr": "14-11 Kumakicho, Chichibu, Saitama", "day": "7",
     "altReason": "Home of Chichibu's nikujiru soba (pork-dipping noodles)", "must": "Nikujiru soba", "hours": "10:30-16:00 (check)", "note": "Near Chichibu Station."},
    {"name": "ALT: Irifune", "en": "Sobadokoro Irifune", "jp": "そば処 入船", "addr": "11-5 Banbamachi, Chichibu, Saitama", "day": "7",
     "altReason": "Old-house soba near Chichibu Shrine known for walnut dipping sauce", "must": "Kurumi-tsuyu soba", "hours": "Lunch + evening; check", "note": "371 m from the shrine."},
    {"name": "ALT: Musashiya", "en": "Teuchi Soba Musashiya", "jp": "手打そば 武蔵屋", "addr": "Chichibu, Saitama", "day": "7",
     "altReason": "Local soba favourite if Honke Hara is closed or full", "must": "Soba", "hours": "Check hours", "note": "Check the day's opening before driving."},
    {"name": "ALT: Roadside Station Chichibu", "en": "Roadside Station Chichibu", "jp": "道の駅ちちぶ", "addr": "Chichibu, Saitama", "day": "7",
     "altReason": "Farm shop and food stalls — miso potato, waraji-katsu, local sake without a queue", "must": "Miso potato, waraji-katsu", "hours": "9:00-18:00 (check)", "note": "Free parking; good rain stop."},

    # --- Izu ---
    {"name": "ALT: Gomiya", "en": "Aji no Mise Gomiya", "jp": "味の店 五味屋", "addr": "Shuzenji, Izu, Shizuoka", "day": "9",
     "altReason": "Shuzenji seafood and wasabi-don local favourite", "must": "Wasabi-don, kinmedai", "hours": "11:30-14:00, 18:00-21:30; closed 3rd Wed", "note": "Lunch or dinner in town."},
    {"name": "ALT: Tokujosoba Oto", "en": "Tokujosoba Oto", "jp": "独鈷そば大戸", "addr": "Shuzenji, Izu, Shizuoka", "day": "9",
     "altReason": "Soba on the stone steps beside Shuzenji Temple", "must": "Tokujo soba", "hours": "Lunch till sold out", "note": "Pairs with the temple visit."},
    {"name": "ALT: Bokunenjin", "en": "Bokunenjin", "jp": "朴念仁", "addr": "Shuzenji, Izu, Shizuoka", "day": "9",
     "altReason": "Quiet Shuzenji soba shop from the local top ranking", "must": "Soba set", "hours": "Check hours", "note": "Backup when Nanaban's queue is long."},
    {"name": "ALT: Joren Falls", "en": "Joren Falls", "jp": "浄蓮の滝", "addr": "Yugashima, Izu, Shizuoka", "day": "9",
     "altReason": "Big roadside waterfall and wasabi country on the Izu east route — swap for Kawazu if it rains", "must": "Falls view, wasabi soft serve", "hours": "24h; shops daytime", "note": "25 min north of Shuzenji."},
    {"name": "ALT: Izu Animal Kingdom", "en": "Izu Animal Kingdom", "jp": "伊豆アニマルキングダム", "addr": "Higashiizu, Kamo, Shizuoka", "day": "8",
     "altReason": "Safari-style animal park — swap if the capybara zoo is rammed", "must": "Safari bus, lion feeding", "hours": "Check hours; closed some Wed", "note": "25 min south of Shuzenji."},
    {"name": "ALT: Marugen", "en": "Rakumiya Marugen", "jp": "楽味家まるげん", "addr": "1-16-6 Yugawa, Ito, Shizuoka", "day": "8",
     "altReason": "Ito Station seafood izakaya with 840 Tabelog reviews", "must": "Sashimi, namero", "hours": "Check hours", "note": "No reservations — go at opening."},
    {"name": "ALT: Gyorakutei", "en": "Gyorakutei", "jp": "魚楽亭", "addr": "Ito, Shizuoka", "day": "8",
     "altReason": "No.1 seafood lunch on Tabelog's Ito ranking", "must": "Sashimi teishoku", "hours": "Lunch only; closes when fish runs out", "note": "Arrive at opening."},
    {"name": "ALT: Uoiso", "en": "Uoiso", "jp": "魚磯", "addr": "Ito, Shizuoka", "day": "8",
     "altReason": "Local seafood restaurant on Ito dining lists", "must": "Sashimi, cooked fish sets", "hours": "Check hours", "note": "Backup if Marugen is full."},

    # --- Misaki / Boso ---
    {"name": "ALT: Kurobatei", "en": "Kurobatei", "jp": "くろば亭", "addr": "1-9-11 Misaki, Miura, Kanagawa", "day": "10",
     "altReason": "Misaki's best-known tuna specialist — 1,095 reviews, rare cuts", "must": "Sashimi platter, maguro kama, rare cuts", "hours": "Check hours; closed Wed", "note": "Queue at lunch."},
    {"name": "ALT: Uoichiba Shokudo", "en": "Uoichiba Shokudo", "jp": "魚市場食堂", "addr": "Misaki, Miura, Kanagawa", "day": "10",
     "altReason": "Market canteen for tuna and local fish rice bowls", "must": "Kaisendon, maguro zuke-don", "hours": "Check hours", "note": "Inside the Misaki market area."},
    {"name": "ALT: Shirahama Beach & Nojimazaki", "en": "Shirahama Beach & Nojimazaki Lighthouse", "jp": "白浜海岸・野島崎灯台", "addr": "Shirahama, Minamiboso, Chiba", "day": "10",
     "altReason": "Long beach and Japan's oldest lighthouse — Boso coast swap if Kujukuri is wind-blown", "must": "Lighthouse, beach walk", "hours": "Lighthouse daytime", "note": "45 min south of Kujukuri."},
    {"name": "ALT: Hamachaya Mukoujima", "en": "Hamachaya Mukoujima", "jp": "浜茶屋 向島", "addr": "Kujukuri, Sanbu, Chiba", "day": "10",
     "altReason": "Said to be the originator of grilled hamaguri on Kujukuri beach", "must": "Grilled clams, iwashi", "hours": "Seasonal; check before driving", "note": "On the beach."},
    {"name": "ALT: Hamachaya Kyouei", "en": "Hamachaya Kyouei", "jp": "浜茶屋 協栄", "addr": "Shirako, Kujukuri, Chiba", "day": "10",
     "altReason": "Seaside hamaguri and net-grilled seafood", "must": "Grilled clams, seafood nets", "hours": "Seasonal; book weekends", "note": "Shirako coast."},
    {"name": "ALT: Kujukuri Mochizuki", "en": "Kominka Shokudo Mochizuki", "jp": "古民家食堂 もちづき", "addr": "Kujukuri, Sanbu, Chiba", "day": "10",
     "altReason": "Old-house diner grilling clams at the table on a shichirin", "must": "Yaki-hamaguri, dried fish", "hours": "Check hours", "note": "Good rainy-day sit-down."},

    # --- Sawara / Narita ---
    {"name": "ALT: Katoriya Honten", "en": "Katoriya Honten", "jp": "香取屋本店", "addr": "525 Sawara-i, Katori, Chiba", "day": "12",
     "altReason": "Sawara shop known for sasa-maki unagi (eel wrapped in bamboo leaf)", "must": "Sasa-maki unagi", "hours": "11:00-14:00 (check)", "note": "Third Sawara unagi option."},
    {"name": "ALT: Surugaya", "en": "Surugaya", "jp": "駿河屋", "addr": "Naritasan Omotesando, Narita, Chiba", "day": "12",
     "altReason": "Narita unagi house named alongside Kawatoyo", "must": "Unaju", "hours": "Check hours", "note": "Temple approach; queue at midday."},
    {"name": "ALT: Kikuya", "en": "Kikuya", "jp": "菊屋", "addr": "Narita, Chiba", "day": "12",
     "altReason": "Long-standing unagi house 200 m from the temple gate", "must": "Unaju", "hours": "Check hours", "note": "Opens earlier than Kawatoyo."},
]

# Per-card alternative rules: if the card name contains any keyword, these alts show.
ALT_RULES = [
    # Day 1 Tokyo — arrival + Kichijoji
    {"k": ["inokashira"], "a": ["Tama Zoological Park", "Zenpukuji Park", "Inokashira Park Zoo"]},
    {"k": ["harmonica yokocho"], "a": ["Iseya Sohonten", "Little Spice", "Koenji", "Kitchen Nankai"]},
    {"k": ["iseya sohonten"], "a": ["Tombo", "Mamezo", "Little Spice", "Koenji"]},

    # Day 2 Koenji / Nakano
    {"k": ["koenji"], "a": ["Kitchen Nankai", "Agemonya", "Shichimencho", "Asagaya shotengai"]},
    {"k": ["nakasu yatai", "nagahama ramen"], "a": ["Kitchen Nankai", "Menya Hashimoto", "Tombo", "Mamezo"]},
    {"k": ["nakano broadway"], "a": ["Daily Chico", "Menya Hashimoto", "Fukuro Chashu", "Asagaya shotengai"]},
    {"k": ["maguro mart"], "a": ["Saigyo no Bansan", "Fukuro Chashu", "Gyokai Nonobu", "Kadouchi Kappo Sanzai"]},

    # Day 3 Kiyosumi / east
    {"k": ["kiyosumi gardens"], "a": ["Sarue Onshi Park", "Togoshi Ginza", "il tram", "Fujimaru Brewery"]},
    {"k": ["blue bottle"], "a": ["ARiSE Coffee Roasters", "iki ESPRESSO", "il tram"]},
    {"k": ["fukagawa edo museum", "fukagawa kamasho"], "a": ["Monzen-nakacho", "il tram", "Fujimaru Brewery", "Togoshi Ginza"]},
    {"k": ["monzen-nakacho"], "a": ["Fukagawa Edo Museum", "Togoshi Ginza", "Sunamachi Ginza", "il tram"]},
    {"k": ["sunamachi ginza", "masuei kamaboko"], "a": ["Togoshi Ginza", "Goto Kamaboko", "Monzen-nakacho", "Sarue Onshi Park"]},

    # Day 4 Yanaka / Shimokitazawa
    {"k": ["yanaka ginza", "yanaka"], "a": ["Kayaba Bakery", "Nezu Shrine", "Izuei Honten", "Togoshi Ginza"]},
    {"k": ["nezu shrine"], "a": ["Yanaka Ginza", "Kayaba Bakery", "Izuei Honten"]},
    {"k": ["shimokitazawa"], "a": ["KALPASI", "Kyu Yamutei", "Hachigatsu", "Koenji"]},
    {"k": ["magic spice"], "a": ["KALPASI", "Kyu Yamutei", "Hachigatsu", "Rojiura Curry SAMURAI"]},

    # Day 5 Koganei / Ebisu
    {"k": ["edo-tokyo open air", "edo-tokyo tatemonoen"], "a": ["Tama Zoological Park", "Tokyo Toy Museum", "Inokashira Park Zoo", "Zenpukuji Park"]},
    {"k": ["lunch & cake", "little spice", "a tes souhaits"], "a": ["Mamezo", "Chai Break", "Tombo", "Ozasa", "Coffee Zingaro", "Dans Dix ans"]},
    {"k": ["ebisu garden place"], "a": ["Museum of Yebisu Beer", "Ebisu Yokocho", "Coffee Zingaro"]},
    {"k": ["ebisu yokocho"], "a": ["Museum of Yebisu Beer", "Kadouchi Kappo Sanzai", "Ebisu Garden Place", "Little Spice"]},

    # Day 6 Kawagoe / Chichibu
    {"k": ["kawagoe", "kashiya yokocho", "kita-in", "chichibu shrine"], "a": ["Kawagoe Hikawa Shrine", "Ichinoya", "Kohinata", "Chichibu Shrine", "Chichibu Nishiki Sake-zukuri no Mori"]},
    {"k": ["ogakiku"], "a": ["Ichinoya", "Kohinata", "Kawagoe Hikawa Shrine"]},
    {"k": ["chichibu morning", "chichibu shrine & check in"], "a": ["Chichibu Nishiki Sake-zukuri no Mori", "Irifune", "Roadside Station Chichibu", "Kawagoe Hikawa Shrine"]},

    # Day 7 Chichibu → Izu
    {"k": ["chichibu nishiki"], "a": ["Chichibu Shrine", "Roadside Station Chichibu", "Irifune", "Yamaju"]},
    {"k": ["honke hara"], "a": ["Yamaju", "Irifune", "Musashiya", "Arakawatei", "Roadside Station Chichibu"]},
    {"k": ["izu fruit park", "mikan picking"], "a": ["Izu Shaboten Zoo", "Joren Falls", "Roadside Station Chichibu", "Izu Animal Kingdom"]},
    {"k": ["check in — shuzenji", "shuzenji onsen"], "a": ["Shuzenji Temple", "Tokujosoba Oto", "Gomiya", "Bokunenjin"]},

    # Day 8 Izu
    {"k": ["izu shaboten"], "a": ["Izu Animal Kingdom", "Joren Falls", "Kawazu Seven Waterfalls", "Jogasaki Coast & Kadowaki"]},
    {"k": ["honke maguroya", "izukogen"], "a": ["Marugen", "Gyorakutei", "Uoiso", "Marutaka Seafood"]},
    {"k": ["jogasaki"], "a": ["Joren Falls", "Izu Animal Kingdom", "Bora Naya", "Marugen"]},
    {"k": ["takamaru"], "a": ["Marugen", "Gyorakutei", "Uoiso", "Bora Naya"]},

    # Day 9 Kawazu / Shuzenji
    {"k": ["kawazu seven", "kawazu falls"], "a": ["Joren Falls", "Izu Animal Kingdom", "Kawazu Seven Waterfalls", "Shuzenji Temple"]},
    {"k": ["wasabi-dana"], "a": ["Kawazu Seven Waterfalls", "Gomiya", "Tokujosoba Oto", "Joren Falls"]},
    {"k": ["zenpuutei", "nanaban"], "a": ["Tokujosoba Oto", "Bokunenjin", "Gomiya", "Soba and Fish Hiroshige", "Yamaju"]},
    {"k": ["shuzenji temple", "tokko-no-yu"], "a": ["Gomiya", "Tokujosoba Oto", "Bokunenjin", "Joren Falls"]},
    {"k": ["dinner at the ryokan", "ryokan"], "a": ["Gomiya", "Tokujosoba Oto", "Soba and Fish Hiroshige", "Bokunenjin"]},

    # Day 10 Misaki / Kujukuri
    {"k": ["shichibeimaru"], "a": ["Kurobatei", "Uoichiba Shokudo", "Watatsumi", "Urari Marche"]},
    {"k": ["urari marche", "misaki port"], "a": ["Jogashima Island", "Kurobatei", "Uoichiba Shokudo", "Kujukuri Beach"]},
    {"k": ["jogashima"], "a": ["Urari Marche", "Jogasaki Coast & Kadowaki", "Kujukuri Beach", "Shirahama Beach & Nojimazaki"]},
    {"k": ["kujukuri beach", "kamenoi"], "a": ["Shirahama Beach & Nojimazaki", "Hamachaya Mukoujima", "Hamachaya Kyouei", "Kujukuri Mochizuki"]},

    # Day 11 Kamogawa / Sawara
    {"k": ["kamogawa sea world"], "a": ["Mother Farm", "Mt Nokogiri Ropeway & Nihonji", "Hota Elementary School roadside station", "Shirahama Beach & Nojimazaki"]},
    {"k": ["sawara canal at dusk", "sawara local dinner"], "a": ["Katoriya Honten", "Unagi Kappo Yamada", "Hasegawa", "Hamachaya Mukoujima"]},

    # Day 12 Sawara / Boso no Mura / Narita
    {"k": ["sawara canal boat", "sawara old town"], "a": ["Boso no Mura", "Katoriya Honten", "Unagi Kappo Yamada", "Kawagoe Hikawa Shrine"]},
    {"k": ["hasegawa"], "a": ["Unagi Kappo Yamada", "Katoriya Honten", "Boso no Mura", "Ichinoya"]},
    {"k": ["boso no mura"], "a": ["Hota Elementary School roadside station", "Mother Farm", "Katoriya Honten", "Sawara Old Town"]},
    {"k": ["naritasan"], "a": ["Kikuya", "Surugaya", "Kawatoyo Nishiguchi-kan", "Boso no Mura"]},
    {"k": ["kawatoyo"], "a": ["Kawatoyo Nishiguchi-kan", "Surugaya", "Kikuya", "Naritasan Shinshoji"]},
    {"k": ["hotel nikko narita"], "a": ["Kawatoyo", "Surugaya", "Kikuya", "Naritasan Shinshoji"]},

    {"k": ["gyokai nonobu"], "a": ["Shimonya Honten", "Kitchen Nankai", "Agemonya", "Menya Hashimoto", "Unatoto Nakano"]},

    # Kids tab & Places backups
    {"k": ["monzen-nakacho fire", "fukagawa fudo"], "a": ["Fukagawa Edo Museum", "Sunamachi Ginza", "Togoshi Ginza", "il tram"]},
    {"k": ["kawagoe kashiya", "kawagoe kurazukuri", "kashiya yokocho"], "a": ["Kawagoe Hikawa Shrine", "Kita-in", "Ichinoya", "Ozasa"]},
    {"k": ["mother farm"], "a": ["Kamogawa Sea World", "Mt Nokogiri Ropeway & Nihonji", "Hota Elementary School roadside station", "Shirahama Beach & Nojimazaki"]},
    {"k": ["nokogiri"], "a": ["Hota Elementary School roadside station", "Mother Farm", "Kamogawa Sea World", "Izuei Honten"]},
    {"k": ["cup noodles museum"], "a": ["Tokyo Toy Museum", "Museum of Yebisu Beer", "Tama Zoological Park", "Inokashira Park Zoo"]},
    {"k": ["tokyo toy museum"], "a": ["Cup Noodles Museum Yokohama", "Tama Zoological Park", "Inokashira Park Zoo", "Zenpukuji Park"]},
    {"k": ["hota elementary", "hota school"], "a": ["Mt Nokogiri Ropeway & Nihonji", "Mother Farm", "Kamogawa Sea World", "Boso no Mura"]},
]
