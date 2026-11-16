---
type: Crop
title: Pomelo
description: 'Largest ancestral citrus (Citrus maxima), strictly monoembryonic and frost-tender, grown for massive thick-rinded fruit requiring long warm seasons, clonal propagation on non-granulating rootstocks, structural limb support, dry curing storage, and grapefruit-like drug-interaction precautions.'
status: draft
sources:
- id: grin-pomelo
  title: 'USDA GRIN-Global — Citrus maxima (Burm.) Merr. Taxon Detail'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10744
- id: luro-pmc12196667
  title: 'Luro et al. 2025 — Reproductive Biology and Polyembryony Evolution in Citrus (PMC12196667)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12196667/
- id: morton-pummelo
  title: 'Purdue NewCROP / Morton (1987) — Pummelo (Citrus maxima)'
  resource: https://hort.purdue.edu/newcrop/morton/pummelo.html
- id: nparks-maxima
  title: 'NParks Singapore Flora&FaunaWeb — Citrus maxima (Burm.) Merr.'
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/2/8/2809
- id: ctahr-fn17
  title: 'University of Hawaii CTAHR (F&N-17) — Pummelo in Hawaii'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-17.pdf
- id: az-1925
  title: 'University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo Production in Arizona'
  resource: https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf
- id: itfnet-pomelo
  title: 'International Tropical Fruits Network (ITFNet) — Pomelo Propagation and Cultivation'
  resource: http://www.itfnet.org/contents/fruit/fruitInfo/html/trdLevel2043.html
- id: uc-ipm-hlb
  title: 'UC IPM — Huanglongbing (HLB) Pest Management Guidelines'
  resource: https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/
- id: cmaj-pmc3589309
  title: 'Bailey et al. 2013 (CMAJ) — Grapefruit-Medication Interactions: Forbidden Fruit or Avoidable Consequences? (PMC3589309)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC3589309/
- id: uf-crec-914
  title: 'UF/IFAS News — Researchers Pinpoint Culprits in Grapefruit/Drug Interactions (UF 914 Hybrid)'
  resource: https://archive.news.ufl.edu/articles/2012/12/researchers-pinpoint-culprits-in-grapefruitdrug-interactions-ufifas-citrus-b.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: monoembryonic-parent-and-fruit-size
    kind: descriptive
    statement: 'Pomelo (Citrus maxima, syn. C. grandis) is an ancestral primary Citrus species whose solitary fruit reaches 10 to 30 cm wide with 1 to 4 cm thick spongy albedo; unlike polyembryonic orange and grapefruit, C. maxima produces strictly monoembryonic, gametophytically self-incompatible sexual seeds.'
    quantity:
      property: mature_fruit_diameter_cm
      min: 10
      max: 30
      unit: cm
    applicability:
      conditions: Seed-grown plants segregate widely, develop stout 5 cm trunk spines, and take up to 8 years to bear, so clonal budding or (in quarantine-free tropics) air-layering is essential; isolated single clones often produce mostly seedless fruit unless cross-pollinated.
    evidence:
    - source_id: grin-pomelo
      relation: supports
      locator: Taxon Detail
    - source_id: luro-pmc12196667
      relation: supports
      locator: Gametophytic Self-Incompatibility and Monoembryony
    - source_id: morton-pummelo
      relation: supports
      locator: 'Description / Pollination'
    - source_id: nparks-maxima
      relation: supports
      locator: 'Description / Propagation'
    - source_id: az-1925
      relation: supports
      locator: Table 1 (Grapefruit vs Pummelo)
  - id: warm-frost-free-season-and-culture
    kind: descriptive
    statement: 'Pomelo requires a long, frost-free tropical or hot subtropical growing season (25 to 30 °C optimal and elevations below 400 m in equatorial zones) to sweeten giant fruit, reaching 5 to 15 m tall and bearing 70 to 100 fruit per mature tree across up to four tropical harvests annually.'
    quantity:
      property: optimal_tropical_temp_c
      min: 25
      max: 30
      unit: °C
    applicability:
      conditions: Mature wood suffers freeze injury near 20 to 24 °F and fruit below 26 °F (much less cold tolerant than satsuma mandarin); Thai delta cultivars also demonstrate unusual brackish raised-dike salt tolerance compared with orchard salinity norms.
    evidence:
    - source_id: nparks-maxima
      relation: supports
      locator: Ecological Requirements
    - source_id: morton-pummelo
      relation: supports
      locator: 'Climate / Soils and Raised Beds'
    - source_id: ctahr-fn17
      relation: supports
      locator: 'Habit / Yield / Harvest Cycles'
    - source_id: az-1925
      relation: supports
      locator: Subtropical Cultivars (Chandler / Valentine / Sarawak)
  - id: granulation-rootstock-and-limb-support
    kind: recommendation
    statement: 'Plant only HLB-tested clonal budded trees from certified screenhouse nurseries (respecting ACP/HLB quarantines), avoid Volkameriana and Macrophylla rootstocks that trigger severe internal vesicle granulation in pomelo, shape spreading scaffolds early, and prop heavy fruiting branches bearing 1 to 2+ kg fruit.'
    applicability:
      conditions: Granulation worsens under heavy or late-season nitrogen feeding and delayed harvests; air-layering is viable only in quarantine-exempt regions with CTV/HLB-clean mother stock.
    evidence:
    - source_id: uc-ipm-hlb
      relation: supports
      locator: Quarantine and Certified Budwood
    - source_id: az-1925
      relation: supports
      locator: 'Pummelo Rootstock Caution / Granulation Mitigation'
    - source_id: itfnet-pomelo
      relation: supports
      locator: Nursery Propagation
    - source_id: morton-pummelo
      relation: supports
      locator: Growth Habit and Brackish Beds
  - id: drug-interaction-and-peel-safety
    kind: recommendation
    statement: 'Treat pomelo (pummelo) with the same furanocoumarin medication precautions as grapefruit because typical cultivars inhibit intestinal CYP3A4 drug metabolism; additionally wear gloves when harvesting or cutting thick rinds to avoid limonene/terpene contact dermatitis.'
    applicability:
      conditions: Specific furanocoumarin concentrations vary across pomelo landraces (low-furanocoumarin pomelo parents contributed to the experimental UF 914 hybrid), so verify specific prescriptions with a pharmacist rather than assuming pomelo is safe.
    evidence:
    - source_id: cmaj-pmc3589309
      relation: supports
      locator: Key Scientific Concepts (Other Interacting Citrus)
    - source_id: az-1925
      relation: supports
      locator: Furanocoumarins
    - source_id: uf-crec-914
      relation: supports
      locator: Low-Furanocoumarin Pummelo Breeding
    - source_id: morton-pummelo
      relation: supports
      locator: Toxicity (Peel Dermatitis)
---

# Pomelo (*Citrus maxima*)

<a id="monoembryonic-parent-and-fruit-size"></a>
Pomelo (*Citrus maxima* (Burm.) Merr., syn. *C. grandis*) is the largest true citrus species and an ancestral parent of [sweet orange](orange.md) and [grapefruit](grapefruit.md).[^grin-pomelo][^luro-pmc12196667] Fruit hangs **singly** rather than in clusters, spans **`10–30 cm`** (`1–4 cm` spongy white or pink albedo), and hides crisp, separable membranes filled with firm juice vesicles.[^morton-pummelo][^nparks-maxima][^az-1925] Critically, *C. maxima* is **monoembryonic and gametophytically self-incompatible**: seedlings segregate unpredictably, grow ferocious `5 cm` trunk thorns, and wait up to `8 years` to flower, so clonal propagation (T-budding or clean air-layering) is mandatory—and isolated single cultivars (`'Chandler'`, `'Hirado Buntan'`, `'Tahitian'`) frequently stay nearly seedless unless cross-pollinated by neighboring trees.[^luro-pmc12196667][^nparks-maxima][^ctahr-fn17][^morton-pummelo]

<a id="warm-frost-free-season-and-culture"></a>
True sweet, juicy pomelos demand a **long, frost-free tropical or hot subtropical season** (`25–30 °C` and `< 400 m` elevation in humid lowlands), reaching `5–15 m` at maturity and yielding `70–100 fruit/tree/year` across up to **four harvests annually** in evergreen Hawaii/Southeast Asia (`'Chandler'` pink, `'Sarawak'`/`'Tahitian'` green-yellow, `'Thong Di'`, `'Khao Phuang'`).[^nparks-maxima][^ctahr-fn17][^morton-pummelo][^az-1925] Thai Chao Phraya delta orchards famously raise sweet pomelos on aerated raised clay dikes flanked by brackish ditches (`up to 2.11% salt`), demonstrating localized coastal salt tolerance when roots stay perched above standing saturation.[^morton-pummelo]

<a id="granulation-rootstock-and-limb-support"></a>
Inside HLB/ACP quarantine areas, plant ONLY certified clean budded stock from indoor screenhouses (`itfnet` air-layering or field budding applies strictly to quarantine-free pathogen-tested operations).[^uc-ipm-hlb][^itfnet-pomelo] Crucially, **avoid `Volkameriana` and `Macrophylla` rootstocks** on pomelo because both induce severe internal **granulation** (dry, tasteless crystallized vesicles).[^az-1925] Train low spreading branches into `3–4` strong upward scaffolds and **prop or rope heavy fruiting limbs** so `1–2+ kg` terminal globes do not snap mature wood.[^morton-pummelo][^ctahr-fn17]

<a id="drug-interaction-and-peel-safety"></a>
**Medication & skin caution:** Clinical reviews explicitly group **pomelos alongside grapefruit**, Seville orange, and lime as **CYP3A4-inhibiting furanocoumarin sources**—patients taking interacting oral statins, calcium channel blockers, antiarrhythmics, blood thinners, or immunosuppressants should avoid pomelo until cleared by their pharmacist even though low-furanocoumarin pomelo accessions (parents of experimental `UF 914`) exist in breeding collections.[^cmaj-pmc3589309][^az-1925][^uf-crec-914] Thick rinds also ooze abundant terpenes/limonene capable of triggering contact dermatitis on bare hands.[^morton-pummelo]

## Quick Reference

| Topic | Summary | Details |
| :--- | :--- | :--- |
| **Material** | Certified clonal T-budded cultivars (`'Chandler'`, `'Sarawak'`/`'Tahitian'`, `'Thong Di'`, `'Valentine'` hybrid) | Strictly monoembryonic—never grow seedlings for fruiting; avoid `Volkameriana` & `Macrophylla` stocks due to granulation [`establish-pomelo`](../procedures/establish-pomelo.md) |
| **Site / Soil / pH** | Full sun (`>= 6–8 hr`), long frost-free warmth (`25–30 °C` tropics; `< 400 m` / hot subtropics), well-drained loam or raised beds | Passes `24–36 hr` drainage (`pH 6.0–7.5`); Thai delta dikes tolerate `2.11%` tidal salt above water table [`establish-pomelo`](../procedures/establish-pomelo.md) |
| **Planting / Spacing / Propagules** | `10–15 ft` Thai raised beds; `15–20+ ft` orchard spacing, union `>= 6 in` above grade | Spineless clonal scions fruit in `2–4 yr` (vs up to `8 yr` thorny seedlings); isolate clone if seedless fruit desired [`establish-pomelo`](../procedures/establish-pomelo.md) |
| **Care / Pruning / Training** | Shape `3–4` strong main scaffolds, lift skirts `12–18 in`, prop/tie weighted limbs, limit late N | Avoid heavy late-season nitrogen feeding and over-irrigation that aggravate dry granulation [`establish-pomelo`](../procedures/establish-pomelo.md) |
| **Diagnostics / Investigate** | Internal ricey granulation vs HLB blotchy mottle, *Phytophthora* foot/brown rot, giant swallowtail/leafminer | Cut representative fruit early to catch vesicle granulation before harvesting full block [`harvest-pomelo`](../procedures/harvest-pomelo.md) |
| **Harvest & Storage** | Pick early as aroma & yellow/blush glands swell (avoid `< 26 °F` freezes); **cure/store `3–6+ months` cool dry** | Thick `1–4 cm` peel cures without rotting on shaded racks as skins wrinkle softly [`harvest-pomelo`](../procedures/harvest-pomelo.md) |
| **Safety / Quarantines** | **CYP3A4 furanocoumarin medication warning** + *d*-limonene peel dermatitis + HLB/ACP quarantine | Counsel medicated consumers identically to [grapefruit](grapefruit.md); wear gloves when prepping thick pith/peel [`harvest-pomelo`](../procedures/harvest-pomelo.md) |
| **Sources / Gaps** | [Pomelo Research Synthesis](../sources/pomelo-research.md) | Furanocoumarin quantification across Asian landraces (`Thong Di`, `Kao Nampueng`) vs low-furanocoumarin parents remains sparse |

## Linked Procedures & Reference

- [Establish, rootstock-filter, shape, and prop pomelo trees](../procedures/establish-pomelo.md) — clonal monoembryonic selection, avoiding granulating `Volkameriana`/`Macrophylla` stocks, raised-bed vs orchard drainage, scaffold shaping, limb propping, and HLB quarantine rules.
- [Harvest, cure in storage, diagnose, and manage pomelo safety](../procedures/harvest-pomelo.md) — early picking to beat granulation, long `3–6+ month` curing storage, diagnostics, and furanocoumarin/peel-oil safeguards.
- [Pomelo Research Synthesis](../sources/pomelo-research.md) — curated tropical, subtropical, genomic, and pharmacology bibliography.

[^grin-pomelo]: [USDA GRIN-Global — Citrus maxima (Burm.) Merr. Taxon Detail](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10744).
[^luro-pmc12196667]: [Luro et al. 2025 — Reproductive Biology and Polyembryony Evolution in Citrus (PMC12196667)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12196667/).
[^morton-pummelo]: [Purdue NewCROP / Morton (1987) — Pummelo (Citrus maxima)](https://hort.purdue.edu/newcrop/morton/pummelo.html).
[^nparks-maxima]: [NParks Singapore Flora&FaunaWeb — Citrus maxima (Burm.) Merr.](https://www.nparks.gov.sg/florafaunaweb/flora/2/8/2809).
[^ctahr-fn17]: [University of Hawaii CTAHR (F&N-17) — Pummelo in Hawaii](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-17.pdf).
[^az-1925]: [University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo Production in Arizona](https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf).
[^itfnet-pomelo]: [International Tropical Fruits Network (ITFNet) — Pomelo Propagation and Cultivation](http://www.itfnet.org/contents/fruit/fruitInfo/html/trdLevel2043.html).
[^uc-ipm-hlb]: [UC IPM — Huanglongbing (HLB) Pest Management Guidelines](https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/).
[^cmaj-pmc3589309]: [Bailey et al. 2013 (CMAJ) — Grapefruit-Medication Interactions: Forbidden Fruit or Avoidable Consequences? (PMC3589309)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3589309/).
[^uf-crec-914]: [UF/IFAS News — Researchers Pinpoint Culprits in Grapefruit/Drug Interactions (UF 914 Hybrid)](https://archive.news.ufl.edu/articles/2012/12/researchers-pinpoint-culprits-in-grapefruitdrug-interactions-ufifas-citrus-b.html).
