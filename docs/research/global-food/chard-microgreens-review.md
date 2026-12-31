> Current status, 2026-12-31: the initial review below is superseded for establishment by the [home-task repair](chard-home-establishment-review.md) and for harvest by the [harvest repair](chard-harvest-review.md). Its prior score is not a current collection pass. Identity, seed-processing, yield, composition and controlled systems require further audit.

# Chard Microgreens — Global Food Research Review (`chard-microgreens`)

This review assesses Wave 5 evidence quality for **`chard-microgreens`** (*Beta vulgaris* L. subsp. *vulgaris* Cicla / Flavescens cultivars grown to the cotyledon-to-first-true-leaf stage), covering [the Chard Microgreens crop profile](../../../skills/steelthumb-almanac/references/crops/chard-microgreens.md), [Establish Chard Microgreens](../../../skills/steelthumb-almanac/references/procedures/establish-chard-microgreens.md), [Harvest Chard Microgreens](../../../skills/steelthumb-almanac/references/procedures/harvest-chard-microgreens.md), and [Chard Microgreens Research Sources](../../../skills/steelthumb-almanac/references/sources/chard-microgreens-research.md).

## Narrative Walk

The `chard-microgreens` collection captures the key practical differences between Swiss chard and table beet microgreens while honoring their shared *Beta vulgaris* multigerm glomerule biology: mechanical decortication (`'Bright Lights'` `703D` `30,400 seeds/lb` vs unrubbed multicolor `25,700/lb`), UF/IFAS's explicit `"cover best"` burial rule for Swiss chard (`3–6 mm` mix/vermiculite cover + weighted blackout), staggered emergence across multicolor rainbow lines (`~12–25 d`, `16.5 d` Johnny's trial average at first true leaf), and the nearly fourfold empirical yield contrast between Penn State unlit winter greenhouse `'Ruby Red Chard'` (`70.6 g/tray` at `10–15 g` seed) and Johnny's lit `'Bright Lights'` runs (`9.5 oz` / `~269 g` at `31.5 g` seed). Cross-links connect cleanly to [Swiss Chard](../../../skills/steelthumb-almanac/references/crops/swiss-chard.md), [Indoor Microgreen Trays](../../../skills/steelthumb-almanac/references/systems/indoor-microgreen-trays.md), and [Microgreen Water and Handling](../../../skills/steelthumb-almanac/references/guides/microgreen-water-and-handling.md).

Main research gaps mirror those in beet microgreens, plus color-line germination curves for rainbow blends (`'Bright Lights'`, `'Rainbow Sprinkles Mix'`).

## 10-Dimension Rubric Score (`I/S/F/C/Q/T/D/G/O/N`)

Overall rating: **4/4/4/4/3/4/4/4/3/4** (composite weighted score `3.80 / 5`).

| Code | Dimension | Rating | Notes |
| :--- | :--- | :--- | :--- |
| `I` (`a`) | Identity & Stage Clarity | 4 | Separates *Beta vulgaris* Cicla/Flavescens microgreens cleanly from sprouts and 55-day mature bunching Swiss chard. |
| `S` (`b`) | Source Grounding & Traceability | 4 | Built from GRIN-Global, PSU (`Ruby Red` trial), Johnny's (`703D`, `703DM`, `4106MG`, `8079`), UMD, UF/IFAS, USU, UDel/Rutgers, Murphy/Lee (2004/2006), Purdue, and PMC9864543. |
| `F` (`c`) | Propagation & Establishment Fidelity | 4 | Highlights decorticated vs unrubbed glomerules, 6–12 h soak / vermiculite pre-germ, 3–6 mm `"cover best"` burial, and weighted blackout hull stripping. |
| `C` (`d`) | Care, Nutrition & Environmental Control | 4 | Documents sub-irrigation, airflow, `65–75 °F` bounds, DLI `<20 mol/m²/day`, and optional `50–100 ppm N` supplementation. |
| `Q` (`e`) | Diagnostics & IPM Specificity | 3 | Contrasts benign helmet-head husks and root hairs against *Cercospora beticola*, damping-off, and mold disposal; lacks indoor *Cercospora* incidence rates. |
| `T` (`f`) | Harvest, Postharvest & Culinary Safety | 4 | Preserves `12–25 d` staggered first-true-leaf harvest, sharp-scissor cut, `41 °F` dark shelf life (`10–14 d`), and unwashed commercial vs running-water consumer wash. |
| `D` (`g`) | Disagreement & Uncertainty Handling | 4 | Preserves `70.6 g` vs `269 g` yield disparity and soaking vs vermiculite conditioning options without averaging. |
| `G` (`h`) | Internal Cross-Linking & Bundle Reuse | 4 | Links cleanly to `../crops/swiss-chard.md`, `../systems/indoor-microgreen-trays.md`, and `../guides/microgreen-water-and-handling.md`. |
| `O` (`i`) | Chemical Safety & Oxalate/Nitrate Rigor | 3 | Reports chlorophyll/phenolic/anthocyanin metrics and carries mature Cicla high-oxalate caution while flagging missing cultivar-level microgreen oxalate data. |
| `N` (`j`) | OKF v0.2 Structural Conformance | 4 | Valid YAML quoting, exact `<a id>` claim anchors, verified `FINAL_URL` citations, and compliant `relations` predicates. |

## Prioritized Gaps & Validation Note

1. **Priority Gap 1:** Quantify soluble oxalate (`mg/100 g FW`) and nitrate accumulation specifically across `'Bright Lights'` and `'Ruby Red'` Swiss chard microgreens under clear water vs N fertigation.
2. **Priority Gap 2:** Document emergence lag variance across individual pigment segregants (yellow/gold vs crimson vs white) in multicolor rainbow chard seed lots.
3. **Validation Note:** Verified via `audit_crop.py` (per-crop OKF v0.2, link, anchor, footnote, verified HTTP 200 URL, and review checks) and `check_bundle.py` bundle validation with zero errors on `chard-microgreens` bundle files; direct comparative `multigerm` vs. rubbed `decorticated` emergence/hull-shedding trials and stage-specific Swiss chard microgreen oxalate benchmarks remain open research targets.
