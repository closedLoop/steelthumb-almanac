# Cornelian Cherry OKF Collection Review

- **Score:** 89/100 (`9/9/13/5/9/13/9/4/9/9` across `I/S/F/C/Q/T/D/G/O/N`)
- **Scope walked:** [cornelian-cherry.md](../../../skills/steelthumb-almanac/references/crops/cornelian-cherry.md), [establish-cornelian-cherry.md](../../../skills/steelthumb-almanac/references/procedures/establish-cornelian-cherry.md), [harvest-cornelian-cherry.md](../../../skills/steelthumb-almanac/references/procedures/harvest-cornelian-cherry.md), and [cornelian-cherry-research.md](../../../skills/steelthumb-almanac/references/sources/cornelian-cherry-research.md).

## Narrative walk

The *Cornus mas* collection synthesizes 9 verified HTTP 200 sources spanning USDA GRIN-Global, RHS, UW-Madison CIAS, Penn State Extension, Cornell Small Farms, NC State Extension, UF/IFAS (`ENH352`), Morton Arboretum, and the Philadelphia Orchard Project.

Key operational decisions encoded cleanly:
1. **Late-winter bloom hardiness & low-chill limit:** Separates extreme cold resilience (-20°F dormant buds, 18°F open yellow umbels before foliage) from Deep South insufficient-chill failure (`'Spring Glow'` exception).
2. **Slow establishment & permanent siting:** Flags multi-year slow woody start (~4 years to first crop), bare-root procurement, low road-salt tolerance, and Morton vs. UF/IFAS transplant tension (`Transplants well: No` once settled vs. young whips).
3. **Two-cultivar cross-pollination:** Pairs partial self-fertility with specific large-fruited cultivars (`'Pioneer'`, `'Elegant'`, `'Jolico'`, `'Bodacious'`, `'Yellow'`), spacing (12–24 ft specimen; 10 ft hedge), and July–August greenwood cutting or 90–120 d warm + 90–120 d cold double-dormancy propagation.
4. **Maroon + softening harvest cue:** Contrasts astringent bright-red firm fruit (suited only to salted olive-brining) against softened deep dark-red/maroon berries collected by sheet-shaking right before natural drop.

## 10-Dimension Rubric Table

| Dim | Dimension | Score / Max | Notes |
| :--- | :--- | :---: | :--- |
| **I** | Identity & Taxonomy | 9/10 | Exact *Cornus mas* L. / Cornaceae identity, cultivar list (`'Pioneer'`, `'Elegant'`, `'Jolico'`, `'Golden Glory'`, `'Spring Glow'`), and non-edible *Forsythia* lookalike check. |
| **S** | Source Quality | 9/10 | 9 primary HTTP 200 sources across USDA GRIN, RHS, 5 U.S. university extensions, Morton Arboretum, and POP. |
| **F** | Factual Accuracy & Units | 13/15 | Verified bounds for bloom frost tolerance (18°F / -20°F bud), pH (5.5–7.5), spacing (12–24 ft / 10 ft hedge), bearing lag (~4 yr), and double-dormancy seed stratification (180–240 d total). |
| **C** | Conflict Preservation | 5/5 | Preserves UW-Madison leaf-spot/anthracnose nursery observation vs. PSU/Morton high anthracnose resistance, Morton `Transplants well: No` vs. UF young-stock ease, UK vs. U.S. mature dimensions, and post-bloom vs. dormant pruning tradeoffs. |
| **Q** | Quick-Reference Completeness | 9/10 | Full 8-row seed-packet table covering cultivar pairing, salt sensitivity, gall/Botrytis checks, maroon softening test, and stone extraction. |
| **T** | Task & Procedure Actionability | 13/15 | Clear two-procedure workflow for permanent bare-root establishment/training and tarp-shake harvest/pitting. |
| **D** | Diagnostics & Risk Guardrails | 9/10 | Separates *Botrytis* fading-bloom blight, nursery leaf spots, club gall midge tip swellings, mower-wound cankers, wet crown rot, and tight pit handling. |
| **G** | Actionable Gaps | 4/5 | Logs missing quantitative cultivar Brix/acidity harvest curves and exact cold-storage day windows. |
| **O** | OKF Format & Schema | 9/10 | Valid OKF v0.2 YAML, quoted `'0.2'`, `steelthumb.relations` `applies_to`, valid finite `quantity` fields, matched `<a id>` claim anchors. |
| **N** | Navigation & Citations | 9/10 | Full relative links across all 4 bundle docs and 1:1 `sources[]` / footnote fidelity. |

## Actionable Gaps & Next Evidence

- **Cultivar Brix and titratable acidity curves across firm-red to soft-maroon ripeness -> affected decision: objective harvest timing across diverse orchard cultivars -> next evidence:** Inspect Eastern European / U.S. pomological maturity trials (e.g., `'Jolico'`, `'Pioneer'`, `'Elegant'`) for sugar-acid ratios at drop.
- **Refrigerated fresh shelf life (days at 0–4°C) -> affected decision: postharvest cold-chain handling before pitting/processing -> next evidence:** Inspect controlled storage trials for tree-shaken vs. hand-picked *C. mas* drupes.

## Validation

Verified with `audit_crop.py cornelian-cherry` after authoring.
