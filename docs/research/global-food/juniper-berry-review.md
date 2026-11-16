# Crop Review — Common Juniper (*Juniperus communis*)

- **Slug:** `juniper-berry`
- **Cluster:** `w2-c9-aperitif-botanicals` (Wave 2)
- **Group:** `herb-spice-flower`
- **Status:** `draft` (OKF v0.2 complete; awaiting cluster-wide audit)

## Authoring walk

Twelve verified primary, extension, pharmacopeial, and peer-reviewed sources were inspected (`USDA GRIN-Global`, `NC State Extension` for both *J. communis* and *J. sabina*, `RHS`, `USDA-FS FEIS`, `Penn State Extension`, `UMN Extension`, `EMA/HMPC/241320/2021` Monograph and `EMA/HMPC/241319/2021` Assessment Report, `21 CFR 182.20`, and PMC reviews `PMC8952110` and `PMC11676215`). No commercial orchard production manual with age-indexed shrub yields was found in open-access extension holdings, so the bundle focuses cleanly on botanical verification, dioecious pollination, sharp-drainage siting, pathology diagnostics, 2–3 year selective berry harvest, toxic *J. sabina* exclusion, and reconciled EMA/FDA safety boundaries.

### Bundle files authored
- Crop hub: [juniper-berry.md](file:///home/gibson/orca/steelthumb-almanac/skills/steelthumb-almanac/references/crops/juniper-berry.md)
- Establishment procedure: [establish-juniper-berry.md](file:///home/gibson/orca/steelthumb-almanac/skills/steelthumb-almanac/references/procedures/establish-juniper-berry.md)
- Harvest & curing procedure: [harvest-juniper-berry.md](file:///home/gibson/orca/steelthumb-almanac/skills/steelthumb-almanac/references/procedures/harvest-juniper-berry.md)
- Source synthesis & gaps: [juniper-berry-research.md](file:///home/gibson/orca/steelthumb-almanac/skills/steelthumb-almanac/references/sources/juniper-berry-research.md)

## Ten-dimension rubric evaluation

| Code | Dimension | Weight | Score (0–4) | Weighted | Rationale |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **I** | Identity & Taxonomy | 10% | 4 | 10.00 | GRIN taxonomic hierarchy, Cupressaceae section *Juniperus* vs *Sabina*, dioecy, and galbulus cone morphology verified. |
| **S** | Site, Soil & Climate | 10% | 4 | 10.00 | Full-sun / semi-shade tolerance, pH range (`<6.0` to `>8.0`), mandatory drainage, and `<Zone 6` heat limit documented. |
| **F** | Fertility, Propagation & Planting | 15% | 3 | 11.25 | Vegetative nursery preference over double-dormant seed, male-female pairing, and spacing documented; cultivar orchard fertilization rates absent. |
| **C** | Cultivars & Varieties | 5% | 3 | 3.75 | Representative upright, columnar (`'Compressa'`, `'Hibernica'`), and alpine/prostrate forms noted; culinary berry-yield trials across clones lacking. |
| **Q** | Quantities & Units | 10% | 4 | 10.00 | `2–3 yr` cone maturation, `2.5–4 m` mature spread, `2.0–2.5 g` tea single dose (`2.5–10 g/d`), `>=10 mL/kg` Ph. Eur. oil, and `2-wk` cap structured cleanly. |
| **T** | Harvest, Postharvest & Culinary/Use | 15% | 4 | 15.00 | Selective Year 2–3 dark blue-black picking leaving Year-1 green cohorts, cool shade drying, whole-berry storage, and point-of-use crushing covered. |
| **D** | Diagnostics, Pests & Diseases | 10% | 4 | 10.00 | Differential checks separating *Kabatina*, *Phomopsis*, *Cercospora*, *Phytophthora* root rot, and spring *Gymnosporangium* orange rust horns. |
| **G** | Explicit Gaps & Conflicts | 5% | 4 | 5.00 | Preserves Schilcher & Heil (1994) vs older nephritis/thujone warnings alongside gaps in orchard yield and controlled drying curves. |
| **O** | OKF v0.2 Conformance | 10% | 4 | 10.00 | Quoted strings, `ontology_version: '0.2'`, `applies_to` link, unique anchors, valid quantities, and complete footnotes throughout. |
| **N** | Non-trivial Safety & Lookalikes | 10% | 4 | 10.00 | Clear exclusion of abortifacient/toxic *Juniperus sabina* (opposite scale leaves, `5–8 mm` dark cones) plus EMA pregnancy/renal/age exclusions. |

**Rubric rating:** `4/4/3/3/4/4/4/4/4/4` (`I=4, S=4, F=3, C=3, Q=4, T=4, D=4, G=4, O=4, N=4`) — **Total: 95.00 / 100**

## Remaining gaps for future iterations

1. **Multi-year commercial shrub yield & clone selection (`F/C`):** Almost all market juniper cones come from wild stands; future work should seek European forestry/agroforestry trials measuring annual cone yield (`kg/shrub`) across female clones.
2. **Double-dormancy seed-pretreatment tables & drying optimization (`F/T`):** Quantified cold/warm stratification durations and kiln-drying curves preserving `alpha-pinene`/`myrcene` vs. mold control remain to be documented from forestry nursery manuals.

## Validation note

- Verified HTTP 200 status and inspected full text/PDF contents for all 12 cited URLs (`USDA GRIN-Global`, `NC State Extension` *J. communis* and *J. sabina*, `RHS`, `USDA-FS FEIS`, `Penn State Extension`, `UMN Extension`, `EMA/HMPC/241320/2021`, `EMA/HMPC/241319/2021`, `21 CFR 182.20`, `PMC8952110`, and `PMC11676215`).
- `python3 /home/gibson/.gemini/antigravity-cli/brain/29768381-aaf2-4d33-92d4-e38c67af8047/scratch/audit_crop.py angelica juniper-berry wormwood yellow-gentian` — `PASS` (`4` crop collections, `16` cached concepts checked).
- `python3 .agents/skills/build-crop-knowledge/scripts/check_bundle.py skills/steelthumb-almanac/references` — `PASS` (`2343` documents, `7654` claims, `14534` local references; structural checks only).
