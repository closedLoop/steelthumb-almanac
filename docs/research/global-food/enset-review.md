# Enset — Wave 3 Quality Review

- **Crop:** Enset (*Ensete ventricosum* (Welw.) Cheesman)
- **Cluster:** `w3-c4-artocarpus-durian-enset`
- **Status:** `draft` (OKF v0.2)
- **Files authored:**
  - `skills/steelthumb-almanac/references/crops/enset.md`
  - `skills/steelthumb-almanac/references/procedures/establish-enset.md`
  - `skills/steelthumb-almanac/references/procedures/harvest-enset.md`
  - `skills/steelthumb-almanac/references/sources/enset-research.md`

## Task Walk & Authoring Decisions

1. **Monocarpic highland staple distinct from fruiting *Musa*:** Positioned *Ensete ventricosum* (`root-and-allium`) via USDA GRIN and Borrell et al. (2019) as Ethiopia's `1,200–3,100 m` highland pseudostem-and-corm starch staple (`>20 million` people), explicitly contrasting its inedible seedy dry berries against sweet *Musa* fruit bananas.
2. **Mother-corm macropropagation & nursery succession:** Grounded Ethiopian propagation mechanics in Yemataw et al. (2018) and Haile et al. (2021): breaking strict apical dominance by cutting `2–6 yr` corms (`tero`/`tubo`), gouging out the central meristem, halving/quartering, and burying `20–30 cm` deep with manure (`71–79 d` shoot emergence and `60–140+` suckers/corm vs `2.5–22` whole), followed by `1–4` progressive nursery transplants (`2.5 × 2.5 m` final field geometry).
3. **Wilt & nematode biosecurity + pre-flowering *kocho*/*bulla*/*amicho*:** Incorporated Nakato et al. (2018) *Xanthomonas* wilt diagnostics (`20-day` blade survival -> mandatory fire/hypochlorite tool disinfection, roguing, `'Mezya'`/`'Hiniba'`/`'Bedadet'`), Kidane et al. (2021) *Pratylenchus goodeyi* (`100%` infestation across `340` farmer suckers -> cortex paring & clean nursery multiplication), strict **pre-flower-emergence harvest** (`4–8 yr`), two-stage *kocho* lactic fermentation (`15–21 d` heap + `1–12+ mo` pit/*erosa* at `pH 3.8–4.5`), decanted *bulla*, boiled *amicho*, and protein-complementation guidance (`Addisu et al. 2016`, `Seboka et al. 2023`).

## 10-Dimension Rubric Assessment

Rating string (`I/S/F/C/Q/T/D/G/O/N`, 0–4 scale): `4/4/4/3/4/4/4/4/4/4`

| Dim | Metric | Weight | Score (0–4) | Weighted | Assessment |
| --- | --- | --- | --- | --- | --- |
| **I** | Identity & Scope | 10% | 4 | 10.0 | Accurate *E. ventricosum* scope separating non-suckering highland corm/pseudostem production from dessert *Musa*. |
| **S** | Source Quality & Grounding | 10% | 4 | 10.0 | 8 verified HTTP-200 USDA-GRIN, *Annals of Botany*, CIRAD *Fruits*, BMC/PMC, and Tropentag publications. |
| **F** | Factual Accuracy & Precision | 15% | 4 | 15.0 | Quantified emergence days (`71–79 d`), sucker yields (`60–140+`), tool steel survival (`20 d`), `100%` nematode sucker rate, and fermentation pH (`3.8–4.5`). |
| **C** | Coverage & Lifecycle Completeness | 5% | 3 | 3.75 | Full propagation-to-*kocho*/*bulla*/*amicho* coverage; hot-water nematode dip curves and strict soil pH limits beyond volcanic soils remain minor gaps. |
| **Q** | Actionability & Decision Readiness | 10% | 4 | 10.0 | Clear meristem-gouging steps, `20–30 cm` planting depth, fire/bleach blade sanitation, pre-bloom cut rule, and two-stage fermentation workflow. |
| **T** | Safety, Diagnostics & Edge Cases | 15% | 4 | 15.0 | Distinguishes bacterial wilt ooze vs nematode corm blackening, stresses seedy inedible fruit, sanitary pit covers, and mandatory protein pairing. |
| **D** | Documentation Transparency & Gaps | 10% | 4 | 10.0 | Explicitly marks thermal nematode disinfestation trials and non-volcanic soil pH limits as open evidence needs. |
| **G** | Grounding in OKF Structure | 5% | 4 | 5.0 | Valid OKF v0.2 metadata (`'0.2'`, `draft`, `MIT`), finite quantity spans, matching `<a id>` anchors and `[^source_id]` footnotes. |
| **O** | Organization & Navigation | 10% | 4 | 10.0 | Clear Quick Reference table in `crops/enset.md` linked strictly within the reference bundle. |
| **N** | Narrative Clarity & Conciseness | 10% | 4 | 10.0 | Sharp agronomic prose clearly explaining why pre-flower vegetative harvest and microbial processing define enset. |

- **Weighted subtotal:** `98.75 / 100`
- **Release blockers:** None observed.

## Remaining Gaps & Next Evidence Target

- Validated thermal hot-water sanitation time/temperature curves for *Pratylenchus goodeyi* in enset corms vs bud mortality.
- Quantitative soil pH boundary tolerances and mineral NPK equivalents where animal manure supplies are limiting.

## Validation Note

- Inspected HTTP 200 status and extracted content for all 8 cited sources before authoring.
- Passed `audit_crop.py durian jackfruit breadfruit enset` (exit code `0`; `16` cached concepts checked) and passed `check_bundle.py` on an isolated temporary bundle containing all `16` Wave 3 cluster concepts (`durian`, `jackfruit`, `breadfruit`, `enset`; `73` claims, `72` local references).
