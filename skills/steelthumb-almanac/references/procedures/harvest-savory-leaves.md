---
type: Procedure
title: Harvest savory leaves
description: Physical fresh-shoot picking with species and source-specific boundaries.
status: draft
sources:
- id: rhs-savory
  title: RHS Advice Team — How to Grow Savory
  resource: https://www.rhs.org.uk/herbs/savory/grow-your-own
- id: johnny-summer-savory
  title: 'Johnny’s Selected Seeds — Summer Savory: Key Growing Information'
  resource: https://www.johnnyseeds.com/growers-library/herbs/savory/summer-savory-key-growing-information.html
- id: johnny-winter-savory
  title: 'Johnny’s Selected Seeds — Winter Savory: Key Growing Information'
  resource: https://www.johnnyseeds.com/growers-library/herbs/savory/winter-savory-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: rhs-readiness
    kind: recommendation
    statement: RHS permits light shoot harvesting from seed-grown savory at about 10 cm tall; strip fresh
      leaves from the harvested stems.
    applicability:
      conditions: Summer or winter savory, RHS UK garden guidance; not an established global climate prescription.
    evidence:
    - source_id: rhs-savory
      relation: supports
      locator: Harvesting
    quantity:
      property: initial_light_harvest_height
      unit: cm
      value: 10
      basis: Approximate plant height, seed-grown RHS branch.
  - id: summer-cut
    kind: recommendation
    statement: Cut summer savory for fresh use once established; Johnny’s also permits whole-plant harvest
      at flower-bud stage.
    applicability:
      conditions: Summer savory; repeat fresh cutting and whole-plant harvest are different endpoints.
    evidence:
    - source_id: johnny-summer-savory
      relation: supports
      locator: Harvest
  - id: winter-readiness
    kind: recommendation
    statement: Johnny’s permits winter savory leaf harvest at a plant height of 6 inches.
    applicability:
      conditions: Winter savory supplier branch; not equivalent to the RHS 10 cm light-picking cue.
    evidence:
    - source_id: johnny-winter-savory
      relation: supports
      locator: Harvest
    quantity:
      property: initial_leaf_harvest_height
      unit: in
      value: 6
      basis: Supplier plant height threshold.
  - id: winter-pruning
    kind: descriptive
    statement: RHS advises light winter-savory pruning in mid- to late spring; Johnny’s also describes
      autumn cutting near ground level for whole-plant harvest.
    applicability:
      conditions: Winter savory; differing seasonal purposes and cutting severity.
    evidence:
    - source_id: rhs-savory
      relation: supports
      locator: Pruning And Training
    - source_id: johnny-winter-savory
      relation: supports
      locator: Harvest; Note
  relations:
  - predicate: applies_to
    target: /crops/summer-savory.md
  - predicate: applies_to
    target: /crops/winter-savory.md
---

# Harvest savory leaves

Check the species label, establishment and new growth before choosing a readiness branch. Have clean scissors and a collection bowl. Tool choice is editorial implementation; the sources describe cutting/harvesting without prescribing this tool.

<a id="rhs-readiness"></a>
RHS permits light shoot harvesting from seed-grown savory at about 10 cm tall; strip fresh leaves from the harvested stems.[^rhs-savory]

<a id="summer-cut"></a>
Cut summer savory for fresh use once established; Johnny’s also permits whole-plant harvest at flower-bud stage.[^johnny-summer-savory]

<a id="winter-readiness"></a>
Johnny’s permits winter savory leaf harvest at a plant height of 6 inches.[^johnny-winter-savory]

<a id="winter-pruning"></a>
RHS advises light winter-savory pruning in mid- to late spring; Johnny’s also describes autumn cutting near ground level for whole-plant harvest.[^rhs-savory]

The final comparison draws on both sources.[^johnny-winter-savory] For repeat fresh leaves, snip a few healthy shoot tips, strip the leaves and retain growing foliage. The few-tip limit is a conservative editorial implementation of light harvest, not a tested removal fraction. Observe regrowth before repeating; stop picking weak plants and [investigate moisture or seasonal decline](care-for-savory.md#investigate).

Keep the supplier winter readiness threshold separate from the earlier RHS light-picking cue; they are different instructions, not unit conversions. For summer whole-plant harvest, cut the established plant at bud stage and record that as the endpoint, not a repeat-harvest treatment. This task does not supply a drying/storage protocol.

The autumn winter-savory hard cut is recorded as a source difference, not selected for a retained perennial. Survival and regrowth after severe cutting under local winters need evidence before using it as routine maintenance. The RHS light spring branch likewise has no numeric cutting depth. Quantified harvest frequency, removal fraction, yield and flower use remain unresolved.

[Summer crop](../crops/summer-savory.md) · [Winter crop](../crops/winter-savory.md) · [Sources](../sources/savory-research.md).


[^rhs-savory]: [RHS Advice Team — How to Grow Savory](https://www.rhs.org.uk/herbs/savory/grow-your-own).
[^johnny-summer-savory]: [Johnny’s Selected Seeds — Summer Savory: Key Growing Information](https://www.johnnyseeds.com/growers-library/herbs/savory/summer-savory-key-growing-information.html).
[^johnny-winter-savory]: [Johnny’s Selected Seeds — Winter Savory: Key Growing Information](https://www.johnnyseeds.com/growers-library/herbs/savory/winter-savory-key-growing-information.html).
