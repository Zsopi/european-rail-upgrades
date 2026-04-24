# A Modern Orient Express: Where Should Europe Lay Its Next Fast Tracks?

*A data-driven look at the highest-value rail upgrade opportunities across the continent — and why the Budapest–Vienna corridor deserves more attention than it is getting.*

---

## A one-hour Budapest–Vienna

The fastest train between Budapest and Vienna today takes two hours and twenty minutes. That is not a bad number by global standards. But consider what the same corridor would look like at 250 km/h, on a modern alignment, with no intermediate stops: the 250 km trip would take roughly 75 minutes, station-to-station. An hour-and-a-quarter.

Below about ninety minutes, something qualitative happens to the relationship between two cities. They begin to function as a single labour market. People commute in one direction two or three days a week and work from home on the others. Firms can locate in the cheaper city without losing access to the more expensive city's clients and suppliers. Cultural and academic life cross-fertilises. Weekend second homes become normal. Property markets, price levels, even dialects begin to blend at the margin.

Vienna and Budapest were once parts of the same empire, then sat on opposite sides of the Iron Curtain for forty years, and have spent the last thirty-five drifting back together. A fast train would finish the job. With a stop in Bratislava — only 55 km from Vienna, and 190 km from Budapest — the effect would extend to three capital cities housing roughly seven million people within a single commuter envelope. Nothing quite like it exists anywhere in Europe today.

Is this the highest-value European rail upgrade available? It is not — not even close, in raw scoring terms. But *with* the adjacent Munich–Vienna upgrade, and understood as a piece of a longer corridor, the case gets much stronger. That is what this post is about: where the continent's rail upgrade priorities actually sit once you look at the network properly, and how a few unglamorous segments turn out to matter more than the big-name projects.

![Map of European rail upgrade priorities: top-15 single-segment priorities as thick black lines with four candidate trunk corridors overlaid](plot_A_priority_map.png)

*The top-15 single-segment upgrade priorities (thick black, thickness proportional to gravity-weighted benefit) overlaid on four candidate trunk corridors. Sofia–Istanbul dominates; Turin–Lyon, Frankfurt–Strasbourg, Munich–Vienna, Zurich–Milan and Venice–Munich cluster through central Europe; Copenhagen–Hamburg anchors the Jutland approach; Düsseldorf–Ruhr is a tiny high-leverage pinch point. The Alpine Orient (red) and Rhine-Danube (blue) corridors share most of their length east of Munich.*

---

## What this study does, and doesn't do

I modelled 99 metropolitan areas across the EU, Switzerland, Norway, the Western Balkans, Moldova, Ukraine (pre-war metros, excluding Donetsk and Luhansk) and Turkey, connected by 120 currently-operational rail segments. The UK, Iceland, Cyprus, Malta, Belarus and Russia are excluded. For each segment I asked: if this one segment alone were upgraded to 250 km/h (or to 300 km/h if it is already at 250), how much travel time would be saved, weighted by realistic population flows?

Two scoring methods:

- **Direct benefit (M1)**: simply `(population of city A + population of city B) × time saved`. Captures only the two metros at the edge's endpoints.

- **Gravity-weighted network benefit (M2A)**: for each candidate upgrade, the all-pairs shortest-path times across the entire European rail network are recomputed. Every pair of cities whose fastest route traverses the upgraded edge contributes a gravity-weighted share of the benefit: `pop_A × pop_B × time_saved / current_time²`. The `1/time²` factor reflects the empirical regularity that intercity travel demand scales roughly with the product of populations divided by travel time squared, which automatically discounts very long, very slow connections without any arbitrary distance cutoff.

Current travel times use real-world timetable data for sixteen key corridors (Budapest–Vienna, Paris–Lyon, Madrid–Barcelona, Berlin–Hamburg, Frankfurt–Cologne, Bucharest–Budapest, Munich–Vienna, Naples–Palermo, Sofia–Istanbul and several others) and a calibrated formula elsewhere. Upgraded times use a simple model: `60 × km / new_speed + 15 minutes`, where the fifteen-minute overhead captures station approach, acceleration and deceleration on a nonstop direct service. I do not assume intermediate stops, only theoretical point-to-point high-speed connections.

Populations are in thousands. Scores are comparable within a ranking, not across methods.

---

## The top individual segments

Here is the Realistic scenario ranked by the gravity-weighted network benefit (M2A). These are the ten segments whose single-edge upgrade to 250 km/h would produce the largest network-wide gravity-weighted benefit:

| Rank | Segment | km | Current → New time | M2A score | Notable |
|------|---------|----|--------------------|-----------|---------|
| 1 | Sofia–Istanbul | 850 | 1020 → 219 min | 953,070 | Non-EU; currently almost non-functional |
| 2 | Turin–Lyon | 310 | 319 → 89 min | 551,478 | France↔Italy bottleneck |
| 3 | Frankfurt–Strasbourg | 220 | 141 → 68 min | 481,462 | Germany↔France trunk |
| 4 | Sofia–Belgrade | 360 | 364 → 101 min | 391,741 | Fragmented Balkan corridor |
| 5 | Zurich–Milan | 280 | 172 → 89 min | 388,552 | Swiss–Italian axis |
| 6 | Istanbul–Kocaeli | 90 | 76 → 39 min | 382,600 | Short, but feeds Istanbul's 16M |
| 7 | Munich–Vienna | 440 | 236 → 121 min | 376,000 | Key hub edge |
| 8 | Düsseldorf–Ruhr | 65 | 63 → 32 min | 319,706 | Short, within Rhine-Ruhr |
| 9 | Venice–Munich | 500 | 415 → 135 min | 306,910 | Currently painfully slow |
| 10 | Copenhagen–Hamburg | 500 | 415 → 135 min | 306,101 | Jutland bottleneck |

Ranked by direct benefit (M1), the picture is very different: Sofia–Istanbul dominates even more decisively (14.3 million person-minutes), followed by Bucharest–Budapest (3.6M), Chișinău–Kyiv (2.3M), Eskişehir–Izmir (2.2M), Madrid–Bilbao (2.0M), and Belgrade–Thessaloniki (1.9M). These are all *long* segments between *large* cities with *dreadful* current service — the direct benefit rewards raw time savings between a single pair.

Budapest–Vienna sits at rank 19 on M2A (176,394) and rank 17 on M1 (377,000). Respectable, but not dominant. The story gets more interesting when you stop looking at segments in isolation.

![Horizontal bar chart comparing current realistic travel times against post-upgrade times for 18 key European rail segments](plot_B_time_compression.png)

*What a 250 km/h (or 300 km/h where currently 250) nonstop direct service would deliver on 18 key segments. Current times from timetables where sourced, from a calibrated formula otherwise. Upgraded times assume 60·km/v + 15 minutes for station approach, acceleration and deceleration; no intermediate stops. The top four (Sofia–Istanbul, Belgrade–Thessaloniki, Bucharest–Budapest, Chișinău–Kyiv) each save 10+ hours per journey — a qualitative rather than an incremental change. Vienna–Budapest's 2h20 → 1h15 is what tips the two cities into a single-commuter-zone envelope.*

---

## Munich, quietly everywhere

Look at the top ten again. Munich appears as an endpoint in three of them (Munich–Vienna, Venice–Munich, the stealth contribution to others via the Frankfurt–Strasbourg feeder). If I pull out every Munich-endpoint candidate upgrade:

| Segment | M2A |
|---------|-----|
| Munich–Vienna | 376,000 |
| Venice–Munich | 306,910 |
| Prague–Munich | 210,379 |
| Munich–Zurich | 187,300 |
| Zagreb–Munich | 91,968 |
| Stuttgart–Munich | 62,619 |

Six Munich-radial upgrades sum to roughly 1.23 million M2A points — more than any other single city's hub score. Munich sits geographically at the continent's centre of gravity, between the Rhine-Main economy and the Danube basin, between the Alps and the north German plain. Every Bavarian eastward or southward rail upgrade compounds for Munich, as does every upgrade into Munich from the west. This is already visible in today's patterns (the Munich-based Railjet is Austria's busiest international service, the ICE network's southeast corner terminates there), but it is likely to intensify. Munich's economy has been growing faster than Frankfurt's, Berlin's, or Paris's for a decade, and its position at the head of the Alpine corridor gives it structural leverage in any future southern European high-speed build-out.

---

## The corridor view

Individual segment scores understate the case for coordinated upgrades, because high-speed rail is a network good. A 250 km/h Paris–Lyon line is worth relatively less if the next segment runs at 100. This is why the real comparison is between *strings* of segments, not isolated ones.

I tested four candidate trunk corridors, summing the M2A and M1 benefits of each constituent edge that would benefit from an upgrade to 250/300 km/h:

**"Alpine Orient"**: Paris → Lyon → Turin → Milan → Venice → Munich → Vienna → Budapest → Bucharest → Sofia → Istanbul
- Total combined M2A: **2.60 million**
- Total combined M1: **22.4 million**
- End-to-end time: from ~59 hours today to ~17.5 hours — a reduction of about 41.5 hours

**"Rhine-Danube Orient"**: Paris → Strasbourg → Frankfurt → Stuttgart → Munich → Vienna → Budapest → Bucharest → Sofia → Istanbul
- M2A: **2.60 million** (essentially tied with Alpine Orient)
- M1: **21.0 million**
- Time: from ~50 hours to ~16 hours

**"Balkan Orient"**: Paris → Strasbourg → Frankfurt → Munich → Vienna → Budapest → Belgrade → Sofia → Istanbul
- M2A: **2.56 million**
- M1: **17.2 million**
- Time: from ~35 hours to ~11.5 hours

**"EU Orient"**: Paris → Strasbourg → Frankfurt → Munich → Vienna → Budapest → Bucharest *(stopping at the EU's eastern edge, no Istanbul)*
- M2A: **1.17 million**
- M1: **5.2 million**
- Time: from ~23 hours to ~8 hours

A few observations jump out.

First, **there is no single obviously-dominant corridor**. The Alpine and Rhine-Danube variants score nearly identically on M2A. The Alpine route is longer and includes spectacular cross-Alpine segments (Turin–Lyon, Venice–Munich) with huge individual benefits. The Rhine-Danube route is shorter and relies more on incremental improvements through the German trunk network.

Second, **Sofia–Istanbul alone accounts for 37% of the Alpine Orient's M2A** and 68% of its M1. This is a statistical artifact of how bad today's Sofia–Istanbul rail service is — it runs at 80 km/h and takes 17 hours for a trip that Google Maps shows as a nine-hour drive. Remove it from any corridor and the scores collapse by a third to two-thirds. The dominance of this single segment is the biggest caveat to the whole analysis.

Third, **the EU-only variant stopping at Bucharest is a plausible political unit that looks much weaker** — 1.17 million M2A, less than half of the cross-Turkey variants. This is not surprising: once you stop at an EU external border, you lose the connection to a 16-million-person metropolis. But it matters for policy, because EU funds naturally stop at EU borders.

Fourth, **the Balkan route via Belgrade is a genuine competitor to the Carpathian route via Bucharest**. The Budapest–Belgrade segment by itself scores slightly *higher* than Budapest–Vienna on M2A (178,338 vs 176,394), thanks to the large downstream flows it feeds (Sofia, Istanbul, Thessaloniki). But this comes with a caveat the raw numbers don't capture: the route leaves the EU. Every international rail journey via Serbia carries Schengen-exit and re-entry border checks, plus the operational frictions of crossing an EU boundary twice. In practical terms, that probably deducts 30 to 60 minutes from each traversal and introduces schedule uncertainty. It also affects the political economy of funding: EU cohesion funds do not flow to Serbian track. The controversial Budapest–Belgrade upgrade project (financed largely with Chinese loans, with opacity around pricing) illustrates exactly this difficulty — it scores well on the network map, but the institutional case for *Hungary* to fund it is weaker than a segment within the EU, because the beneficiaries are disproportionately on the other side of a hard border.

---

## What the data says about Budapest–Vienna

Budapest–Vienna ranks 19th on M2A. Not a top-ten entry on its own. But it is a *connector*, and that changes the interpretation.

Consider the sequence of adjacent upgrades (to 250 km/h from current state, realistic current times):

| Edge | M2A | Post-upgrade time |
|------|-----|-------------------|
| Munich–Vienna | 376,000 | 121 min |
| Vienna–Budapest | 176,394 | 75 min |
| Budapest–Bucharest | 134,063 | 219 min |

Upgrading just the Munich–Vienna–Budapest pair (a string of two adjacent edges) delivers combined M2A of 552,000 — which would rank third among all single-edge upgrades, behind only Sofia–Istanbul and Turin–Lyon. Adding Budapest–Bucharest brings the three-segment total to 686,000.

More importantly, the *qualitative* outcome of upgrading both Munich–Vienna and Vienna–Budapest together is unusual. Munich–Vienna would drop from 3h56 to 2h — itself transformative between Germany's third city and Austria's capital. Vienna–Budapest would drop from 2h20 to 1h15 — the single-agglomeration threshold I mentioned at the start. And the trio Munich → Vienna → Budapest, which today is 6h16 by train (versus 8h30 by Intercity in practice), would fall to about 3h15. That is fast enough that Munich and Budapest, two cities 675 km apart with 2.9 and 3.0 million people respectively, begin to experience each other as same-day business destinations. Add Bratislava — which already sits inside the Vienna commuter zone — and you have something resembling a four-city macroregion of 10+ million people along a single 750 km high-speed spine.

The population economics of this are striking. Munich-Vienna-Bratislava-Budapest together outweigh the Paris conurbation and match Greater London. But these are four *different* political units, four different education systems, four different labour markets today. A rail link at the one-hour-between-adjacent-pairs threshold would not merge them, but it would reshape them in ways that the model in this post does not fully capture. The M2A scores I report reflect time savings for existing travel. They do not reflect the induced travel from a qualitatively different kind of proximity — the three-days-in-Budapest-two-days-in-Vienna pattern that would become possible and was not possible before.

---

## Patterns that surprised me

![Scatter plot of all 120 evaluated edges with M1 direct benefit on x-axis and M2A gravity-weighted network benefit on y-axis, colored by region](plot_C_m1_vs_m2a_scatter.png)

*Each point is one rail segment under the Realistic scenario (log-log scale). Upper-middle: "trunk" edges with network leverage far above their raw endpoint benefit (Frankfurt–Strasbourg, Zurich–Milan, Munich–Vienna, Turin–Lyon, Copenhagen–Hamburg). Lower-right: "bilateral bottleneck" edges where the two endpoints themselves are huge but the segment isn't on many other pairs' shortest paths (Bucharest–Budapest, Belgrade–Thessaloniki, Madrid–Bilbao, Chișinău–Kyiv). Sofia–Istanbul is an outlier on both axes. Color shows the less-western endpoint's region.*

**Many of the highest-value upgrades are still in Western Europe.** I had expected the rankings to be dominated by "fix the east" — slow lines in the Balkans and eastern Europe. They aren't. Seven of the top fifteen M2A-ranked segments are in western or central Europe: Turin–Lyon, Frankfurt–Strasbourg, Zurich–Milan, Munich–Vienna, Düsseldorf–Ruhr, Venice–Munich, Copenhagen–Hamburg. The reason is that Western European segments connect much larger pop × pop products, and the gravity weighting amplifies this. Even with slower current times in the east, the sheer mass of traveller flows through the Rhine axis and the Alpine gates outweighs them.

**Short segments can dominate long ones** if they sit at a network pinch point. Düsseldorf–Ruhr (65 km) and Istanbul–Kocaeli (90 km) both rank top-eight, not because of their own endpoint pairs but because thousands of other pairs route through them. The Düsseldorf-Ruhr stretch feeds the entire Rhine-Ruhr network. Istanbul–Kocaeli is the sole land approach to Istanbul's 16-million-person metro.

**Trans-Alpine traffic is under-served.** Both Turin–Lyon and Venice–Munich are top-ten. The current trans-Alpine rail offering is poor (Turin–Lyon depends on the very slow historic line while its base tunnel is still under construction; Venice–Munich passes over the Brenner on conventional track). Once the infrastructure projects now in progress are finished, these edges will drop out of the ranking — they will have been solved. But today they are among Europe's biggest missing pieces.

**Copenhagen–Hamburg is surprisingly valuable** despite already being planned. The Fehmarn Belt Fixed Link, due to open in 2029, will cut Copenhagen–Hamburg from ~4h40 to around 2h30. That project is not in my model (I include only currently-operational rail), but its inclusion in M2A terms is about 306,000 points of potential benefit, which matches the value of the *whole* Rhine-Danube trunk upgrades. The Danes, Germans, and Swedes have quietly been building one of Europe's highest-leverage segments for years.

**Prague–Munich and Prague–Nuremberg are huge.** Both currently run at 100 km/h and take around 6 hours each. Both rank in the M2A top 25. Both sit squarely within the EU. Both have been talked about for a decade. Both are still not funded.

---

## Important limitations

This analysis ranks upgrades by *benefit*. It does not rank them by *cost-benefit ratio*. Building 850 km of 250 km/h line from Sofia to Istanbul would cost tens of billions of euros; upgrading the existing Düsseldorf–Ruhr stretch to 250 km/h would cost a small fraction of that per kilometre (and probably cannot be done at all in the dense urban fabric). A rigorous priority list would divide each M2A score by an honest capital cost estimate. The lowest cost-per-benefit probably sits among the short German and Benelux segments, not the long eastern ones.

**It does not weight by economic activity.** Paris is richer than Bucharest, and richer places travel more — business class, short-notice trips, weekend leisure. A proper gravity model would weight by something closer to population × GDP per capita, which would amplify the case for Western and Northwestern European segments further. I used population alone for transparency and because metropolitan GDP data is patchy for much of the sample. But this means the analysis somewhat *under-weights* the economic case for Western European upgrades.

**It assumes a nonstop direct service post-upgrade.** Real HSR lines tend to accumulate intermediate stops over time. Each additional commercial stop adds roughly 4–7 minutes. A "Budapest–Vienna in 75 minutes" is plausible for the fastest nonstop service; the typical service would probably call at Bratislava and Győr and arrive closer to 90 minutes.

**It treats infrastructure speed as the only bottleneck.** Realised journey times reflect not just line speed but signalling, border controls, single-track pinches, junctions, curve radii, gradient, and rolling stock. Fixing these collectively is often cheaper than lifting line speed but is harder to model as a clean "upgrade".

**Sofia–Istanbul's dominance is real but fragile as a score.** Roughly 80% of my realistic current time for Sofia–Istanbul comes from track-state problems and timetable degradation, not fundamental infrastructure speed. Much of its apparent benefit could be unlocked by a moderate refurbishment (say, 160 km/h) rather than a full 250 km/h build. The model does not separate these.

**Path stability is half-true.** Method 2A recomputes shortest paths after each single-edge upgrade, so bypassed edges get credit when the upgrade makes them the new trunk. But I evaluate each edge in isolation. The *combined* benefit of upgrading several adjacent edges is not simply the sum of their individual M2A scores — it's often more, because the composite route opens up pairs that neither individual edge alone could. The corridor totals above slightly understate joint benefits.

**Induced demand is ignored.** Real HSR construction typically increases total travel by 20–60% between endpoints, via mode shift from air and car, and via new trips that would not have been made at all. I use pre-upgrade gravity weights throughout, which is conservative. A "rule of half" adjustment (splitting the weight between pre- and post-upgrade travel times) would typically increase each segment's score by 30–100%, with the largest increases for segments with the largest time savings — meaning Sofia–Istanbul, Bucharest–Budapest, and the Alpine edges would benefit most.

---

## Closing: the Habsburg arch

The Budapest–Vienna corridor is not Europe's highest-value single upgrade. It is a mid-ranked segment in a tight cluster of candidates. But it sits at a specific geographic hinge — the junction between the Rhine-Danube trunk and the Carpathian-Balkan approaches — and it shares an endpoint with Munich–Vienna, the seventh-ranked segment overall. As a package, Munich–Vienna–Bratislava–Budapest is one of the strongest two-to-three segment upgrades in Europe, comparable in network value to the Turin–Lyon base tunnel project that has been under construction for fifteen years.

There is a nice historical arch here. The Budapest–Vienna corridor ran at about 100 km/h on the 1867 Südbahn. These two cities were the twin capitals of a single state from 1867 to 1918, with property, careers, and families spanning both. Forty years of the Iron Curtain cut that relationship down to near-nothing. The gradual integration since 1989 has been led first by EU accession (2004 for Hungary, earlier for Austria), then by Schengen (2007 for Hungary). What remains is infrastructure. A modern fast train between the two capitals — ideally with a Bratislava stop, and with Munich attached on the western end — would not recreate the dual monarchy. It would do something in some ways more interesting: create an integrated Central European urban region that no single country needs to own, governed by the normal rules of European mobility, but functioning in the way great agglomerations actually function. Some people would commute daily. Many more would spend one or two days a week on the other side. Economic density would spread outward from the endpoints. House prices would gradually converge. Students would study in one city and work in the other without moving. The 90-minute rule would do its usual work.

The cost of building it is probably in the mid-single-digit billions of euros. The cost of *not* building it — of leaving Central Europe stitched together at the pace of a 1990s intercity network — is harder to see, but it is there in every Vienna-Budapest business trip that takes five hours door-to-door instead of two, in every cultural event that isn't co-hosted because the logistics don't work, in every Bratislava startup that hits a Vienna talent-pool limit at 200 employees.

The rail data won't tell you this is Europe's top priority. It will tell you it's close, and that together with the adjacent Munich link it is very close indeed. That is probably good enough to justify getting on with it.
