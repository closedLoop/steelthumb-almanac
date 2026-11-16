# Loquat OKF Collection Review

- **Score:** 91/100 (`9/9/14/5/9/14/9/4/9/9` across `I/S/F/C/Q/T/D/G/O/N`)
- **Scope walked:** [loquat.md](../../../skills/steelthumb-almanac/references/crops/loquat.md), [establish-loquat.md](../../../skills/steelthumb-almanac/references/procedures/establish-loquat.md), [prune-thin-loquat.md](../../../skills/steelthumb-almanac/references/procedures/prune-thin-loquat.md), [harvest-loquat.md](../../../skills/steelthumb-almanac/references/procedures/harvest-loquat.md), and [loquat-research.md](../../../skills/steelthumb-almanac/references/sources/loquat-research.md).

## Narrative walk

The loquat collection brings together USDA GRIN-Global, UF/IFAS Extension (`MG050` rev. 2023 and Nassau fire blight clinic), LSU AgCenter (`Pub 3054`), UC IPM, Purdue NewCROP / Morton (*Fruits of Warm Climates*), NC State Extension, and CIFOR-ICRAF Agroforestree Database—all verified HTTP 200 sources.

Highlights for practitioner decisions:
1. **Winter-bloom frost mismatch:** Separates woody hardiness (8–12°F) cleanly from fall-winter panicle/seed freeze injury (<25–28°F), guiding slope/warm-wall siting and late-summer post-August nitrogen cessation.
2. **Cluster thinning & size payoff:** Captures UF/IFAS's 4–10 fruit/panicle target (+25–100% fruit size) alongside intensive Japanese 1–2 fruit/cluster thinning and paper-bagging against Caribbean fruit fly and purple sunburn.
3. **Fire blight triage & regional conflict preservation:** Contrasts humid southeastern extension rules (12–18 in below external blight, routine 1:9 bleach dip) with UC IPM's branch-junction and internal bark-flecking rule (6–8+ in below red streaking, active-spring-only tool sterilization).
4. **Tree-ripe clipping & amygdalin safety:** Enforces ~90-day full-color taste testing (green loquats stay sour off-tree), two-step panicle/stalk clipping to prevent skin tearing, and strict peeling plus seed exclusion to prevent cyanogenic amygdalin poisoning.

## 10-Dimension Rubric Table

| Dim | Dimension | Score / Max | Notes |
| :--- | :--- | :---: | :--- |
| **I** | Identity & Taxonomy | 9/10 | *Eriobotrya japonica* nomenclature, Chinese vs Japanese horticultural groups, and rootstock contrast (seedling vs dwarf quince) clear. |
| **S** | Source Quality | 9/10 | 8 institutional HTTP 200 sources spanning UF/IFAS, LSU, UC IPM, Purdue NewCROP, NCSU, GRIN, and ICRAF. |
| **F** | Factual Accuracy & Units | 14/15 | Verified thresholds for tree vs flower/seed freeze temps, 2–3 ft wet mounds, 6–12 ft height cap, 4–10 fruit thinning, +25–100% size gain, ~90 d maturation, and 10 d ambient life; upstream ICRAF `60-75 m` typo identified and excluded. |
| **C** | Conflict Preservation | 5/5 | Preserves UF plastic-bag cold storage vs Morton PE-bag internal browning conflict, UF/LSU vs UC IPM fire blight pruning rules, cultivar self-fertility variation, and pH tolerance differences. |
| **Q** | Quick-Reference Completeness | 9/10 | Full 8-row reference card covering pH, cold split, thinning, fire blight bark-streak diagnostics, two-step clipping, and amygdalin risks. |
| **T** | Task & Procedure Actionability | 14/15 | Three concrete procedures step cleanly through warm-wall/mound establishment, cluster thinning + bagging + fire blight surgery, and tree-ripe two-step clipping. |
| **D** | Diagnostics & Risk Guardrails | 9/10 | Contrasts *Erwinia amylovora* shepherd's-crook & red internal bark streaking against purple sunburn; documents amygdalin child/poultry ingestion risks. |
| **G** | Actionable Gaps | 4/5 | Logs cold-storage RH/film permeability reconciliation and regional chill-free cultivar chilling studies. |
| **O** | OKF Format & Schema | 9/10 | OKF v0.2 valid, quoted `'0.2'`, `steelthumb.relations` `applies_to`, finite `quantity` fields, matched `<a id>` claim tags. |
| **N** | Navigation & Citations | 9/10 | Full relative cross-links and 1:1 `sources[]` / footnote fidelity across all 5 bundle files. |

## Actionable Gaps & Next Evidence

- **Vented vs. sealed cold-storage film permeability and RH% -> affected decision: choosing wrap/container method for 2+ week cold holding -> next evidence:** Inspect controlled postharvest storage trials measuring internal browning under perforated vs sealed LDPE bags at 0–5°C.
- **Quantitative flower chill-hour bounds across coastal-temperate Zone 8a/8b microclimates -> affected decision: predicting reliable fruit set outside humid subtropics -> next evidence:** Inspect California / Mediterranean commercial loquat phenology trials.

## Validation

Verified with `audit_crop.py loquat` after authoring.
