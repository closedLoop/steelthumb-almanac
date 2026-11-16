# Jujube Knowledge Review

Task walk: authored [jujube.md](../../../skills/steelthumb-almanac/references/crops/jujube.md) covering *Ziziphus jujuba* late leaf-out frost escape, soil pH 5.0-8.5 drought resilience, multi-cultivar pollination pairing (`Zaocuiwang` pollen sterility and `Sugar Cane` cross-pollination), four-shoot `"one cut stops, two cuts sprout"` physiology, *Z. spinosa* sucker and thorn hazards, and fresh crisp vs. dried red-date divergence; linked [establish-jujube.md](../../../skills/steelthumb-almanac/references/procedures/establish-jujube.md) (Zone 7+ cultivar gating, pollinizers, *Z. spinosa* stratification and bark/whip grafting, staking, sucker control, `"two cuts"` training) and [harvest-jujube.md](../../../skills/steelthumb-almanac/references/procedures/harvest-jujube.md) (staggered crisp creamy-to-mahogany picks, 40 F storage, semiarid tree-cure vs. humid-climate indoor drying, rain-cracking scouts, sharp-pit labeling); documented 8 inspected sources in [jujube-research.md](../../../skills/steelthumb-almanac/references/sources/jujube-research.md).

## Rubric Assessment

Dimensions follow `RUBRIC.md`: `I/S/F/C` (Research `/40`), `Q/T/D/G` (Usefulness `/40`), `O/N` (Structure `/20`).

| Entity | Ratings | Research /40 | Usefulness /40 | Structure /20 | Total /100 | Deduction and next work |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `crops/jujube.md` | 9/9/14/5/8/14/9/5/10/9 | 37.0 | 36.0 | 19.0 | 92.0 | -3.0 Research (orchard spacing matrices & chill minima across climates), -4.0 Usefulness (no field report attached; spacing quantity left open), -1.0 Structure |
| `procedures/establish-jujube.md` | 9/9/14/5/9/14/9/5/10/9 | 37.0 | 37.0 | 19.0 | 93.0 | -3.0 Research (verified spacing distance per training system), -3.0 Usefulness (awaiting multi-climate field reports), -1.0 Structure |
| `procedures/harvest-jujube.md` | 9/9/14/5/9/14/9/5/10/9 | 37.0 | 37.0 | 19.0 | 93.0 | -3.0 Research (verified dehydrator temperature/humidity targets for humid regions), -3.0 Usefulness (no field report attached yet), -1.0 Structure |
| `sources/jujube-research.md` | 9/9/14/5/8/13/9/5/10/10 | 37.0 | 35.0 | 20.0 | 92.0 | -3.0 Research (pending eastern humid-climate spacing & dehydrator trials), -5.0 Usefulness (source-only index awaiting field logs) |

Validation note: `audit_crop.py persimmon-asian jujube olive carob` passed (`PASS`, exit code 0 across all 17 `w1-c6` documents); standalone `check_bundle.py` on the 17-file `w1-c6` slice passed (`PASS: 17 documents, 80 claims, 87 local references`), and whole-repo `check_bundle.py` flagged zero issues in `jujube` (remaining repo-wide exit 1 failures belong solely to pre-existing/unrelated slugs). Field reports and humid-region dehydrator calibration remain pending.
