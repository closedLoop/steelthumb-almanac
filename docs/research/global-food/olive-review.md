# Olive Knowledge Review

Task walk: authored [olive.md](../../../skills/steelthumb-almanac/references/crops/olive.md) for *Olea europaea* covering winter chill induction (13-15 weeks in 5-15.5 C), alternate bearing, freeze bounds (<25 F injury, <15 F mortality), soil drainage vs. *Verticillium dahliae* and *Phytophthora* root rot, olive fruit fly, dry-summer olive knot pruning, and mandatory oleuropein debittering; linked three procedures—[establish-olive.md](../../../skills/steelthumb-almanac/references/procedures/establish-olive.md) (chill/cultivar pairing, old cotton/vegetable Verticillium screening, berm drainage, 30x30 ft spacing, dry-summer pruning), [harvest-olive.md](../../../skills/steelthumb-almanac/references/procedures/harvest-olive.md) (12-18 day bloom thinning, fruit fly trapping/sanitation, vascular-vs-crown-bark diagnostic check, squeeze-juice maturity sorting, 41-50 F fresh storage), and [cure-olive.md](../../../skills/steelthumb-almanac/references/procedures/cure-olive.md) (water, brine, dry-salt, and 100% NaOH lye debittering, PPE/metal bans, 70-90 F fermentation, >=240 F pressure-canning vs. botulism, 30-min boiled spoilage detox); logged 15 verified sources in [olive-research.md](../../../skills/steelthumb-almanac/references/sources/olive-research.md).

## Rubric Assessment

Dimensions follow `RUBRIC.md`: `I/S/F/C` (Research `/40`), `Q/T/D/G` (Usefulness `/40`), `O/N` (Structure `/20`).

| Entity | Ratings | Research /40 | Usefulness /40 | Structure /20 | Total /100 | Deduction and next work |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `crops/olive.md` | 9/10/14/5/9/14/9/5/10/9 | 38.0 | 37.0 | 19.0 | 94.0 | -2.0 Research (super-high-density hedgerow & named Verticillium-tolerant rootstock comparisons), -3.0 Usefulness (no field report attached yet), -1.0 Structure |
| `procedures/establish-olive.md` | 9/9/14/5/9/14/9/5/10/9 | 37.0 | 37.0 | 19.0 | 93.0 | -3.0 Research (SHD trellis spacing & named Verticillium-resistant rootstocks), -3.0 Usefulness (awaiting multi-site cold/drainage field reports), -1.0 Structure |
| `procedures/harvest-olive.md` | 9/9/14/5/9/14/9/5/10/9 | 37.0 | 37.0 | 19.0 | 93.0 | -3.0 Research (home-scale manual thinning timing & organic spinosad fruit-fly thresholds), -3.0 Usefulness (awaiting harvest/oil-yield field logs), -1.0 Structure |
| `procedures/cure-olive.md` | 10/10/15/5/9/14/9/5/10/9 | 40.0 | 37.0 | 19.0 | 96.0 | -3.0 Usefulness (home batch fermentation pH verification logs unattached yet), -1.0 Structure (add reference brining table if needed) |
| `sources/olive-research.md` | 9/10/14/5/8/13/9/5/10/10 | 38.0 | 35.0 | 20.0 | 93.0 | -2.0 Research (SHD orchard and small-scale oil milling literature), -5.0 Usefulness (summary index; awaiting field logs) |

Validation note: `audit_crop.py persimmon-asian jujube olive carob` passed (`PASS`, exit code 0 across all 17 `w1-c6` documents); standalone `check_bundle.py` on the 17-file `w1-c6` slice passed (`PASS: 17 documents, 80 claims, 87 local references`), and whole-repo `check_bundle.py` flagged zero issues in `olive` (remaining repo-wide exit 1 failures belong solely to pre-existing/unrelated slugs). Field reports, SHD hedgerow spacing, and named Verticillium-tolerant rootstock comparisons remain pending.
