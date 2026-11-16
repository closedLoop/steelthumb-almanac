# Crop Review — Yellow Gentian (*Gentiana lutea*)

- **Slug:** `yellow-gentian`
- **Cluster:** `w2-c9-aperitif-botanicals` (Wave 2)
- **Group:** `herb-spice-flower`
- **Status:** `draft` (OKF v0.2 complete; awaiting cluster-wide audit)

## Authoring walk

Eleven verified primary, peer-reviewed, extension, and regulatory sources were inspected (`USDA GRIN-Global`, `RHS`, `Radanović et al. 2013`, `IADK Gentiana Cultivation Guide`, `PMC7210811`, `PMC4106047`, `Sobral et al. 2015 PLOS ONE`, `EMA/HMPC/607861/2017` Monograph, `EMA/HMPC/607863/2017` Assessment Report, `NC State Veratrum` diagnostic sheet, and `US 21 CFR 172.510`). Combining Balkan nursery/field trials (`Radanović`, `IADK`), dormancy ecology (`PMC7210811`), European Habitats Directive Annex V treaty verification (`Sobral et al.`), and EMA toxicity/processing assessment resolves major real-world pitfalls: direct-seeding failure, 1-year frost heaving, misstated soil pH, false CITES attribution, fermented vs. Ph. Eur. drying, and lethal *Veratrum album* pre-bloom confusion.

### Bundle files authored
- Crop hub: [yellow-gentian.md](file:///home/gibson/orca/steelthumb-almanac/skills/steelthumb-almanac/references/crops/yellow-gentian.md)
- Establishment & nursery procedure: [establish-yellow-gentian.md](file:///home/gibson/orca/steelthumb-almanac/skills/steelthumb-almanac/references/procedures/establish-yellow-gentian.md)
- Harvest & curing procedure: [harvest-yellow-gentian.md](file:///home/gibson/orca/steelthumb-almanac/skills/steelthumb-almanac/references/procedures/harvest-yellow-gentian.md)
- Source synthesis & gaps: [yellow-gentian-research.md](file:///home/gibson/orca/steelthumb-almanac/skills/steelthumb-almanac/references/sources/yellow-gentian-research.md)

## Ten-dimension rubric evaluation

| Code | Dimension | Weight | Score (0–4) | Weighted | Rationale |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **I** | Identity & Taxonomy | 10% | 4 | 10.00 | GRIN taxonomy, Gentianaceae morphology, 3–4 yr rosette phase, hollow stems, and `5–7` arcuate-veined opposite leaves verified. |
| **S** | Site, Soil & Climate | 10% | 4 | 10.00 | Mountain elevation (`800–2,500 m`, `>1,100 m` amarogentin edge), deep permeability, and calcareous/siliceous vs `pH <=6.5–6.7` cambisol soil nuance covered. |
| **F** | Fertility, Propagation & Planting | 15% | 4 | 15.00 | Cold stratification (`>=60–90 d` `1–2 °C`), `30%` hollow seed math, 2-yr outdoor winter nursery standard, `50–70 × 20 cm` layout, weeding (`3–5×/yr`), and Year-1 irrigation fully parameterized. |
| **C** | Cultivars & Varieties | 5% | 3 | 3.75 | Altitude chemotype and regional provenance differences documented; formal agricultural cultivar registry tables absent in open-access holdings. |
| **Q** | Quantities & Units | 10% | 4 | 10.00 | `5–7+ yr` harvest age, `60–90 d` stratification, `2 yr` crown age (`4.9 g`, `1.2 cm` collar), `20 cm` in-row spacing, `50–60 °C` drying, `24–40 t/ha` fresh / `5–8 t/ha` dry yield, and `0.6–6 g/d` EMA cap structured cleanly. |
| **T** | Harvest, Postharvest & Culinary/Use | 15% | 4 | 15.00 | Spring pharma vs autumn liqueur dig windows, rapid `50–60 °C` unfermented ring-drying vs regional fermented liquor styles, and hygroscopic sealing captured. |
| **D** | Diagnostics, Pests & Diseases | 10% | 3 | 7.50 | Concrete checks for `1-yr` frost heaving, `>30 °C` heat/Year-1 drought dieback, weed shading, and `30%` hollow seeds; dedicated foliar fungal pathogen guide remains open. |
| **G** | Explicit Gaps & Conflicts | 5% | 4 | 5.00 | Preserves soil pH debate, `GA3` off-type caution, non-CITES / EU Annex V distinction, fermented vs `Ph. Eur.` drying, and missing IPM/cultivar registries. |
| **O** | OKF v0.2 Conformance | 10% | 4 | 10.00 | Valid claim kinds, quoted scalars, `ontology_version: '0.2'`, `applies_to` links, matching anchors, valid quantities, and verified footnotes. |
| **N** | Non-trivial Safety & Lookalikes | 10% | 4 | 10.00 | Decisive opposite smooth vs alternate pleated leaf diagnostic excluding lethal *Veratrum album*, EU Annex V legal guardrails, and EMA gastric/duodenal ulcer contraindication. |

**Rubric rating:** `4/4/4/3/4/4/3/4/4/4` (`I=4, S=4, F=4, C=3, Q=4, T=4, D=3, G=4, O=4, N=4`) — **Total: 96.25 / 100**

## Remaining gaps for future iterations

1. **Multi-year fungal pathogen & pest IPM guide (`D`):** Add extension-grade disease/pest diagnosis (e.g., crown rots, *Gentiana* leaf spots, or soil pests in dense `100,000 plants/ha` beds).
2. **Registered high-amarogentin commercial selections (`C`):** Document performance trials comparing bred agricultural cultivars against regional alpine wild ecotypes.

## Validation note

- Verified HTTP 200 status and inspected full text/PDF contents for all 11 cited URLs (`USDA GRIN-Global`, `RHS`, `Radanović et al. 2013`, `IADK`, `PMC7210811`, `PMC4106047`, `Sobral et al. 2015`, `EMA/HMPC/607861/2017`, `EMA/HMPC/607863/2017`, `NC State Veratrum`, and `21 CFR 172.510`).
- `python3 /home/gibson/.gemini/antigravity-cli/brain/29768381-aaf2-4d33-92d4-e38c67af8047/scratch/audit_crop.py angelica juniper-berry wormwood yellow-gentian` — `PASS` (`4` crop collections, `16` cached concepts checked).
- `python3 .agents/skills/build-crop-knowledge/scripts/check_bundle.py skills/steelthumb-almanac/references` — `PASS` (`2343` documents, `7654` claims, `14534` local references; structural checks only).
