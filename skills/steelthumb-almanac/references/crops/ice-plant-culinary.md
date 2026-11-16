---
type: Crop
title: Ice plant culinary
description: Frost-tender Aizoaceae annual culinary succulent (Mesembryanthemum crystallinum) featuring glistening epidermal water-and-salt bladder cells, clearly separated from invasive perennial highway iceplant (Carpobrotus edulis).
status: draft
sources:
- id: grin-ice-plant
  title: USDA-ARS GRIN-Global — Mesembryanthemum crystallinum L.
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=24132
- id: rhs-ice-plant
  title: RHS Plant Finder — Mesembryanthemum crystallinum (ice plant)
  resource: https://www.rhs.org.uk/plants/141386/mesembryanthemum-crystallinum/details
- id: pfaf-ice-plant
  title: Plants For A Future — Mesembryanthemum crystallinum
  resource: https://pfaf.org/user/Plant.aspx?LatinName=Mesembryanthemum+crystallinum
- id: cal-ipc-carpobrotus
  title: Cal-IPC Plant Profile — Carpobrotus edulis (highway iceplant)
  resource: https://www.cal-ipc.org/plants/profile/carpobrotus-edulis-profile/
- id: ucanr-carpobrotus
  title: UC ANR — Invasive Spotlight Highway Iceplant (Carpobrotus edulis)
  resource: https://ucanr.edu/blog/pests-urban-landscape/article/invasive-spotlight-highway-iceplant
- id: pmc9497535
  title: 'Xia et al. (2022) — Sensory Evaluation of Common Ice Plant (Mesembryanthemum crystallinum L.) in Response to Sodium Chloride Concentration in Hydroponic Nutrient Solution'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9497535/
- id: pmc10427017
  title: 'Farzana et al. (2023) — Salinity and nitrogen source affect productivity and nutritional value of edible halophytes'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10427017/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity-and-bladders
    kind: descriptive
    statement: Culinary crystalline ice plant (Mesembryanthemum crystallinum L., family Aizoaceae) is a frost-tender annual or short-lived prostrate succulent whose leaves and young stems bear prominent glistening epidermal bladder cells (EBCs) that sequester water and sodium chloride, creating a crunchy, cool, mildly salty salad texture.
    applicability:
      conditions: Seed-grown annual edible greens in sunny frost-free beds, lean containers, or controlled-environment hydroponics.
    evidence:
    - source_id: grin-ice-plant
      relation: supports
      locator: Taxon Mesembryanthemum crystallinum L.
    - source_id: rhs-ice-plant
      relation: supports
      locator: Plant details & tender annual/succulent habit
    - source_id: pmc9497535
      relation: supports
      locator: Abstract & Figure 1c (EBC anatomy & salad traits)
  - id: lookalike-carpobrotus
    kind: recommendation
    statement: Do not confuse frost-tender culinary Mesembryanthemum crystallinum with perennial highway iceplant (Carpobrotus edulis, hottentot fig)—Carpobrotus is a thick, three-sided-leaved, invasive California coastal dune mat rated High by Cal-IPC rather than the crisp bladder-frosted culinary annual.
    applicability:
      conditions: Coastal gardens, Mediterranean-climate hillsides, seed/cutting sourcing, and wild habitat stewardship.
    evidence:
    - source_id: cal-ipc-carpobrotus
      relation: supports
      locator: Carpobrotus edulis invasive status
    - source_id: ucanr-carpobrotus
      relation: supports
      locator: Diagnostic morphology & coastal invasion risk
  - id: salinity-sweet-spot
    kind: recommendation
    statement: Target light brackish salinity of 50 to 100 mM NaCl in hydroponic production to balance higher fresh yield with crisp green flavor—while pot biomass remains high up to 100 to 200 mM NaCl, panel sensory testing shows 200 to 400 mM NaCl sharply degrades liking by boosting salty, sour, and fishy notes and reducing green flavor and juiciness.
    quantity:
      property: culinary_salinity_optimum
      min: 50
      max: 100
      unit: mM NaCl
    applicability:
      conditions: Controlled hydroponics targeting fresh edible leaves; drained pot beds tolerate slightly higher brackish water (100–200 mM NaCl) for yield if sodium levels remain acceptable.
    evidence:
    - source_id: pmc9497535
      relation: supports
      locator: Abstract, Table 1, & Section 4 Discussion (0.05–0.10 M optimal vs >=0.20 M rejection)
    - source_id: pmc10427017
      relation: supports
      locator: Experiment 1 (100–200 mM pot biomass vs Na accumulation)
  - id: oxalate-nitrate-tradeoff
    kind: recommendation
    statement: Moderate dietary portions for soluble oxalate and shoot sodium, recognizing a nitrogen-source tradeoff—ice plant shoots accumulate around 79.8 to 81.4 mg/g DW soluble oxalate when nitrate-fed (both at 0 and 200 mM NaCl), whereas switching entirely to ammonium nitrogen drops oxalate to 28.8 mg/g DW at the cost of a steep yield reduction.
    applicability:
      conditions: Kidney-stone/calcium-sensitive or sodium-restricted diets and fertigation formulation in commercial greenhouses.
    evidence:
    - source_id: pmc10427017
      relation: supports
      locator: Abstract & Experiment 2 Results (NO3- vs NH4+ oxalate & DW)
    - source_id: pmc9497535
      relation: supports
      locator: Section 4 Discussion (397–1,679 mg Na/100 g FW)
    - source_id: pfaf-ice-plant
      relation: supports
      locator: Edible uses & cultivation summary
---

# Ice plant culinary

<a id="identity-and-bladders"></a>
Culinary crystalline ice plant (*Mesembryanthemum crystallinum* L., family Aizoaceae) is a frost-tender annual or short-lived prostrate succulent whose leaves and young stems bear prominent glistening epidermal bladder cells (EBCs) that sequester water and sodium chloride, creating a crunchy, cool, mildly salty salad texture.[^grin-ice-plant][^rhs-ice-plant][^pmc9497535]

<a id="lookalike-carpobrotus"></a>
Do not confuse frost-tender culinary *Mesembryanthemum crystallinum* with perennial highway iceplant (*Carpobrotus edulis*, hottentot fig)—*Carpobrotus* is a thick, three-sided-leaved, invasive California coastal dune mat rated High by Cal-IPC rather than the crisp bladder-frosted culinary annual.[^cal-ipc-carpobrotus][^ucanr-carpobrotus]

<a id="salinity-sweet-spot"></a>
Target light brackish salinity of 50 to 100 mM NaCl in hydroponic production to balance higher fresh yield with crisp green flavor—while pot biomass remains high up to 100 to 200 mM NaCl,[^pmc10427017] panel sensory testing shows 200 to 400 mM NaCl sharply degrades liking by boosting salty, sour, and fishy notes and reducing green flavor and juiciness.[^pmc9497535]

<a id="oxalate-nitrate-tradeoff"></a>
Moderate dietary portions for soluble oxalate and shoot sodium, recognizing a nitrogen-source tradeoff—ice plant shoots accumulate around 79.8 to 81.4 mg/g DW soluble oxalate when nitrate-fed (both at 0 and 200 mM NaCl), whereas switching entirely to ammonium nitrogen drops oxalate to 28.8 mg/g DW at the cost of a steep yield reduction.[^pmc10427017][^pmc9497535][^pfaf-ice-plant]

## Quick reference

| Decision | Guidance |
| --- | --- |
| Material | True *Mesembryanthemum crystallinum* annual seed (NOT *Carpobrotus edulis* coastal groundcover); expect delicate frost-tender foliage coated in visible sparkling bladder cells[^grin-ice-plant][^cal-ipc-carpobrotus] |
| Site / Soil / pH | Full bright sun and sharp lean drainage (`1:1:1` peat/perlite/vermiculite in pots, gravelly coastal soil outdoors, or DWC maintained at pH `5.5–6.0`) in [Establish ice plant](../procedures/establish-ice-plant-culinary.md) |
| Planting / Spacing / Propagules | Start indoors warm (~`20 °C` day/night) or direct-sow after all frost; transplant at 4 weeks (`4–5` true leaves) into DWC or thin to 2 plants per 2 L pot (15.5 cm) in [Establish ice plant](../procedures/establish-ice-plant-culinary.md) |
| Care / Salinity / Feeding | Step irrigation salinity up only after seedling establishment (`4–6` wk): `50–100 mM` NaCl optimizes taste and hydroponic growth; adjust `NO3-:NH4+` cautiously if managing oxalate vs biomass in [Establish ice plant](../procedures/establish-ice-plant-culinary.md) |
| Diagnostics / Investigate | Trace bland watery greens to zero-salt production, strong fishy/sour harshness or dried juiciness to high `>= 200–400 mM` salinity, stalled growth to `NH4+` overdose or waterlogged poor drainage, and watch dry flowering stems switching toward tough woody seed capsules in [Harvest ice plant](../procedures/harvest-ice-plant-culinary.md) |
| Harvest & Postharvest | Snip crisp tender young tips and plump middle leaves around 8 weeks in hydroponics (`70 DAS` pre-flowering in pots) before tough woody stalks and capsules form; eat raw cold or chilled briefly without crushing translucent bladders in [Harvest ice plant](../procedures/harvest-ice-plant-culinary.md) |
| Safety / Lookalikes | Do not confuse with invasive perennial *Carpobrotus edulis*; avoid coastal escape in sensitive sandy reserves; high soluble oxalate (`~80 mg/g DW` when nitrate-fed) plus `397–1,679 mg Na/100 g FW` require portion awareness for kidney-stone or low-sodium diets[^pmc10427017][^pmc9497535][^ucanr-carpobrotus] |
| Sources / Gaps | [Source inspection](../sources/ice-plant-culinary-research.md) summarizes Cornell sensory trials, Southern Cross mineral/oxalate data, Cal-IPC/UCANR weed warnings, and missing soil drought-CAM harvest metrics |

Commercial pinitol/ononitol nutraceutical extraction and winter indoor supplemental spectra sit outside this culinary salad profile. No supplied field report is attached.

[^grin-ice-plant]: [USDA-ARS GRIN-Global — Mesembryanthemum crystallinum L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=24132).
[^rhs-ice-plant]: [RHS Plant Finder — Mesembryanthemum crystallinum (ice plant)](https://www.rhs.org.uk/plants/141386/mesembryanthemum-crystallinum/details).
[^pfaf-ice-plant]: [Plants For A Future — Mesembryanthemum crystallinum](https://pfaf.org/user/Plant.aspx?LatinName=Mesembryanthemum+crystallinum).
[^cal-ipc-carpobrotus]: [Cal-IPC Plant Profile — Carpobrotus edulis (highway iceplant)](https://www.cal-ipc.org/plants/profile/carpobrotus-edulis-profile/).
[^ucanr-carpobrotus]: [UC ANR — Invasive Spotlight Highway Iceplant (Carpobrotus edulis)](https://ucanr.edu/blog/pests-urban-landscape/article/invasive-spotlight-highway-iceplant).
[^pmc9497535]: [Xia et al. (2022) — Sensory Evaluation of Common Ice Plant (Mesembryanthemum crystallinum L.) in Response to Sodium Chloride Concentration in Hydroponic Nutrient Solution](https://pmc.ncbi.nlm.nih.gov/articles/PMC9497535/).
[^pmc10427017]: [Farzana et al. (2023) — Salinity and nitrogen source affect productivity and nutritional value of edible halophytes](https://pmc.ncbi.nlm.nih.gov/articles/PMC10427017/).
