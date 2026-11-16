# Hardy kiwi initial author review

2026-11-14, Wave 1 cluster `w1-c5-kiwis-chaenomeles-american-persimmon`. Authored OKF v0.2 crop hub (`crops/hardy-kiwi.md`), three linked lifecycle procedures (`establish-hardy-kiwi.md`, `prune-hardy-kiwi.md`, `harvest-hardy-kiwi.md`), and research register (`sources/hardy-kiwi-research.md`) backed exclusively by inspected HTTP 200 university extension manuals, USDA GRIN-Global, and British Columbia trial literature.

## Evidence and tasks

All numeric claims and growing practices map directly to inspected text in OSU PNW 507, UMN Extension, Cornell Cooperative Extension, UW-Madison Horticulture, Penn State Extension, Kabaluk et al. (1997), and GRIN-Global. Disagreements between maritime Oregon and continental Upper Midwest guidance—specifically soil pH tolerance ceiling (5.5–6.0 optimal / >7.2 poor vs. 5.5–7.5 tolerated), male:female ratios (1:8–10 vs. 1:4–8), and dormant pruning season (Dec–Jan vs. mid-to-late autumn after soil freezes)—are preserved as scoped regional qualifications rather than collapsed into a single average.

Five core grower tasks walked and verified against the authored collection:
1. **Species & cultivar selection:** Separates smooth-skinned *A. arguta* from fuzzy *A. deliciosa*, warns about Oregon `'Ananasnaya'` (*A. arguta*) vs. Russian `'Ananasnaya'` (*A. kolomikta*), and explains `'Issai'` self-fertility vs. reduced cold hardiness (`0 to -10 F`) and uneven ripening.
2. **Site drainage & industrial trellising:** Specifies raised-bed mitigation (`~30 cm` mounding against >3-day waterlogging/*Phytophthora*), potassium chloride/fertilizer salt burn avoidance, juglone separation from black walnut, and full timber/wire dimensions for T-bar vs. overhead pergola supports.
3. **Dioecious layout & young vine training:** Details 1:6–1:8 male distribution (within 40–50 ft), nectarless honeybee stocking (3–4 hives/acre at >=10% female bloom), trunk sunscald wraps, and hardware-cloth cat guards.
4. **Dormant & summer pruning:** Explains sap-bleed timing, ~70% wood renewal, 8–12 bud lateral spurring (contrasted with 2–4 buds on *A. deliciosa*), 3–4 year cordon replacement, post-bloom male cutting, summer 4–6 leaf heading, and benign post-bloom shoot-tip self-termination blackening.
5. **Brix harvest & short cold storage:** Separates firm commercial picking (`8–14 Brix`) for `<2 months` refrigerated clamshell storage (`0–2 C`) from vine-ripened soft picking (`18–25 Brix`).

## Rubric

I/S/F/C/Q/T/D/G/O/N order (`10/10/15/5/10/15/10/5/10/10` weights, max 4 per dimension). Draft literature baseline—no real garden field-observation outcomes recorded yet.

| Concept | Ratings | Score | Deductions and next action |
| --- | --- | --- | --- |
| Hardy kiwi hub | 4/4/4/4/3/4/4/4/2/3 | 90.0 | Full species split, cultivar caveats, diagnostics, and regional qualifications; score deducted on observation/field outcomes (`O=2`) and unverified cultivar-specific chill/Brix gaps (`Q=3, N=3`). Gather structured cultivar chill and Brix field trials. |
| Establish & trellis | 4/4/4/4/4/4/3/4/2/4 | 92.5 | Concrete post/wire/berm quantities and pollination layout; small diagnostic gap on site-specific irrigation salt thresholds (`D=3`) and zero field outcome reports (`O=2`). Log trellis wind/load and winter wrap survival reports. |
| Prune winter & summer | 4/4/4/4/4/4/4/4/2/4 | 95.0 | Preserves PNW vs. MN sap-bleed timing conflict, 70% removal, 8–12 bud count, summer 4–6 leaf heading, and self-termination diagnostic; lacks multi-year yield-pruning trial logs (`O=2`). |
| Harvest & store | 4/4/4/4/3/4/3/4/2/4 | 90.0 | Explicit firm vs. vine-ripe Brix and <2 mo cold storage window; lacks cultivar-by-cultivar minimum Brix curves beyond `'Ananasnaya'` (`Q=3`) and postharvest decay logs (`D=3, O=2`). |
| Research register | 4/4/4/4/3/4/4/4/3/4 | 95.0 | All seven primary sources fetched HTTP 200 and cross-mapped cleanly; chill hours and `'Issai'` cross-pollination yield uplift remain explicit open research items. |

## Validation note

Passed `audit_crop.py hardy-kiwi fuzzy-kiwi japanese-quince persimmon-american` (exit 0; 18 cached concepts checked across all four cluster crops), confirming YAML validity, quoted strings, claim-to-anchor integrity, footnote parity, finite `quantity` structures, and bundle-internal link containment. Running `check_bundle.py skills/steelthumb-almanac/references` across the full multi-worker bundle reported zero errors on `hardy-kiwi` (exit 1 due only to unrelated files outside this cluster). Structural checks do not verify physical field efficacy across local microclimates.
