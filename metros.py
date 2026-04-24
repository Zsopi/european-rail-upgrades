"""
Metropolitan areas in scope: EU + Switzerland + Norway + Balkans + Moldova +
Ukraine (excluding Donetsk/Luhansk) + Turkey.

Excluded: UK, Iceland, Cyprus, Malta, Belarus, Russia.

Populations in thousands. Where sources conflict, larger figure is taken (per user).
Sources: Eurostat metropolitan-region 2023, OECD FUA 2020, NetValuator 2025
(based on Eurostat/UN WUP/OECD), TÜİK 2024 for Turkey, national stats elsewhere.

Borderline = population in 0.6-1.0M range but included per user instruction.
"""

METROS = {
    # --- FRANCE ---
    "PAR": {"name": "Paris", "country": "FR", "pop": 12400, "border": False},
    "LYO": {"name": "Lyon", "country": "FR", "pop": 2300, "border": False},
    "MRS": {"name": "Marseille", "country": "FR", "pop": 1900, "border": False},
    "LIL": {"name": "Lille", "country": "FR", "pop": 1500, "border": False},
    "TLS": {"name": "Toulouse", "country": "FR", "pop": 1500, "border": False},
    "BDX": {"name": "Bordeaux", "country": "FR", "pop": 1400, "border": False},
    "NTS": {"name": "Nantes", "country": "FR", "pop": 1000, "border": False},
    "NIC": {"name": "Nice", "country": "FR", "pop": 1000, "border": False},
    "STR": {"name": "Strasbourg", "country": "FR", "pop": 850, "border": True},
    "REN": {"name": "Rennes", "country": "FR", "pop": 750, "border": True},

    # --- SPAIN ---
    "MAD": {"name": "Madrid", "country": "ES", "pop": 7000, "border": False},
    "BCN": {"name": "Barcelona", "country": "ES", "pop": 5800, "border": False},
    "VLC": {"name": "Valencia", "country": "ES", "pop": 1700, "border": False},
    "SEV": {"name": "Seville", "country": "ES", "pop": 1500, "border": False},
    "MAL": {"name": "Málaga", "country": "ES", "pop": 1100, "border": False},
    "BIL": {"name": "Bilbao", "country": "ES", "pop": 1000, "border": False},
    "ZGZ": {"name": "Zaragoza", "country": "ES", "pop": 1000, "border": False},

    # --- PORTUGAL ---
    "LIS": {"name": "Lisbon", "country": "PT", "pop": 3000, "border": False},
    "POR": {"name": "Porto", "country": "PT", "pop": 1700, "border": False},

    # --- GERMANY ---
    "BER": {"name": "Berlin", "country": "DE", "pop": 5500, "border": False},
    "HAM": {"name": "Hamburg", "country": "DE", "pop": 3300, "border": False},
    "MUN": {"name": "Munich", "country": "DE", "pop": 2900, "border": False},
    "FRA": {"name": "Frankfurt", "country": "DE", "pop": 5800, "border": False},   # Rhine-Main
    "STG": {"name": "Stuttgart", "country": "DE", "pop": 2800, "border": False},
    "DOR": {"name": "Ruhr (Dortmund)", "country": "DE", "pop": 5100, "border": False},
    "DUS": {"name": "Düsseldorf", "country": "DE", "pop": 1500, "border": False},
    "COL": {"name": "Cologne", "country": "DE", "pop": 3000, "border": False},   # Rhein-Süd
    "MAN": {"name": "Mannheim", "country": "DE", "pop": 2400, "border": False},  # Rhine-Neckar
    "HAN": {"name": "Hannover", "country": "DE", "pop": 1400, "border": False},
    "BRE": {"name": "Bremen", "country": "DE", "pop": 1200, "border": False},
    "NUE": {"name": "Nuremberg", "country": "DE", "pop": 1300, "border": False},
    "LEI": {"name": "Leipzig", "country": "DE", "pop": 1100, "border": False},
    "DRE": {"name": "Dresden", "country": "DE", "pop": 1100, "border": False},

    # --- NETHERLANDS (Randstad split per user) ---
    "AMS": {"name": "Amsterdam", "country": "NL", "pop": 2500, "border": False},
    "ROT": {"name": "Rotterdam", "country": "NL", "pop": 1500, "border": False},
    "HAG": {"name": "The Hague", "country": "NL", "pop": 1100, "border": False},
    "UTR": {"name": "Utrecht", "country": "NL", "pop": 1000, "border": False},

    # --- BELGIUM ---
    "BRU": {"name": "Brussels", "country": "BE", "pop": 2100, "border": False},
    "ANT": {"name": "Antwerp", "country": "BE", "pop": 1000, "border": False},

    # --- AUSTRIA ---
    "VIE": {"name": "Vienna", "country": "AT", "pop": 2800, "border": False},

    # --- SWITZERLAND ---
    "ZUR": {"name": "Zurich", "country": "CH", "pop": 1400, "border": False},
    "GVA": {"name": "Geneva", "country": "CH", "pop": 1200, "border": False},   # cross-border
    "BAS": {"name": "Basel", "country": "CH", "pop": 850, "border": True},  # trinational

    # --- ITALY ---
    "ROM": {"name": "Rome", "country": "IT", "pop": 4300, "border": False},
    "MIL": {"name": "Milan", "country": "IT", "pop": 4300, "border": False},
    "NAP": {"name": "Naples", "country": "IT", "pop": 3100, "border": False},
    "TUR": {"name": "Turin", "country": "IT", "pop": 1800, "border": False},
    "PAL": {"name": "Palermo", "country": "IT", "pop": 1200, "border": False},
    "FLO": {"name": "Florence", "country": "IT", "pop": 1500, "border": False},
    "BOL": {"name": "Bologna", "country": "IT", "pop": 1000, "border": False},
    "GEN": {"name": "Genoa", "country": "IT", "pop": 850, "border": True},
    "VEN": {"name": "Venice", "country": "IT", "pop": 850, "border": True},
    "CAT": {"name": "Catania", "country": "IT", "pop": 1100, "border": False},

    # --- GREECE ---
    "ATH": {"name": "Athens", "country": "GR", "pop": 3200, "border": False},
    "THS": {"name": "Thessaloniki", "country": "GR", "pop": 1000, "border": False},

    # --- POLAND ---
    "WAW": {"name": "Warsaw", "country": "PL", "pop": 3300, "border": False},
    "KRK": {"name": "Kraków", "country": "PL", "pop": 1400, "border": False},
    "LOD": {"name": "Łódź", "country": "PL", "pop": 1100, "border": False},
    "GDA": {"name": "Gdańsk", "country": "PL", "pop": 1500, "border": False},
    "POZ": {"name": "Poznań", "country": "PL", "pop": 1000, "border": False},
    "WRO": {"name": "Wrocław", "country": "PL", "pop": 1200, "border": False},
    "KAT": {"name": "Katowice", "country": "PL", "pop": 2500, "border": False},

    # --- CZECHIA ---
    "PRG": {"name": "Prague", "country": "CZ", "pop": 2700, "border": False},
    "OST": {"name": "Ostrava", "country": "CZ", "pop": 900, "border": True},

    # --- HUNGARY ---
    "BUD": {"name": "Budapest", "country": "HU", "pop": 3000, "border": False},

    # --- SLOVAKIA ---
    "BTS": {"name": "Bratislava", "country": "SK", "pop": 900, "border": True},

    # --- ROMANIA ---
    "BUH": {"name": "Bucharest", "country": "RO", "pop": 2500, "border": False},

    # --- BULGARIA ---
    "SOF": {"name": "Sofia", "country": "BG", "pop": 1400, "border": False},

    # --- CROATIA ---
    "ZAG": {"name": "Zagreb", "country": "HR", "pop": 1100, "border": False},

    # --- SERBIA ---
    "BEG": {"name": "Belgrade", "country": "RS", "pop": 1700, "border": False},

    # --- ALBANIA ---
    "TIA": {"name": "Tirana", "country": "AL", "pop": 900, "border": True},
    # (Tirana included but no functioning rail to Balkans currently — likely no edges)

    # --- MOLDOVA ---
    "CHI": {"name": "Chișinău", "country": "MD", "pop": 700, "border": True},

    # --- UKRAINE (excluding occupied Donetsk/Luhansk) ---
    "KIE": {"name": "Kyiv", "country": "UA", "pop": 2900, "border": False},
    "KHR": {"name": "Kharkiv", "country": "UA", "pop": 1400, "border": False},
    "ODS": {"name": "Odesa", "country": "UA", "pop": 1000, "border": False},
    "DNP": {"name": "Dnipro", "country": "UA", "pop": 1000, "border": False},
    "LVV": {"name": "Lviv", "country": "UA", "pop": 1100, "border": False},

    # --- IRELAND ---
    "DUB": {"name": "Dublin", "country": "IE", "pop": 1400, "border": False},
    # Dublin is on a separate island; no rail connections to continent — will have 0 edges

    # --- NORDICS ---
    "STO": {"name": "Stockholm", "country": "SE", "pop": 2400, "border": False},
    "GBG": {"name": "Gothenburg", "country": "SE", "pop": 1000, "border": False},
    "MLM": {"name": "Malmö", "country": "SE", "pop": 750, "border": True},  # Øresund
    "CPH": {"name": "Copenhagen", "country": "DK", "pop": 2100, "border": False},
    "OSL": {"name": "Oslo", "country": "NO", "pop": 1500, "border": False},
    "HEL": {"name": "Helsinki", "country": "FI", "pop": 1500, "border": False},
    # Helsinki has no rail to rest of Europe (different gauge + sea); no edges to others

    # --- TURKEY ---
    "IST": {"name": "Istanbul", "country": "TR", "pop": 16500, "border": False},
    "ANK": {"name": "Ankara", "country": "TR", "pop": 5800, "border": False},
    "IZM": {"name": "Izmir", "country": "TR", "pop": 4500, "border": False},
    "BUR": {"name": "Bursa", "country": "TR", "pop": 3200, "border": False},
    "ANY": {"name": "Antalya", "country": "TR", "pop": 2700, "border": False},
    "KOC": {"name": "Kocaeli", "country": "TR", "pop": 2100, "border": False},
    "KON": {"name": "Konya", "country": "TR", "pop": 2300, "border": False},
    "ADA": {"name": "Adana", "country": "TR", "pop": 2300, "border": False},
    "GAZ": {"name": "Gaziantep", "country": "TR", "pop": 2200, "border": False},
    "SUR": {"name": "Şanlıurfa", "country": "TR", "pop": 2200, "border": False},
    "MER": {"name": "Mersin", "country": "TR", "pop": 1900, "border": False},
    "DIY": {"name": "Diyarbakır", "country": "TR", "pop": 1800, "border": False},
    "HTY": {"name": "Hatay", "country": "TR", "pop": 1600, "border": False},
    "KYS": {"name": "Kayseri", "country": "TR", "pop": 1400, "border": False},
    "SMS": {"name": "Samsun", "country": "TR", "pop": 1400, "border": False},
    "ESK": {"name": "Eskişehir", "country": "TR", "pop": 900, "border": True},
}

if __name__ == "__main__":
    print(f"Total metros: {len(METROS)}")
    # Count by country
    from collections import Counter
    c = Counter(m["country"] for m in METROS.values())
    for cc, n in sorted(c.items()):
        print(f"  {cc}: {n}")
    borderline = [k for k, m in METROS.items() if m["border"]]
    print(f"\nBorderline (800k-1M) included: {len(borderline)}")
    for k in borderline:
        m = METROS[k]
        print(f"  {k}: {m['name']} ({m['country']}, {m['pop']}k)")
