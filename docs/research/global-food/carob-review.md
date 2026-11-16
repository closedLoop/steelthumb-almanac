# Carob Knowledge Review

Task walk: authored [carob.md](../../../skills/steelthumb-almanac/references/crops/carob.md) for *Ceratonia siliqua* highlighting frost-tender Mediterranean ecology (350 mm fruit set vs. 500-550 mm crop, pH 6.2-8.6, non-nitrogen-fixing Caesalpinioideae roots up to 18 m), female/hermaphrodite/male sex biology with Sept-Nov autumn bloom, 100-175 trees/ha spacing, pest/vertebrate diagnostics, and explicit fraction separation between sweet pulp flour (80-90%) and seed endosperm locust bean gum (LBG / E410); linked [establish-carob.md](../../../skills/steelthumb-almanac/references/procedures/establish-carob.md) (elevation/drainage selection, interspersed male+hermaphrodite vs. `Santa Fe`/`Clifford` hermaphrodite blocks, taproot container care, 6-7 yr bearing, gopher/rat protection) and [harvest-carob.md](../../../skills/steelthumb-almanac/references/procedures/harvest-carob.md) (dry harvest before autumn rains while sparing active flowers, ~8% moisture drying curves, kibbling pulp vs. seed dehusking/degerming/LBG, carob moth & mildew culling); compiled 9 verified sources in [carob-research.md](../../../skills/steelthumb-almanac/references/sources/carob-research.md).

## Rubric Assessment

Dimensions follow `RUBRIC.md`: `I/S/F/C` (Research `/40`), `Q/T/D/G` (Usefulness `/40`), `O/N` (Structure `/20`).

| Entity | Ratings | Research /40 | Usefulness /40 | Structure /20 | Total /100 | Deduction and next work |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `crops/carob.md` | 9/9/14/5/9/14/9/5/10/9 | 37.0 | 37.0 | 19.0 | 93.0 | -3.0 Research (empirical pollinator ratios & regional cultivar sugar/gum tables), -3.0 Usefulness (awaiting multi-site orchard field reports), -1.0 Structure |
| `procedures/establish-carob.md` | 9/9/14/5/8/14/9/5/10/9 | 37.0 | 36.0 | 19.0 | 92.0 | -3.0 Research (quantified male-to-female block ratio trials), -4.0 Usefulness (exact smallholder fertilization schedules & field logs open), -1.0 Structure |
| `procedures/harvest-carob.md` | 9/10/14/5/9/14/9/5/10/9 | 38.0 | 37.0 | 19.0 | 94.0 | -2.0 Research (home carob pulp roasting temp/time profiles & organic *Myelois* controls), -3.0 Usefulness (no field report attached yet), -1.0 Structure |
| `sources/carob-research.md` | 9/9/14/5/8/13/9/5/10/10 | 37.0 | 35.0 | 20.0 | 92.0 | -3.0 Research (pending cultivar chemistry & pest IPM field trials), -5.0 Usefulness (source index awaiting field logs) |

Validation note: `audit_crop.py persimmon-asian jujube olive carob` passed (`PASS`, exit code 0 across all 17 `w1-c6` documents); standalone `check_bundle.py` on the 17-file `w1-c6` slice passed (`PASS: 17 documents, 80 claims, 87 local references`), and whole-repo `check_bundle.py` flagged zero issues in `carob` (remaining repo-wide exit 1 failures belong solely to pre-existing/unrelated slugs). Field reports and smallholder fertilization/roasting trials remain pending.
