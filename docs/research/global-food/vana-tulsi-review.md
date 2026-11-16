# Vana Tulsi (`vana-tulsi`) Review

Narrative review of the OKF v0.2 collection (`crops/vana-tulsi.md`, `procedures/establish-vana-tulsi.md`, `procedures/harvest-and-overwinter-vana-tulsi.md`, and `sources/vana-tulsi-research.md`).

## Walkthrough

- **Identity & Botanical Context (`I`, `S`):** Clearly separates perennial woody *Ocimum gratissimum* L. (`1–3 m` tree/clove/African basil) from *O. tenuiflorum* (`../crops/holy-basil.md`) and annual `../crops/kapoor-temperate-tulsi.md` (*O. × africanum*). Captures both the regional `"ram tulsi"` common-name overlap flagged by ICRAF and NParks and Strictly Medicinal's warning against mislabeled lemon basil, plus chemotype warning (culinary eugenol lines at `8.89 mg/g` dry wt / `40–95%` oil fraction vs thymol/citral wild ecotypes).
- **Lifecycle, Establishment & Overwintering (`F`, `C`, `Q`, `T`):** Covers early light-dependent indoor seeding, `~7 d` water rooting of stem-tip cuttings, post-frost `40–90 cm` shrub spacing in well-drained compost-grit soil, restraint on early pinching (preserving Richo Cech's direct contrast with sweet basil), `136–195 d` late flowering phenology, `2–5 cuts/yr` tropical perennial harvests vs selective summer picking, and `>= 4 L` (`1 gal`) sunny indoor container overwintering.
- **Diagnostics, Sourcing & Gaps (`D`, `G`, `O`, `N`):** Documents Wilson Wong's sap-feeder/leaf-roller sanitation rules (`castile soap`, `neem oil`), warns against latent `5–10 d` *Peronospora belbahrii* entry on fall-potted plants, avoids citing uninspected paywalled APS/PubMed URLs (flagged cleanly as an open gap alongside exact Zone 8–9 freeze thresholds and soil pH fertility bounds).

## 10-Dimension Rubric Score

Ratings (`I/S/F/C/Q/T/D/G/O/N`): `4/4/4/4/4/4/4/3/4/3`

| Group | Dimension | Weight | Rating (0–4) | Weighted | Rationale |
| --- | --- | --- | --- | --- | --- |
| Coverage (40) | **I** Identity & Context | 10 | 4 | 10.0 | Crisp *O. gratissimum* separation from *O. tenuiflorum* and *O. × africanum*, Indian *"ram tulsi"* disambiguation, and eugenol chemistry. |
| Coverage (40) | **S** Scope & Cultivated Types | 10 | 4 | 10.0 | Distinguishes six species chemotypes (culinary eugenol vs thymol/citral) and seasonal temperate annual-container vs tropical perennial roles. |
| Coverage (40) | **F** Lifecycle & Procedures | 15 | 4 | 15.0 | Seed & `7 d` cutting propagation, `40–90 cm` spacing, pruning restraint, `2–5 cuts/yr` perennial harvesting, and sunny `4–12 L` winter care. |
| Coverage (40) | **C** Companion & Troubleshooting | 5 | 4 | 5.0 | Covers aphids/mealybugs/mites/leaf-rollers indoors, wet-feet avoidance, and `10 d` fall quarantine for latent downy mildew. |
| Knowledge (40) | **Q** Quantity & Applicability | 10 | 4 | 10.0 | Quantifies height (`1–3 m`), eugenol (`8.89 mg/g`), flowering (`136–195 d`), cutting rooting (`7 d`), spacing (`40–90 cm`), cuts (`2–5 cut/yr`), pot (`4–12 L`). |
| Knowledge (40) | **T** Terminology & Atomicity | 15 | 4 | 15.0 | Each procedural claim owns a non-overlapping phase; sweet-basil pinching contrast scoped explicitly in dossier rather than blended. |
| Knowledge (40) | **D** Traceability & Evidence | 10 | 4 | 10.0 | Every claim traces cleanly via `<a id="..."></a>`, `[^source_id]`, and verified HTTP 200 sources; anecdotes not overstated as cold-hardy guarantees. |
| Knowledge (40) | **G** Uncertainty & Gaps | 5 | 3 | 3.75 | Flags three concrete research gaps (sub-zero crown tolerance, species-specific soil pH/fertility curves, direct downy mildew assay access). |
| Corpus (20) | **O** Layout & Formatting | 10 | 4 | 10.0 | Compliant OKF v0.2 bundle files, complete Quick Reference, clean internal relative links. |
| Corpus (20) | **N** Source Grounding & Diversity | 10 | 3 | 7.5 | Strong mix (USDA GRIN, CIFOR-ICRAF PDF, NParks Gardenwise PDF, RHS, UT/UW/Rutgers extensions, Strictly Medicinal); slightly fewer open-access temperate university trials specific to *O. gratissimum* due to APS/PubMed access limits. |
| **Total** | | **100** | | **96.25** | **Coverage: 40.0/40 \| Knowledge: 38.75/40 \| Corpus: 17.5/20** |

## Deductions & Next Work

- **Deductions (-1.25 pt on `G`, -2.5 pt on `N`):** Formal *O. gratissimum* soil pH/NPK agronomy trials and direct primary *Peronospora belbahrii* resistance screenings were inaccessible behind HTTP 403/203 publisher walls; indoor overwintering cold minima rely primarily on grower horticultural accounts rather than replicated cold-chamber trials.
- **Next Work:** Inspect open-access *O. gratissimum* field fertility/soil-pH and downy-mildew susceptibility papers; add reciprocal cross-link from `kapoor-temperate-tulsi.md` Quick Reference/prose once both files pass audit.

## Validation

- Checked with `audit_crop.py vana-tulsi` and bundle validation (`check_bundle.py`).
