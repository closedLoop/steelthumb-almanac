---
type: Procedure
title: Sow tatsoi for baby leaves
description: Prepare a soil bed and choose a harvest-purpose-specific seed layout.
status: draft
sources:
- id: rhs-tatsoi
  title: RHS — Brassica rapa var. rosularis
  resource: https://www.rhs.org.uk/plants/280713/brassica-rapa-var-rosularis/details
- id: sare-tatsoi
  title: Jean-Paul Courtens — Tatsoi, Northeast Crop Production and Harvest Manual, 2025
  resource: https://www.sare.org/publications/northeast-crop-production-harvest-manual/tatsoi/
- id: johnny-tatsoi
  title: Johnny’s Selected Seeds — Tatsoi Organic, product 2897
  resource: https://www.johnnyseeds.com/vegetables/greens/asian-greens/tatsoi-organic-asian-green-seed-2897.html
- id: ontario-tatsoi
  title: OMAFRA — Tah Tsai, October 2012
  resource: https://omafra.gov.on.ca/CropOp/en/spec_veg/brassicas/taht.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: RHS lists full sun and moist, well-drained soil for tatsoi.
    applicability:
      conditions: UK horticultural profile under Brassica rapa var. rosularis.
    evidence:
    - source_id: rhs-tatsoi
      relation: supports
      locator: Position; Growing Conditions
  - id: bed
    kind: recommendation
    statement: For direct-sown tatsoi, Courtens specifies a fine, firm seedbed and soil-test-based compost
      decisions.
    applicability:
      conditions: Northeastern US production manual, 2025.
    evidence:
    - source_id: sare-tatsoi
      relation: supports
      locator: Production — Soil preparation
  - id: baby-sow
    kind: recommendation
    statement: For baby leaves, sow ¼ inch deep, 3–5 seeds per inch of row, with rows at least 2 inches
      apart.
    applicability:
      conditions: Tatsoi baby leaves in soil; Johnny’s product 2897 and its shared baby-leaf Brassica
        directions.
    evidence:
    - source_id: johnny-tatsoi
      relation: supports
      locator: Growing Information — DIRECT SEEDING
    quantity:
      property: sowing_depth
      unit: in
      value: 0.25
      basis: Baby-leaf soil sowing; density and minimum row spacing are preserved in the statement.
  - id: ontario-layout
    kind: recommendation
    statement: OMAFRA gives 20 cm between plants and 45–60 cm between rows for its Ontario field crop.
    applicability:
      conditions: Ontario field Tah Tsai profile, 2012; not the supplier baby-leaf density.
    evidence:
    - source_id: ontario-tatsoi
      relation: supports
      locator: In-row spacing; Between row spacing
    quantity:
      property: plant_spacing
      unit: cm
      value: 20
      basis: Within row; between-row range is separate.
  relations:
  - predicate: applies_to
    target: /crops/tatsoi.md
---

# Sow tatsoi for baby leaves

Have labeled seed, a prepared soil bed, water and crop-protection mesh if needed. Record sowing date and intended baby-leaf harvest. Match the sowing window to the actual local packet and climate; no global calendar is implied.

<a id="site"></a>
RHS lists full sun and moist, well-drained soil for tatsoi.[^rhs-tatsoi]

<a id="bed"></a>
For direct-sown tatsoi, Courtens specifies a fine, firm seedbed and soil-test-based compost decisions.[^sare-tatsoi]

<a id="baby-sow"></a>
For baby leaves, sow ¼ inch deep, 3–5 seeds per inch of row, with rows at least 2 inches apart.[^johnny-tatsoi]

<a id="ontario-layout"></a>
OMAFRA gives 20 cm between plants and 45–60 cm between rows for its Ontario field crop.[^ontario-tatsoi]

## Establish the selected route

Use the dense baby-leaf settings for that harvest purpose. Editorial implementation: mark rows, place seeds at the stated depth, cover gently and water without washing them out. Check seed-zone moisture and drainage; avoid allowing it to dry during establishment or leaving standing water. Record emergence separately from sowing. Obtain germination-temperature and expected-emergence guidance from the actual packet before diagnosing a delayed stand.

The Ontario layout is a separate field branch, not thinning instructions for the dense baby-leaf bed. Its profile supplies no sowing depth in that branch; a complete Ontario full-size route still needs local stock instructions and physical head-harvest guidance. Do not average the two densities.

Resolve soil amendments from a soil test and an applicable local recommendation. No fertilizer product dose is established here. Container depth, medium volume and feeding are unresolved: RHS listing patio/container use is not a dimensional setup. Greenhouse or tunnel protection also needs local light/temperature/ventilation settings before overwintering can be claimed.

Apply the [pest protection and moisture checks](care-and-harvest-tatsoi.md) during establishment. If the stand is poor, compare moisture, depth, temperature and visible feeding; investigate before reseeding under identical conditions. [Crop](../crops/tatsoi.md) · [Sources](../sources/tatsoi-research.md).


[^rhs-tatsoi]: [RHS — Brassica rapa var. rosularis](https://www.rhs.org.uk/plants/280713/brassica-rapa-var-rosularis/details).
[^sare-tatsoi]: [Jean-Paul Courtens — Tatsoi, Northeast Crop Production and Harvest Manual, 2025](https://www.sare.org/publications/northeast-crop-production-harvest-manual/tatsoi/).
[^johnny-tatsoi]: [Johnny’s Selected Seeds — Tatsoi Organic, product 2897](https://www.johnnyseeds.com/vegetables/greens/asian-greens/tatsoi-organic-asian-green-seed-2897.html).
[^ontario-tatsoi]: [OMAFRA — Tah Tsai, October 2012](https://omafra.gov.on.ca/CropOp/en/spec_veg/brassicas/taht.html).
