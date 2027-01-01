---
type: Procedure
title: Sow finger millet in a prepared Tamil Nadu nursery
description: Nursery sowing and initial channel watering, with separate preparation and transplanting
  prerequisites.
status: draft
sources:
- id: tnau-finger
  title: TNAU Agritech — Crop Production, Ragi; publication date unspecified
  resource: https://agritech.tnau.ac.in/agriculture/millets_ragi.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: rate
    kind: recommendation
    statement: Use 5 kg seed per 500 m² nursery.
    applicability:
      conditions: TNAU irrigated soil nursery; not trays or direct-sown grain.
    evidence:
    - source_id: tnau-finger
      relation: supports
      locator: I.1 nursery area and I.4 sowing rate
  - id: sow
    kind: recommendation
    statement: Make rills no deeper than 1 cm, broadcast seed, and level soil over it.
    applicability:
      conditions: TNAU irrigated soil nursery; not trays or direct-sown grain.
    evidence:
    - source_id: tnau-finger
      relation: supports
      locator: I.4 Sowing and covering the seeds
  - id: cover
    kind: recommendation
    statement: Cover exposed seed with powdered farmyard manure at 500 kg per 500 m² and lightly firm.
    applicability:
      conditions: TNAU irrigated soil nursery; not trays or direct-sown grain.
    evidence:
    - source_id: tnau-finger
      relation: supports
      locator: I.1 nursery area and I.4 covering
  - id: water
    kind: recommendation
    statement: Water through surrounding channels until beds are wet, then stop inflow.
    applicability:
      conditions: TNAU irrigated soil nursery; not trays or direct-sown grain.
    evidence:
    - source_id: tnau-finger
      relation: supports
      locator: I.5 Water management
  relations:
  - predicate: applies_to
    target: /crops/finger-millet.md
---

# Sow finger millet in a prepared Tamil Nadu nursery

[Finger millet crop and route overview](../crops/finger-millet.md).

This task establishes a nursery for the [TNAU transplanting method](transplant-finger-millet-tnau.md). Start with identified, locally suitable seed and a prepared raised soil bed with working irrigation channels. It is not a tray or hydroponic recipe.

## Prerequisites

Have nursery soil preparation, fertility, drainage, manure suitability and any locally required seed treatment resolved before sowing. This procedure does not reproduce the undated source's chemical or microbial treatment instructions. Measure the actual nursery area rather than the future main-field area, and obtain a local watering plan for the soil and weather. Use the [bed-forming task](form-finger-millet-nursery-beds.md) for the physical layout; fertility and treatment selection remain unresolved.

## Sow and water

<a id="rate"></a>

1. Use 5 kg seed per 500 m² nursery.[^tnau-finger]

<a id="sow"></a>

2. Make rills no deeper than 1 cm, broadcast seed, and level soil over it.[^tnau-finger]

<a id="cover"></a>

3. Cover exposed seed with powdered farmyard manure at 500 kg per 500 m² and lightly firm.[^tnau-finger]

<a id="water"></a>

4. Water through surrounding channels until beds are wet, then stop inflow.[^tnau-finger]

Arithmetic for measuring a smaller prepared nursery: the rates above equal 10 g seed and 1 kg covering manure per m². This is an area conversion, not a trial establishing performance at household scale. Keep the source nursery-area basis when scaling, and distinguish the covering material from basal fertility. The source does not explicitly separate gross nursery footprint from net sown-bed area in its rate denominator; confirm that basis locally before applying the conversion to a new layout.

## Inspect and follow up

Editorial implementation: label the nursery with cultivar and sowing date. Check for exposed seed, uneven coverage, channel blockage and areas that remain dry while others wet. Resolve uneven water delivery before repeating irrigation. Record emergence by location; if establishment is poor, inspect placement and moisture distribution before attributing it to seed quality or disease. Obtain local diagnosis for unexplained losses rather than increasing seed treatment or fertilizer blindly.

Continue the agreed nursery watering plan and inspect the developing stand. A calendar alone is not a substitute for that plan. The [transplant task](transplant-finger-millet-tnau.md#seedlings) owns the seedling-age selection; record days from sowing separately from days after transplanting. This sowing task does not establish a transplant-survival guarantee, a mature grain yield or complete nursery disease management.

[^tnau-finger]: [TNAU Agritech — Crop Production, Ragi](https://agritech.tnau.ac.in/agriculture/millets_ragi.html), I. Preparation of nursery, sections 1, 4 and 5; publication date unspecified.
