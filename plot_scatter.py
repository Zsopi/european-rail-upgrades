"""Plot C: M1 vs M2A scatter, with country-pair color coding."""
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from analyze import run

results = run("realistic")

# Region classification for coloring
REGION = {
    "FR": "W", "ES": "W", "PT": "W", "DE": "W", "NL": "W", "BE": "W",
    "AT": "W", "CH": "W", "IT": "W", "IE": "W", "GB": "W",
    "DK": "N", "SE": "N", "NO": "N", "FI": "N",
    "PL": "C", "CZ": "C", "SK": "C", "HU": "C",
    "GR": "S", "RO": "SE", "BG": "SE", "HR": "SE", "RS": "SE", "AL": "SE",
    "MK": "SE", "BA": "SE", "ME": "SE", "SI": "C",
    "MD": "E", "UA": "E",
    "TR": "T",
}

REGION_COLORS = {
    "W":  ("#1f77b4", "Western Europe"),
    "N":  ("#17becf", "Scandinavia"),
    "C":  ("#9467bd", "Central Europe"),
    "S":  ("#ff7f0e", "Southern Europe"),
    "SE": ("#d62728", "SE Europe / Balkans"),
    "E":  ("#8c564b", "Eastern Europe"),
    "T":  ("#e377c2", "Turkey"),
}


def classify(row):
    cs = row["country_pair"].split("-")
    regs = {REGION.get(c, "?") for c in cs}
    # cross-region: use the "less western" one
    order = ["W", "N", "C", "S", "SE", "E", "T"]
    for r in order[::-1]:  # prefer the less-central end
        if r in regs:
            return r
    return "?"


fig, ax = plt.subplots(figsize=(13, 9.5), dpi=140)
fig.patch.set_facecolor("white")
ax.set_facecolor("#fbfaf5")

# Plot by region for proper legend
for reg, (color, label) in REGION_COLORS.items():
    pts = [r for r in results if classify(r) == reg]
    if not pts: continue
    xs = [r["M1"] / 1000 for r in pts]
    ys = [r["M2A"] / 1000 for r in pts]
    ax.scatter(xs, ys, s=55, color=color, label=label, alpha=0.78,
               edgecolor="white", linewidth=0.8, zorder=4)

# Log-log scale because of Sofia-Istanbul outlier
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlabel("M1 \u2014 direct benefit (thousand person-minutes, log scale)", fontsize=11.5)
ax.set_ylabel("M2A \u2014 gravity-weighted network benefit (log scale)", fontsize=11.5)

# Annotate ~18 notable edges
to_label = [
    ("SOF", "IST"), ("TUR", "LYO"), ("FRA", "STR"), ("MUN", "VIE"),
    ("ZUR", "MIL"), ("VEN", "MUN"), ("CPH", "HAM"), ("DUS", "DOR"),
    ("SOF", "BEG"), ("IST", "KOC"), ("VIE", "BUD"), ("BUD", "BEG"),
    ("BUH", "BUD"), ("CHI", "KIE"), ("PRG", "MUN"), ("THS", "BEG"),
    ("MAD", "BIL"), ("FRA", "MAN"), ("BER", "HAM"),
]
lbl_offsets = {
    ("SOF", "IST"): (-130, 0),
    ("TUR", "LYO"): (12, 4),
    ("FRA", "STR"): (-130, 6),
    ("MUN", "VIE"): (-80, -18),
    ("ZUR", "MIL"): (-85, 4),
    ("VEN", "MUN"): (12, -5),
    ("CPH", "HAM"): (12, 4),
    ("DUS", "DOR"): (-130, -2),
    ("SOF", "BEG"): (12, 4),
    ("IST", "KOC"): (12, -8),
    ("VIE", "BUD"): (-110, -2),
    ("BUD", "BEG"): (12, -5),
    ("BUH", "BUD"): (12, 4),
    ("CHI", "KIE"): (-100, -3),
    ("PRG", "MUN"): (12, 4),
    ("THS", "BEG"): (-170, -3),
    ("MAD", "BIL"): (-110, -3),
    ("FRA", "MAN"): (-130, -15),
    ("BER", "HAM"): (-100, -4),
}
keys_to_label = {frozenset([a, b]) for a, b in to_label}
for r in results:
    key = frozenset([r["a"], r["b"]])
    if key not in keys_to_label:
        continue
    offs = lbl_offsets.get((r["a"], r["b"]), lbl_offsets.get((r["b"], r["a"]), (10, 4)))
    ax.annotate(r["edge"], xy=(r["M1"]/1000, r["M2A"]/1000),
                xytext=offs, textcoords="offset points",
                fontsize=8.8, color="#111",
                path_effects=[pe.Stroke(linewidth=2.2, foreground="white"), pe.Normal()])

# Grid
ax.grid(True, which="both", linestyle=":", color="#d8d1bf", linewidth=0.5, zorder=0)

# Reference diagonal where M2A / M1 ≈ constant?
# Actually skip - adds clutter

# Titles
fig.suptitle("Trunk Edges vs. Bilateral Edges",
             fontsize=16, fontweight="bold", y=0.965)
ax.set_title("Each point is one rail segment. Upper-left = high network leverage relative to "
             "raw endpoint benefit (trunk pinch-point). Lower-right = big bilateral impact, "
             "less network reuse. Log-log scale.",
             fontsize=11, color="#444", pad=10)

# Legend
leg = ax.legend(loc="lower right", fontsize=10, framealpha=0.95,
                edgecolor="#bbb", title="Region (less-western endpoint)", title_fontsize=10.5)
leg.get_title().set_fontweight("bold")

# Clean spines
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
ax.spines["left"].set_color("#aaa")
ax.spines["bottom"].set_color("#aaa")

# Footer
fig.text(0.5, 0.02,
         "Realistic scenario, 120 segments. A segment high on M2A but lower on M1 is a network hub "
         "(many downstream pairs route through it). High M1 but lower M2A means the two endpoints "
         "are themselves huge but the segment isn\u2019t on many other pairs\u2019 shortest path.",
         ha="center", fontsize=8.8, style="italic", color="#666")

plt.tight_layout(rect=[0, 0.03, 1, 0.94])
out = "plot_C_m1_vs_m2a_scatter.png"
plt.savefig(out, dpi=140, bbox_inches="tight", facecolor="white")
print(f"Saved: {out}")
