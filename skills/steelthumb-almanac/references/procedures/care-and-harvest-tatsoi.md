---
type: Procedure
title: Care for and harvest tatsoi baby leaves
description: Maintain moisture, investigate pest or flowering changes and cut leaves while retaining the
  base.
status: draft
sources:
- id: sare-tatsoi
  title: Jean-Paul Courtens — Tatsoi, Northeast Crop Production and Harvest Manual, 2025
  resource: https://www.sare.org/publications/northeast-crop-production-harvest-manual/tatsoi/
- id: rhs-flea
  title: RHS Advice Team — Flea beetles on brassicas and allied plants
  resource: https://www.rhs.org.uk/biodiversity/flea-beetles-on-brassicas-and-allied-plants
- id: ontario-tatsoi
  title: OMAFRA — Tah Tsai, October 2012
  resource: https://omafra.gov.on.ca/CropOp/en/spec_veg/brassicas/taht.html
- id: johnny-tatsoi
  title: Johnny’s Selected Seeds — Tatsoi Organic, product 2897
  resource: https://www.johnnyseeds.com/vegetables/greens/asian-greens/tatsoi-organic-asian-green-seed-2897.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Courtens advises frequent irrigation, with frequency adjusted for soil, evaporation, rain
      and crop needs.
    applicability:
      conditions: Northeastern US soil-grown tatsoi, 2025.
    evidence:
    - source_id: sare-tatsoi
      relation: supports
      locator: Other cultural practices
  - id: flea-signs
    kind: descriptive
    statement: Small rounded leaf holes together with small beetles jumping when disturbed are signs to
      investigate for flea beetles.
    applicability:
      conditions: Brassica flea-beetle guidance, UK; signs are not a laboratory identification.
    evidence:
    - source_id: rhs-flea
      relation: supports
      locator: Quick facts; Symptoms
  - id: cover
    kind: recommendation
    statement: Courtens recommends covering tatsoi with row cover or insect netting before emergence,
      or immediately after transplanting, and keeping it covered until harvest.
    applicability:
      conditions: Northeastern US tatsoi exclusion branch; pesticide alternatives not adopted.
    evidence:
    - source_id: sare-tatsoi
      relation: supports
      locator: Insect and disease protection — Flea beetles
  - id: bolting
    kind: descriptive
    statement: OMAFRA identifies early cold, temperature extremes, poor soil or nutrition, and long days
      as possible contributors to premature tatsoi seedstalk development.
    applicability:
      conditions: Ontario profile, 2012; multiple possible contributors, not a diagnosis from appearance
        alone.
    evidence:
    - source_id: ontario-tatsoi
      relation: supports
      locator: Special Notes
  - id: baby-cut
    kind: recommendation
    statement: For baby leaves around 3–6 inches long, Johnny’s directs a knife cut above the basal plate
      to allow another harvest.
    applicability:
      conditions: Tatsoi baby leaves in soil; Johnny’s product 2897 and its shared baby-leaf Brassica
        directions.
    evidence:
    - source_id: johnny-tatsoi
      relation: supports
      locator: HARVEST
    quantity:
      property: leaf_length_at_harvest
      unit: in
      min: 3
      max: 6
      basis: Baby-leaf readiness range, not cut height above soil.
  relations:
  - predicate: applies_to
    target: /crops/tatsoi.md
---

# Care for and harvest tatsoi baby leaves

Start with the [selected soil sowing route](sow-tatsoi.md). Have irrigation, suitable exclusion mesh and a clean sharp knife. Record crop stage and recent conditions before changing care.

<a id="water"></a>
Courtens advises frequent irrigation, with frequency adjusted for soil, evaporation, rain and crop needs.[^sare-tatsoi]

<a id="flea-signs"></a>
Small rounded leaf holes together with small beetles jumping when disturbed are signs to investigate for flea beetles.[^rhs-flea]

<a id="cover"></a>
Courtens recommends covering tatsoi with row cover or insect netting before emergence, or immediately after transplanting, and keeping it covered until harvest.[^sare-tatsoi]

<a id="bolting"></a>
OMAFRA identifies early cold, temperature extremes, poor soil or nutrition, and long days as possible contributors to premature tatsoi seedstalk development.[^ontario-tatsoi]

<a id="baby-cut"></a>
For baby leaves around 3–6 inches long, Johnny’s directs a knife cut above the basal plate to allow another harvest.[^johnny-tatsoi]

## Inspect, respond and follow up

Editorial moisture check: inspect the root zone as well as the surface and adjust irrigation after rain. The source gives no universal litres per plant or fixed weekly schedule. Persistent wilt in wet soil needs drainage/root-health investigation rather than automatic extra water. Soil/product-specific fertility remains a prerequisite, not a dose inferred from leaf colour.

Inspect new damage and look for the jumping beetles; holes alone can have other causes. Check that mesh is intact and its edges exclude pests, and inspect underneath before enclosing an already infested crop. That inspection is editorial implementation of exclusion, not proof that covers eradicate existing beetles. Compare damage on subsequent leaves. Heavy damage or unidentified insects require local diagnosis; no chemical treatment is specified.

Distinguish an emerging flower stalk from foliage with holes or wilt. Review cold exposure, subsequent temperature changes, day length and soil/water history before attributing bolting to one cause. Editorial response: plan replacement sowing in a better-matched local window rather than promise that removing a stalk restores leaf quality. Record the next planting separately.

## Cut and assess recovery

Select sound leaves at the stated size. Locate the plant base before cutting; do not translate leaf length into a cut height. Retain the basal growing region for the repeat-cut branch. Observe regrowth and harvest again only when usable leaves reach the intended size; a supplier interval is not a guaranteed recovery time. If growth is weak, pause cutting and examine moisture, root condition, flowering and pest damage.

This procedure does not supply a mature-rosette uprooting/cutting route, washing-sanitizer recipe, storage shelf life or microgreen food-safety protocol. [Crop](../crops/tatsoi.md) · [Sources and unresolved timing](../sources/tatsoi-research.md).


[^sare-tatsoi]: [Jean-Paul Courtens — Tatsoi, Northeast Crop Production and Harvest Manual, 2025](https://www.sare.org/publications/northeast-crop-production-harvest-manual/tatsoi/).
[^rhs-flea]: [RHS Advice Team — Flea beetles on brassicas and allied plants](https://www.rhs.org.uk/biodiversity/flea-beetles-on-brassicas-and-allied-plants).
[^ontario-tatsoi]: [OMAFRA — Tah Tsai, October 2012](https://omafra.gov.on.ca/CropOp/en/spec_veg/brassicas/taht.html).
[^johnny-tatsoi]: [Johnny’s Selected Seeds — Tatsoi Organic, product 2897](https://www.johnnyseeds.com/vegetables/greens/asian-greens/tatsoi-organic-asian-green-seed-2897.html).
