"""Plot A — Priority map, clean network style (no external basemap)."""
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from matplotlib.lines import Line2D
import numpy as np
from analyze import run
from metros import METROS
from coords import COORDS
from edges import EDGES

results = run("realistic")
r_by_key = {frozenset([r["a"], r["b"]]): r for r in results}

top15 = sorted(results, key=lambda r: -r["M2A"])[:15]
top15_keys = {frozenset([r["a"], r["b"]]) for r in top15}

corridors = {
    "Alpine Orient":  (["PAR", "LYO", "TUR", "MIL", "VEN", "MUN", "VIE", "BUD", "BUH", "SOF", "IST"],
                       "#d62728"),
    "Rhine\u2013Danube":   (["PAR", "STR", "FRA", "STG", "MUN", "VIE", "BUD", "BUH", "SOF", "IST"],
                       "#1f77b4"),
    "Balkan route":   (["PAR", "STR", "FRA", "MUN", "VIE", "BUD", "BEG", "SOF", "IST"],
                       "#2ca02c"),
}

# Albers equal-area conic (manual implementation)
def project(lat_deg, lon_deg):
    lon0 = 15.0; lat0 = 50.0; phi1 = 40.0; phi2 = 60.0
    lon = np.radians(lon_deg); lat = np.radians(lat_deg)
    lon0r = np.radians(lon0); lat0r = np.radians(lat0)
    phi1r = np.radians(phi1); phi2r = np.radians(phi2)
    n = 0.5 * (np.sin(phi1r) + np.sin(phi2r))
    C = np.cos(phi1r)**2 + 2*n*np.sin(phi1r)
    rho0 = np.sqrt(C - 2*n*np.sin(lat0r)) / n
    rho = np.sqrt(C - 2*n*np.sin(lat)) / n
    theta = n * (lon - lon0r)
    x = rho * np.sin(theta)
    y = rho0 - rho * np.cos(theta)
    return x, y

def proj_pair(a, b):
    lat1, lon1 = COORDS[a]; lat2, lon2 = COORDS[b]
    lats = np.linspace(lat1, lat2, 20)
    lons = np.linspace(lon1, lon2, 20)
    return project(lats, lons)

fig, ax = plt.subplots(figsize=(15, 11), dpi=140)
ax.set_facecolor("#fbfaf5")

# Light graticule
for lat in range(30, 70, 5):
    lons = np.linspace(-15, 50, 200); lats = np.full_like(lons, lat)
    xs, ys = project(lats, lons)
    lw = 0.8 if lat % 10 == 0 else 0.4
    col = "#d8d4c8" if lat % 10 == 0 else "#e6e2d6"
    ax.plot(xs, ys, color=col, linewidth=lw, zorder=0)
for lon in range(-15, 51, 5):
    lats = np.linspace(30, 66, 200); lons = np.full_like(lats, lon)
    xs, ys = project(lats, lons)
    lw = 0.8 if lon % 10 == 0 else 0.4
    col = "#d8d4c8" if lon % 10 == 0 else "#e6e2d6"
    ax.plot(xs, ys, color=col, linewidth=lw, zorder=0)

# Background edges
for a, b, km, sp, note in EDGES:
    if frozenset([a, b]) in top15_keys:
        continue
    xs, ys = proj_pair(a, b)
    ax.plot(xs, ys, color="#c4bfae", linewidth=0.7, zorder=2, alpha=0.8)

# Corridors
for name, (nodes, color) in corridors.items():
    for i in range(len(nodes) - 1):
        a, b = nodes[i], nodes[i+1]
        if a not in COORDS or b not in COORDS:
            continue
        xs, ys = proj_pair(a, b)
        ax.plot(xs, ys, color=color, linewidth=4.5, zorder=3, alpha=0.45,
                solid_capstyle="round")

# Top-15 edges
m2a_max = max(r["M2A"] for r in top15)
for r in top15:
    xs, ys = proj_pair(r["a"], r["b"])
    lw = 2.0 + 5.0 * (r["M2A"] / m2a_max) ** 0.65
    ax.plot(xs, ys, color="#111", linewidth=lw, zorder=5,
            solid_capstyle="round",
            path_effects=[pe.Stroke(linewidth=lw+2, foreground="white"), pe.Normal()])

# Cities
for m, (lat, lon) in COORDS.items():
    x, y = project(lat, lon)
    pop = METROS[m]["pop"]
    size = 10 + (pop / 1000) ** 1.1 * 3
    ax.scatter(x, y, s=size, color="#333", zorder=6, linewidth=0.5, edgecolor="white")

# Labels
key_labels = set()
for m in sorted(METROS, key=lambda k: -METROS[k]["pop"])[:25]:
    key_labels.add(m)
for r in top15:
    key_labels.add(r["a"]); key_labels.add(r["b"])
for nodes, _ in corridors.values():
    for n in nodes: key_labels.add(n)
key_labels.update(["BTS", "STR", "CPH"])

label_offsets = {
    "PAR": (-4, 7), "BRU": (-8, 6), "AMS": (-3, 7),
    "BER": (6, 3), "HAM": (6, 3), "MUN": (6, -11), "FRA": (-10, -6),
    "ZUR": (-7, 6), "MIL": (-4, -10), "TUR": (-12, -7), "VEN": (6, 4),
    "ROM": (6, -2), "NAP": (6, -7), "PAL": (6, -7),
    "VIE": (6, -8), "BUD": (6, 4), "PRG": (-5, 7), "WAW": (6, 4),
    "BEG": (6, -6), "SOF": (-5, -10), "BUH": (6, 4), "CHI": (6, 0),
    "ATH": (6, -6), "IST": (6, -8), "ANK": (6, 5), "IZM": (-12, -8),
    "KOC": (6, 3),
    "MAD": (-4, 7), "BCN": (6, -3), "LIS": (-10, -6),
    "KIE": (6, -2), "DUB": (-18, -6), "HEL": (6, 0), "OSL": (-10, 5),
    "STO": (6, 3), "CPH": (-6, 7), "STR": (-15, -3), "STG": (-16, 2),
    "COL": (-18, -3), "DUS": (-22, 3), "HAN": (7, -2), "BRE": (-12, 5),
    "LEI": (6, 4), "DRE": (7, 4), "NUE": (6, -3), "MAN": (-18, -6),
    "LYO": (-15, -3), "BAS": (-10, -8),
    "BTS": (-15, 5),
}

for m in key_labels:
    if m not in COORDS: continue
    lat, lon = COORDS[m]
    x, y = project(lat, lon)
    dx, dy = label_offsets.get(m, (5, 4))
    name = METROS[m]["name"]
    pop = METROS[m]["pop"]
    weight = "bold" if pop >= 3000 else "normal"
    size = 10 if pop >= 3000 else 8.8
    ax.annotate(name, xy=(x, y),
                xytext=(dx, dy), textcoords="offset points",
                fontsize=size, fontweight=weight, color="#222",
                zorder=7,
                path_effects=[pe.Stroke(linewidth=2.8, foreground="white"), pe.Normal()])

# Bounds & aspect
all_x = []; all_y = []
for m, (lat, lon) in COORDS.items():
    x, y = project(lat, lon)
    all_x.append(x); all_y.append(y)
xmin, xmax = min(all_x), max(all_x)
ymin, ymax = min(all_y), max(all_y)
px = (xmax - xmin) * 0.06; py = (ymax - ymin) * 0.06
ax.set_xlim(xmin - px, xmax + px)
ax.set_ylim(ymin - py, ymax + py)  # N at top (not inverted)
ax.set_aspect("equal")
ax.set_xticks([]); ax.set_yticks([])
for spine in ax.spines.values():
    spine.set_color("#ccc")

# Legend
legend_elems = [
    Line2D([0], [0], color="#111", lw=4,
           label="Top-15 upgrade priority  (thickness \u221d M2A benefit)"),
    Line2D([0], [0], color="#c4bfae", lw=1, label="Other modelled rail segments"),
]
for name, (_, color) in corridors.items():
    legend_elems.append(Line2D([0], [0], color=color, lw=4, alpha=0.5, label=name))

leg = ax.legend(handles=legend_elems, loc="lower left", fontsize=10.5, framealpha=0.93,
                title="Upgrade priorities & candidate trunk corridors",
                title_fontsize=11.5, edgecolor="#888")
leg.get_title().set_fontweight("bold")

fig.suptitle("Where Should Europe Lay Its Next Fast Tracks?",
             fontsize=18, fontweight="bold", y=0.965)
ax.set_title("Top-15 single-segment upgrade priorities and four candidate trunk corridors",
             fontsize=12.5, color="#333", pad=6)

fig.text(0.5, 0.018,
         "Gravity-weighted network benefit (M2A) under the Realistic scenario \u2014 current times from real timetables where available, "
         "upgraded to 250 km/h (or 300 km/h if already at 250). Light grid is 5\u00b0 lat/lon.",
         ha="center", fontsize=9, style="italic", color="#555")

plt.tight_layout(rect=[0, 0.03, 1, 0.94])
out = "plot_A_priority_map.png"
plt.savefig(out, dpi=140, bbox_inches="tight", facecolor="white")
print(f"Saved: {out}")
