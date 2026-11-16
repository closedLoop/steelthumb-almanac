---
type: Crop
title: Grapefruit
description: 'High-heat-unit subtropical hybrid citrus (Citrus x paradisi, pomelo x sweet orange) grown on clonal grafted rootstocks with wide spacing, chilling sensitivity below 50 °F, strict HLB quarantine biosecurity, and clinically significant furanocoumarin medication interactions.'
status: draft
sources:
- id: grin-grapefruit
  title: 'USDA GRIN-Global — Citrus x paradisi Macfad. Taxon Detail'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10772
- id: luro-pmc12196667
  title: 'Luro et al. 2025 — Reproductive Biology and Polyembryony Evolution in Citrus (PMC12196667)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12196667/
- id: morton-grapefruit
  title: 'Purdue NewCROP / Morton (1987) — Grapefruit (Citrus paradisi)'
  resource: https://hort.purdue.edu/newcrop/morton/grapefruit.html
- id: az-1925
  title: 'University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo Production in Arizona'
  resource: https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf
- id: uc-santa-clara
  title: 'UC Master Gardeners of Santa Clara County — Growing Great Citrus'
  resource: https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/growing-great-citrus
- id: lsu-pub1234
  title: 'LSU AgCenter (Pub. 1234) — Citrus Production in Louisiana'
  resource: https://www.lsuagcenter.com/~/media/system/0/3/0/3/0303c226dfecea46ee66229eb7bf1d7f/pub1234citrus_adapdf.pdf
- id: uga-b804
  title: 'UGA Cooperative Extension (B 804) — Citrus Fruit for Southern and Coastal Georgia'
  resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
- id: uc-ipm-hlb
  title: 'UC IPM — Huanglongbing (HLB) Pest Management Guidelines'
  resource: https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/
- id: fda-grapefruit-drugs
  title: 'U.S. FDA — Grapefruit Juice and Some Drugs Dont Mix'
  resource: https://www.fda.gov/consumers/consumer-updates/grapefruit-juice-and-some-drugs-dont-mix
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
  - id: hybrid-origin-and-polyembryony
    kind: descriptive
    statement: 'Grapefruit (Citrus x paradisi) arose spontaneously in the Caribbean as a hybrid between monoembryonic pomelo (Citrus maxima) and polyembryonic sweet orange (Citrus x sinensis), retaining nucellar polyembryony and cluster fruiting habit (10 to 15 cm fruit on vigorous 15 to 45 ft unpruned trees).'
    quantity:
      property: mature_fruit_diameter_cm
      min: 10
      max: 15
      unit: cm
    applicability:
      conditions: Commercial and home growers still plant certified clonal budded rootstocks rather than seedlings for early cropping, salinity or Phytophthora adaptation, and uniform size.
    evidence:
    - source_id: grin-grapefruit
      relation: supports
      locator: Taxon Detail
    - source_id: luro-pmc12196667
      relation: supports
      locator: Hybrid Origins and Polyembryony
    - source_id: az-1925
      relation: supports
      locator: Table 1 (Grapefruit vs Pummelo)
    - source_id: morton-grapefruit
      relation: supports
      locator: 'Description / Propagation'
  - id: high-heat-unit-demand
    kind: descriptive
    statement: 'Grapefruit requires the highest sustained tropical and subtropical heat units of commercial citrus to reduce juice acidity and build sugars and red lycopene: hot desert Imperial Valley crops ripen in 7 to 8 months vs 13 months in cooler Riverside, California, while coastal cool-summer zones favor triploid hybrids Oroblanco or Melogold.'
    quantity:
      property: desert_fruit_maturity_months
      min: 7
      max: 8
      unit: mo
    applicability:
      conditions: Mature wood suffers severe injury around 20 to 24 °F and ripe fruit freezes below 26 °F (substantially less cold hardy than dormant satsuma mandarins); cool humid tropics produce thinner rinds than arid deserts.
    evidence:
    - source_id: morton-grapefruit
      relation: supports
      locator: 'Climate / Season'
    - source_id: uc-santa-clara
      relation: supports
      locator: 'Grapefruit / Oroblanco and Melogold'
    - source_id: az-1925
      relation: supports
      locator: Heat Units and Pigmented Cultivars
    - source_id: uga-b804
      relation: supports
      locator: Cold Hardiness Thresholds
  - id: spacing-and-rootstock-filters
    kind: recommendation
    statement: 'Provide generous canopy spacing (20 to 40 ft mature spread in Gulf soils; 14 to 20 ft commercial orchard width on semi-dwarfing stocks) and match budded rootstocks to soil clay, pH, CTV status, salinity, and Phytophthora risk while observing HLB/ACP quarantine rules.'
    applicability:
      conditions: Swingle citrumelo offers strong CTV and foot-rot defense on neutral-acid sands but develops iron chlorosis and stunting on heavy high-pH clay where tristeza-free sour orange thrives; Star Ruby is unusually vulnerable to Phytophthora and salinity.
    evidence:
    - source_id: lsu-pub1234
      relation: supports
      locator: 'Tree Spacing'
    - source_id: az-1925
      relation: supports
      locator: 'Cultivars / Rootstock Adaptation'
    - source_id: morton-grapefruit
      relation: supports
      locator: 'Soils / Rootstocks'
    - source_id: uc-ipm-hlb
      relation: supports
      locator: Quarantine Compliance
  - id: furanocoumarin-drug-caution
    kind: recommendation
    statement: 'Exercise strict dietary medication caution with grapefruit: one whole fruit or 200 to 250 mL of juice irreversibly inhibits intestinal CYP3A4 (retaining ~25 percent suppression at 24 hours and dangerously spiking oral statins, calcium channel blockers, antiarrhythmics, and immunosuppressants) and blocks OATP uptake of fexofenadine.'
    quantity:
      property: interaction_trigger_juice_volume_ml
      min: 200
      max: 250
      unit: mL
    applicability:
      conditions: Separating pill ingestion by several hours does NOT avoid the CYP3A4 interaction; pomelo, Seville orange, and lime share furanocoumarins whereas sweet orange and mandarin lack them, and UF 914 represents experimental low-furanocoumarin breeding still under clinical evaluation.
    evidence:
    - source_id: fda-grapefruit-drugs
      relation: supports
      locator: 'How Grapefruit Juice Can Interfere With Medications'
    - source_id: cmaj-pmc3589309
      relation: supports
      locator: 'Key Scientific Concepts / Circumstances of Consumption / Table 1'
    - source_id: az-1925
      relation: supports
      locator: Furanocoumarins and Medications
    - source_id: uf-crec-914
      relation: supports
      locator: 'UF 914 Hybrid Summary'
---

# Grapefruit (*Citrus × paradisi*)

<a id="hybrid-origin-and-polyembryony"></a>
Grapefruit (*Citrus × paradisi* Macfad.) emerged in the Caribbean as a spontaneous cross between monoembryonic [pomelo](pomelo.md) (*C. maxima*) and polyembryonic [sweet orange](orange.md) (*C. × sinensis*), producing smooth `10–15 cm` fruit borne in grape-like clusters on large vigorous trees (`15–45 ft` unpruned).[^grin-grapefruit][^az-1925][^morton-grapefruit] Although polyembryonic seeds preserve maternal nucellar clones, commercial and home production relies on **certified budded trees on selected rootstocks** for early fruiting, canopy control, salt/*Phytophthora* tolerance, and quarantine pathogen exclusion.[^luro-pmc12196667][^az-1925]

<a id="high-heat-unit-demand"></a>
Among major orchard citrus, grapefruit demands the **highest sustained heat units** to lower fruit acidity, elevate soluble solids, and color red-fleshed sports (`'Rio Red'`, `'Star Ruby'`, `'Flame'`, `'Redblush'` vs white `'Marsh'` and `'Duncan'`).[^az-1925][^morton-grapefruit] Fruit matures in just **`7–8 months`** in hot Imperial Valley desert air vs **`13 months`** in cooler Riverside, California, and cool coastal gardens produce overly sour true grapefruit—making triploid pomelo-grapefruit hybrids (`'Oroblanco'`, `'Melogold'`) better choices where summers stay mild.[^morton-grapefruit][^uc-santa-clara] Wood is more cold-sensitive (`20–24 °F`; ripe fruit `< 26 °F`) than dormant [mandarin](mandarin.md) satsuma (`14–15 °F`).[^uga-b804]

<a id="spacing-and-rootstock-filters"></a>
Give vigorous grapefruit ample spacing (`15–20 ft` residential minimum, up to `30–40 ft` spread in fertile Gulf soils) and screen rootstocks carefully for local CTV, alkalinity/clay, salinity, and *Phytophthora* history (`'Star Ruby'` is especially sensitive to foot rot and salt injury).[^lsu-pub1234][^az-1925][^morton-grapefruit] Maintain strict HLB/Asian citrus psyllid quarantine boundaries when ordering or pruning.[^uc-ipm-hlb]

<a id="furanocoumarin-drug-caution"></a>
**Medication & safety warning:** Both fresh whole grapefruit and **`200–250 mL`** of juice contain furanocoumarins that covalently inactivate intestinal **CYP3A4** for more than **24–72 hours**, spiking blood levels of susceptible oral drugs (simvastatin/atorvastatin, nifedipine/felodipine, amiodarone, cyclosporine/tacrolimus, buspirone) even if pills are spaced hours apart, while also blocking **OATP** absorption of fexofenadine.[^fda-grapefruit-drugs][^cmaj-pmc3589309] [Pomelo](pomelo.md), Seville orange, and lime produce similar furanocoumarin effects (`'UF 914'` is an experimental low-furanocoumarin hybrid), whereas [sweet orange](orange.md) and [mandarin](mandarin.md) do not.[^cmaj-pmc3589309][^az-1925][^uf-crec-914]

## Quick Reference

| Topic | Summary | Details |
| :--- | :--- | :--- |
| **Material** | Clonal certified budded tree (`'Rio Red'`, `'Star Ruby'`, `'Marsh'`, `'Duncan'`; `'Oroblanco'` for cool summers) | Never grow non-certified backyard budwood or move trees across ACP/HLB quarantine lines [`establish-grapefruit`](../procedures/establish-grapefruit.md) |
| **Site / Soil / pH** | Hot sunny site with `>= 6–8 hr` sun, rapid `24–36 hr` drainage, `pH 6.0–7.0` (`6.0–8.0` on non-trifoliate stocks) | Swingle suffers Fe chlorosis on heavy high-pH clay where CTV-free sour orange thrives [`establish-grapefruit`](../procedures/establish-grapefruit.md) |
| **Planting / Spacing / Propagules** | Wide `15–20+ ft` home / `20–40 ft` Gulf spread, bud union `>= 6 in` high, `1 in` proud rootball | Avoid low frost pockets (`20–24 °F` wood limit); bank young trunks `15 in` Nov–Mar [`establish-grapefruit`](../procedures/establish-grapefruit.md) |
| **Care / Pruning / Training** | Deep cycles (`4–6 in/mo` summer) without wet trunks; minimal pruning after bloom/freeze | Skirt branches `12–18 in` off ground; supplement foliar Zn/Mn/Fe on high-pH clay [`establish-grapefruit`](../procedures/establish-grapefruit.md) |
| **Diagnostics / Investigate** | Asymmetrical HLB mottle, *Phytophthora* foot rot (`'Star Ruby'` high risk), high-pH Fe chlorosis, `< 50 °F` peel pitting | Separate `< 50 °F` chilling injury from fungal brown rot and salt tip-burn [`harvest-grapefruit`](../procedures/harvest-grapefruit.md) |
| **Harvest & Storage** | Taste-test above tart winter threshold (`4–6+ mo` tree storage); store picked fruit at **`50–59 °F`** (`2–3 wk` home fridge) | Do not chill commercials `< 50 °F` without `60.8 °F` 7-day preconditioning; pick ahead of `< 26 °F` freezes [`harvest-grapefruit`](../procedures/harvest-grapefruit.md) |
| **Safety / Quarantines** | **Critical CYP3A4 / OATP drug interaction** (`>= 24–72 hr` window after `200 mL`), *d*-limonene peel dermatitis, ACP/HLB quarantine | Verify prescriptions before eating grapefruit or pomelo; wear gloves when juicing in bulk [`harvest-grapefruit`](../procedures/harvest-grapefruit.md) |
| **Sources / Gaps** | [Grapefruit Research Synthesis](../sources/grapefruit-research.md) | Heat-unit degree-day cutoffs for Texas/Florida vs California red pigmentation remain regional estimates |

## Linked Procedures & Reference

- [Establish and manage grapefruit trees](../procedures/establish-grapefruit.md) — certified HLB-safe sourcing, clay/salinity/CTV rootstock selection, proud mounding, wide canopy spacing, and irrigation/fertility.
- [Harvest, store, diagnose, and apply safety checks for grapefruit](../procedures/harvest-grapefruit.md) — heat-unit taste timing, `< 50 °F` chilling injury avoidance, *Phytophthora*/HLB triage, and furanocoumarin medication protocol.
- [Grapefruit Research Synthesis](../sources/grapefruit-research.md) — curated horticultural, clinical pharmacology, and extension sources.

[^grin-grapefruit]: [USDA GRIN-Global — Citrus x paradisi Macfad. Taxon Detail](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10772).
[^luro-pmc12196667]: [Luro et al. 2025 — Reproductive Biology and Polyembryony Evolution in Citrus (PMC12196667)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12196667/).
[^morton-grapefruit]: [Purdue NewCROP / Morton (1987) — Grapefruit (Citrus paradisi)](https://hort.purdue.edu/newcrop/morton/grapefruit.html).
[^az-1925]: [University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo Production in Arizona](https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf).
[^uc-santa-clara]: [UC Master Gardeners of Santa Clara County — Growing Great Citrus](https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/growing-great-citrus).
[^lsu-pub1234]: [LSU AgCenter (Pub. 1234) — Citrus Production in Louisiana](https://www.lsuagcenter.com/~/media/system/0/3/0/3/0303c226dfecea46ee66229eb7bf1d7f/pub1234citrus_adapdf.pdf).
[^uga-b804]: [UGA Cooperative Extension (B 804) — Citrus Fruit for Southern and Coastal Georgia](https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/).
[^uc-ipm-hlb]: [UC IPM — Huanglongbing (HLB) Pest Management Guidelines](https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/).
[^fda-grapefruit-drugs]: [U.S. FDA — Grapefruit Juice and Some Drugs Dont Mix](https://www.fda.gov/consumers/consumer-updates/grapefruit-juice-and-some-drugs-dont-mix).
[^cmaj-pmc3589309]: [Bailey et al. 2013 (CMAJ) — Grapefruit-Medication Interactions: Forbidden Fruit or Avoidable Consequences? (PMC3589309)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3589309/).
[^uf-crec-914]: [UF/IFAS News — Researchers Pinpoint Culprits in Grapefruit/Drug Interactions (UF 914 Hybrid)](https://archive.news.ufl.edu/articles/2012/12/researchers-pinpoint-culprits-in-grapefruitdrug-interactions-ufifas-citrus-b.html).
