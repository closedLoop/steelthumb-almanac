---
type: Procedure
title: 'Plant winged bean: supplier ground route'
description: General Baker Creek direct sowing with explicit seed-preparation limits.
status: draft
sources:
- id: bc-guide
  title: Shannon McCabe, Baker Creek — How To Grow Bean Seeds (Winged Beans), undated
  resource: https://www.rareseeds.com/blog/post/how-to-grow-winged-beans
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Direct sow after frost risk has passed and the soil has warmed.
    applicability:
      conditions: Baker Creek general winged-bean guide; local season required.
    evidence:
    - source_id: bc-guide
      relation: supports
      locator: Start
  - id: prepare
    kind: recommendation
    statement: The general guide advises nicking seeds and soaking overnight before sowing.
    applicability:
      conditions: Not identical to the Urizun product FAQ; confirm seed-lot pretreatment.
    evidence:
    - source_id: bc-guide
      relation: supports
      locator: Start
  - id: layout
    kind: recommendation
    statement: Sow 1 inch deep and 3–6 inches apart, retaining a final spacing of 6 inches.
    applicability:
      conditions: General supplier ground route.
    evidence:
    - source_id: bc-guide
      relation: supports
      locator: Start
    quantity:
      property: sowing_depth
      unit: in
      value: 1
      basis: Seed depth; initial and final spacing retained in statement.
  - id: support
    kind: recommendation
    statement: Provide a trellis, fence or other climbing structure.
    applicability:
      conditions: Ground-grown winged bean; structure dimensions remain cultivar/site inputs.
    evidence:
    - source_id: bc-guide
      relation: supports
      locator: Grow
  relations:
  - predicate: applies_to
    target: /crops/winged-bean.md
---

# Plant winged bean: supplier ground route

Choose identified winged-bean seed with locally suitable flowering response. Have a sunny, drained bed, water, labels and a support sized for the actual selection. Obtain seed-lot instructions before scarification; treated or already prepared seed may have different handling requirements, which this guide does not establish.

<a id="season"></a>
Direct sow after frost risk has passed and the soil has warmed.[^bc-guide]

<a id="prepare"></a>
The general guide advises nicking seeds and soaking overnight before sowing.[^bc-guide]

<a id="layout"></a>
Sow 1 inch deep and 3–6 inches apart, retaining a final spacing of 6 inches.[^bc-guide]

<a id="support"></a>
Provide a trellis, fence or other climbing structure.[^bc-guide]

Editorial sequence: choose one source branch, prepare the support, sow a single line at its settings, cover, label and monitor emergence. Use the final stand spacing rather than treating the initial seed count as the mature population. Multiple-row access spacing is not specified by this guide; obtain it before scaling the layout.

Where emergence fails, inspect seed condition, root-zone moisture and temperature before repeating the same treatment. The nicking location/tool technique and precise soaking temperature are not detailed in the source; obtain supplier clarification if needed to perform that step without damaging the embryo. Alternative product instructions belong to their actual product.

Continue [care](care-for-winged-bean.md) and [young-pod harvest](harvest-winged-bean-pods.md). Container dimensions cannot be inferred from plant spacing. [Crop](../crops/winged-bean.md).


[^bc-guide]: [Shannon McCabe, Baker Creek — How To Grow Bean Seeds (Winged Beans), undated](https://www.rareseeds.com/blog/post/how-to-grow-winged-beans).
