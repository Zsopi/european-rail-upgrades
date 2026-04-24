"""Build the final comprehensive output spreadsheet with all scenarios and extra columns."""
from analyze import run
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

OUT = "rankings.xlsx"

print("Computing all 5 scenarios...")
scenarios = {}
for s in ("tier1", "tier2", "tier3", "unified", "realistic"):
    scenarios[s] = run(s)
    print(f"  {s}: {len(scenarios[s])} rows")

# Styles
HEADER_FONT = Font(name="Arial", bold=True, color="FFFFFF", size=11)
HEADER_FILL = PatternFill("solid", start_color="1F4E78")
TITLE_FONT = Font(name="Arial", bold=True, size=14, color="1F4E78")
SECTION_FONT = Font(name="Arial", bold=True, size=12, color="1F4E78")
BODY_FONT = Font(name="Arial", size=10)
OVERRIDE_FILL = PatternFill("solid", start_color="FFF2CC")  # highlight overridden rows
WRAP = Alignment(wrap_text=True, vertical="top")
CENTER = Alignment(horizontal="center", vertical="center")
RIGHT = Alignment(horizontal="right", vertical="center")
LEFT = Alignment(horizontal="left", vertical="center")
THIN = Side(border_style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
ALT_FILL = PatternFill("solid", start_color="F2F2F2")

wb = Workbook()
wb.remove(wb.active)

# ======== Summary ========
ws = wb.create_sheet("Summary")
ws["A1"] = "European Rail Speed-Upgrade Benefit Analysis"
ws["A1"].font = TITLE_FONT
ws.merge_cells("A1:I1")

intro = [
    "",
    "Scope: neighbouring metro pairs (≥ ~1M population, with borderline ~0.8–1M cases included) across the EU, Switzerland, "
    "Norway, the Western Balkans, Moldova, Ukraine (pre-war metros excl. Donetsk/Luhansk), and Turkey. Excluded: UK, Iceland, "
    "Cyprus, Malta, Belarus, Russia.",
    "",
    "A 'neighbouring' pair is two metros with no other ≥1M metro on the shortest rail route between them. 99 metros and "
    "146 directly-operational rail edges were modelled. Six metros have no qualifying rail connection in the model "
    "(Tirana, Dublin, Helsinki, Bursa, Samsun, Antalya) and therefore appear in no ranking.",
    "",
    "FIVE UPGRADE SCENARIOS are evaluated in separate rankings:",
    "  Tier 1 — any current edge with line speed ≤ 160 km/h is upgraded to 200 km/h",
    "  Tier 2 — any current edge with line speed 161–220 km/h is upgraded to 250 km/h",
    "  Tier 3 — any current edge with line speed 221–270 km/h is upgraded to 300 km/h",
    "  Unified — everything <250 km/h is upgraded to 250, everything currently at 250 is upgraded to 300, "
    "using infrastructure (theoretical) current times as in tiers 1–3",
    "  Realistic — same upgrade rule as Unified, but current times use real-world timetable data where available, "
    "and the calibrated formula elsewhere; upgraded times use the user's formula '60·km/v_new + 15 min' "
    "(representing a nonstop direct service with fixed station-approach and accel/decel overhead)",
    "",
    "TWO BENEFIT METHODS (per scenario):",
    "  Method 1 (direct):  (pop_A + pop_B) × Δt_edge  — only the two metros at the ends of the upgraded edge benefit",
    "  Method 2A (gravity, primary):  for each candidate single-edge upgrade, all-pairs shortest paths are re-computed; "
    "pairs that save time each contribute pop_X · pop_Y · pair_Δt / T_before², summed into the edge's score. The 1/T² "
    "gravity weighting discounts very long, slow connections; rerouting after upgrade is fully modelled.",
    "  Method 2B (log-scaled cross-check):  Σ (pop_X + pop_Y) · ln(T_before/T_after).",
    "",
    "Population figures are in thousands; M1 and M2B are in (thousand-people)·minutes; M2A is a dimensionless gravity-"
    "weighted relative score. Scores are comparable WITHIN a scenario × method cell; not across methods or scenarios.",
    "",
    "Sheets in this workbook:",
    "  Summary             — this sheet",
    "  Assumptions         — full method, caveats, data provenance, realized-time calibration",
    "  T1_Method1, T1_Method2  — Tier 1 rankings (→200 km/h)",
    "  T2_Method1, T2_Method2  — Tier 2 rankings (→250 km/h)",
    "  T3_Method1, T3_Method2  — Tier 3 rankings (→300 km/h)",
    "  U_Method1,  U_Method2   — Unified rankings (single pass, theoretical current times)",
    "  R_Method1,  R_Method2   — Realistic rankings (real-world current times, user's new-time formula)",
    "  All_Rows            — the full underlying result set across all scenarios",
    "",
    "In the Realistic sheets, rows where the current time uses a curated real-timetable override "
    "(rather than the calibration formula) are highlighted in yellow.",
]
row = 2
for line in intro:
    c = ws.cell(row=row, column=1, value=line)
    c.font = BODY_FONT
    c.alignment = WRAP
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=9)
    if line and line.endswith(":") or line.startswith(("FIVE UPGRADE", "TWO BENEFIT", "Sheets", "Scope", "In the Realistic")):
        c.font = SECTION_FONT
    row += 1
ws.column_dimensions["A"].width = 30
for col in "BCDEFGHI":
    ws.column_dimensions[col].width = 14

# ======== Assumptions ========
ws = wb.create_sheet("Assumptions")
ws["A1"] = "Assumptions, caveats, data provenance"
ws["A1"].font = TITLE_FONT
ws.merge_cells("A1:F1")
notes = [
    "",
    "POPULATION DATA",
    "Metropolitan populations are the larger of Eurostat metropolitan region 2023 and NetValuator/Demographia 2024–25; "
    "Turkish cities use TÜİK 2024 province-level data; Ukrainian metros use pre-war (2021) figures and exclude Donetsk "
    "and Luhansk. Pop_A and Pop_B columns report the two endpoint cities separately; Combined Pop = A + B.",
    "Multi-core agglomerations are treated as a single node EXCEPT the Randstad (AMS/ROT/HAG separate) and the Ruhr "
    "(Dortmund is the node; Düsseldorf and Cologne are separate adjacent nodes).",
    "",
    "RAIL DISTANCES & INFRASTRUCTURE SPEEDS",
    "Edge distances are shortest operational rail-route kilometres. Where authoritative numbers could not be sourced, a "
    "great-circle × 1.25 detour factor was used.",
    "Edge speeds are LINE-INFRASTRUCTURE maximum speeds, quantised to {80, 100, 120, 140, 160, 200, 250, 300} km/h. Per "
    "user direction, conventional unmodernised lines (the 'grey' map category) are treated as 120 km/h. Line-speed data "
    "comes from the Wikipedia HSR reference map and national infrastructure-manager publications.",
    "",
    "Only currently operational rail links are included. Excluded: Fehmarnbelt link (under construction), Helsinki–Tallinn "
    "tunnel (proposal only), Lisbon–Madrid Sud Express (suspended since 2020), Istanbul–Bursa (no through service), and "
    "any line presently closed for war.",
    "",
    "TIER LOGIC (Tiers 1–3)",
    "Each edge is evaluated at most once per tier. An edge currently at 100 km/h is eligible only for Tier 1 (→200 km/h). "
    "This interprets each tier as 'the next sensible step for this corridor'.",
    "",
    "UNIFIED SCENARIO",
    "Single pass: every edge currently < 250 km/h is upgraded to 250; every edge at 250 is upgraded to 300; 300 km/h edges "
    "stay. Uses theoretical (infrastructure-speed-based) current times, same as the tiered analyses.",
    "",
    "REALISTIC SCENARIO",
    "Replaces theoretical current times with real-world timetable data. For each edge the current time is either:",
    "  (a) an OVERRIDE — curated from published schedules of the fastest direct service on the corridor;",
    "  (b) a formula estimate, calibrated against the overrides.",
    "",
    "Overrides in effect (min): Budapest–Vienna 140, Paris–Lyon 115, Madrid–Barcelona 150, Berlin–Hamburg 115, "
    "Frankfurt–Cologne 62, Bucharest–Budapest 880, Munich–Vienna 236, Naples–Palermo 565 (incl. train ferry), "
    "Munich–Prague 360, Sofia–Istanbul 1020, Thessaloniki–Belgrade 900, Chișinău–Kyiv 790, Madrid–Lisbon 990.",
    "",
    "Formula: realized_time(km, v) = (60·km/v) · multiplier(v) + overhead(v), where",
    "   v ≥ 250 km/h → multiplier 1.15, overhead 18 min",
    "   200 ≤ v < 250 → multiplier 1.25, overhead 22 min",
    "   140 ≤ v < 200 → multiplier 1.35, overhead 30 min",
    "   v < 140 → multiplier 1.50, overhead 40 min",
    "The formula captures two things jointly: that real trains don't run end-to-end at line maximum (sections, curves, "
    "junctions, single-track pinches), AND that stations impose a per-journey fixed overhead. Calibration residuals vs "
    "overrides are typically ±15% of total time — adequate for ranking, imperfect for absolute magnitudes.",
    "",
    "UPGRADED TIMES IN REALISTIC SCENARIO",
    "Per user instruction: new_time = 60·km/v_new + 15 min. The 15 min represents station approach/departure speed "
    "restrictions, acceleration and deceleration on a nonstop direct service with no intermediate stops. This formula is "
    "applied per edge in the Dijkstra graph; for multi-edge paths the overhead aggregates per edge (a minor overcount for "
    "long-distance through-journeys that would in practice have only a single accel/decel cycle).",
    "",
    "Edges where the user formula would give a NEW time greater than the CURRENT time (this can happen for very short "
    "edges, e.g. 30 km metro–suburb links, where the +15 min overhead dominates) are dropped from the Realistic ranking. "
    "They appear in the Unified ranking (theoretical times, no overhead) but not the Realistic one.",
    "",
    "METHOD 1 — DIRECT BENEFIT",
    "M1 = (pop_A + pop_B) × Δt_edge. Captures only the two metros at the ends of the upgraded edge.",
    "",
    "METHOD 2A — GRAVITY-WEIGHTED NETWORK BENEFIT (primary)",
    "For each candidate edge upgrade E, all-pairs shortest-path times are recomputed with E's time replaced by its new "
    "value. For every pair (X,Y), pair_Δt_XY = T_before_XY − T_after_XY ≥ 0. E's score is "
    "Σ pop_X · pop_Y · pair_Δt_XY / T_before_XY². Because the all-pairs shortest paths are recomputed, edges currently "
    "bypassed for being too slow (e.g. Prague–Munich direct at 100 km/h, presently detoured via Dresden-Leipzig-Nuremberg) "
    "still earn credit when the upgrade makes them the new shortest path.",
    "",
    "METHOD 2B — LOG-SCALED CROSS-CHECK",
    "Σ (pop_X + pop_Y) · ln(T_before/T_after), over pairs that benefit.",
    "",
    "ISOLATED METROS (no rail connection in model, absent from all rankings):",
    "Tirana, Dublin, Helsinki, Bursa, Samsun, Antalya.",
    "",
    "BORDERLINE METROS (~0.8–1.0 M, included per user direction): Strasbourg, Rennes, Basel, Genoa, Venice, Ostrava, "
    "Bratislava, Chișinău, Malmö, Eskişehir.",
    "",
    "INTERPRETATION",
    "Use Method 1 to identify the highest-leverage individual segments; Method 2A to identify which segments matter "
    "most in the wider network. Use Tiers 1–3 for stepwise investment prioritisation; Unified for a single 'everything "
    "up one class' vision; Realistic for the scenario that reflects present-day timetable performance and the user's "
    "direct-service post-upgrade assumption.",
]
row = 2
for line in notes:
    c = ws.cell(row=row, column=1, value=line)
    c.font = BODY_FONT
    c.alignment = WRAP
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=6)
    if line and line == line.upper() and len(line) < 60:
        c.font = SECTION_FONT
    row += 1
ws.column_dimensions["A"].width = 32
for col in "BCDEF":
    ws.column_dimensions[col].width = 16

# ======== ranking sheet builder ========
HEADERS = [
    ("Rank", 6),
    ("Segment", 36),
    ("Countries", 11),
    ("km", 7),
    ("From (km/h)", 10),
    ("To (km/h)", 10),
    ("Time before (min)", 13),
    ("Time after (min)", 13),
    ("Edge Δt (min)", 12),
    ("Pop A (k)", 10),
    ("Pop B (k)", 10),
    ("Combined pop (k)", 13),
    ("M1 score", 14),
    ("M2A gravity score", 17),
    ("M2B log score", 14),
    ("Pairs benefiting", 14),
    ("Total person·min saved (k)", 17),
    ("Note", 36),
]


def write_rank_sheet(name, rows, sort_key, title, top_n=50, highlight_override=False):
    ws = wb.create_sheet(name)
    ws["A1"] = title
    ws["A1"].font = TITLE_FONT
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=len(HEADERS))

    # header
    for i, (h, w) in enumerate(HEADERS, start=1):
        c = ws.cell(row=3, column=i, value=h)
        c.font = HEADER_FONT
        c.fill = HEADER_FILL
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BORDER
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.row_dimensions[3].height = 32

    sorted_rows = sorted(rows, key=sort_key, reverse=True)[:top_n]
    for rank, r in enumerate(sorted_rows, start=1):
        excel_row = 3 + rank
        vals = [
            rank,
            r["edge"],
            r["country_pair"],
            r["km"],
            r["from_speed"],
            r["to_speed"],
            r["from_time_min"],
            r["to_time_min"],
            r["dt_min"],
            r["pop_a_k"],
            r["pop_b_k"],
            r["pop_combined_k"],
            round(r["M1"], 0),
            round(r["M2A"], 2),
            round(r["M2B"], 1),
            r["n_pairs_benefiting"],
            round(r["total_person_min_saved"], 0),
            r["note"],
        ]
        overridden = highlight_override and r.get("realized_override", False)
        for i, v in enumerate(vals, start=1):
            c = ws.cell(row=excel_row, column=i, value=v)
            c.font = BODY_FONT
            c.border = BORDER
            if i == 1:
                c.alignment = CENTER
            elif i in (2, 3):
                c.alignment = LEFT
            elif i == 18:
                c.alignment = Alignment(wrap_text=True, vertical="center")
            else:
                c.alignment = RIGHT
            if overridden:
                c.fill = OVERRIDE_FILL
            elif rank % 2 == 0:
                c.fill = ALT_FILL

        for col_idx, fmt in [(4, "#,##0"), (7, "#,##0.0"), (8, "#,##0.0"),
                             (9, "#,##0.0"), (10, "#,##0"), (11, "#,##0"),
                             (12, "#,##0"), (13, "#,##0"), (14, "#,##0.00"),
                             (15, "#,##0.0"), (17, "#,##0")]:
            ws.cell(row=excel_row, column=col_idx).number_format = fmt

    ws.freeze_panes = "C4"


# ======== write ranking sheets ========
titles = {
    "tier1": "Tier 1 — upgrade to 200 km/h (currently ≤160 km/h)",
    "tier2": "Tier 2 — upgrade to 250 km/h (currently 161–220 km/h)",
    "tier3": "Tier 3 — upgrade to 300 km/h (currently 221–270 km/h)",
    "unified": "Unified — upgrade everything <250 to 250, everything =250 to 300 (theoretical current times)",
    "realistic": "Realistic — real-world current times; upgraded times = 60·km/v + 15 min (user formula, no intermediate stops)",
}
sheet_prefix = {"tier1": "T1", "tier2": "T2", "tier3": "T3", "unified": "U", "realistic": "R"}

for s in ("tier1", "tier2", "tier3", "unified", "realistic"):
    pref = sheet_prefix[s]
    rows = scenarios[s]
    highlight = (s == "realistic")
    # Realistic sheets get all rows; others keep top-50
    top_n = len(rows) if s == "realistic" else 50
    write_rank_sheet(f"{pref}_Method1", rows, lambda r: r["M1"],
                     titles[s] + " — ranked by Method 1 (direct benefit)",
                     top_n=top_n, highlight_override=highlight)
    write_rank_sheet(f"{pref}_Method2", rows, lambda r: r["M2A"],
                     titles[s] + " — ranked by Method 2A (gravity-weighted network benefit)",
                     top_n=top_n, highlight_override=highlight)

# ======== all rows sheet ========
ws = wb.create_sheet("All_Rows")
ws["A1"] = "All evaluated upgrades across all 5 scenarios"
ws["A1"].font = TITLE_FONT
all_headers = ["Scenario"] + [h for h, _ in HEADERS[1:]]
ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=len(all_headers))
for i, h in enumerate(all_headers, start=1):
    c = ws.cell(row=3, column=i, value=h)
    c.font = HEADER_FONT
    c.fill = HEADER_FILL
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    c.border = BORDER
    ws.column_dimensions[get_column_letter(i)].width = 13
ws.row_dimensions[3].height = 32
ws.column_dimensions["B"].width = 36
ws.column_dimensions[get_column_letter(len(all_headers))].width = 36

# combine all
combined = []
scenario_label = {"tier1": "T1", "tier2": "T2", "tier3": "T3", "unified": "U", "realistic": "R"}
for s in ("tier1", "tier2", "tier3", "unified", "realistic"):
    for r in scenarios[s]:
        rr = dict(r); rr["_label"] = scenario_label[s]
        combined.append(rr)
# sort by scenario then M1 desc
combined.sort(key=lambda r: (r["_label"], -r["M1"]))

for idx, r in enumerate(combined, start=1):
    excel_row = 3 + idx
    vals = [
        r["_label"], r["edge"], r["country_pair"], r["km"], r["from_speed"], r["to_speed"],
        r["from_time_min"], r["to_time_min"], r["dt_min"],
        r["pop_a_k"], r["pop_b_k"], r["pop_combined_k"],
        round(r["M1"], 0), round(r["M2A"], 2), round(r["M2B"], 1),
        r["n_pairs_benefiting"], round(r["total_person_min_saved"], 0), r["note"],
    ]
    overridden = r["_label"] == "R" and r.get("realized_override", False)
    for i, v in enumerate(vals, start=1):
        c = ws.cell(row=excel_row, column=i, value=v)
        c.font = BODY_FONT
        c.border = BORDER
        if i in (2, 3):
            c.alignment = LEFT
        elif i == 18:
            c.alignment = Alignment(wrap_text=True, vertical="center")
        else:
            c.alignment = RIGHT
        if overridden:
            c.fill = OVERRIDE_FILL
        elif idx % 2 == 0:
            c.fill = ALT_FILL
ws.freeze_panes = "C4"

wb.save(OUT)
print(f"Wrote {OUT}")
