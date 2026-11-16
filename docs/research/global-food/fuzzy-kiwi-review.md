# Fuzzy kiwi initial author review

2026-11-14, Wave 1 cluster `w1-c5-kiwis-chaenomeles-american-persimmon`. Authored OKF v0.2 crop hub (`crops/fuzzy-kiwi.md`), three linked procedures (`establish-fuzzy-kiwi.md`, `prune-fuzzy-kiwi.md`, `harvest-fuzzy-kiwi.md`), and research register (`sources/fuzzy-kiwi-research.md`) grounded in OSU PNW 507, UC ANR *California Agriculture* (2012), Auburn University releases and MS thesis (Brantley 2016), RHS UK, and GRIN-Global.

## Evidence and tasks

All claims cross-link strictly to inspected HTTP 200 primary publications. Regional and cultivar differences—specifically high-chill `'Hayward'` (>950 hr, 225–240 frost-free days) vs. low-chill Auburn releases (`'AU Fitzgerald'`, `'AU Golden Dragon'`, `'AU Gulf Coast Gold'`, 700–800 chill hr) and the absence of thinning benefit on tested *A. chinensis* lines—are retained as scoped qualifications.

Five grower tasks verified:
1. **Taxonomy & chill fit:** Separates green *A. deliciosa* from golden *A. chinensis*, compares low-chill Gulf Coast vs. Pacific Northwest/UK maritime chill and frost-free season limits, and documents self-fertile `'Blake'`/`'Jenny'` caveats.
2. **Trellis engineering & drainage:** Preserves full T-bar/pergola post/wire dimensions, 30 cm drainage berms (>3 days standing water risk), KCl chloride toxicity avoidance, and young-trunk cold-split wrapping.
3. **Dioecious pollination & bee density:** Details 1:6–10 matched-bloom male placement, 3–4 hives/acre at 10% female bloom, and 1–3 DAA peak pollination timing inside the 4–6 DAA effective window.
4. **Spur & summer pruning:** Contrasts *A. deliciosa* tight 2–4 bud fruiting lateral spurring against *A. arguta* (8–12 buds), specifies 70% winter wood renewal before sap flow, post-bloom male cutting, and summer 4–6 leaf pruning preserving fruit sun-shade.
5. **Dry matter / Brix harvest & softening:** Encodes >=6.2–6.5% SSC, California >=15.1–16.1% dry matter quality cutoffs, 0 °C ethylene-free storage for 3–6 months, and off-vine starch-to-sugar ripening to 12–18% SSC plus **actinidin** protease handling note.

## Rubric

I/S/F/C/Q/T/D/G/O/N order (`10/10/15/5/10/15/10/5/10/10` weights, max 4 per dimension). Draft literature baseline with no real field-observation outcome records yet.

| Concept | Ratings | Score | Deductions and next action |
| --- | --- | --- | --- |
| Fuzzy kiwi hub | 4/4/4/4/4/4/3/4/2/3 | 90.0 | Strong taxonomy, chill-hour split, dry matter, and actinidin notes; deducted for absent Psa canker guidance (`D=3, N=3`) and zero field outcome logs (`O=2`). Add verified Psa management extension literature. |
| Establish & trellis | 4/4/4/4/4/4/3/4/2/4 | 92.5 | Complete structural specs, male matching table, and trunk-split protection; minor gap on site irrigation salinity thresholds (`D=3`) and field observations (`O=2`). Collect cold-spell trunk wrap outcome logs. |
| Prune winter & summer | 4/4/4/4/4/4/3/4/2/4 | 92.5 | Explicitly contrasts 2-4 bud spurring and *A. chinensis* thinning findings; lacks multi-year yield-pruning diagnostics (`D=3, O=2`). Track lateral spur renewal performance by cultivar. |
| Harvest & ripen | 4/4/4/4/4/4/3/4/2/4 | 92.5 | Quantifies SSC, dry matter/RTA linkage, ethylene-free storage, and starch hydrolysis; golden-cultivar dry matter thresholds (`D=3`) and home storage loss logs (`O=2`) remain open. |
| Research register | 4/4/4/4/4/4/4/4/3/4 | 97.5 | Primary sources inspected HTTP 200; cultivar-specific dry matter for *A. chinensis* and Psa protocols cleanly queued as remaining gaps. |

## Validation note

Passed `audit_crop.py hardy-kiwi fuzzy-kiwi japanese-quince persimmon-american` (exit 0; 18 cached concepts checked), confirming YAML validity, footnote/claim parity, quoted strings, finite quantities, and internal link containment across `fuzzy-kiwi` and paired `hardy-kiwi` cross-links. Running `check_bundle.py skills/steelthumb-almanac/references` across the full multi-worker bundle reported zero errors on `fuzzy-kiwi` (exit 1 due only to unrelated files outside this cluster). Checks confirm structural conformance, not field efficacy.
