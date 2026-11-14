---
type: Procedure
title: Sow and maintain food barley
description: Initial spring hulless field establishment and care; local cultivar, timing and input decisions
  still required.
status: draft
sources:
- id: rhs-barley
  title: RHS — Hordeum vulgare
  resource: https://www.rhs.org.uk/plants/277900/hordeum-vulgare/details
- id: idaho-barley2025
  title: Spackman et al., University of Idaho — BUL 1089, Spring Hulless Food Barley Production Quick
    Facts (January 2025)
  resource: https://content-hub.uidaho.edu/api/public/content/17c122acefe641e4aa2862967d572b13?v=f0a7f6b5
- id: vt-hulless2024
  title: Thomason et al., Virginia Cooperative Extension — Growing Hulless Barley in the Mid-Atlantic
    (reviewed June 2024)
  resource: https://www.pubs.ext.vt.edu/424/424-022/424-022.html
- id: wada-barley2022
  title: Wada et al. (2022) — Farmers’ knowledge on cultivation, utilization and conservation practices
    of barley in three selected districts in Ethiopia
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9441066/
- id: assefa-barley2021
  title: Assefa, Shewangizaw, Yassin and Getaneh (2021) — Food-barley sulfur field experiment in the North
    Central Highland of Ethiopia
  resource: https://link.springer.com/article/10.1007/s12892-021-00094-5
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Grow barley in full sun with well-drained soil.
    applicability:
      conditions: RHS general barley cultivation; no soil-pH optimum inferred.
    evidence:
    - source_id: rhs-barley
      relation: supports
      locator: How to Grow — Cultivation
  - id: rotation
    kind: recommendation
    statement: Prefer alternatives to preceding small grains or maize to reduce disease pressure.
    applicability:
      conditions: Southern Idaho spring hulless food barley; field production, University of Idaho January
        2025 guidance.
    evidence:
    - source_id: idaho-barley2025
      relation: supports
      locator: PDF page 1 — Rotation and Seeding
  - id: layout
    kind: recommendation
    statement: Sow 1–1.5 inches deep in rows 6–8 inches apart.
    applicability:
      conditions: Southern Idaho spring hulless food barley; field production, University of Idaho January
        2025 guidance.
    evidence:
    - source_id: idaho-barley2025
      relation: supports
      locator: PDF page 1 — Rotation and Seeding
    quantity:
      property: sowing_depth
      unit: in
      basis: Seed depth; row spacing separately retained in statement.
      min: 1
      max: 1.5
  - id: rate
    kind: recommendation
    statement: The irrigated seeding range is 1–1.2 million seeds per acre; adjust for seed size, purity,
      germination and viability.
    applicability:
      conditions: Southern Idaho spring hulless food barley; field production, University of Idaho January
        2025 guidance.
    evidence:
    - source_id: idaho-barley2025
      relation: supports
      locator: PDF page 1 — Rotation and Seeding
    quantity:
      property: seeding_rate
      unit: seed/ac
      basis: Source seed-count range, not established plants or a fixed mass conversion.
      min: 1000000
      max: 1200000
  - id: contact
    kind: recommendation
    statement: Provide moist soil and close contact between seed and soil.
    applicability:
      conditions: Southern Idaho spring hulless food barley; field production, University of Idaho January
        2025 guidance.
    evidence:
    - source_id: idaho-barley2025
      relation: supports
      locator: PDF page 1 — Rotation and Seeding
  - id: nutrition
    kind: recommendation
    statement: Use soil testing to plan nutrient management.
    applicability:
      conditions: Southern Idaho spring hulless food barley; field production, University of Idaho January
        2025 guidance.
    evidence:
    - source_id: idaho-barley2025
      relation: supports
      locator: 'PDF page 2 — Fertilization: Sampling'
  - id: water
    kind: recommendation
    statement: Base irrigation on soil-water depletion; moisture stress is especially damaging at tillering
      and from booting through flowering.
    applicability:
      conditions: Southern Idaho spring hulless food barley; field production, University of Idaho January
        2025 guidance.
    evidence:
    - source_id: idaho-barley2025
      relation: supports
      locator: PDF page 1 — Irrigation
  - id: lodging
    kind: descriptive
    statement: Excess moisture can contribute to lodging.
    applicability:
      conditions: Southern Idaho spring hulless food barley; field production, University of Idaho January
        2025 guidance.
    evidence:
    - source_id: idaho-barley2025
      relation: supports
      locator: PDF page 1 — Irrigation
  - id: saved-seed
    kind: recommendation
    statement: Have saved hulless barley seed lots tested for germination before sowing.
    applicability:
      conditions: Mid-Atlantic hulless barley; seed-lot quality check, not a transfer of winter seeding
        rates.
    evidence:
    - source_id: vt-hulless2024
      relation: supports
      locator: Seeding Rates
  - id: ethiopian-seed-selection
    kind: descriptive
    statement: Farmers in the study reported selecting seed after harvest for the following growing season
      and rotating barley with other crops.
    applicability:
      conditions: Reported farmer knowledge in Misha (Hadiya), Gumer (Gurage) and Hetosa (Arsi), Ethiopia;
        purposive interviews July–December 2021, published 2022. Not a controlled cultivar or food-safety
        trial.
    evidence:
    - source_id: wada-barley2022
      relation: supports
      locator: Results — Seed selection and conservation practice of barley
  - id: ethiopian-trial-rows
    kind: descriptive
    statement: The HB-1307 sulfur experiment used rows 20 cm apart.
    applicability:
      conditions: HB-1307 food barley in the Goshebado and Gudoberet field experiments, Ethiopia, 2014–2016;
        experimental establishment, not an optimized or worldwide recommendation.
    evidence:
    - source_id: assefa-barley2021
      relation: supports
      locator: Materials and methods — Treatments, design, and experimental procedure
    quantity:
      property: trial_row_spacing
      unit: cm
      value: 20
      basis: Distance between rows in experimental plots; not spacing between plants.
  - id: ethiopian-trial-rate
    kind: descriptive
    statement: The experiment sowed HB-1307 at 137.7 kg seed per hectare.
    applicability:
      conditions: HB-1307 food barley in the Goshebado and Gudoberet field experiments, Ethiopia, 2014–2016;
        experimental establishment, not an optimized or worldwide recommendation.
    evidence:
    - source_id: assefa-barley2021
      relation: supports
      locator: Materials and methods — Treatments, design, and experimental procedure
    quantity:
      property: trial_seed_rate
      unit: kg/ha
      value: 137.7
      basis: Experimental seed mass per area; germination-adjusted seed count and final stand not supplied.
  - id: ethiopian-trial-soils
    kind: descriptive
    statement: The study identifies Nitisols at Goshebado and Cambisols at Gudoberet.
    applicability:
      conditions: HB-1307 food barley in the Goshebado and Gudoberet field experiments, Ethiopia, 2014–2016;
        experimental establishment, not an optimized or worldwide recommendation.
    evidence:
    - source_id: assefa-barley2021
      relation: supports
      locator: Materials and methods — Description of the study areas
  relations:
  - predicate: applies_to
    target: /crops/barley.md
---

# Sow and maintain food barley

## Purpose and prerequisites

Establish labeled spring hulless food barley using the southern Idaho branch. Record seed lot, germination result, sowing area, soil test, preceding crop and irrigation access. Obtain a local cultivar sowing window and nutrient recommendation before planting. Have a depth-controlled sowing method and means to inspect soil moisture. The RHS site statement is general; numerical field settings below come from Idaho, not a home-container trial.

## Establish and maintain

<a id="site"></a>
Grow barley in full sun with well-drained soil.[^rhs-barley]

<a id="rotation"></a>
Prefer alternatives to preceding small grains or maize to reduce disease pressure.[^idaho-barley2025]

<a id="layout"></a>
Sow 1–1.5 inches deep in rows 6–8 inches apart.[^idaho-barley2025]

<a id="rate"></a>
The irrigated seeding range is 1–1.2 million seeds per acre; adjust for seed size, purity, germination and viability.[^idaho-barley2025]

<a id="contact"></a>
Provide moist soil and close contact between seed and soil.[^idaho-barley2025]

<a id="nutrition"></a>
Use soil testing to plan nutrient management.[^idaho-barley2025]

<a id="water"></a>
Base irrigation on soil-water depletion; moisture stress is especially damaging at tillering and from booting through flowering.[^idaho-barley2025]

<a id="lodging"></a>
Excess moisture can contribute to lodging.[^idaho-barley2025]

<a id="saved-seed"></a>
Have saved hulless barley seed lots tested for germination before sowing.[^vt-hulless2024]

Do not interpret the seed-count range as a final plant density or substitute a fixed seed weight without seed-lot data. The Idaho dryland branch is not developed here; obtain a local rainfed assessment rather than transferring the irrigated rate.

## Investigate and follow up

Editorial scouting workflow: distinguish failure to emerge from plants that emerged and later fell over. For poor emergence, compare seed-lot germination with sowing depth, contact and moisture records; request local diagnosis if these do not explain the pattern. For fallen stems, record whether the root plate tipped or stems bent/broke and inspect recent irrigation/rainfall. Excess moisture is one supported contributor above, not a diagnosis of every lodged stand. Review irrigation with local advice and observe whether further lodging occurs; recovery is not promised. Record weed competition and seek a locally supported control method before it compromises the stand.

## Ethiopian seed-practice evidence

<a id="ethiopian-seed-selection"></a>
Farmers in the study reported selecting seed after harvest for the following growing season and rotating barley with other crops.[^wada-barley2022]

This records an existing practice rather than prescribing seed sanitation, storage or an optimal rotation. A locally executable route still needs identified planting material, season, seed quality and field inputs. Keep community-derived knowledge and contributor credit with those future records.

## Ethiopian HB-1307 field-trial context

<a id="ethiopian-trial-rows"></a>
The HB-1307 sulfur experiment used rows 20 cm apart.[^assefa-barley2021]

<a id="ethiopian-trial-rate"></a>
The experiment sowed HB-1307 at 137.7 kg seed per hectare.[^assefa-barley2021]

<a id="ethiopian-trial-soils"></a>
The study identifies Nitisols at Goshebado and Cambisols at Gudoberet.[^assefa-barley2021]

The randomized block experiment tested sulfur treatments over three seasons at two sites. Row spacing and seed rate were fixed management choices, not the factors being optimized. They do not establish that this cultivar is hulless, that these settings fit a home bed, or that the Idaho seed-count rate converts to this mass rate. Keep this branch separate from the southern Idaho spring hulless procedure.

Before repeating a local route, obtain cultivar identity/seed quality, sowing date/depth, water and weed management, and a locally interpreted soil test. The study's incomplete management description cannot supply those missing operations. Its fertilizer wording has unresolved inconsistencies recorded in the source notes; no fertilizer treatment is prescribed here.

## Unresolved inputs

A fixed watering volume, fertilizer dose, weed-control operation, local calendar and cultivar-specific maturity are not established here. Resolve them with local agronomy and the actual soil/seed tests. No pesticide or growth-regulator prescription is imported. [Harvest planning](harvest-hulless-barley.md) must be resolved before scaling a food crop. Record sowing, emergence, growth stages and interventions separately from outcomes.

[Crop card](../crops/barley.md) · [Source notes](../sources/barley-research.md).


[^rhs-barley]: [RHS — Hordeum vulgare](https://www.rhs.org.uk/plants/277900/hordeum-vulgare/details).
[^idaho-barley2025]: [Spackman et al., University of Idaho — BUL 1089, Spring Hulless Food Barley Production Quick Facts (January 2025)](https://content-hub.uidaho.edu/api/public/content/17c122acefe641e4aa2862967d572b13?v=f0a7f6b5).
[^vt-hulless2024]: [Thomason et al., Virginia Cooperative Extension — Growing Hulless Barley in the Mid-Atlantic (reviewed June 2024)](https://www.pubs.ext.vt.edu/424/424-022/424-022.html).

[^wada-barley2022]: [Wada et al. (2022) — Farmers’ knowledge on cultivation, utilization and conservation practices of barley in three selected districts in Ethiopia](https://pmc.ncbi.nlm.nih.gov/articles/PMC9441066/).

[^assefa-barley2021]: [Assefa, Shewangizaw, Yassin and Getaneh (2021) — Food-barley sulfur field experiment in the North Central Highland of Ethiopia](https://link.springer.com/article/10.1007/s12892-021-00094-5).
