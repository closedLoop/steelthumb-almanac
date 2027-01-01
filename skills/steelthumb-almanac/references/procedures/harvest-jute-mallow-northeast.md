---
type: Procedure
title: Cut jute greens for northeastern-US market bunches
description: Node-relative stem cutting, with food-stage and unspecified cold-storage limits.
status: draft
sources:
- id: enyf-south-asian-guide
  title: East New York Farms! — Growing Specialty Ethnic Crops for a South Asian Market in the Northeast;
    undated guide
  resource: https://projects.sare.org/media/pdf/C/r/o/Crop-Guide-for-South-Asian-Vegetables-in-NE1.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: length
    kind: recommendation
    statement: For bunching, the guide describes harvested stems approximately one foot long.
    applicability:
      conditions: East New York Farms! northeastern-US market-gardening guide; cultivated vegetable Corchorus
        olitorius, unnamed seed lot. Not a global calendar or food-stage assay.
    evidence:
    - source_id: enyf-south-asian-guide
      relation: supports
      locator: PDF p. 11, Harvest
    quantity:
      property: harvested_stem_length
      value: 1
      unit: ft
      basis: Approximate length of stems collected for bunching; not retained stump height.
  - id: cut
    kind: recommendation
    statement: Cut just above a leaf node to encourage branching.
    applicability:
      conditions: East New York Farms! northeastern-US market-gardening guide; cultivated vegetable Corchorus
        olitorius, unnamed seed lot. Not a global calendar or food-stage assay.
    evidence:
    - source_id: enyf-south-asian-guide
      relation: supports
      locator: PDF p. 11, Harvest
  - id: cool
    kind: recommendation
    statement: Harvest during a cool part of the day and move bunches promptly to cold storage.
    applicability:
      conditions: East New York Farms! northeastern-US market-gardening guide; cultivated vegetable Corchorus
        olitorius, unnamed seed lot. Not a global calendar or food-stage assay.
    evidence:
    - source_id: enyf-south-asian-guide
      relation: supports
      locator: PDF p. 11, Harvest
  relations:
  - predicate: applies_to
    target: /crops/jute-mallow.md
---

# Cut jute greens for northeastern-US market bunches


Use this East New York Farms! branch only for established, labeled [jute mallow](../crops/jute-mallow.md) at an appropriate leafy harvest stage. First apply the [food-stage guidance](../guides/jute-mallow-food-stage-boundaries.md): exclude seedlings, seeds and pods; the Tokyo household branch stops at flowering. The source’s elapsed-day estimates do not override those decisions.

Have suitable cutting tools and clean collection containers, and resolve an appropriate cooling/handling plan before harvesting for storage or sale. These are editorial setup checks; the source does not give a storage temperature, humidity, cooling deadline or shelf life.

## Cut and collect

<a id="length"></a>For bunching, the guide describes harvested stems approximately one foot long.[^enyf-south-asian-guide]

<a id="cut"></a>Cut just above a leaf node to encourage branching.[^enyf-south-asian-guide]

<a id="cool"></a>Harvest during a cool part of the day and move bunches promptly to cold storage.[^enyf-south-asian-guide]

Identify the node before cutting. The collected stem length is not an instruction to leave a stump of that height. Check retained growth rather than combining this method with the South African retained-height instruction. The source does not establish a minimum number of retained nodes or a repeat-cut interval; obtain plant-specific advice if the planned cut leaves uncertain regrowth potential.

Inspect the collected material for excluded parts and retain the lot identity and harvest date. If a bunch wilts, review harvest conditions and handling delay; wilting alone does not identify the cause or validate a rehydration treatment. Do not claim a shelf-life extension from chilling without the missing storage inputs.

Record the cut position and observe side growth before planning another harvest. Neither promised branching nor a successful household result is recorded here. This is a physical leafy-harvest task, not a cooking method, seedling-harvest route or fiber-retting procedure. [Regional planning](../guides/jute-mallow-northeast-market.md) · [Source limits](../sources/jute-mallow-northeast-research.md).

[^enyf-south-asian-guide]: [East New York Farms! — Growing Specialty Ethnic Crops for a South Asian Market in the Northeast; undated guide](https://projects.sare.org/media/pdf/C/r/o/Crop-Guide-for-South-Asian-Vegetables-in-NE1.pdf).

For an accepted culinary leaf lot, [Ohara’s Japanese ohitashi](prepare-jute-mallow-ohitashi.md) is a separate preparation option. It does not establish northeastern-US storage or food-stage suitability.
