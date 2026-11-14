---
type: Procedure
title: Establish and monitor Indian long pepper
description: TNAU plains branch with explicit planting and water limitations.
status: draft
sources:
- id: tnau-long
  title: TNAU — Indian long pepper (Tippili)
  resource: https://agritech.tnau.ac.in/horticulture/horti_medicinal%20crops_tippili.html
- id: kau-long
  title: Kerala Agricultural University — Thippali
  resource: https://old.celkau.in/Crops/Medicinal%20Plants/Thippali.aspx
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stock
    kind: recommendation
    statement: Establish Indian long pepper from rooted cuttings.
    applicability:
      conditions: Field establishment, not a rooting protocol.
    evidence:
    - source_id: tnau-long
      relation: supports
      locator: Seed and sowing
  - id: site
    kind: recommendation
    statement: Use well-drained loamy soil rich in organic matter.
    applicability:
      conditions: Regional Indian crop guidance.
    evidence:
    - source_id: tnau-long
      relation: supports
      locator: Soil and Climate
  - id: layout
    kind: recommendation
    statement: TNAU gives 60 × 30 cm spacing for plains cultivation.
    applicability:
      conditions: Separate from its 2 × 2 m hill branch; axes are not labeled.
    evidence:
    - source_id: tnau-long
      relation: supports
      locator: Spacing
    quantity:
      property: layout_long_axis
      unit: cm
      value: 60
      basis: Paired with 30 cm short axis; source does not identify row versus plant axis.
  - id: pit
    kind: recommendation
    statement: Prepare 15 cm-deep pits and place rooted cuttings in their centers.
    applicability:
      conditions: Excavation dimension, not required stem burial.
    evidence:
    - source_id: tnau-long
      relation: supports
      locator: Planting
    quantity:
      property: pit_depth
      unit: cm
      value: 15
      basis: Prepared field pit, not root collar depth.
  - id: care
    kind: recommendation
    statement: Weed and earth up during the first three months; mulch with dry leaves.
    applicability:
      conditions: Regional establishment care.
    evidence:
    - source_id: tnau-long
      relation: supports
      locator: After cultivation
    quantity:
      property: initial_care_period
      unit: month
      value: 3
      basis: After establishment; not time to harvest.
  - id: wet-nursery
    kind: descriptive
    statement: KAU warns that excess nursery moisture can cause Phytophthora wilt.
    applicability:
      conditions: Nursery risk statement, not diagnosis of any wilting plant.
    evidence:
    - source_id: kau-long
      relation: supports
      locator: Nursery preparation
  relations:
  - predicate: applies_to
    target: /crops/long-pepper.md
---

# Establish and monitor Indian long pepper

Start with identified healthy rooted stock, a prepared drained bed, water access, mulch and an amendment plan based on the site. Ask the nursery for cultivar and known sex; a leaf-only cutting does not demonstrate future fruit production. Retain that uncertainty in the planting record.

<a id="stock"></a>
Establish Indian long pepper from rooted cuttings.[^tnau-long]

<a id="site"></a>
Use well-drained loamy soil rich in organic matter.[^tnau-long]

<a id="layout"></a>
TNAU gives 60 × 30 cm spacing for plains cultivation.[^tnau-long]

<a id="pit"></a>
Prepare 15 cm-deep pits and place rooted cuttings in their centers.[^tnau-long]

<a id="care"></a>
Weed and earth up during the first three months; mulch with dry leaves.[^tnau-long]

Editorial placement: mark the selected layout, prepare pits and place each rooted unit without burying the stem below its nursery medium level. Settle soil around the roots and water. Pit preparation is not a recommendation to bury the collar by the full pit depth. Keep the stock label with the planting date.

The source separates plains and hill settings and regional planting seasons. This procedure uses the plains branch; it does not average the two layouts. Arrange appropriate partial shade with local guidance rather than importing black-pepper support-tree spacing. Bed dimensions, fertilizer amounts and irrigation volumes remain site inputs. Choose a current local soil-based amendment plan and inspect moisture before watering; a calendar interval alone does not establish water need.

## Investigate and follow up

<a id="wet-nursery"></a>
KAU warns that excess nursery moisture can cause Phytophthora wilt.[^kau-long]

Editorial checks: distinguish dry-medium wilt from saturated-medium wilt, collar or root decay and leaf lesions. Improve drainage where water stagnates, exclude suspect plants from propagation and obtain a plant-health diagnosis for persistent decline. The cited nursery warning does not justify diagnosing every field loss as Phytophthora, nor does it establish a chemical treatment.

If there are no fruiting spikes, record plant age, stock identity, whether flowers are present and whether they are male or female. The [crop's separate-sex biology](../crops/long-pepper.md#sex) makes planting history relevant, but the required pollinator access, sex ratio and compatibility have not been established in this collection. Seek reproductive guidance before adding fertilizer or promising that a second plant solves the problem.

Record subsequent root-zone conditions, new growth and spike development separately from interventions. [Harvest spikes](harvest-indian-long-pepper-spikes.md) · [Crop](../crops/long-pepper.md).


[^tnau-long]: [TNAU — Indian long pepper (Tippili)](https://agritech.tnau.ac.in/horticulture/horti_medicinal%20crops_tippili.html).
[^kau-long]: [Kerala Agricultural University — Thippali](https://old.celkau.in/Crops/Medicinal%20Plants/Thippali.aspx).
