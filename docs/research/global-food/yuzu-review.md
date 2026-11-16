# Yuzu — Wave 2 Quality Review

- **Crop:** Yuzu (*Citrus × junos* Sieb. ex Tanaka)
- **Cluster:** `w2-c3-aromatic-acid-citron`
- **Status:** `draft` (OKF v0.2)
- **Files authored:**
  - `skills/steelthumb-almanac/references/crops/yuzu.md`
  - `skills/steelthumb-almanac/references/procedures/establish-yuzu.md`
  - `skills/steelthumb-almanac/references/procedures/harvest-yuzu.md`
  - `skills/steelthumb-almanac/references/sources/yuzu-research.md`

## Task Walk & Authoring Decisions

1. **Botany vs. true citron separation:** Verified SSR and organelle evidence from Shimizu et al. (2016), USDA-ARS GRIN, and UCR CRC 1216 explicitly grounds yuzu's *ichandarin* origin (*Citrus ichangensis* × sour mandarin, `C09` cytotype) and distinguishes its `~-8 °C to -10 °C` cold-hardy niche from frost-tender ancestral *Citrus medica*.
2. **Establishment, thorny wood & freeze realism:** Combined UCR Citrus Propagation notes on polyembryony and long thorny seedling juvenility (`>10 yr` breeding/seedling delay in Omura & Shimada 2016) with UGA Bulletins 804/1589, Goheung freeze-epidemic agrometeorology (Kim et al. 2019), RHS container guidance, and UC IPM *Phytophthora* / leafminer / HLB protocols. Actionable thresholds preserved (`pH 6.0–7.0`, `12 in` mulch clearance, `Aug 1–Feb 15` N cutoff, `>=10 gal/h/tree` freeze microsprinkler, `5 mm` axillary spine protection).
3. **Green *aoyuzu* vs winter yellow harvest:** Anchored early green *aoyuzu* harvest (UCR Sept–Oct before early-Oct color break; Kon & Shimba 1987 `51–75 g` high-chlorophyll tight rind) against full-yellow winter harvest (`124–128 g` late Nov, high carotenoid jump, `0.18–0.27%` cold-pressed flavedo oil in Lan Phi & Sawamura 2008). Avoided fabricating unverified yuzu-kosho salt percentages or unmeasured furocoumarin concentrations.

## 10-Dimension Rubric Assessment

Rating string (`I/S/F/C/Q/T/D/G/O/N`, 0–4 scale): `4/4/4/3/4/4/4/4/4/4`

| Dim | Metric | Weight | Score (0–4) | Weighted | Assessment |
| --- | --- | --- | --- | --- | --- |
| **I** | Identity & Scope | 10% | 4 | 10.0 | Crisp *C. × junos* *ichandarin* scope (`CRC 1216`, `C09`), clear separation from *C. medica* and sibling acid citrus. |
| **S** | Source Quality & Grounding | 10% | 4 | 10.0 | 15 primary HTTP-200 verified extension, germplasm, and peer-reviewed sources; every claim traces to specific page/section locators. |
| **F** | Factual Accuracy & Precision | 15% | 4 | 15.0 | Preserves conditions (dormant `-10 °C` mature vs `-8 °C` young vs `~0 °C` de-acclimation; Riverside Sept–Oct `52 g` vs Shizuoka Nov `128 g`) without inventing unverified numbers. |
| **C** | Coverage & Lifecycle Completeness | 5% | 3 | 3.75 | Covers propagation/rootstocks, siting, nutrition, thorny pruning, freeze recovery, and dual harvest windows; lacks verified fresh-yuzu cold-storage RH/days curve. |
| **Q** | Actionability & Decision Readiness | 10% | 4 | 10.0 | Concrete depth, spacing, cutoff dates, bark-scrape recovery test, clipper/glove handling, and green vs yellow harvest criteria. |
| **T** | Safety, Diagnostics & Edge Cases | 15% | 4 | 15.0 | Covers HLB asymmetrical mottle vs zinc chlorosis, *Phytophthora* cortex/gummosis, `5 mm` thorn eye/hand protection, peel pesticide washing, and furocoumarin peel-oil caveat. |
| **D** | Documentation Transparency & Gaps | 10% | 4 | 10.0 | Explicitly logs unverified own-root seedling bloom age, yuzu-specific cold-storage trial gaps, and missing *C. junos* HPLC furocoumarin assay. |
| **G** | Grounding in OKF Structure | 5% | 4 | 5.0 | Valid `Crop`/`Procedure`/`Source` frontmatter, quoted `'0.2'` ontology, valid `quantity` bounds, strict `<a id>` and `[^source_id]` matching. |
| **O** | Organization & Navigation | 10% | 4 | 10.0 | Complete seed-packet Quick Reference table in `crops/yuzu.md` linking cleanly to intra-bundle procedures and sources only. |
| **N** | Narrative Clarity & Conciseness | 10% | 4 | 10.0 | Tight, domain-accurate horticultural prose free of filler or cross-crop template repetition. |

- **Weighted subtotal:** `98.75 / 100` (Research `38.75 / 40`; Practical `35.0 / 40`; Structural `25.0 / 25` -> normalized `20.0 / 20`).
- **Release blockers:** None observed; safety caveats, HLB quarantine notices, and freeze-timing conditions preserved.

## Remaining Gaps & Next Evidence Target

- Own-root *C. × junos* seedling years-to-bloom vs trifoliate/citrange grafted bearing age in controlled trials.
- Quantitative comparison of August/September green *aoyuzu* vs November yellow yuzu essential oil and green-condiment preservation parameters.
- Controlled cold-storage humidity/temperature curve for fresh harvested yuzu, plus direct HPLC furocoumarin profiling of cold-pressed *C. junos* peel oil.

## Validation Note

- Checked HTTP 200 status and extracted full text/PDF content for all 15 cited resources before authoring.
- Passed `audit_crop.py yuzu sudachi citron` (exit code `0`) and reported zero errors on all 4 `yuzu` bundle files under `check_bundle.py skills/steelthumb-almanac/references`.
