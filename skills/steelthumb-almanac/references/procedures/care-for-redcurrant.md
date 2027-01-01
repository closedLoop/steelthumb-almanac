---
type: Procedure
title: Care for redcurrants and investigate leaf loss
description: Separate ground/container water decisions, labeled feeding and an initial sawfly investigation.
status: draft
sources:
- id: ontario-currant
  title: OMAFRA (November 2022), factsheet 22-033 — Growing Currants and Gooseberries for Home Gardens
  resource: https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf
- id: rhs-red
  title: RHS Advice Team — How to grow redcurrants
  resource: https://www.rhs.org.uk/fruit/redcurrants/grow-your-own
- id: rhs-sawfly
  title: RHS Advice Team — Gooseberry sawfly
  resource: https://www.rhs.org.uk/biodiversity/gooseberry-sawfly
- id: rhs-white
  title: RHS Advice Team — How to grow whitecurrants
  resource: https://www.rhs.org.uk/fruit/whitecurrants/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ground-water
    kind: recommendation
    statement: Ontario guidance calls for about 25 mm weekly rain plus irrigation from bloom through harvest;
      water prolonged postharvest drought without stimulating late-fall growth.
    applicability:
      conditions: OMAFRA Ontario home-garden redcurrant guidance; ground-grown nursery plants.
    evidence:
    - source_id: ontario-currant
      relation: supports
      locator: Irrigation, PDF page 3
    quantity:
      property: weekly_total_water
      unit: mm/week
      value: 25
      basis: Approximate combined rain and irrigation during bloom-to-harvest; not a container dose.
  - id: pot-care
    kind: recommendation
    statement: Keep container compost evenly moist; during active growth, RHS offers fortnightly organic
      high-potassium liquid feeding. Use the actual product dilution.
    applicability:
      conditions: RHS UK redcurrant and whitecurrant guidance; pot-care applies only to containers.
    evidence:
    - source_id: rhs-red
      relation: supports
      locator: Watering; Feeding
    - source_id: rhs-white
      relation: supports
      locator: Watering; Feeding
    quantity:
      property: liquid_feed_interval
      unit: week
      value: 2
      basis: Active-growing-season option; concentration requires the product label.
  - id: sawfly
    kind: descriptive
    statement: Leaf loss with pale-green, black-spotted, black-headed larvae can indicate common gooseberry
      sawfly; other sawflies and moth larvae also feed on currants.
    applicability:
      conditions: RHS UK redcurrant and whitecurrant guidance; pot-care applies only to containers.
    evidence:
    - source_id: rhs-sawfly
      relation: supports
      locator: Symptoms
  - id: inspect-larvae
    kind: recommendation
    statement: Inspect leaves regularly, including the lower bush interior; tolerate sawflies where possible
      or remove larvae by hand when needed and practical.
    applicability:
      conditions: RHS UK redcurrant and whitecurrant guidance; pot-care applies only to containers.
    evidence:
    - source_id: rhs-sawfly
      relation: supports
      locator: Management; Biology
  - id: repot
    kind: recommendation
    statement: Repot container redcurrants and whitecurrants every few years, preferably in spring, using
      a larger pot and peat-free compost.
    applicability:
      conditions: RHS UK guidance for established container-grown redcurrants and whitecurrants; no cold-continental
        or hydroponic validation.
    evidence:
    - source_id: rhs-red
      relation: supports
      locator: Plant Care — Repotting
    - source_id: rhs-white
      relation: supports
      locator: Plant Care — Repotting
  - id: same-pot
    kind: recommendation
    statement: When a larger pot is impractical, RHS advises reusing the pot, replacing loose compost
      and trimming roots lightly.
    applicability:
      conditions: RHS UK guidance for established container-grown redcurrants and whitecurrants; no cold-continental
        or hydroponic validation.
    evidence:
    - source_id: rhs-red
      relation: supports
      locator: Plant Care — Repotting
    - source_id: rhs-white
      relation: supports
      locator: Plant Care — Repotting
  - id: topdress
    kind: recommendation
    statement: Between repotting years, remove the upper compost layer and replace it with fresh compost.
    applicability:
      conditions: RHS UK guidance for established container-grown redcurrants and whitecurrants; no cold-continental
        or hydroponic validation.
    evidence:
    - source_id: rhs-red
      relation: supports
      locator: Plant Care — Repotting
    - source_id: rhs-white
      relation: supports
      locator: Plant Care — Repotting
  relations:
  - predicate: applies_to
    target: /crops/redcurrant.md
  - predicate: applies_to
    target: /crops/whitecurrant.md
---

# Care for redcurrants and investigate leaf loss

Use this after [planting](plant-redcurrant.md). Have access to water, a rainfall record for the ground branch, and the exact feed label for the pot branch. Cultivar, soil and local growing season remain part of the care record.

[Whitecurrants](../crops/whitecurrant.md) share the pot-care, compost-renewal and sawfly sections here; use their [own ground-care page](care-for-whitecurrant.md). Ontario ground water guidance remains redcurrant-only.

## Moisture and nutrients

<a id="ground-water"></a>
Ontario guidance calls for about 25 mm weekly rain plus irrigation from bloom through harvest; water prolonged postharvest drought without stimulating late-fall growth.[^ontario-currant]

<a id="pot-care"></a>
Keep container compost evenly moist; during active growth, RHS offers fortnightly organic high-potassium liquid feeding. Use the actual product dilution.[^rhs-red][^rhs-white]

The Ontario water figure is not a universal indoor irrigation schedule. Editorial practice: compare rainfall and soil moisture before irrigation, and investigate poor drainage rather than interpreting every wilted leaf as a need for more water. For ground nutrition, obtain a soil-based recommendation and product instructions; for pots, the stated interval does not determine concentration. For compost renewal, use the section below. Cold-winter root protection remains unresolved; seek local container guidance for the named cultivar and winter exposure.

## Renew container compost

Use this branch for an established plant in a container whose setup is already suitable. Have fresh medium matching the [container planting specification](plant-redcurrant.md#container), a record of previous renewal, and access to the plant without damaging its training supports. This is maintenance of an existing setup, not a specification for selecting pot depth or volume.

<a id="repot"></a>
Repot container redcurrants and whitecurrants every few years, preferably in spring, using a larger pot and peat-free compost.[^rhs-red][^rhs-white]

<a id="same-pot"></a>
When a larger pot is impractical, RHS advises reusing the pot, replacing loose compost and trimming roots lightly.[^rhs-red][^rhs-white]

<a id="topdress"></a>
Between repotting years, remove the upper compost layer and replace it with fresh compost.[^rhs-red][^rhs-white]

The sources do not quantify the root cut, surface-layer thickness or pot-size increment. Do not turn “lightly” into an invented fraction of the root system. If the roots prevent straightforward renewal or the pot cannot be moved safely, obtain a nursery demonstration for that plant before cutting. This leaves difficult same-pot root work conditional, rather than supplying a complete root-pruning protocol.

Editorial follow-up: record the date, medium and work performed; resume the [container moisture and feeding branch](#pot-care), and monitor new growth and water behaviour. If decline continues, compare moisture conditions and visible feeding damage before assuming another repot will solve it. Do not combine liquid feeding with the source's alternative granular treatment merely because compost was replaced.

## Distinguish feeding damage from unexplained decline

<a id="sawfly"></a>
Leaf loss with pale-green, black-spotted, black-headed larvae can indicate common gooseberry sawfly; other sawflies and moth larvae also feed on currants.[^rhs-sawfly]

<a id="inspect-larvae"></a>
Inspect leaves regularly, including the lower bush interior; tolerate sawflies where possible or remove larvae by hand when needed and practical.[^rhs-sawfly]

Editorial follow-up: photograph or describe larvae and the location of fresh damage, then recheck for new feeding and additional larvae after any removal. Leaf spots, scorch or wilting without visible feeding need another diagnosis. This preliminary check cannot identify every larva or justify a pesticide selection. No chemical or purchased biological treatment is prescribed.

For poor cropping, record whether flowers formed, whether fruit set, and whether fruit later disappeared; obtain a region-appropriate diagnosis before changing pruning or nutrition. [Pruning](prune-redcurrant.md) owns that separate task; [harvest](harvest-redcurrant.md) owns picking. [Crop](../crops/redcurrant.md).


[^ontario-currant]: [OMAFRA (November 2022), factsheet 22-033 — Growing Currants and Gooseberries for Home Gardens](https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf).
[^rhs-red]: [RHS Advice Team — How to grow redcurrants](https://www.rhs.org.uk/fruit/redcurrants/grow-your-own).
[^rhs-sawfly]: [RHS Advice Team — Gooseberry sawfly](https://www.rhs.org.uk/biodiversity/gooseberry-sawfly).

[^rhs-white]: [RHS Advice Team — How to grow whitecurrants](https://www.rhs.org.uk/fruit/whitecurrants/grow-your-own).
