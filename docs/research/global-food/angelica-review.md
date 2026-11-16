# Garden Angelica — Wave 2 Quality Review

- **Crop:** Garden Angelica (*Angelica archangelica* L.)
- **Cluster:** `w2-c9-aperitif-botanicals`
- **Status:** `draft` (OKF v0.2)
- **Files authored:**
  - `skills/steelthumb-almanac/references/crops/angelica.md`
  - `skills/steelthumb-almanac/references/procedures/establish-angelica.md`
  - `skills/steelthumb-almanac/references/procedures/harvest-angelica.md`
  - `skills/steelthumb-almanac/references/sources/angelica-research.md`

## Task Walk & Authoring Decisions

1. **Botanical identity & monocarpic cycle:** Grounded taxonomy and native Euro-Siberian/Caucasian distribution in USDA-ARS GRIN (`id=3415`), NC State Extension, RHS (`#1274`), and Mikaela Kylin's SLU synthesis (2010). Preserved the monocarpic life history (Year 1 vegetative rosette, Year 2–3 flowering death) alongside RHS/Dragland guidance on cutting flower stalks to extend vegetative life by roughly one season without damaging root aroma.
2. **Propagation & siting specificity:** Documented short seed viability, photoblastic shallow/surface placement (`0–1 cm`), RHS cold stratification (`4–6 weeks` at `4 °C`) vs German pre-swelled Bavarian treatment (`1–4 weeks` at `5–10 °C`), optimal transplant size (`10–25 cm`), `pH 4.5–7.3` span, sand-soil `50%` root yield penalty, RHS container exclusion, `5–6 year` *Sclerotinia* fallow rotation, and *Dasypolia templi* exclusion netting.
3. **Harvest, processing & safety integration:** Split part-specific windows for Year 1 leaf blades (`30–40 °C`), spring tender petioles, Year 2–3 seeds, and autumn non-bolted roots washed coarsely in `2–4` chunks and dried at `35–45 °C` (`<=10%` moisture). Embedded prominent furocoumarin PPE/UV guidance (`EMA/HMPC/317913/2006`) and fatal Apiaceae lookalike exclusion checks separating *Conium maculatum* (smooth purple-spotted stems, lacy leaves, coniine) and *Cicuta maculata* (veins terminating in leaf-tooth notches, cicutoxin).

## 10-Dimension Rubric Assessment

Rating string (`I/S/F/C/Q/T/D/G/O/N`, 0–4 scale): `4/4/4/3/4/4/4/4/4/4`

| Dim | Metric | Weight | Score (0–4) | Weighted | Assessment |
| --- | --- | --- | --- | --- | --- |
| **I** | Identity & Scope | 10% | 4 | 10.0 | Crisp *Angelica archangelica* L. identity (`herb-spice-flower`), monocarpic habit, and explicit distinction from *A. sylvestris*, *Conium*, and *Cicuta*. |
| **S** | Source Quality & Grounding | 10% | 4 | 10.0 | 12 verified HTTP-200 institutional/extension/EMA/FDA/academic sources inspected in full; every claim links to exact section/page locators. |
| **F** | Factual Accuracy & Precision | 15% | 4 | 15.0 | Preserves real disagreements across cold stratification (`4 °C` 4–6 wks vs `5–10 °C` 1–4 wks), seeding rate (`4` vs `20 kg/ha`), and Nordic vs Central European yields. |
| **C** | Coverage & Lifecycle Completeness | 5% | 3 | 3.75 | Full seed-to-dried-root/leaf/seed coverage and crop rotation; lacks verified named culinary/essential-oil cultivar trials. |
| **Q** | Actionability & Decision Readiness | 10% | 4 | 10.0 | Concrete sowing depth (`0–1 cm`), transplant limit (`10–25 cm`), rotation (`5–6 yr`), coarse root washing rule, and `35–45 °C` drying targets. |
| **T** | Safety, Diagnostics & Edge Cases | 15% | 4 | 15.0 | Covers *Conium maculatum* & *Cicuta maculata* stem/venation checks, furocoumarin phototoxicity PPE, *Sclerotinia* hollow-stalk check, and *Dasypolia templi* exclusion. |
| **D** | Documentation Transparency & Gaps | 10% | 4 | 10.0 | Explicitly logs missing registered cultivar yield comparison, unquantified container-size depth limits, and missing candied-petiole furocoumarin assays. |
| **G** | Grounding in OKF Structure | 5% | 4 | 5.0 | Complete OKF v0.2 metadata (`status: draft`, quoted `'0.2'`, `MIT` license), `applies_to` procedure links, finite `quantity` bounds, matching `<a id>` and `[^source_id]`. |
| **O** | Organization & Navigation | 10% | 4 | 10.0 | Complete 8-row Quick Reference hub in `crops/angelica.md` with clean intra-bundle procedure/research cross-links only. |
| **N** | Narrative Clarity & Conciseness | 10% | 4 | 10.0 | Concise, non-repetitive, domain-specific horticultural and safety guidance across all four bundle files. |

- **Weighted total:** `98.75 / 100` (`Research Quality I+S+F+C = 38.75 / 40`; `Practical Usefulness Q+T+D = 35.0 / 35`; `Structural Integrity G+O+N = 25.0 / 25`).
- **Release blockers:** None observed; poison/water hemlock exclusion and furocoumarin UV precautions preserved prominently.

## Remaining Gaps & Next Evidence Target

- Registered cultivar and chemotype comparison trials (*A. archangelica* subsp. *archangelica* vs subsp. *litoralis*) quantifying root essential oil and phellandrene/pentadecanolide yield in North American vs European climates.
- Controlled pot-depth trials quantifying minimum container depth before taproot deformation or bolting occurs.
- Analytical quantification of residual furocoumarins (`5-MOP`, `8-MOP`, `imperatorin`) in home-candied or poached spring angelica stems.

## Validation Note

- Verified HTTP 200 status and extracted text/PDF contents via `fetch_source.py` for all 12 cited URLs before writing.
- `python3 /home/gibson/.gemini/antigravity-cli/brain/29768381-aaf2-4d33-92d4-e38c67af8047/scratch/audit_crop.py angelica juniper-berry wormwood yellow-gentian` — `PASS` (`4` crop collections, `16` cached concepts checked).
- `python3 .agents/skills/build-crop-knowledge/scripts/check_bundle.py skills/steelthumb-almanac/references` — `PASS` (`2343` documents, `7654` claims, `14534` local references; structural checks only).
