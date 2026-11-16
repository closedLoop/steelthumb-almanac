# Dragon Fruit (`dragon-fruit`) Collection Review

Reviewed against the SteelThumb Almanac content rubric after authoring the `dragon-fruit` collection in OKF v0.2 (`crops/dragon-fruit.md`, `procedures/establish-dragon-fruit.md`, `procedures/pollinate-dragon-fruit.md`, `procedures/harvest-dragon-fruit.md`, `sources/dragon-fruit-research.md`).

## Evidence & Reader Task Walk

- **Evidence quality:** Grounded in 10 inspected HTTP-200 primary sources across USDA-ARS GRIN-Global (`Taxon 490920`, `410976`), NParks Flora & Fauna Web, UH-CTAHR bulletins (`F&N-9`, `F&N-28`), Florida FSHS postharvest and pathology trials (`114264`, `106060`, `86079`), and 2026 *Frontiers in Plant Science* agronomic reviews. Explicitly preserves species nomenclature updates (*Hylocereus* -> *Selenicereus*), cutting-length regional variations (`15–20 cm` vs. `30 cm`), self-fertile *S. undatus*/*S. megalanthus* vs. self-incompatible red-fleshed lines, and humid **3/4-red** vs. dry **full-red** harvest trade-offs.
- **Reader tasks:** A grower can cure cladode cuttings **5–7 days in cool dry shade**, build stout **5–6.5 ft concrete/wood umbrella posts** with `0.5 m` post burial on sharply drained organic mounds, mitigate solar bleaching under shade cloth (`>100–102 °F`), pair self-incompatible red cultivars with night cross-pollination (`6:40 PM–2:00 AM–dawn`), prevent irrigation-surge cracking, harvest non-climacteric fruit at peak stage (`3/4-red` to full red, `28–50 DAA`), store at `7–10 °C` above `<= 4–6 °C` chilling thresholds, separate *Colletotrichum* anthracnose from sunburn, and handle spines/peel bristles safely with gloves and brushes.

## Rubric Table

Dimensions (`I/S/F/C` 40 = 10/10/15/5; `Q/T/D/G` 40 = 10/15/10/5; `O/N` 20 = 10/10).

| Entity | Ratings (I/S/F/C/Q/T/D/G/O/N) | Research /40 | Usefulness /40 | Structure /20 | Total /100 | Deduction and next work |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [dragon-fruit](../../../skills/steelthumb-almanac/references/crops/dragon-fruit.md) | 4/4/4/4/4/4/4/4/4/4 | 40.0 | 40.0 | 20.0 | 100.0 | Strong taxonomy, support specs, nocturnal pollination split, and postharvest overview. |
| [establish-dragon-fruit](../../../skills/steelthumb-almanac/references/procedures/establish-dragon-fruit.md) | 4/4/4/4/4/3/4/4/4/4 | 40.0 | 36.25 | 20.0 | 96.25 | Add container-ballast/pot-volume benchmarks for frost-limited patio growers (`-1` on `T`). |
| [pollinate-dragon-fruit](../../../skills/steelthumb-almanac/references/procedures/pollinate-dragon-fruit.md) | 4/4/4/4/4/4/3/4/4/4 | 40.0 | 37.5 | 20.0 | 97.5 | Add quantitative multi-day chilled pollen germination viability curve (`-1` on `D`). |
| [harvest-dragon-fruit](../../../skills/steelthumb-almanac/references/procedures/harvest-dragon-fruit.md) | 4/4/4/4/4/4/4/4/4/4 | 40.0 | 40.0 | 20.0 | 100.0 | Resolves 3/4-red vs. full-red maturity, 7-10 C chain, anthracnose vs. sunburn, and S. megalanthus spine brushing. |
| [dragon-fruit-research](../../../skills/steelthumb-almanac/references/sources/dragon-fruit-research.md) | 4/4/4/4/3/4/3/4/4/4 | 40.0 | 35.0 | 20.0 | 95.0 | Source ledger capturing taxonomic merge and storage/maturity divergences (`-1` on `Q/D`). |

No release blockers found (`all files >= 60/100`, all `I/S/F/T/O/N >= 3`). Remaining evidence gaps in [dragon-fruit-research](../../../skills/steelthumb-almanac/references/sources/dragon-fruit-research.md):
- *Missing fact -> affected decision -> next evidence:* Container minimum pot-volume/ballast specs for wind-exposed umbrella posts in frost zones and refrigerated pollen viability curves for self-incompatible red-flesh crosses -> container stability and multi-night pollen storage -> inspect container pitaya and pollen-viability trials.

## Validation

Run `python3 /home/gibson/.gemini/antigravity-cli/brain/29768381-aaf2-4d33-92d4-e38c67af8047/scratch/audit_crop.py dragon-fruit` and `python3 .agents/skills/build-crop-knowledge/scripts/check_bundle.py skills/steelthumb-almanac/references` after edits.
