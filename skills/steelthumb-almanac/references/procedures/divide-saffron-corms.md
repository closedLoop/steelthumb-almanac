---
type: Procedure
title: Lift and renew saffron corms
description: Recover sound dormant planting stock from an established saffron bed.
status: draft
sources:
- id: uvm-corm
  title: Skinner, Parker, Chapple-Sokol and Ghalehgolabbehbahani — Saffron Corm Harvesting, July 2021
  resource: https://www.uvm.edu/~saffron/pages/factsheets/Cormharvesting2021.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: renewal
    kind: recommendation
    statement: UVM generally recommends renewing a saffron bed after 4–5 years, because multiplying corms
      become crowded and rise toward the surface.
    applicability:
      conditions: UVM northern Vermont saffron guidance; Crocus sativus, outdoor or protected soil as
        specified. Calendars are regional.
    evidence:
    - source_id: uvm-corm
      relation: supports
      locator: p. 1, opening paragraph
    quantity:
      property: bed_renewal_interval
      unit: year
      min: 4
      max: 5
      basis: General regional recommendation; inspect actual bed condition.
  - id: lift
    kind: recommendation
    statement: During dormancy, carefully lift soil and corms with a shovel, avoiding cuts; gently sieve
      the soil away.
    applicability:
      conditions: UVM northern Vermont saffron guidance; Crocus sativus, outdoor or protected soil as
        specified. Calendars are regional.
    evidence:
    - source_id: uvm-corm
      relation: supports
      locator: p. 1, harvesting steps 1–3
  - id: sort
    kind: recommendation
    statement: Keep the protective brown husk; discard cut, soft, rotten or diseased corms away from the
      bed and compost.
    applicability:
      conditions: UVM northern Vermont saffron guidance; Crocus sativus, outdoor or protected soil as
        specified. Calendars are regional.
    evidence:
    - source_id: uvm-corm
      relation: supports
      locator: p. 2, steps 5–6
  - id: storage
    kind: recommendation
    statement: Dry and hold sound corms around 75°F (24°C), protected from rodents; replant once fully
      dry.
    applicability:
      conditions: UVM northern Vermont saffron guidance; Crocus sativus, outdoor or protected soil as
        specified. Calendars are regional.
    evidence:
    - source_id: uvm-corm
      relation: supports
      locator: p. 2, step 6
    quantity:
      property: corm_storage_temperature
      unit: degF
      value: 75
      basis: Approximate room-temperature recommendation, not spice storage.
  - id: size
    kind: recommendation
    statement: Corms larger than 8 cm in circumference are generally suitable for planting, but may still
      not flower in their first year.
    applicability:
      conditions: UVM northern Vermont saffron guidance; Crocus sativus, outdoor or protected soil as
        specified. Calendars are regional.
    evidence:
    - source_id: uvm-corm
      relation: supports
      locator: p. 2, step 7
    quantity:
      property: planting_corm_circumference_boundary
      unit: cm
      value: 8
      basis: Greater-than boundary, circumference rather than diameter; not guaranteed flowering.
  relations:
  - predicate: applies_to
    target: /crops/saffron.md
---

# Lift and renew saffron corms


## Prerequisites

A labeled [saffron](../crops/saffron.md) bed with leaves dried into [dormancy](care-for-saffron.md#dormancy), known planting depth, shovel, sieve, collecting tray and rodent-protected drying/storage space. This is propagation stock, not edible corm harvest.

## Steps

<a id="renewal"></a>
UVM generally recommends renewing a saffron bed after 4–5 years, because multiplying corms become crowded and rise toward the surface.[^uvm-corm]

<a id="lift"></a>
During dormancy, carefully lift soil and corms with a shovel, avoiding cuts; gently sieve the soil away.[^uvm-corm]

<a id="sort"></a>
Keep the protective brown husk; discard cut, soft, rotten or diseased corms away from the bed and compost.[^uvm-corm]

<a id="storage"></a>
Dry and hold sound corms around 75°F (24°C), protected from rodents; replant once fully dry.[^uvm-corm]

<a id="size"></a>
Corms larger than 8 cm in circumference are generally suitable for planting, but may still not flower in their first year.[^uvm-corm]

Start excavation outside the known corm position and expose the clump gradually; the source's top-layer removal dimensions must not be copied onto a shallower or upward-migrating bed. This is an editorial adjustment to avoid cutting stock. Sort sizes separately and retain bed/lot labels. Smaller corms need a grow-on plan rather than a promised flower harvest.

## Follow-up

Return sound dry corms to the [planting route](plant-saffron.md) without overwintering them unplanted for spring. Record damage and rot separately from the naturally shriveled old parent corm. Repeated soft losses call for drainage and disease assessment before reusing the same conditions. Nursery density for small corms, controlled storage humidity and certified disease-free propagation remain unresearched here.


[^uvm-corm]: [Skinner, Parker, Chapple-Sokol and Ghalehgolabbehbahani — Saffron Corm Harvesting, July 2021](https://www.uvm.edu/~saffron/pages/factsheets/Cormharvesting2021.pdf).
