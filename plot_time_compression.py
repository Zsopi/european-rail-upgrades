"""Plot B - Time compression chart."""
import matplotlib.pyplot as plt
from analyze import run


def fmt_time(minutes):
    h, m = divmod(int(round(minutes)), 60)
    if h == 0:
        return f"{m}m"
    return f"{h}h{m:02d}"


results = run("realistic")
r_by_key = {frozenset([r["a"], r["b"]]): r for r in results}

pick_ids = [
    ("SOF", "IST"), ("TUR", "LYO"), ("FRA", "STR"), ("SOF", "BEG"),
    ("ZUR", "MIL"), ("IST", "KOC"), ("MUN", "VIE"), ("DUS", "DOR"),
    ("VEN", "MUN"), ("CPH", "HAM"),
    ("VIE", "BUD"), ("BUD", "BEG"), ("PRG", "MUN"), ("BUH", "BUD"),
    ("CHI", "KIE"), ("THS", "BEG"),
    ("MUN", "ZUR"), ("FRA", "MAN"),
]

rows = []
for a, b in pick_ids:
    key = frozenset([a, b])
    if key in r_by_key:
        rows.append(r_by_key[key])
rows.sort(key=lambda r: -r["from_time_min"])

labels = [r["edge"] for r in rows]
before = [r["from_time_min"] for r in rows]
after = [r["to_time_min"] for r in rows]
dt = [r["dt_min"] for r in rows]

fig, ax = plt.subplots(figsize=(13.5, 9.5), dpi=140)
fig.patch.set_facecolor("white")
ax.set_facecolor("#fbfaf5")

y_pos = list(range(len(rows)))
bar_thickness = 0.28
gap = 0.04
up_offset = gap / 2 + bar_thickness / 2
dn_offset = -gap / 2 - bar_thickness / 2

# Current: muted warm gray (top bar)
ax.barh([y + up_offset for y in y_pos], before, height=bar_thickness,
        color="#b5a487", edgecolor="#8a7955", linewidth=0.4, label="Current time")
# Upgraded: green (bottom bar)
ax.barh([y + dn_offset for y in y_pos], after, height=bar_thickness,
        color="#2a9d5f", edgecolor="#1a6e3f", linewidth=0.4, label="After upgrade (60\u00b7km/v + 15 min)")

# Annotate
max_before = max(before)
for y, b, a, sv, r in zip(y_pos, before, after, dt, rows):
    ax.text(b + 12, y + up_offset, fmt_time(b),
            va="center", fontsize=8.5, color="#6a5a38")
    ax.text(a + 12, y + dn_offset, fmt_time(a),
            va="center", fontsize=8.5, fontweight="bold", color="#1a6e3f")
    pct = int(round(100 * sv / b))
    ax.text(max_before * 1.08, y, f"\u2212{fmt_time(sv)}  (\u2212{pct}%)",
            va="center", fontsize=9.2, color="#222", fontweight="bold")
    ax.text(max_before * 1.08 + 180, y, f"{r['km']} km",
            va="center", fontsize=8, color="#888")

# Y axis labels
ax.set_yticks(y_pos)
ax.set_yticklabels(labels, fontsize=9.8)
ax.invert_yaxis()  # longest at top

# X axis
ax.set_xlim(0, max_before * 1.22)
ax.set_xlabel("Journey time (minutes)", fontsize=10.5)
# Add hour markers
for h in [1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 18]:
    if h * 60 > max_before * 1.2:
        break
    ax.axvline(h * 60, color="#ddd", linewidth=0.5, zorder=0)
    ax.text(h * 60, len(rows) - 0.2, f"{h}h", ha="center", va="top",
            fontsize=7.5, color="#999")

# Grid
ax.grid(axis="x", linestyle=":", color="#d0c9b5", linewidth=0.6, zorder=0)
ax.set_axisbelow(True)

# Clean spines
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
ax.spines["left"].set_color("#aaa")
ax.spines["bottom"].set_color("#aaa")

# Title
fig.suptitle("Time Compression: What a Single-Segment Upgrade Would Deliver",
             fontsize=16, fontweight="bold", y=0.97)
ax.set_title("18 key segments \u2014 current realistic travel time vs time after upgrade to 250 km/h "
             "(or 300 if already 250), nonstop direct service",
             fontsize=11, color="#444", pad=10)

# Legend
ax.legend(loc="upper right", fontsize=10, framealpha=0.95, edgecolor="#bbb")

# Footer
fig.text(0.5, 0.02,
         "Upgraded times use the formula 60\u00b7km/v_new + 15 min (station approach, acceleration, deceleration; "
         "no intermediate stops). Savings shown at right in minutes and as % of current time.",
         ha="center", fontsize=8.5, style="italic", color="#666")

plt.tight_layout(rect=[0, 0.03, 1, 0.94])
out = "plot_B_time_compression.png"
plt.savefig(out, dpi=140, bbox_inches="tight", facecolor="white")
print(f"Saved: {out}")
