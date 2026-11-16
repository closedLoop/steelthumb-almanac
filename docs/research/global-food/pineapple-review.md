# Pineapple Collection Review

Reviewed against the SteelThumb Almanac content rubric after migrating the `pineapple` collection to OKF v0.2 (`crops/pineapple.md`, `procedures/establish-pineapple.md`, `procedures/harvest-pineapple.md`, `sources/pineapple-research.md`).

## Evidence & Reader Task Walk

- **Evidence quality:** Grounded in 8 inspected HTTP-200 institutional and botanical sources: UH-CTAHR extension bulletins (`F&N-7`, `F&N-32`, `PD-106`), UF/IFAS Gardening Solutions, Julia Morton (*Fruits of Warm Climates*), TNAU Agritech Portal, USDA-ARS GRIN-Global (`Taxon 3074`), and NParks Flora&FaunaWeb. Genuine source disagreements—most importantly UF/IFAS's home remark about ripening mature-green fruit indoors versus CTAHR `F&N-32` postharvest data proving pineapple does not sweeten post-pick, plus curing duration (`7–14 d` vs `1–2 d`) and upper pH tolerance (`4.5–5.5` vs `5.5–7.0` with micronutrients)—are preserved explicitly rather than averaged.
- **Reader tasks:** A grower can select and cure crowns, slips, hapas, or suckers without basal rot, build sharp-drained acidic beds or `3–7 gal` containers, plant at depth-appropriate targets (`5 cm` crowns vs `9–10 cm` slips/suckers) while keeping soil out of the central heart, time harvest using basal yellowing plus flat glossy eyes, store safely above `7 °C`, manage a single ratoon, and separate *Phytophthora* heart rot, root rot, mealybug wilt, and Zn crookneck using the two-part tug check. Safety notes address spiny leaf margins, unripe caustic/purgative toxicity, and core bezoars.

## Rubric Table

Dimensions (`I/S/F/C` 40 = 10/10/15/5; `Q/T/D/G` 40 = 10/15/10/5; `O/N` 20 = 10/10).

| Entity | Ratings (I/S/F/C/Q/T/D/G/O/N) | Research /40 | Usefulness /40 | Structure /20 | Total /100 | Deduction and next work |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [pineapple](../../../skills/steelthumb-almanac/references/crops/pineapple.md) | 4/4/4/4/4/4/3/4/4/4 | 40.0 | 37.5 | 20.0 | 97.5 | Missing non-chemical ant/mealybug exclusion thresholds; test cultivar chilling limits for low-acid `'MD-2'` (`-1` on `D`). |
| [establish-pineapple](../../../skills/steelthumb-almanac/references/procedures/establish-pineapple.md) | 4/4/4/4/4/4/3/4/4/4 | 40.0 | 37.5 | 20.0 | 97.5 | Add quantitative rainfall-threshold drainage sizing beyond `15-30 cm` raised mounds (`-1` on `D`). |
| [harvest-pineapple](../../../skills/steelthumb-almanac/references/procedures/harvest-pineapple.md) | 4/4/4/4/4/4/4/4/4/4 | 40.0 | 40.0 | 20.0 | 100.0 | Strongest postharvest & tug-test diagnostic card; verify organic floral-forcing alternatives if adding forcing card later. |
| [pineapple-research](../../../skills/steelthumb-almanac/references/sources/pineapple-research.md) | 4/4/4/4/3/3/3/4/4/4 | 40.0 | 32.5 | 20.0 | 92.5 | Source index rather than grower card; record cultivar-specific Brix targets per market class (`-1` on `Q/T/D`). |

No release blockers found (`all files >= 60/100`, all `I/S/F/T/O/N >= 3`). Remaining evidence gaps in [pineapple-research](../../../skills/steelthumb-almanac/references/sources/pineapple-research.md):
- *Missing fact -> affected decision -> next evidence:* Cultivar-specific cold-storage thresholds below `10 °C` for low-acid fresh hybrids (`'MD-2'`) and organic ant-exclusion thresholds for *Dysmicoccus* mealybug wilt -> storage temp and wilt prevention -> inspect comparative postharvest/IPM trials.

## Validation

Run `python3 /home/gibson/.gemini/antigravity-cli/brain/29768381-aaf2-4d33-92d4-e38c67af8047/scratch/audit_crop.py pineapple` and `python3 .agents/skills/build-crop-knowledge/scripts/check_bundle.py skills/steelthumb-almanac/references` after edits.
