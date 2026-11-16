# Sudachi — Wave 2 Quality Review

- **Crop:** Sudachi (*Citrus × sudachi* hort. ex Shirai)
- **Cluster:** `w2-c3-aromatic-acid-citron`
- **Status:** `draft` (OKF v0.2)
- **Files authored:**
  - `skills/steelthumb-almanac/references/crops/sudachi.md`
  - `skills/steelthumb-almanac/references/procedures/establish-sudachi.md`
  - `skills/steelthumb-almanac/references/procedures/harvest-sudachi.md`
  - `skills/steelthumb-almanac/references/sources/sudachi-research.md`

## Task Walk & Authoring Decisions

1. **Origin & Taxonomic Precision:** Preserved the genuine tension between traditional *ichandarin* (*C. ichangensis* × mandarin) attribution (UCR CRC 3471), GRIN's *C. × junos* × *C. maxima* note, and Shimizu et al. (2016)'s `C18` (Koji cytotype) / `Cluster III` placement—distinguishing sudachi's yuzu/*ichangensis* hybrid pool from ancestral *Citrus medica*.
2. **Stature & Disease Profile:** Captured UCR's 26-year height benchmark (`~8 ft` on Carrizo/C-35), W. P. Bitters' observations on citrus canker, gummosis, and root borer resistance, `5 mm` axillary spines inside dense interior branching, and persistent winter "mummy" fruit clinging. Kept *C. × sudachi*-specific lethal freeze temperatures marked as an unverified evidence gap rather than copying yuzu's `-10 °C` value directly.
3. **Green-Only Window & MA Storage Specificity:** Anchored the critical contrast against yuzu—sudachi **must** be picked immature green (mid-Aug to early Oct in Tokushima; before Sept color break at Riverside) because yellowing loses characteristic fragrance and drops juice quality—plus Kitagawa et al. (1982)'s exact `2–4 day` `23–28 °C` curing (`3.6–7.1%` weight loss) -> `0.02–0.03 mm` LDPE seal -> `1–2 °C` storage (`4–6 months`) and CO2-injury failure mode on `0.06–0.08 mm` film.

## 10-Dimension Rubric Assessment

Rating string (`I/S/F/C/Q/T/D/G/O/N`, 0–4 scale): `4/4/4/3/4/4/4/4/4/4`

| Dim | Metric | Weight | Score (0–4) | Weighted | Assessment |
| --- | --- | --- | --- | --- | --- |
| **I** | Identity & Scope | 10% | 4 | 10.0 | Clear *C. × sudachi* identity (`CRC 3471`, `C18` cytotype), contrasted sharply against yuzu and true citron. |
| **S** | Source Quality & Grounding | 10% | 4 | 10.0 | 13 primary HTTP-200 verified sources including J-STAGE storage/ethanol trials, UCR 5-yr evaluation table, and Shimizu genomics. |
| **F** | Factual Accuracy & Precision | 15% | 4 | 15.0 | Preserves conditions (UCR 27.2 g Sept–Oct green picks, 34.4% juice, 5% acid; Kitagawa LDPE gauge & curing weight-loss tolerances); avoids extrapolating yuzu `-10 °C` hardiness as tested on sudachi. |
| **C** | Coverage & Lifecycle Completeness | 5% | 3 | 3.75 | Full coverage from certified stock, compact `6–10 ft` spacing, thorny canopy/mummy pruning, green pick window, and 4–6 mo LDPE cold storage; lacks tested cultivar-level freeze curves. |
| **Q** | Actionability & Decision Readiness | 10% | 4 | 10.0 | Clear decision rules for green-before-color-break picking, curing weight-loss check, film gauge selection (`0.02–0.03` vs `0.06–0.08 mm`), and clipping past `5 mm` spines. |
| **T** | Safety, Diagnostics & Edge Cases | 15% | 4 | 15.0 | Documents `5 mm` spine eye/hand care, mummy cleanup, HLB asymmetrical mottle vs zinc chlorosis, *Phytophthora* crown hygiene, residue washing, and cold-pressed oil phototoxicity gap. |
| **D** | Documentation Transparency & Gaps | 10% | 4 | 10.0 | Explicitly flags missing *C. × sudachi* freeze-threshold trial, longitudinal August-vs-September harvest curves, and unassayed furocoumarin levels. |
| **G** | Grounding in OKF Structure | 5% | 4 | 5.0 | Valid `Crop`/`Procedure`/`Source` OKF v0.2 YAML, `applies_to` under `steelthumb.relations`, valid `quantity` bounds, matching anchors and footnotes. |
| **O** | Organization & Navigation | 10% | 4 | 10.0 | Quick reference seed-packet table covers all domains and links cleanly within `references/`. |
| **N** | Narrative Clarity & Conciseness | 10% | 4 | 10.0 | Distinct operational focus on green harvest & postharvest MA film storage without filler. |

- **Weighted score:** `98.75 / 100` (Research `38.75 / 40`; Practical `35.0 / 40`; Structural `25.0 / 25` -> normalized `20.0 / 20` on 20-pt scale).
- **Release blockers:** None; all quarantine, storage injury, and thorny handling cautions preserved.

## Remaining Gaps & Next Evidence Target

- Side-by-side dormant & budbreak freeze-threshold assays (`°C`) measured specifically on *Citrus × sudachi* scions vs *C. × junos*.
- Longitudinal Tokushima Brix/citric-acid/volatile monitoring comparing mid-August vs mid-September picks for balancing juice yield (`34%+`) and green shelf life.
- Quantitative HPLC linear furocoumarin profiling of cold-pressed *C. × sudachi* flavedo oil.

## Validation Note

- All 13 cited URLs returned HTTP 200 and full readable text/PDF extractions prior to authoring.
- Passed `audit_crop.py yuzu sudachi citron` (exit code `0`) and reported zero errors on all 4 `sudachi` bundle files under `check_bundle.py skills/steelthumb-almanac/references`.
