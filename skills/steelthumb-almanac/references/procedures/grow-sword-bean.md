---
type: Procedure
title: Establish and observe sword bean for tender pods
description: Partial ground establishment with an explicitly separate SBS 1 harvest branch.
status: draft
sources:
- id: nparks-sword
  title: NParks — Canavalia gladiata, species record updated 20 March 2023
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/5/2/5203
- id: inrae-sword
  title: INRAE Ephytia Tropilég — Sword bean, updated 25 July 2022
  resource: https://ephytia.inrae.fr/en/C/24351/Tropileg-Sword-bean
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: NParks describes a sunny, humid site and well-drained, fertile loam for sword bean.
    applicability:
      conditions: Singapore Canavalia gladiata reference, not a container or irrigation recipe.
    evidence:
    - source_id: nparks-sword
      relation: supports
      locator: Cultivation; Plant Care and Propagation — Rootzone Tolerance
  - id: sow
    kind: recommendation
    statement: INRAE specifies direct sowing 5–8 cm deep, rows 75–90 cm apart and plants 45–60 cm apart.
    applicability:
      conditions: Source groups Canavalia gladiata and C. ensiformis; not SBS 1-specific.
    evidence:
    - source_id: inrae-sword
      relation: supports
      locator: Seed characteristics
    quantity:
      property: sowing_depth
      unit: cm
      min: 5
      max: 8
      basis: Grouped-species ground guidance; not interchangeable with ECHO’s shallower jack-bean route.
  relations:
  - predicate: applies_to
    target: /crops/sword-bean.md
---

# Establish and observe sword bean for tender pods

## Choose the route

Use labeled Canavalia gladiata planting stock with a stated food purpose and regional supplier instructions. Prepare a measured, draining bed, labels and water access. Confirm whether the selection climbs and arrange cultivar-appropriate support before planting; trellis dimensions and loading are not established here. Confirm local irrigation, nutrition and season suitability. The [food preparation boundary](../guides/canavalia-food-boundaries.md) remains unresolved.

<a id="site"></a>
NParks describes a sunny, humid site and well-drained, fertile loam for sword bean.[^nparks-sword]

<a id="sow"></a>
INRAE specifies direct sowing 5–8 cm deep, rows 75–90 cm apart and plants 45–60 cm apart.[^inrae-sword]

The site and sowing sources are a disclosed advisory combination, not a jointly tested package. Editorial execution: mark the selected layout, sow, cover, label and record emergence. The generic INRAE branch and [TNAU SBS 1 spacing](../cultivars/sword-bean-sbs-1.md#layout) are alternatives with different scope. The SBS 1 branch still needs a supported planting depth; do not mix settings silently.

## Observe, collect and follow up

For authenticated SBS 1, use the [cultivar’s sowing-based interval](../cultivars/sword-bean-sbs-1.md#pods) as a prompt to inspect pods, not as proof of readiness in every climate. Editorial collection adaptation: support a selected tender pod and clip its stalk with clean cutting tools; retain its cultivar, date and stage record. TNAU supplies the tender-pod timing, not this clipping technique. This is not a preparation method or confirmation of food suitability.

If there are no pods, distinguish absent flowers from flowers without pod formation. Record sowing date, cultivar identity, growth habit, flowering, light exposure and moisture history; obtain local advice rather than declaring photoperiod, pollination or nutrition to be the cause. For other selections, the SBS 1 date is not a diagnostic deadline. Later observations should record new flowers and pods separately. No pesticide or fertilizer rescue is prescribed without diagnosis and product/site evidence.

Support design, detailed pest diagnosis, harvest handling, food preparation, measured storage, containers and protected/soilless production remain open. [Crop hub](../crops/sword-bean.md) · [Source scope](../sources/canavalia-research.md).


[^nparks-sword]: [NParks — Canavalia gladiata, species record updated 20 March 2023](https://www.nparks.gov.sg/florafaunaweb/flora/5/2/5203).
[^inrae-sword]: [INRAE Ephytia Tropilég — Sword bean, updated 25 July 2022](https://ephytia.inrae.fr/en/C/24351/Tropileg-Sword-bean).
