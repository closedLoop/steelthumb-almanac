# Asian Persimmon Knowledge Review

Task walk: authored [persimmon-asian.md](../../../skills/steelthumb-almanac/references/crops/persimmon-asian.md) as the *Diospyros kaki* hub, separating crisp-eating PCNA (`Fuyu`, `Jiro`) and soft-cured PCA (`Hachiya`, `Tanenashi`, `Saijo`) plus PVNA/PVA pollination classes, regional rootstock tradeoffs (*D. virginiana* vs. *D. kaki* vs. *D. lotus*), and winter-only pruning; linked [establish-persimmon-asian.md](../../../skills/steelthumb-almanac/references/procedures/establish-persimmon-asian.md) (rootstocks, `Gailey` 1:8 pollination rule, open-center wide scaffolds at 12-18 in, 4-6 in nurse twigs, sucker and irrigation control) and [harvest-persimmon-asian.md](../../../skills/steelthumb-almanac/references/procedures/harvest-persimmon-asian.md) (fruit thinning and limb propping, calyx-clip harvest, crisp PCNA storage vs. 24-48 hr freezing/CO2/ethanol/drying curing for PCA, calyx pest vs. sunburn diagnostics); summarized 12 verified sources in [persimmon-asian-research.md](../../../skills/steelthumb-almanac/references/sources/persimmon-asian-research.md).

## Rubric Assessment

Dimensions follow `RUBRIC.md`: `I/S/F/C` (Research `/40`), `Q/T/D/G` (Usefulness `/40`), `O/N` (Structure `/20`).

| Entity | Ratings | Research /40 | Usefulness /40 | Structure /20 | Total /100 | Deduction and next work |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `crops/persimmon-asian.md` | 9/9/14/5/9/14/9/5/10/9 | 37.0 | 37.0 | 19.0 | 93.0 | -3.0 Research (pending clinical phytobezoar & cultivar chill/heat trials), -3.0 Usefulness (missing verified numeric thinning spacing & field validation), -1.0 Structure (add cultivar sub-cards if expanding PCNA/PCA matrices) |
| `procedures/establish-persimmon-asian.md` | 9/9/14/5/9/14/9/5/10/9 | 37.0 | 37.0 | 19.0 | 93.0 | -3.0 Research (fertilizer rate tables across soil types), -3.0 Usefulness (no field report attached yet), -1.0 Structure |
| `procedures/harvest-persimmon-asian.md` | 9/9/14/5/8/14/9/5/10/9 | 37.0 | 36.0 | 19.0 | 92.0 | -3.0 Research (exact CO2/ethanol dosing & chamber duration), -4.0 Usefulness (numeric post-drop fruit spacing per shoot left open; no field report), -1.0 Structure |
| `sources/persimmon-asian-research.md` | 9/9/14/5/8/13/9/5/10/10 | 37.0 | 35.0 | 20.0 | 92.0 | -3.0 Research (food-science curing & phytobezoar papers to fetch), -5.0 Usefulness (summary-only source hub; awaiting field reports) |

Validation note: `audit_crop.py persimmon-asian jujube olive carob` passed (`PASS`, exit code 0 across all 17 `w1-c6` documents); standalone `check_bundle.py` on the 17-file `w1-c6` slice passed (`PASS: 17 documents, 80 claims, 87 local references`), and whole-repo `check_bundle.py` flagged zero issues in `persimmon-asian` (remaining repo-wide exit 1 failures belong solely to pre-existing/unrelated slugs). Field reports and regional calibration remain pending.
