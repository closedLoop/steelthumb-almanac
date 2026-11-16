# Beet Microgreens — Global Food Research Review (`beet-microgreens`)

This review summarizes initial Wave 5 research quality for **`beet-microgreens`** (*Beta vulgaris* L. subsp. *vulgaris*, table/garden beet cultivars grown to the cotyledon-to-first-true-leaf microgreen stage), authored across [the Beet Microgreens crop profile](../../../skills/steelthumb-almanac/references/crops/beet-microgreens.md), [Establish Beet Microgreens](../../../skills/steelthumb-almanac/references/procedures/establish-beet-microgreens.md), [Harvest Beet Microgreens](../../../skills/steelthumb-almanac/references/procedures/harvest-beet-microgreens.md), and [Beet Microgreens Research Sources](../../../skills/steelthumb-almanac/references/sources/beet-microgreens-research.md).

## Narrative Walk

Propagation guidance rests on unusually strong quantitative greenhouse and extension evidence. Murphy (2006) tested table beet `'Early Wonder Tall Top'` in replicated bench and commercial trough experiments (seed count `56/g`, multigerm 3–5 achenes/glomerule, phenolic inhibitor biology, `15–25 °C` germination curves, `0.25X–1.00X` density vs leaf size trade-offs, peat-lite vs wood/paper fiber mulch nutrition, fine vermiculite pre-germination `+18%`, and `Ca(NO3)2 + 21-5-20` fertigation `+52%` with salt burn ceiling), complemented by Johnny's 2017 yield trial (`23 g/1020 flat` `'Bull's Blood'` -> `7.5 oz` at `17 d`) and multiple U.S. Extension microgreen bulletins (`UMD`, `UF/IFAS`, `Penn State`, `USU`, `Purdue`). Key disagreements (e.g., `6–12 h` vs `24 h` soaking vs vermiculite pre-germination; clear-water home trays vs commercial fertigation) are kept distinct rather than averaged, and mature-stage root/top cropping in [Beet](../../../skills/steelthumb-almanac/references/crops/beet.md) is cleanly separated from raw culinary microgreen hygiene in [Microgreen Water and Handling](../../../skills/steelthumb-almanac/references/guides/microgreen-water-and-handling.md).

Remaining weaknesses sit mainly in cultivar-specific soluble oxalate and tissue nitrate values for fertilized beet microgreens and quantitative indoor tray transmission thresholds for seed-borne *Cercospora beticola*.

## 10-Dimension Rubric Score (`I/S/F/C/Q/T/D/G/O/N`)

Overall rating: **4/4/4/4/3/4/4/4/3/4** (composite weighted score `3.80 / 5`).

| Code | Dimension | Rating | Notes |
| :--- | :--- | :--- | :--- |
| `I` (`a`) | Identity & Stage Clarity | 4 | Distinct `Beta vulgaris` subsp. `vulgaris` microgreen hub cross-linked cleanly to mature `beet.md`, separating sprouts, microgreens, and baby/mature roots. |
| `S` (`b`) | Source Grounding & Traceability | 4 | Backed by USDA GRIN, UDel M.S. thesis empirical trials, PSU/UMD/UFAS/USU/Purdue Extension, Johnny's yield trial data, UDel/Rutgers pathology, and PMC peer-reviewed reviews. |
| `F` (`c`) | Propagation & Establishment Fidelity | 4 | Captures corky multigerm seed-ball phenolics, 2–5 mm burial + weighted blackout hull stripping, and soak/pre-germination trade-offs with quantitative quantities. |
| `C` (`d`) | Care, Nutrition & Environmental Control | 4 | Reconciles home clear-water peat-lite sufficiency against greenhouse N/Ca fertigation ceilings (`1000+100` vs `1000+150` mg N/L burn) and DLI/temperature bounds. |
| `Q` (`e`) | Diagnostics & IPM Specificity | 3 | Contrasts benign helmet-head hulls and root hairs against *Cercospora beticola*, damping-off, and fuzzy mold disposal; lacks indoor threshold curves for *Cercospora*. |
| `T` (`f`) | Harvest, Postharvest & Culinary Safety | 4 | Clean one-cut timing (`17 d` benchmark), sharp scissor advantage, unwashed commercial pack vs consumer rinse, and `41 °F` dark storage window preserved. |
| `D` (`g`) | Disagreement & Uncertainty Handling | 4 | Explicit non-averaged conflicts (`6–12 h` vs `24 h` vs vermiculite pre-germ; fertigation regimes; commercial unwashed vs home rinse). |
| `G` (`h`) | Internal Cross-Linking & Bundle Reuse | 4 | Reuses `../crops/beet.md`, `../systems/indoor-microgreen-trays.md`, and `../guides/microgreen-water-and-handling.md` without duplicating shared boilerplates. |
| `O` (`i`) | Chemical Safety & Oxalate/Nitrate Rigor | 3 | Documents betalain/vitamin C metrics and high-oxalate Amaranthaceae caution, while flagging missing cultivar-level microgreen oxalate/nitrate tables as an explicit gap. |
| `N` (`j`) | OKF v0.2 Structural Conformance | 4 | Schema-compliant frontmatter, exact `<a id>` claim anchors, verified `FINAL_URL` citations, and well-formed `quantity` objects. |

## Prioritized Gaps & Validation Note

1. **Priority Gap 1:** Obtain replicated soluble-oxalate (`mg/100 g FW`) and nitrate-accumulation ranges specifically measured in `'Bull's Blood'` and `'Early Wonder Tall Top'` beet microgreens across clear-water vs `100 mg N/L` fertigation.
2. **Priority Gap 2:** Clarify *Cercospora beticola* symptom expression frequency inside 14–21 day heated indoor microgreen trays from uncertified seed lots.
3. **Validation Note:** Verified via `audit_crop.py` (per-crop OKF v0.2, link, anchor, footnote, verified HTTP 200 URL, and review checks) and `check_bundle.py` bundle validation with zero errors on `beet-microgreens` bundle files; soluble-vs-total oxalate quantification at the `microgreen-stage` harvest window and cultivar-specific pre-soak duration trials remain open research targets.
