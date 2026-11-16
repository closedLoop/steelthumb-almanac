# Garlic Mustard (`garlic-mustard`) Review

Narrative review of the OKF v0.2 collection (`crops/garlic-mustard.md`, `procedures/manage-and-contain-garlic-mustard.md`, `procedures/harvest-garlic-mustard.md`, and `sources/garlic-mustard-research.md`).

## Walkthrough

- **Identity & North American Invasive Biosecurity (`I`, `S`):** Correctly profiles *Alliaria petiolata* (Brassicaceae) as a shade-tolerant Eurasian biennial (`0.5–1.0 m` year-2 bolting, `20–70 mm` siliques, `5–10 yr` seedbank), placing an unambiguous biosecurity and statutory warning at the top: **never sow or transplant outdoors in North America**, preserving European native-range pollinator contrast (`rhs.org.uk`) strictly in scope and rejecting NC State's contradictory auto-populated "division" boilerplate via Penn State seed-only verification.
- **Containment vs Foraging Procedures (`F`, `C`, `Q`, `T`):** Replaces conventional garden sowing with containment stewardship: `6–8 wk` moist-spring pull window with kinked S-taproot verification against native toothworts, wild ginger, violets, sweet cicely, and creeping Charlie; hard summer cutoff once pods dry and shatter; mandatory double-bagging/solarizing with zero composting (`MN` landfill ban noted); plus stage-selective culinary use (mild pre-bolt rosettes/buds vs bitter post-flower tops vs horseradish-pungent early spring/autumn roots).
- **Food Chemistry & Gaps (`D`, `G`, `O`, `N`):** Explains glucosinolates (`sinigrin`, `glucotropaeolin`) and enzymatic hydrogen cyanide (`HCN`) release in cut/chewed tissues alongside chopping-airing and cooking mitigation (`NatGeo / Cipollini`) and herbicide-spray safety checks (`VT`). Documents direct HCN degradation assay access (`PubMed 203`) and county-by-county statute details as open gaps.

## 10-Dimension Rubric Score

Ratings (`I/S/F/C/Q/T/D/G/O/N`): `4/4/4/4/4/4/4/3/4/4`

| Group | Dimension | Weight | Rating (0–4) | Weighted | Rationale |
| --- | --- | --- | --- | --- | --- |
| Coverage (40) | **I** Identity & Context | 10 | 4 | 10.0 | Crisp taxonomy, biennial rosette-to-silique phenology, and strong North American legal/ecological invasive alert contrasting UK native equilibrium. |
| Coverage (40) | **S** Scope & Cultivated Types | 10 | 4 | 10.0 | Clearly separates invaded foraging-containment stewardship from Eurasian native-range status and isolates pre-bolt vs post-bolt vs root culinary roles. |
| Coverage (40) | **F** Lifecycle & Procedures | 15 | 4 | 15.0 | Complete `6–8 wk` pre-shatter pull workflow, summer dry-pod cutoff, double-bag disposal, `5–10 yr` follow-up, and HCN-mitigating prep. |
| Coverage (40) | **C** Companion & Troubleshooting | 5 | 4 | 5.0 | Detailed lookalike table (`toothworts`, `wild ginger`, `violets`, `sweet cicely`, `creeping Charlie`), West Virginia white butterfly/mycorrhizal risk, and herbicide check. |
| Knowledge (40) | **Q** Quantity & Applicability | 10 | 4 | 10.0 | Bounded bolted height (`0.5–1.0 m`), seedbank (`5–10 yr`), depletion campaign (`5–10 yr`), `>=90%` removal target, and pod/seed counts explicitly cited. |
| Knowledge (40) | **T** Terminology & Atomicity | 15 | 4 | 15.0 | Clean split across biology/ID (`crops/`), biosecurity/containment (`manage-and-contain-`), harvest/HCN prep (`harvest-`), and ecological debate (`sources/`). |
| Knowledge (40) | **D** Traceability & Evidence | 10 | 4 | 10.0 | Every claim links cleanly to `<a id="..."></a>`, `sources[]`, footnotes, and HTTP 200 URLs; NC State boilerplate error & Blossey/Davis nuance explicitly reconciled. |
| Knowledge (40) | **G** Uncertainty & Gaps | 5 | 3 | 3.75 | Explicitly flags inaccessible primary HCN cooking assay (`PubMed 203`) and state/municipal disposal statute matrix for follow-up. |
| Corpus (20) | **O** Layout & Formatting | 10 | 4 | 10.0 | Full OKF v0.2 structure, warning callout, complete Quick Reference, zero outbound relative links inside bundle. |
| Corpus (20) | **N** Source Grounding & Diversity | 10 | 4 | 10.0 | 11 inspected HTTP 200 sources spanning USDA GRIN, USDA ARS, 6 university extensions (PSU, UMN, UIUC, VT, Cornell, NC State), NYISRI, RHS, and National Geographic. |
| **Total** | | **100** | | **98.75** | **Coverage: 40.0/40 \| Knowledge: 38.75/40 \| Corpus: 20.0/20** |

## Deductions & Next Work

- **Deductions (-1.25 pt on `G`):** Quantitative post-cooking residual HCN (`ppm`) curves could not be verified directly because the primary PubMed source returned HTTP 203; guidance therefore uses Cipollini's qualitative chopping/cooking rules reported in National Geographic.
- **Next Work:** Inspect an open-access full text measuring thermal HCN reduction in cooked *Alliaria petiolata* leaves and verify current state-by-state USDA PLANTS noxious disposal restrictions.

## Validation

- Verified with `audit_crop.py garlic-mustard` and standalone `check_bundle.py`.
