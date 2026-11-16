# Japanese quince initial author review

2026-11-14, Wave 1 cluster `w1-c5-kiwis-chaenomeles-american-persimmon`. Authored OKF v0.2 crop hub (`crops/japanese-quince.md`), two linked procedures (`establish-japanese-quince.md`, `harvest-japanese-quince.md`), and research register (`sources/japanese-quince-research.md`) grounded in RHS, NC State Extension, University of Missouri IPM, GRIN-Global, and Baltic/Polish peer-reviewed horticultural literature.

## Evidence and tasks

All botanical, horticultural, and food-safety claims trace directly to fetched HTTP 200 sources. Critical confusions—between shrubby *Chaenomeles* and tree quince *Cydonia oblonga*, and between sterile fruitless ornamentals (`'Double Take'`), thorny ornamentals, and thornless Baltic fruiting cultivars (`'Cido'`, `'Rasa'`, `'Darius'`, `'Rondo'`)—are separated explicitly.

Five grower and kitchen tasks verified:
1. **Botanical distinction:** Separates *Chaenomeles* (shrubby/thorny, two stamen rows, stem-hugging small <100 g very acidic pomes) from [common quince](../../../skills/steelthumb-almanac/references/crops/quince.md) (*Cydonia oblonga*, single stamen row) and *Pseudocydonia sinensis*.
2. **Cultivar & pollination layout:** Explains self-incompatibility requiring >=3 distinct compatible clones (`'Cido'`, `'Rasa'`, `'Darius'`, `'Rondo'`) and warns against expecting crop harvests from seed-grown shrubs or fruitless double-flowered cultivars.
3. **Site & post-bloom pruning:** Pairs full-sun acid-to-neutral soil guidance (flagging high-pH iron chlorosis in *C. speciosa*) with RHS Group 2/13 immediate post-bloom pruning on old wood, sucker control, and wet-spring leaf spot/fire blight scouting.
4. **Harvest & cold/freezer holding:** Specifies bright yellow skin paired with dark-brown internal seeds (`1 C / 85% RH` storage or `-18 C` pre-pressing freezing).
5. **High-acid culinary processing & seed safety:** Explains why fruit is unfit raw (`pH 2.4–2.9`), guides cooked jelly/jam/preserve and lemon-substitute acidifier juice processing, and enforces **deseeding** prior to blending/extraction due to 0.3–0.7 mg HCN/g seed amygdalin.

## Rubric

I/S/F/C/Q/T/D/G/O/N order (`10/10/15/5/10/15/10/5/10/10` weights, max 4 per dimension). Draft literature baseline without live garden outcome records yet.

| Concept | Ratings | Score | Deductions and next action |
| --- | --- | --- | --- |
| Japanese quince hub | 4/4/4/4/3/4/4/4/2/3 | 90.0 | Crisp taxonomy separation, Baltic thornless vs fruitless cultivars, pruning group, and amygdalin seed caution; lacks North American Baltic yield trials (`Q=3, N=3`) and field observations (`O=2`). |
| Establish & prune | 4/4/4/4/3/4/4/4/2/4 | 92.5 | Clear 3-cultivar layout, alkaline chlorosis diagnostic, post-bloom Group 2/13 cuts, and thorn/sucker control; lacks quantitative North American spacing/yield benchmarks (`Q=3, O=2`). |
| Harvest & cook | 4/4/4/4/4/4/4/4/2/4 | 95.0 | Quantifies pH, organic acids, vitamin C, 1 C storage, -18 C pre-freeze, and exact seed HCN levels; home canning/preserve sugar-ratio logs remain observational (`O=2`). |
| Research register | 4/4/4/4/4/4/4/4/3/4 | 97.5 | Thirteen inspected primary sources reconcile ornamental US vs food-crop Baltic framing cleanly; interspecific compatibility matrix remains an open gap. |

## Validation note

Passed `audit_crop.py hardy-kiwi fuzzy-kiwi japanese-quince persimmon-american` (exit 0; 18 cached concepts checked), confirming YAML validity, quoted strings, claim/anchor/footnote parity, valid quantities, and internal link containment across `japanese-quince`. Running `check_bundle.py skills/steelthumb-almanac/references` across the full multi-worker bundle reported zero errors on `japanese-quince` (exit 1 due only to unrelated files outside this cluster). Structural checks confirm schema and citation parity rather than regional cultivar survival.
