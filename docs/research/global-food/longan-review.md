# Longan Knowledge Quality Review

## Scope & Files Audited

- Crop hub: [crops/longan.md](../../../skills/steelthumb-almanac/references/crops/longan.md)
- Establishment procedure: [procedures/establish-longan.md](../../../skills/steelthumb-almanac/references/procedures/establish-longan.md)
- Harvest & postharvest procedure: [procedures/harvest-longan.md](../../../skills/steelthumb-almanac/references/procedures/harvest-longan.md)
- Source log: [sources/longan-research.md](../../../skills/steelthumb-almanac/references/sources/longan-research.md)

## Five Reader Tasks Walked

1. **Selecting Material**: Botanical profile separates *Dimocarpus longan* clonal marcots/grafted stock (`2–3 yr` fruiting) from `6–8 yr` variable seedlings, highlights `'Chuliang'` rootstock incompatibility (`36%`), and explicitly preserves the disagreement between Morton (`more cold-hardy than lychee`) and UF/IFAS `FC49` (`slightly less cold-tolerant than lychee`, dying below `-4 °C`).
2. **Establishing**: Details `10–12 wk` Apr–Aug marcot rooting, `8 mm` side-veneer/wedge/approach grafting, weathered `60×60×60 cm` pits, `6.7–7.6 m` home spacing vs `1,500–1,800/ha` dwarf `'Shixia'`, wind staking for taprootless air-layers, and high-water-table avoidance.
3. **Maintaining**: Contrasts subtropical `Aug` N cutoff for `<15 °C` winter chill against tropical potassium chlorate ($KClO_3$) induction—enforcing `>60 d` dark-green flush leaf maturity, `15 d` post-treatment moisture, cultivar dose differences (`8 g/m²` `'Daw'` vs `1–4 g/m²` `'Chompoo'`), limestone `Fe-EDDHA` + foliar micronutrient drenches, and `6–12 mm` pea-stage `1/2–2/3` panicle fruit thinning.
4. **Harvesting & Food Safety**: Enforces non-climacteric on-tree tan shell + `>=32 mm` sweetness check, dry-weather `<=30 cm` panicle clipping without tearing brittle shells, US fresh-fruit `SO2` prohibition, `4–7 °C` (`90–95% RH`) un-fumigated cold chain (preserving `F&N-35` vs `F&N-36` `2 °C` disagreement), `18–19%` moisture drying option, and Isenberg et al. (2016) `<LRL` MCPG / low `1.08–2.45 ug/g` dried-aril HGA chemistry.
5. **Investigating Problems**: Distinguishes witches' broom virus (deformed tufted shoots + vector/scion sanitation), `<60 d` leaf flush failure/abscission under $KClO_3$, autumn-N winter vegetative flushing, `>150`-berry alternate-bearing limb splitting, limestone Fe chlorosis, flood dieback, and shell-tear rot.

## Rubric Assessment (OKF v0.2)

Rating summary: `3.5/3.5/3.5/4.0/3.5/3.5/3.5/3.5/3.5/3.5` (Total `88.0 / 100`)

| Dim | Criterion | Weight | Rating (/4) | Score | Assessment Notes |
| --- | --- | --- | --- | --- | --- |
| `I` | Independent Sources | 10 | 3.5 | 8.75 | 14 inspected HTTP 200 primary botanical, FAO, UF/IFAS, UH-CTAHR, and peer-reviewed studies. |
| `S` | Specificity | 10 | 3.5 | 8.75 | Exact `60 d` flush age, $KClO_3$ cultivar rates, `6–12 mm` thinning sizes, cold injury °C thresholds, and drying temperatures. |
| `F` | Factual Accuracy & Citations | 15 | 3.5 | 13.13 | Every factual statement matches an inspected HTTP 200 `FINAL_URL` and audited prose footnote. |
| `C` | Disagreement & Uncertainty | 5 | 4.0 | 5.00 | Explicitly preserves Morton vs UF/IFAS frost-tolerance contradiction and `F&N-35` vs `F&N-36`/FAO cold-storage temperature splits. |
| `Q` | Quick Reference Usefulness | 10 | 3.5 | 8.75 | Scannable summary table covers cultivar choices, induction dichotomy, thinning, cooling, and US `SO2` prohibition. |
| `T` | Procedure & Task Actionability | 15 | 3.5 | 13.13 | Actionable step sequences for marcot/graft propagation, $KClO_3$ safety, distal cluster thinning, and stem-clip harvest. |
| `D` | Diagnostics & Troubleshooting | 10 | 3.5 | 8.75 | Separates witches' broom virus, chlorate overdose, limestone chlorosis, flood asphyxiation, and brittle-shell tearing. |
| `G` | Actionable Gaps | 5 | 3.5 | 4.38 | Specific remaining breeding, fresh-aril HGA, and chlorate residue gaps captured below. |
| `O` | Ontology & Bundle Hygiene | 10 | 3.5 | 8.75 | Clean OKF `0.2` YAML, quoted strings, `applies_to` links, valid quantities, and unique claim anchors. |
| `N` | Navigation & Clarity | 10 | 3.5 | 8.75 | Clean hub-to-procedure split keeping biology/diagnostics central and operational protocols modular. |

**Release-blocker check:** None triggered; zero unverified URLs, zero `verified` / `reviews` placeholders, no outside-bundle links.

## Actionable Remaining Gaps

- **Missing fact:** Paired fresh-versus-dried aril quantification of hypoglycin A and `2-amino-4-methylhex-5-ynoic acid` across mature versus unripe `'Kohala'` and `'Daw'` fruit. **Affected decision:** Clarifying whether trace dried-sample HGA (`1.08–2.45 ug/g`) concentrates strictly from dehydration or varies with maturity/cultivar. **Next evidence:** Search peer-reviewed Sapindaceae metabolomics papers following Isenberg et al. (2016).
- **Missing fact:** Controlled-trial validation separating un-fumigated chilling tolerance between `2 °C` (`UH-CTAHR F&N-36` table) and `4–7 °C` (`UH-CTAHR F&N-35`) across `'Kohala'`, `'Biew Kiew'`, and `'Daw'`. **Affected decision:** Cold-room setpoint optimization for US fresh growers barred from using `SO2`. **Next evidence:** Query Hawaii/Florida cultivar-specific postharvest chilling-injury trials.
- **Missing fact:** Maximum residue limits and soil persistence kinetics for agricultural potassium chlorate ($KClO_3$) in backyard/US fruit blocks. **Affected decision:** Legal label compliance outside Asian commercial production. **Next evidence:** Check EPA/state pesticide/growth-regulator registration databases for chlorate salts on tropical fruit.

## Validation Note

Passed `audit_crop.py lychee longan rambutan mangosteen` (`PASS`, 16 cached concepts checked) and `check_bundle.py skills/steelthumb-almanac/references` (`PASS: 2487 documents, 8155 claims, 15230 local references`).
