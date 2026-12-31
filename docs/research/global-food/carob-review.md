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

## Cyprus landrace identity — 2026-12-31

Previous turn was progress, confirmed by committed/pushed Sudanese trial guide 6f91e71 and a clean starting worktree. Inspected a Cyprus-led primary paper to address the named Cyprus anchor without assuming that broader Mediterranean descriptions settle local identity. Added a guide and source record, three qualitative claims and crop navigation. No new cultivar profile or synonym merge inferred from a shared landrace grouping.

Read original author/date information, introduction, methods and genetic-diversity discussion. Publication is January 2021 despite the 2020 volume/DOI identifier. No numerical table/figure claim adopted. The authors' account of disagreement with an earlier paper remains secondhand, explicitly not independently verified. Marker-resolution limitations are retained. This pass does not endorse or re-audit the older collection's compound cultivation, nutrition or safety claims; those remain a separate citation-review task.

| Concept | Type | I/S/F/C/Q/T/D/G/O/N (0–4) | Total /100 | Deductions and next evidence |
| --- | --- | --- | --- | --- |
| [Landrace guide](../../../skills/steelthumb-almanac/references/guides/carob-cyprus-landrace-identity.md) | Guide | 3/3/4/4/3/3/3/4/4/4 | 86.25 | Local naming and marker limitations explicit; cross-study resolution and actual nursery identity unresolved |
| [Source inspection](../../../skills/steelthumb-almanac/references/sources/carob-cyprus-landrace-research.md) | Source | 4/3/4/4/4/4/4/4/4/4 | 97.5 | Primary discussion inspected with full credit; comparison paper and source-stock tracing still needed |

These new rows use the rubric's 0–4 dimensions; older review rows above display weighted component points and are retained as historical assessments, not recomputed approval. Crop change is navigation only; its earlier factual claims were not rescored.

Task walk: retain supplier spelling/locality/graft status, request mother-tree provenance and actual observed performance, avoid inferring genetic identity from a name, and obtain site-specific pollination/establishment inputs. Poor bearing requires stage-specific observation and local diagnosis, not a label-based assumption. All three added statements and anchors checked. No blocker for this bounded identity guide. No field outcome or global coverage closure claimed.

Validation PASS: repository and standalone-copy structural checks (2713 documents, 8905 claims, 16526 local references), regenerated index (2712 concepts), inventory (497 candidates, 485 linked profiles, 22 system queues), and `git diff --check`. Full specification conformance, nursery identity verification, field efficacy and worldwide completeness remain unproven.

## Drying and storage fidelity correction — 2026-12-31

Previous turn was progress: Cyprus identity guide committed/pushed as 0d70e98, with a clean starting worktree. This pass audits an existing consequential claim rather than adding breadth. PMC challenged browser access, so opened the original Benković et al. journal PDF through Hrčak. Read Introduction and Drying experiment, printed pages 433–434. No table or figure value adopted.

The article's introductory processing moisture was previously promoted to a universal home-storage endpoint, a rapid-mold cutoff and a household oven schedule. Corrected the harvest claim to descriptive background, specified the unresolved percentage basis, removed the safe-storage quantity from the crop hub and repaired card/body/source-summary references. Kept the original claim anchor so incoming links still resolve to the correction. No microbiological storage validation or new field outcome inferred. Remaining compound crop/harvest claims need their own citation audit.

| Reviewed scope | I/S/F/C/Q/T/D/G/O/N (0–4) | Total /100 | Result and remaining work |
| --- | --- | --- | --- |
| Corrected drying subsection only | 3/3/4/4/3/2/3/4/4/4 | 82.5 | Source scope repaired; executable home drying/storage still blocked pending validated method and measurement basis |
| Source correction record only | 4/3/4/4/4/4/4/4/4/4 | 97.5 | Original prose inspected; wider source catalog not reverified |

These are scoped correction assessments, not reapproval of the entire older crop or harvest collection. A reader can identify why the previous numerical guarantee is invalid but cannot complete a validated storage route from the present evidence. Crop card now exposes that gap. Next evidence must cover pod form, equipment, measured endpoint, packaging and conditions. Global goal remains active.

Validation PASS: repository and standalone-copy structural checks (2713 documents, 8905 claims, 16528 local references), index (2712 concepts), inventory (497 candidates, 485 linked profiles, 22 system queues), and `git diff --check`. Final frontmatter formatting was minimized and parsed metadata equality asserted. Checked removal of the obsolete safe-storage cutoff in all three affected bundle pages. Full specification conformance, microbiological storage validation and wider collection citation fidelity remain unproven.

## Orchard layout fidelity correction — 2026-12-31

Previous turn was progress: storage correction committed/pushed as 615675a and starting worktree clean. Opened World Agroforestry's original species PDF, Tree Management page 5. The density/layout equivalence problem exists in the source, so it is disclosed rather than silently replaced with a new agronomic optimum. Grid arithmetic checked: 10,000/(9×9) rounds to 123 and 10,000/(7×8) to 179 trees/ha, excluding access/boundary losses.

Separated transplant handling from source layout discussion. Removed the transplant claim's misleading scalar 7–9 m quantity, added explicit historical regional applicability, and corrected the crop claim, card, body and source summary. The density quantity now has a basis warning about the source's inconsistent conversion. No table or image data adopted and no replacement optimum inferred.

| Reviewed scope | I/S/F/C/Q/T/D/G/O/N (0–4) | Total /100 | Result and next evidence |
| --- | --- | --- | --- |
| Transplant/layout subsection | 3/3/4/4/3/2/3/4/4/4 | 82.5 | Source mismatch explicit; local two-dimensional layout remains required before planting |
| Source correction note | 4/3/4/4/4/4/4/4/4/4 | 97.5 | Original prose inspected; underlying spacing trials and local design unresolved |

These scoped ratings do not reapprove the other compound claims in the older collection. Reader task: select locally appropriate row and within-row distances, reserve access/pollinizer space, calculate usable-area count and record both dimensions. Numerical equivalence alone cannot establish horticultural suitability. Full collection fidelity and global research remain unfinished; no field outcome invented.

Validation PASS: repository and standalone-copy structural checks (2713 documents, 8905 claims, 16532 local references), index (2712 concepts), inventory (497 candidates, 485 linked profiles, 22 system queues), grid calculations and `git diff --check`. Full specification conformance, locally suitable spacing and field efficacy remain unproven.
