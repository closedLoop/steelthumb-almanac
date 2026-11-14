---
type: Procedure
title: Direct sow Good King Henry
description: Chiltern direct-sowing branch with retained dormancy and thinning uncertainties.
status: draft
sources:
- id: chiltern-gkh
  title: Chiltern Seeds — Good King Henry, catalogue 1360A
  resource: https://www.chilternseeds.co.uk/item_1360A_good_king_henry_seeds
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: Direct sow from early spring into summer, in rows 45 cm apart, with a light soil covering.
    applicability:
      conditions: Chiltern Seeds catalogue 1360A, UK direct-sowing branch; not a universal germination
        requirement.
    evidence:
    - source_id: chiltern-gkh
      relation: supports
      locator: Germination Instructions
    quantity:
      property: row_spacing
      unit: cm
      value: 45
      basis: Rows in the direct-sowing method; final in-row plant distance unspecified.
  - id: moisture
    kind: recommendation
    statement: Keep the seedbed moist; emergence can take weeks or months and be irregular.
    applicability:
      conditions: Chiltern Seeds catalogue 1360A, UK direct-sowing branch; not a universal germination
        requirement.
    evidence:
    - source_id: chiltern-gkh
      relation: supports
      locator: Germination Instructions
  - id: in-place
    kind: recommendation
    statement: Leave seedlings where sown and thin as needed rather than transplanting under this method.
    applicability:
      conditions: Chiltern Seeds catalogue 1360A, UK direct-sowing branch; not a universal germination
        requirement.
    evidence:
    - source_id: chiltern-gkh
      relation: supports
      locator: Germination Instructions
  relations:
  - predicate: applies_to
    target: /crops/good-king-henry.md
---

# Direct sow Good King Henry

## Prerequisites

Use labeled [Good King Henry](../crops/good-king-henry.md) seed, an accessible weeded bed, water and row markers. Select a local season compatible with the supplier's UK spring-to-summer direction; dates elsewhere need local evidence. Resolve the eventual plant layout from the actual packet or supplier before establishing a large permanent bed.

<a id="sow"></a>
Direct sow from early spring into summer, in rows 45 cm apart, with a light soil covering.[^chiltern-gkh]

<a id="moisture"></a>
Keep the seedbed moist; emergence can take weeks or months and be irregular.[^chiltern-gkh]

<a id="in-place"></a>
Leave seedlings where sown and thin as needed rather than transplanting under this method.[^chiltern-gkh]

The supplier says both surface sow and cover with a little soil; retain a light covering without inventing a depth. Mark the row and sowing date. At thinning, remove surplus seedlings carefully while leaving selected plants rooted in place. The source does not give final in-row spacing: do not confuse the row distance with a square grid or import the Nordic report's inconsistent densities.

If emergence is absent, check seedbed moisture history, disturbance and elapsed time before treating the seed as dead. Avoid repeatedly sowing over a marked row that may still emerge. A different supplier recommends pre-chilling and transplanting; obtain instructions for the actual lot before switching methods. No guaranteed germination percentage or universal chilling duration is established here.

After emergence, continue [establishment care](../guides/good-king-henry-growing.md). This is a sowing task, not a fully specified permanent-bed design. [Source comparison](../sources/good-king-henry-research.md).


[^chiltern-gkh]: [Chiltern Seeds — Good King Henry, catalogue 1360A](https://www.chilternseeds.co.uk/item_1360A_good_king_henry_seeds).
