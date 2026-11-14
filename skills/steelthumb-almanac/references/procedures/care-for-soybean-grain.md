---
type: Procedure
title: Care for grain soybean and investigate yellowing
description: Moisture and weed care with a scoped iron-chlorosis investigation.
status: draft
sources:
- id: tnau-soy
  title: TNAU — Soybean crop production, updated 10 June 2013
  resource: https://agritech.tnau.ac.in/agriculture/pulses_soybean.html
- id: umn-idc
  title: Daniel E. Kaiser and Seth L. Naeve — Managing iron deficiency chlorosis in soybean, reviewed
    2023
  resource: https://extension.umn.edu/agriculture/crop-production/nutrient-management-for-minnesota-crops/managing-iron-deficiency-chlorosis-in-soybean
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Avoid stagnant water and water stress from flowering through maturity.
    applicability:
      conditions: Tamil Nadu grain soybean; no fixed schedule transferred between climates.
    evidence:
    - source_id: tnau-soy
      relation: supports
      locator: Water Management
  - id: weeds
    kind: recommendation
    statement: Without herbicide, TNAU specifies hand weeding at 20 and 35 days after sowing.
    applicability:
      conditions: Field advisory alternative; inspect actual weeds as well as the calendar.
    evidence:
    - source_id: tnau-soy
      relation: supports
      locator: Weed Management
    quantity:
      property: first_hand_weeding
      unit: day
      value: 20
      basis: After sowing; second pass at day 35 in the statement.
  - id: pattern
    kind: descriptive
    statement: Iron deficiency chlorosis can yellow leaf tissue between veins while veins remain dark
      green.
    applicability:
      conditions: Minnesota soybean diagnostic sign, not a diagnosis from appearance alone.
    evidence:
    - source_id: umn-idc
      relation: supports
      locator: Opening description
  - id: context
    kind: descriptive
    statement: Wet soil and calcium carbonate can aggravate soybean iron deficiency chlorosis.
    applicability:
      conditions: Soybean soil chemistry; not proof that total soil iron is low.
    evidence:
    - source_id: umn-idc
      relation: supports
      locator: Aggravating conditions for IDC — High lime; Wet soil
  - id: prevention
    kind: recommendation
    statement: For fields with an IDC history, choose a tolerant soybean variety and avoid damaging roots
      through excessive deep cultivation.
    applicability:
      conditions: Preventive management for established IDC risk, not a guaranteed rescue.
    evidence:
    - source_id: umn-idc
      relation: supports
      locator: How to manage IDC — Select a tolerant soybean variety; Reduce plant stress
  relations:
  - predicate: applies_to
    target: /crops/soybean-grain.md
---

# Care for grain soybean and investigate yellowing

Retain the planting record, soil assessment, water history and cultivar identity. Check crop stage and affected organs before interpreting yellow foliage as either maturity or nutrient deficiency.

<a id="water"></a>
Avoid stagnant water and water stress from flowering through maturity.[^tnau-soy]

<a id="weeds"></a>
Without herbicide, TNAU specifies hand weeding at 20 and 35 days after sowing.[^tnau-soy]

<a id="pattern"></a>
Iron deficiency chlorosis can yellow leaf tissue between veins while veins remain dark green.[^umn-idc]

<a id="context"></a>
Wet soil and calcium carbonate can aggravate soybean iron deficiency chlorosis.[^umn-idc]

<a id="prevention"></a>
For fields with an IDC history, choose a tolerant soybean variety and avoid damaging roots through excessive deep cultivation.[^umn-idc]

Editorial investigation: compare yellow and green areas, leaf veins and intervening tissue, drainage, soil carbonate/pH information and recent fertilizer or cultivation. Distinguish early interveinal yellowing from the late leaf fall and pod changes in the [harvest procedure](harvest-soybean-grain.md). Uniform yellowing, lesions or root injury warrant other diagnoses. Send the pattern and soil history for local assessment rather than automatically adding nitrogen or an iron product.

Record the assessment, chosen response and subsequent new-leaf condition separately. Where IDC is confirmed, retain the affected patch history for the next cultivar choice; do not claim that old damaged leaves must recover. Weed without adopting an unsupported herbicide recipe. Irrigation amount, crop-specific feeding and other disease/insect differentials remain local evidence needs. [Crop hub](../crops/soybean-grain.md) · [Source limitations](../sources/soybean-grain-research.md).


[^tnau-soy]: [TNAU — Soybean crop production, updated 10 June 2013](https://agritech.tnau.ac.in/agriculture/pulses_soybean.html).
[^umn-idc]: [Daniel E. Kaiser and Seth L. Naeve — Managing iron deficiency chlorosis in soybean, reviewed 2023](https://extension.umn.edu/agriculture/crop-production/nutrient-management-for-minnesota-crops/managing-iron-deficiency-chlorosis-in-soybean).
