# European Rail Upgrades

**A data-driven analysis of where Europe should lay its next fast tracks.**

This repository models 99 metropolitan areas across the EU, Switzerland, Norway, the Balkans, Moldova, Ukraine (pre-war), and Turkey, connected by 120 rail segments, and ranks each segment by the network-wide benefit of a speed upgrade. The full write-up — with three illustrations — is in [**blogpost.md**](blogpost.md).

---

## The short version

Two scoring methods are applied under five scenarios (three tiered, one unified, and one "realistic" scenario that uses real timetable data where available):

- **M1 — direct benefit**: `(pop_A + pop_B) × time_saved`. Captures only the two metros at the edge's endpoints.
- **M2A — gravity-weighted network benefit**: for each candidate upgrade, all-pairs shortest paths are re-computed; every metro pair that saves time contributes `pop_X · pop_Y × pair_Δt / T_before²`. The `1/T²` term reflects the empirical gravity model of intercity travel demand.

The headline finding: Sofia–Istanbul dominates everything, Turin–Lyon is the biggest Western European opportunity, and the Munich–Vienna–Budapest chain deserves more attention than it's getting.

Three illustrations tell the story:

| | |
|---|---|
| ![map](plot_A_priority_map.png) | **Priority map**: top-15 single-segment upgrades (thick black, thickness ∝ M2A) over four candidate trunk corridors. |
| ![time compression](plot_B_time_compression.png) | **Time compression**: current vs upgraded journey times for 18 key segments. |
| ![scatter](plot_C_m1_vs_m2a_scatter.png) | **Trunk vs bilateral**: M1 vs M2A for all 120 edges (log-log). |

---

## What's in here

| File | What it is |
|---|---|
| `blogpost.md` | Full write-up. Start here. |
| `rankings.xlsx` | All results: five scenarios × two methods, plus the full underlying data. |
| `plot_A_priority_map.png` | Priority map (embedded in blog post). |
| `plot_B_time_compression.png` | Time-compression bar chart. |
| `plot_C_m1_vs_m2a_scatter.png` | Trunk-vs-bilateral scatter. |
| `metros.py` | 99 metropolitan areas with populations. |
| `edges.py` | 120 rail segments with distances and infrastructure speeds. |
| `coords.py` | Approximate lat/lon for each metro (used by the map plot). |
| `analyze.py` | Core analysis engine: Dijkstra, all-pairs shortest paths, M1/M2A/M2B scoring. |
| `build_spreadsheet.py` | Generates `rankings.xlsx`. |
| `plot_priority_map.py` | Generates `plot_A_priority_map.png`. |
| `plot_time_compression.py` | Generates `plot_B_time_compression.png`. |
| `plot_scatter.py` | Generates `plot_C_m1_vs_m2a_scatter.png`. |

## Reproducing the results

Python 3.10+ required.

```bash
pip install -r requirements.txt

# Run the analysis (prints top-3 per scenario as a sanity check)
python analyze.py

# Regenerate the full spreadsheet
python build_spreadsheet.py

# Regenerate the three plots
python plot_priority_map.py
python plot_time_compression.py
python plot_scatter.py
```

Full run takes under 30 seconds on a modern laptop. The analysis is deterministic — you should get identical numbers.

## Methodology at a glance

- **Populations**: Eurostat metropolitan regions 2023 / NetValuator 2024–25 (larger of the two), TÜİK 2024 for Turkey, pre-war figures for Ukraine.
- **Distances**: shortest operational rail kilometres; great-circle × 1.25 where authoritative numbers were unavailable.
- **Infrastructure speeds**: quantised to {80, 100, 120, 140, 160, 200, 250, 300} km/h based on the Wikipedia HSR reference map and national infrastructure-manager publications.
- **Realistic current times**: curated overrides from operator timetables (ÖBB, SNCF, DB, Renfe, MÁV, CFR, TCDD, etc.) for 13 major corridors; a calibrated formula elsewhere, validated to within ±15% against the overrides.
- **Upgraded times**: `60 × km / v_new + 15 minutes` (station approach, acceleration and deceleration on a nonstop direct service; no intermediate stops).

See the blog post for full details, limitations, and caveats.

## Limitations

This ranks upgrades by benefit, not cost-benefit. It uses populations alone as the demand proxy (not GDP), which probably under-weights Western European segments. It assumes nonstop direct service post-upgrade. It treats infrastructure speed as the only bottleneck (not signalling, curves, single-track pinches). It ignores induced demand (existing travellers only). It evaluates each segment in isolation — the combined benefit of several adjacent upgrades often exceeds the sum of individual benefits. And the Sofia–Istanbul outlier reflects badly-maintained track as much as infrastructure speed.

The blog post discusses each of these in detail.

## Author

István "Zsopi" Zsoldos

## License

MIT — see [LICENSE](LICENSE).
