---
type: Procedure
title: Harvest outdoor rhubarb stalks
description: Age and readiness gates, physical picking and recovery for unforced UK plants.
status: draft
sources:
- id: rhs-rhubarb
  title: RHS Advice Team — How to grow rhubarb
  resource: https://www.rhs.org.uk/vegetables/rhubarb/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: age
    kind: recommendation
    statement: Pick nothing in the first year, only a few stalks in the second, and normally from the
      third.
    applicability:
      conditions: RHS UK outdoor, unforced rhubarb after crown/potted establishment; not forced crowns
        or seed-grown plants.
    evidence:
    - source_id: rhs-rhubarb
      relation: supports
      locator: Harvesting — newly planted rhubarb
    quantity:
      property: first_normal_harvest_year
      unit: year
      value: 3
      basis: RHS planting-year sequence; first year none, second only a few.
  - id: pick
    kind: recommendation
    statement: Choose a young stalk around 30 cm long with its leaf just fully open; gently twist at the
      base to detach, then remove the leaf.
    applicability:
      conditions: RHS UK outdoor, unforced rhubarb after crown/potted establishment; not forced crowns
        or seed-grown plants.
    evidence:
    - source_id: rhs-rhubarb
      relation: supports
      locator: Harvesting — To harvest
    quantity:
      property: stalk_length_at_harvest
      unit: cm
      value: 30
      basis: Approximate RHS readiness cue, alongside leaf stage; not every cultivar’s maximum length.
  - id: limit
    kind: recommendation
    statement: Take no more than about one-third of the stems at a picking; normally stop in late June
      or early July.
    applicability:
      conditions: RHS UK outdoor, unforced rhubarb after crown/potted establishment; not forced crowns
        or seed-grown plants.
    evidence:
    - source_id: rhs-rhubarb
      relation: supports
      locator: Harvesting — seasonal limit and proportion
    quantity:
      property: maximum_stems_removed_fraction
      unit: fraction
      value: 0.3333333333333333
      basis: Approximate share at a picking in the RHS route; not annual yield.
  relations:
  - predicate: applies_to
    target: /crops/rhubarb.md
---

# Harvest outdoor rhubarb stalks

## Purpose and prerequisites

Harvest [rhubarb](../crops/rhubarb.md) leaf stalks from known culinary stock. Confirm plant age and that this is the ordinary outdoor route, not forced production. Have a knife for trimming detached leaves and a collection container. The [edible-part rule](../crops/rhubarb.md#edible-part) applies throughout handling; discard leaves from the food harvest.

## Decide and pick

<a id="age"></a>
Pick nothing in the first year, only a few stalks in the second, and normally from the third.[^rhs-rhubarb]

<a id="pick"></a>
Choose a young stalk around 30 cm long with its leaf just fully open; gently twist at the base to detach, then remove the leaf.[^rhs-rhubarb]

<a id="limit"></a>
Take no more than about one-third of the stems at a picking; normally stop in late June or early July.[^rhs-rhubarb]

The calendar is UK guidance, not a global harvest cutoff. Use local stock instructions when climate or cultivar differs. Do not replace these limits with Minnesota's less restrictive seasonal wording; that disagreement is retained in the [source record](../sources/rhubarb-research.md).

## Recovery and record

Continue [plant care](care-for-rhubarb.md) after picking. Record plant age, dates, stalk stage, stems removed and remaining growth. Editorial investigation: distinguish an age-ineligible plant from an established plant with weak growth; review water, drainage and nutrient history through the care task before increasing harvest. No guaranteed mass or regeneration interval is established here.

This task ends at fresh stalk collection. Use the separate [in-place forcing procedure](force-rhubarb-in-place.md) or [lifted-crown research guide](../guides/rhubarb-lifted-crown-forcing.md) for forcing; seed-grown plant eligibility, food preparation, freezing and preservation are not covered here.


[^rhs-rhubarb]: [RHS Advice Team — How to grow rhubarb](https://www.rhs.org.uk/vegetables/rhubarb/grow-your-own).
