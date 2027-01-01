---
type: Procedure
title: Pack rutabagas for household root-cellar storage
description: OSU sawdust packing with traced Missouri storage targets and an explicit humidity alternative.
status: draft
sources:
- id: osu-rutabaga-home
  title: Todd Anderson — Rutabagas harvest and storage suggestions?, OSU Extension; revised January 2026
  resource: https://extension.oregonstate.edu/ask-extension/featured/rutabagas-harvest-storage-suggestions
- id: mu-root-cellars
  title: MU Extension — Home Storage of Fruits and Vegetables in Root Cellars, MP562; reviewed January
    2023 by Leslie Bertsch
  resource: https://extension.missouri.edu/publications/mp562
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: trim
    kind: recommendation
    statement: Cut the foliage back to 1 inch above the root.
    applicability:
      conditions: Lifted rutabaga roots; household cellar branch, not guaranteed shelf life.
    evidence:
    - source_id: osu-rutabaga-home
      relation: supports
      locator: Storing rutabagas
  - id: pack
    kind: recommendation
    statement: Pack roots in barely moist sawdust in a bin, keeping the roots from touching.
    applicability:
      conditions: Lifted rutabaga roots; household cellar branch, not guaranteed shelf life.
    evidence:
    - source_id: osu-rutabaga-home
      relation: supports
      locator: Storing rutabagas
  - id: conditions
    kind: descriptive
    statement: Missouri’s root-cellar guidance lists 32–40°F and 90–95% relative humidity for rutabagas.
    applicability:
      conditions: Lifted rutabaga roots; household cellar branch, not guaranteed shelf life.
    evidence:
    - source_id: mu-root-cellars
      relation: supports
      locator: Root Cellar storage requirements — Rutabaga
  relations:
  - predicate: applies_to
    target: /crops/rutabaga.md
---

# Pack rutabagas for household root-cellar storage

Use this task after [careful rutabaga harvest](harvest-rutabaga.md). Start with identified, intact roots accepted for storage and a suitable container, packing material and monitored location. Root cleaning and lot acceptance need a local handling plan; this task does not choose a washing protocol. It ends with a labeled packed lot and a plan to inspect it, not a promised storage duration.

## Confirm the location first

<a id="conditions"></a>
Missouri’s root-cellar guidance lists 32–40°F and 90–95% relative humidity for rutabagas.[^mu-root-cellars]

The OSU household answer explicitly refers to this Missouri guidance. This is one linked source lineage, not two independent storage experiments. Unit conversions: 32–40°F is approximately 0–4.4°C; 1 inch is 2.54 cm. Air relative humidity and the moisture of the packing material are different measurements.

Confirm that the intended space can stay frost-free and meet the selected conditions. Measure at the stored roots' location rather than assuming a room name establishes suitability. Resolve ventilation, measurement equipment and a regular inspection plan before packing. Do not apply a commercial humidity target to this packing method without a separate assessment; see the [source comparison](../sources/rutabaga-storage-research.md).

## Trim and pack

<a id="trim"></a>
Cut the foliage back to 1 inch above the root.[^osu-rutabaga-home]

<a id="pack"></a>
Pack roots in barely moist sawdust in a bin, keeping the roots from touching.[^osu-rutabaga-home]

Editorial implementation: arrange packing material between neighboring roots, check that contact has not occurred during filling, and record cultivar, harvest date, condition and packing date. The source does not quantify “barely moist”; no water-to-sawdust ratio or moisture percentage is invented. Confirm material suitability before using an unidentified sawdust supply.

## Inspect the lot

Check actual temperature/humidity and root condition under the agreed inspection plan. Record shrivelling, softening, visible decay, unintended growth or freezing separately; investigate the storage conditions and affected lot rather than assuming every defect has the same cause. Seek local postharvest advice when deterioration appears. These editorial checks are observations, not a treatment or food-safety clearance.

The [Ontario humidity discrepancy](../guides/rutabaga-ontario.md#chapter-humidity) remains open. This household branch does not settle commercial-storage requirements, prescribe waxing, or supply a shelf-life guarantee. [Crop overview](../crops/rutabaga.md).

[^osu-rutabaga-home]: [Todd Anderson — Rutabagas harvest and storage suggestions?, OSU Extension; revised January 2026](https://extension.oregonstate.edu/ask-extension/featured/rutabagas-harvest-storage-suggestions).

[^mu-root-cellars]: [MU Extension — Home Storage of Fruits and Vegetables in Root Cellars, MP562; reviewed January 2023 by Leslie Bertsch](https://extension.missouri.edu/publications/mp562).
