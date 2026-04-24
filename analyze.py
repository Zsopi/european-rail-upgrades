"""
V3 analysis adds:
  • Unified tier: everything <250 → 250, everything =250 → 300. Single ranking (not tiered).
    Still uses theoretical (infrastructure-speed) current times.

  • Realistic scenario: same upgrade rule as Unified, but current edge times use realized
    (real-world timetable) data — either an explicit override for ~10 curated edges, or a
    calibrated default formula. Upgraded edge times follow the user's formula:
        new_time = 60·km / v_new + 15 min
    (Representing fixed overhead for station-approach, acceleration/deceleration on a
    nonstop service, no intermediate stops.)

Uses the path-dependent Method 2 from analyze_v2 (rerouting allowed after each single-edge
upgrade).
"""

import heapq
import math
from metros import METROS
from edges import EDGES


# ---------- realized-time calibration ----------
# For each edge, the current realized time (what actual passengers experience) is either
# an override (curated from real timetables) or a formula output. The formula was
# calibrated against the curated edges to be reasonably close on average.

def default_realized(km, v_infra):
    """Default model for realized current journey time (minutes) given edge distance
    and infrastructure max speed. Calibrated against BP-Vienna, Paris-Lyon, Mad-Bcn,
    Berlin-Hamburg, Frankfurt-Cologne, Munich-Vienna, Bucharest-Budapest, Naples-Palermo.
    """
    theo = 60.0 * km / v_infra
    if v_infra >= 250:
        return theo * 1.15 + 18
    if v_infra >= 200:
        return theo * 1.25 + 22
    if v_infra >= 140:
        return theo * 1.35 + 30
    return theo * 1.50 + 40


# Curated overrides: fastest realistic scheduled direct-train time on the edge,
# as of current (April 2026) operational state, with construction disruptions averaged
# out where noted. Minutes.
REALIZED_OVERRIDES = {
    frozenset(["BUD", "VIE"]): 140,   # Railjet Xpress ~2h20
    frozenset(["PAR", "LYO"]): 115,   # TGV ~1h55
    frozenset(["MAD", "BCN"]): 150,   # AVE direct 2h30 (nonstop 2h25)
    frozenset(["HAM", "BER"]): 115,   # ICE normal (when not in construction)
    frozenset(["FRA", "COL"]): 62,    # Frankfurt–Cologne ICE Sprinter
    frozenset(["BUH", "BUD"]): 880,   # ~14.5h actual (mountain routing)
    frozenset(["MUN", "VIE"]): 236,   # Railjet 3h56
    frozenset(["NAP", "PAL"]): 565,   # Naples–Palermo via train-ferry
    frozenset(["MUN", "PRG"]): 360,   # ~6h Alex regional
    frozenset(["SOF", "IST"]): 1020,  # Sofia-Istanbul currently limited service, ~17h
    frozenset(["THS", "BEG"]): 900,   # fragmented service through N Macedonia
    frozenset(["CHI", "KIE"]): 790,   # ~13h current
    frozenset(["MAD", "LIS"]): 990,   # No direct day service (Sud Express cancelled)
}


def realized_current(km, v_infra, a=None, b=None):
    if a is not None and b is not None:
        k = frozenset([a, b])
        if k in REALIZED_OVERRIDES:
            return REALIZED_OVERRIDES[k]
    return default_realized(km, v_infra)


# ---------- upgrade rules ----------
def tier_upgrade(curr, tier):
    """Original three-tier rule."""
    if tier == 1 and curr <= 160:
        return 200
    if tier == 2 and 160 < curr <= 220:
        return 250
    if tier == 3 and 220 < curr <= 270:
        return 300
    return None


def unified_upgrade(curr):
    """Unified rule: <250 → 250, =250 → 300, ≥300 → no upgrade."""
    if curr < 250:
        return 250
    if curr == 250:
        return 300
    return None


# ---------- graph + Dijkstra ----------
def build_adj(time_fn, edge_override=None):
    """time_fn(a,b,km,sp) -> edge time minutes. Optionally override one edge."""
    adj = {m: [] for m in METROS}
    for a, b, km, sp, note in EDGES:
        t = time_fn(a, b, km, sp)
        if edge_override is not None:
            ea, eb, new_t = edge_override
            if {a, b} == {ea, eb}:
                t = new_t
        adj[a].append((b, t))
        adj[b].append((a, t))
    return adj


def dijkstra(src, adj):
    dist = {n: math.inf for n in METROS}
    dist[src] = 0.0
    pq = [(0.0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist


def all_pairs(adj):
    return {src: dijkstra(src, adj) for src in METROS}


# ---------- analysis ----------
def run(scenario):
    """
    scenario = "tier1", "tier2", "tier3", "unified", "realistic"
    Returns list of result dicts.
    """
    # Pick edge-time function
    if scenario == "realistic":
        curr_time = lambda a, b, km, sp: realized_current(km, sp, a, b)
        new_time = lambda km, v_new: 60.0 * km / v_new + 15
    else:
        curr_time = lambda a, b, km, sp: 60.0 * km / sp
        new_time = lambda km, v_new: 60.0 * km / v_new

    # Pick upgrade rule
    if scenario == "tier1":
        upgrade_fn = lambda sp: tier_upgrade(sp, 1)
    elif scenario == "tier2":
        upgrade_fn = lambda sp: tier_upgrade(sp, 2)
    elif scenario == "tier3":
        upgrade_fn = lambda sp: tier_upgrade(sp, 3)
    else:  # unified or realistic
        upgrade_fn = unified_upgrade

    base_adj = build_adj(curr_time)
    base_apsp = all_pairs(base_adj)

    node_list = list(METROS.keys())
    results = []

    for a, b, km, sp, note in EDGES:
        new_sp = upgrade_fn(sp)
        if new_sp is None:
            continue

        base_t = curr_time(a, b, km, sp)
        new_t = new_time(km, new_sp)
        dt_edge = base_t - new_t
        if dt_edge <= 0:
            # This can happen for short edges in realistic scenario where the +15
            # overhead exceeds the time saved by upgrading. Skip; upgrade not beneficial.
            continue

        pop_a = METROS[a]["pop"]
        pop_b = METROS[b]["pop"]

        # All-pairs with this one edge's time replaced
        mod_adj = build_adj(curr_time, edge_override=(a, b, new_t))
        mod_apsp = all_pairs(mod_adj)

        m1 = (pop_a + pop_b) * dt_edge
        m2a = 0.0
        m2b = 0.0
        n_pairs = 0
        total_pmin = 0.0

        for i, x in enumerate(node_list):
            for y in node_list[i + 1:]:
                T_old = base_apsp[x][y]
                T_new = mod_apsp[x][y]
                if math.isinf(T_old):
                    continue
                pdt = T_old - T_new
                if pdt <= 1e-9:
                    continue
                px = METROS[x]["pop"]
                py = METROS[y]["pop"]
                m2a += px * py * pdt / (T_old * T_old)
                if T_new > 0:
                    m2b += (px + py) * math.log(T_old / T_new)
                n_pairs += 1
                total_pmin += (px + py) * pdt

        results.append({
            "edge": f"{METROS[a]['name']} — {METROS[b]['name']}",
            "a": a, "b": b,
            "country_pair": f"{METROS[a]['country']}-{METROS[b]['country']}",
            "km": km,
            "from_speed": sp,
            "to_speed": new_sp,
            "from_time_min": round(base_t, 1),
            "to_time_min": round(new_t, 1),
            "dt_min": round(dt_edge, 1),
            "pop_a_k": pop_a,
            "pop_b_k": pop_b,
            "pop_combined_k": pop_a + pop_b,
            "scenario": scenario,
            "M1": m1,
            "M2A": m2a,
            "M2B": m2b,
            "n_pairs_benefiting": n_pairs,
            "total_person_min_saved": total_pmin,
            "note": note,
            "realized_override": (scenario == "realistic"
                                  and frozenset([a, b]) in REALIZED_OVERRIDES),
        })
    return results


if __name__ == "__main__":
    import time
    for s in ("tier1", "tier2", "tier3", "unified", "realistic"):
        t0 = time.time()
        r = run(s)
        print(f"{s:10s}: {len(r):3d} rows  ({time.time()-t0:.1f}s)")
        top = sorted(r, key=lambda x: -x["M2A"])[:3]
        for tr in top:
            print(f"   {tr['edge']:38s} {tr['from_speed']:>3}→{tr['to_speed']:<3} "
                  f"Δt={tr['dt_min']:>6.1f}  M2A={tr['M2A']:>12,.0f}")
