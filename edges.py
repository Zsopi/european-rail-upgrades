"""
Rail edges between neighbouring metro pairs. "Neighbouring" = no other ≥1M
metro on the shortest rail route between the two.

Format per edge: (A, B, distance_km, current_speed_kmh, note)

Speeds are quantized based on Wikipedia HSR map:
  120 = grey/conventional (per user's instruction)
  160 = improved conventional
  200 = upgraded / pre-HSR
  250 = newer HSR
  300 = modern HSR (LGV, AVE, ICE)
  100 = particularly slow legacy/mountain rail (below grey)

Only currently-operational passenger rail links are included (per user).
"""

# Each tuple: (from_id, to_id, km, speed_kmh, note)
EDGES = [
    # --- FRANCE (TGV network) ---
    ("PAR", "LIL", 220, 300, "LGV Nord"),
    ("PAR", "LYO", 465, 300, "LGV Sud-Est"),
    ("PAR", "STR", 490, 300, "LGV Est"),
    ("PAR", "BDX", 580, 300, "LGV Atlantique + LGV SEA"),
    ("PAR", "NTS", 380, 300, "LGV Atlantique"),
    ("PAR", "REN", 390, 300, "LGV BPL"),
    ("LYO", "MRS", 330, 300, "LGV Méditerranée"),
    ("LYO", "STR", 500, 250, "LGV Rhin-Rhône partial"),
    ("LYO", "TLS", 550, 120, "Conventional slow (Clermont route)"),
    ("MRS", "NIC", 220, 160, "Côte d'Azur conventional"),
    ("BDX", "TLS", 260, 200, "Partially upgraded, LGV planned"),
    ("STR", "BAS", 140, 160, "Upper Rhine line"),
    ("LIL", "BRU", 125, 300, "HSL1/HSR"),

    # --- SPAIN (AVE network) ---
    ("MAD", "ZGZ", 310, 300, "AVE"),
    ("ZGZ", "BCN", 310, 300, "AVE"),
    ("MAD", "VLC", 390, 300, "AVE"),
    ("MAD", "SEV", 470, 300, "AVE"),
    ("MAD", "MAL", 520, 300, "AVE via Antequera"),
    ("MAD", "BIL", 450, 120, "Conventional slow via Burgos (HSR under construction)"),
    ("SEV", "MAL", 225, 160, "Partial HSR via Antequera but slow effective"),
    ("BCN", "VLC", 350, 160, "Euromed conventional (HSR sections incomplete)"),
    ("BCN", "LYO", 650, 300, "HSR via Perpignan-Montpellier-Nîmes"),
    ("BCN", "MRS", 510, 300, "HSR via Perpignan-Montpellier-Avignon"),

    # --- PORTUGAL ---
    ("LIS", "POR", 340, 160, "Alfa Pendular"),
    # LIS-MAD passenger service discontinued 2020; Lis-Porto-Vigo slow and no ≥1M city. LIS effectively isolated to POR only.

    # --- GERMANY ---
    ("HAM", "BER", 290, 200, "Berlin-Hamburg 230 km/h"),
    ("HAM", "HAN", 180, 200, "Hamburg-Hannover"),
    ("HAM", "BRE", 115, 200, "Hamburg-Bremen"),
    ("HAN", "BER", 260, 250, "HSR via Wolfsburg"),
    ("HAN", "FRA", 350, 250, "HSR via Göttingen-Kassel"),
    ("HAN", "DOR", 220, 200, "Hannover-Bielefeld-Ruhr"),
    ("HAN", "BRE", 130, 160, "Hannover-Bremen"),
    ("BRE", "DOR", 250, 160, "Via Osnabrück"),
    ("FRA", "COL", 180, 300, "NBS Cologne-Frankfurt HSR"),
    ("COL", "DUS", 45, 250, "HSR short link"),
    ("DUS", "DOR", 65, 160, "Via Essen (inside Rhine-Ruhr)"),
    ("FRA", "MAN", 75, 200, "Frankfurt-Mannheim Riedbahn"),
    ("MAN", "STG", 100, 250, "HSR Mannheim-Stuttgart NBS"),
    ("STG", "MUN", 220, 200, "Stuttgart-Ulm HSR (2022) + older Ulm-Munich"),
    ("MUN", "NUE", 170, 300, "HSR Nuremberg-Ingolstadt-Munich"),
    ("NUE", "FRA", 220, 200, "Via Würzburg partly upgraded"),
    ("NUE", "LEI", 280, 300, "VDE 8 HSR Nuremberg-Erfurt-Leipzig"),
    ("LEI", "BER", 190, 200, "Upgraded conventional"),
    ("LEI", "DRE", 115, 160, "Sachsen-Franken Magistrale"),
    ("DRE", "BER", 195, 160, "Upgrading to 200 underway"),
    ("MAN", "BAS", 270, 200, "Rhine Valley line, upgraded sections"),
    # Note: COL-MAN goes via FRA (Frankfurt is on route), so not direct neighbour

    # --- BENELUX ---
    ("AMS", "UTR", 40, 160, ""),
    ("AMS", "HAG", 55, 160, "Via Haarlem"),
    ("AMS", "ROT", 75, 250, "HSL-Zuid (300 km/h infra)"),
    ("UTR", "ROT", 55, 160, "Via Gouda"),
    ("HAG", "ROT", 25, 160, ""),
    ("AMS", "ANT", 160, 300, "HSR via Breda"),
    ("ANT", "BRU", 55, 300, "HSR"),
    ("BRU", "COL", 220, 300, "HSL3 via Aachen-Liège"),
    ("UTR", "DOR", 180, 160, "Via Arnhem-Emmerich-Duisburg"),

    # --- AUSTRIA / SWITZERLAND ---
    ("MUN", "ZUR", 310, 160, "Via Lindau, electrified 2020"),
    ("MUN", "VIE", 440, 200, "Westbahn 230 km/h"),
    ("VIE", "BTS", 65, 160, ""),
    ("VIE", "PRG", 335, 160, "Via Brno"),
    ("VIE", "BUD", 250, 200, "Upgraded Vienna-Budapest corridor"),
    ("VIE", "GRAZ_skip", 0, 0, ""),  # Graz not a node
    ("BAS", "ZUR", 90, 160, ""),
    ("BAS", "GVA", 250, 160, "Via Biel/Lausanne"),
    ("ZUR", "GVA", 270, 140, "Via Bern"),
    ("ZUR", "MIL", 280, 160, "Via Gotthard Base Tunnel"),
    ("STG", "ZUR", 220, 120, "Slow via Singen-Schaffhausen"),
    ("FRA", "STR", 220, 160, "Via Karlsruhe partially HSR"),

    # --- ITALY ---
    ("MIL", "TUR", 140, 300, "HSR"),
    ("MIL", "BOL", 220, 300, "HSR"),
    ("BOL", "FLO", 100, 250, "HSR Apennine crossing"),
    ("FLO", "ROM", 280, 300, "HSR"),
    ("ROM", "NAP", 220, 300, "HSR"),
    ("NAP", "PAL", 650, 100, "Via Reggio Calabria train-ferry at Messina"),
    ("PAL", "CAT", 240, 100, "Slow Sicilian mountain rail"),
    ("MIL", "VEN", 270, 200, "Partial HSR, Brescia-Verona still 160"),
    ("VEN", "BOL", 160, 200, "Padova-Bologna, HSR under construction"),
    ("MIL", "GEN", 140, 120, "Slow (Terzo Valico HSR not yet open)"),
    ("TUR", "GEN", 150, 120, "Slow coastal/old line"),
    ("FLO", "GEN", 220, 120, "Coastal via Pisa, slow"),
    ("ROM", "GEN", 500, 120, "Tyrrhenian coastal, slow"),
    ("TUR", "LYO", 310, 100, "Via Modane (new base tunnel under construction)"),
    ("VEN", "VIE", 600, 120, "Via Villach-Klagenfurt"),
    ("VEN", "MUN", 500, 120, "Via Brenner-Innsbruck-Salzburg (Brenner tunnel under construction)"),

    # --- GREECE ---
    ("ATH", "THS", 510, 200, "Modernized mainline"),
    # Thessaloniki has only very slow/unreliable service to neighbouring countries.
    # Including Sofia-Thessaloniki under Bulgaria section below

    # --- CZECHIA / POLAND / SLOVAKIA ---
    ("PRG", "BER", 345, 120, "Conventional, HSR planned"),
    ("PRG", "DRE", 190, 120, "Slow (Elbe valley line)"),
    ("PRG", "MUN", 385, 100, "Via Pilsen-Regensburg, slow"),
    ("PRG", "NUE", 390, 100, "Via Cheb-Marktredwitz, slow"),
    ("PRG", "OST", 350, 160, "Via Olomouc, fastest CZ line"),
    ("PRG", "WRO", 400, 100, "Slow secondary line"),
    ("BTS", "PRG", 330, 160, "Via Brno-Břeclav"),
    ("BTS", "BUD", 200, 120, "Slow"),
    ("WAW", "POZ", 310, 160, "Pendolino 200 max"),
    ("POZ", "BER", 280, 160, "Cross-border upgrades limited"),
    ("WAW", "GDA", 330, 160, "Pendolino 200 max"),
    ("WAW", "KAT", 290, 200, "Central Main Line (CMK)"),
    ("WAW", "KRK", 300, 200, "Via CMK, bypasses Katowice"),
    ("KAT", "KRK", 80, 120, "Slow local"),
    ("WAW", "LOD", 135, 120, ""),
    ("LOD", "WRO", 200, 120, "Slow direct line"),
    ("LOD", "POZ", 200, 120, ""),
    ("KAT", "WRO", 200, 120, ""),
    ("KAT", "OST", 90, 120, ""),
    ("WRO", "POZ", 180, 160, "Pendolino"),
    ("WRO", "BER", 360, 120, "Slow cross-border"),
    ("KRK", "BUD", 475, 120, "Via Slovakia, slow"),
    ("LVV", "KRK", 345, 100, "Gauge change at Przemyśl"),
    ("LVV", "WAW", 380, 100, "Similar issue"),

    # --- UKRAINE ---
    ("KIE", "LVV", 540, 120, "Intercity+ 160 km/h peak"),
    ("KIE", "ODS", 475, 120, ""),
    ("KIE", "KHR", 480, 120, ""),
    ("KIE", "DNP", 470, 120, ""),
    ("KHR", "DNP", 220, 120, ""),
    ("DNP", "ODS", 450, 100, "Via Mykolaïv, slow"),

    # --- MOLDOVA ---
    ("CHI", "ODS", 200, 100, "Via Ungheni, slow"),
    ("CHI", "BUH", 450, 100, "Via Iași-Galați, slow"),
    ("CHI", "KIE", 600, 100, "Direct overnight"),

    # --- ROMANIA / BULGARIA / BALKANS ---
    ("BUH", "SOF", 400, 100, "Via Ruse-Giurgiu, slow"),
    ("BUH", "BUD", 850, 100, "Via Arad-Timișoara-Curtici; very slow"),
    # BUH-BUD doesn't pass through ≥1M city; though long. Include at 100.
    ("SOF", "BEG", 360, 100, "Slow via Niš (Sofia-Belgrade)"),
    ("SOF", "THS", 450, 100, "Via Kulata-Promachonas, rare service"),
    ("SOF", "IST", 850, 80, "Via Plovdiv-Edirne, very slow (HSR Halkalı-Kapıkule under construction)"),
    ("BEG", "BUD", 360, 160, "Being modernized 200 km/h partially"),
    ("BEG", "ZAG", 410, 100, "Slow"),
    ("BEG", "THS", 700, 100, "Via Niš-Skopje, limited service"),
    ("ZAG", "BUD", 420, 120, "Via Koprivnica"),
    ("ZAG", "VEN", 400, 120, "Via Trieste"),
    ("ZAG", "MUN", 550, 120, "Via Salzburg, slow"),
    # Tirana: no functioning passenger rail internationally. No edges.

    # --- NORDICS ---
    ("CPH", "HAM", 500, 120, "Via Jutland (Fehmarnbelt tunnel 2029+)"),
    ("MLM", "CPH", 40, 160, "Øresund bridge"),
    ("MLM", "GBG", 290, 160, "Swedish west coast"),
    ("GBG", "STO", 470, 200, "X2000"),
    ("GBG", "OSL", 350, 120, "Slow cross-border"),
    ("OSL", "STO", 570, 120, "Slow cross-country"),
    # Helsinki: separate gauge + sea, no operational rail to rest. No edges.
    # Dublin: island. No edges.

    # --- TURKEY ---
    ("IST", "KOC", 90, 160, "Marmaray + upgraded"),
    ("KOC", "ESK", 200, 250, "YHT"),
    ("ESK", "ANK", 260, 250, "YHT Ankara-Istanbul line"),
    ("ANK", "KON", 310, 250, "YHT Ankara-Konya line"),
    ("ANK", "KYS", 380, 120, "Conventional (HSR spur completing 2026)"),
    ("KON", "ADA", 400, 100, "Conventional slow mountain"),
    ("ADA", "MER", 70, 120, ""),
    ("ADA", "GAZ", 220, 100, ""),
    ("GAZ", "SUR", 145, 100, ""),
    ("SUR", "DIY", 185, 100, ""),
    ("ADA", "HTY", 180, 120, ""),
    ("KYS", "DIY", 650, 100, "Via Sivas-Malatya-Elazığ, very slow"),
    ("ESK", "IZM", 580, 100, "Via Afyon-Manisa, very slow (HSR under construction)"),
    # Istanbul-Bursa: no operational passenger rail. Skip.
    # Istanbul-Edirne: HSR under construction, not operational (~120 slow). Sofia route covers cross-border.
    # Antalya: no rail network. Skip.
    # Samsun, Diyarbakir isolated from main HSR; kept slow conventional only.
]

# Remove any placeholder/invalid rows
EDGES = [e for e in EDGES if e[0] != "VIE" or e[1] != "GRAZ_skip"]

if __name__ == "__main__":
    from metros import METROS
    print(f"Total edges: {len(EDGES)}")
    # Check all edges reference known metros
    for e in EDGES:
        a, b = e[0], e[1]
        if a not in METROS:
            print(f"UNKNOWN from: {e}")
        if b not in METROS:
            print(f"UNKNOWN to: {e}")
    # Speed distribution
    from collections import Counter
    sd = Counter(e[3] for e in EDGES)
    for sp, n in sorted(sd.items()):
        print(f"  {sp} km/h: {n} edges")
    # Check graph connectivity by country pairs
    cross = set()
    for e in EDGES:
        ca = METROS[e[0]]["country"]
        cb = METROS[e[1]]["country"]
        if ca != cb:
            cross.add(tuple(sorted([ca, cb])))
    print(f"\nCross-border corridors: {len(cross)}")
    for c in sorted(cross):
        print(f"  {c[0]}-{c[1]}")
    # Which metros have no edges?
    nodes_with_edges = set()
    for e in EDGES:
        nodes_with_edges.add(e[0])
        nodes_with_edges.add(e[1])
    isolated = [k for k in METROS if k not in nodes_with_edges]
    print(f"\nIsolated metros (no rail edges): {len(isolated)}")
    for k in isolated:
        print(f"  {k}: {METROS[k]['name']} ({METROS[k]['country']})")
