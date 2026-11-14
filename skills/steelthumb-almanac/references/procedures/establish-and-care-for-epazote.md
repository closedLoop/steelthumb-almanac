---
type: Procedure
title: Establish epazote and care for the leaf crop
description: Supplier row sowing with moisture, spread and leaf-damage checks.
status: draft
sources:
- id: wcs-epazote
  title: West Coast Seeds — How to Grow Epazote, April 15, 2021
  resource: https://www.westcoastseeds.com/blogs/how-to-grow/grow-epazote
- id: ncsu-epazote
  title: NC State Extension Plant Toolbox — Dysphania ambrosioides
  resource: https://plants.ces.ncsu.edu/plants/dysphania-ambrosioides/
- id: pvamu-epazote
  title: Ampim and Rivera-Ocasio — Epazote, Prairie View A&M University
  resource: https://www.pvamu.edu/cafnr/wp-content/uploads/sites/27/Fact-Sheet-Epazote.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: West Coast Seeds allows indoor sowing in mid-spring or outdoor sowing once soil warms in
      late spring or early summer.
    applicability:
      conditions: Supplier northern-season guidance; use local warmth rather than exporting calendar months.
    evidence:
    - source_id: wcs-epazote
      relation: supports
      locator: Timing
  - id: placement
    kind: recommendation
    statement: Press epazote seed into the soil, barely cover it and maintain moisture until germination.
    applicability:
      conditions: West Coast Seeds sowing branch; qualitative shallow covering.
    evidence:
    - source_id: wcs-epazote
      relation: supports
      locator: Starting
  - id: temperature
    kind: recommendation
    statement: West Coast Seeds gives 21°C as the optimum germination temperature for epazote.
    applicability:
      conditions: Supplier germination guidance; no tested temperature response curve.
    evidence:
    - source_id: wcs-epazote
      relation: supports
      locator: Timing
    quantity:
      property: germination_temperature
      unit: degC
      value: 21
      basis: Germination environment; source does not explicitly distinguish air from medium.
  - id: spacing
    kind: recommendation
    statement: Thin or transplant epazote to 15 cm apart within the row.
    applicability:
      conditions: West Coast Seeds row layout; not a pot count or microgreen density.
    evidence:
    - source_id: wcs-epazote
      relation: supports
      locator: Starting
    quantity:
      property: within_row_spacing
      unit: cm
      value: 15
      basis: Within-row spacing; row width not supplied.
  - id: site
    kind: recommendation
    statement: NC State describes full sun and moderately fertile, moist, well-drained soil for epazote.
    applicability:
      conditions: General species guidance combined editorially with supplier sowing.
    evidence:
    - source_id: ncsu-epazote
      relation: supports
      locator: Description, site paragraph
  - id: reseeding
    kind: descriptive
    statement: Epazote readily reseeds.
    applicability:
      conditions: Seed-mediated spread; not proof of legal invasive status in every region.
    evidence:
    - source_id: ncsu-epazote
      relation: supports
      locator: Description, first paragraph
  - id: leaf-miners
    kind: descriptive
    statement: Prairie View A&M lists leaf-mining fly larvae among potential epazote pests.
    applicability:
      conditions: Pest association; a mined leaf still needs local identification.
    evidence:
    - source_id: pvamu-epazote
      relation: supports
      locator: PDF page 2 — Potential pests and diseases
  relations:
  - predicate: applies_to
    target: /crops/epazote.md
---

# Establish epazote and care for the leaf crop

Have authenticated seed, a warm sunny location, fine prepared soil or drained nursery trays, water and a label. For nursery starting, select a seed-starting medium from its instructions; the precise medium recipe is not established by the supplier page.

<a id="season"></a>
West Coast Seeds allows indoor sowing in mid-spring or outdoor sowing once soil warms in late spring or early summer.[^wcs-epazote]

<a id="placement"></a>
Press epazote seed into the soil, barely cover it and maintain moisture until germination.[^wcs-epazote]

<a id="temperature"></a>
West Coast Seeds gives 21°C as the optimum germination temperature for epazote.[^wcs-epazote]

<a id="spacing"></a>
Thin or transplant epazote to 15 cm apart within the row.[^wcs-epazote]

<a id="site"></a>
NC State describes full sun and moderately fertile, moist, well-drained soil for epazote.[^ncsu-epazote]

Editorial implementation: prepare the chosen nursery or bed, place seed as directed and water gently so the small seeds remain in place. Label lot and date, observe emergence and maintain the selected spacing. If nursery-grown, acclimate rooted seedlings to their destination and set them at their previous soil level; this handling is a disclosed adaptation, not a separate epazote transplant trial. Record actual dates and growth rather than promising a fixed first harvest.

Keep weeds from crowding seedlings. Check root-zone moisture and drainage before watering; a wet root zone and a dry one need different responses to wilting. Choose any fertilizer using the actual soil/medium and product information. The sources do not establish a universal feeding dose or irrigation volume. Final container dimensions, planting count and feeding remain unresolved; do not convert row spacing alone into a proven pot layout.

## Spread and leaf-damage checks

<a id="reseeding"></a>
Epazote readily reseeds.[^ncsu-epazote]

<a id="leaf-miners"></a>
Prairie View A&M lists leaf-mining fly larvae among potential epazote pests.[^pvamu-epazote]

Editorial containment: for a leaf-purpose planting, remove developing flower stalks before seed dispersal and monitor surrounding soil for volunteers; a pot alone does not catch dispersed seed. Prairie View A&M also advises pruning the central stem and flowers under Caring for the growing plant.[^pvamu-epazote]

Distinguish tunnels inside leaves from holes through them and from yellowing without feeding marks. Retain a labeled sample or photograph and ask a local crop adviser to identify suspected miners before choosing control; no epazote-specific pesticide prescription is supplied. Check new leaves after any action and record whether fresh damage appears. Persistent decline without insects needs soil/root and disease assessment, not automatic pest treatment.

[Harvest](harvest-epazote-leaves.md) · [Crop hub](../crops/epazote.md).


[^wcs-epazote]: [West Coast Seeds — How to Grow Epazote, April 15, 2021](https://www.westcoastseeds.com/blogs/how-to-grow/grow-epazote).
[^ncsu-epazote]: [NC State Extension Plant Toolbox — Dysphania ambrosioides](https://plants.ces.ncsu.edu/plants/dysphania-ambrosioides/).
[^pvamu-epazote]: [Ampim and Rivera-Ocasio — Epazote, Prairie View A&M University](https://www.pvamu.edu/cafnr/wp-content/uploads/sites/27/Fact-Sheet-Epazote.pdf).
