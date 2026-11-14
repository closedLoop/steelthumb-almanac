---
type: Guide
title: Knol-khol in Jammu and Kashmir
description: Distinct Kashmir transplant and subtropical Jammu direct-sown references for kohlrabi.
status: draft
sources:
- id: skuast-k-april-2025
  title: SKUAST Kashmir Directorate of Extension — Message for the Month of April (2025)
  resource: https://skuastkashmir.ac.in/frmPDF.aspx?FN=April+02042025.pdf
- id: skuast-j-vegetables-2020
  title: 'SKUAST Jammu — Package of Practices: Vegetable Crops (2020)'
  resource: https://skuast.org/admin/backend/news/1693218037POP%20Vegetable%20POP%202020.pdf.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: seedling-selection
    kind: descriptive
    statement: The Kashmir advisory excludes weak, lanky, over-aged or diseased seedlings.
    applicability:
      conditions: Kashmir April 2025 advisory for nursery-grown field transplants; dated local guidance,
        not a perennial national calendar.
    evidence:
    - source_id: skuast-k-april-2025
      relation: supports
      locator: Printed p. 6, Cabbage, Knol khol and Kale — transplanting impact points
  - id: harden-and-lift
    kind: descriptive
    statement: Harden seedlings before transplanting and lift healthy plants while the nursery bed is
      moist.
    applicability:
      conditions: Kashmir April 2025 advisory for nursery-grown field transplants; dated local guidance,
        not a perennial national calendar.
    evidence:
    - source_id: skuast-k-april-2025
      relation: supports
      locator: Printed p. 6, Cabbage, Knol khol and Kale — transplanting impact points
  - id: kashmir-spacing
    kind: descriptive
    statement: The advisory specifies a 30 × 20 cm layout for knol-khol.
    applicability:
      conditions: Kashmir April 2025 advisory for nursery-grown field transplants; dated local guidance,
        not a perennial national calendar.
    evidence:
    - source_id: skuast-k-april-2025
      relation: supports
      locator: Printed p. 6, Cabbage, Knol khol and Kale — transplanting impact points
    quantity:
      property: planting_layout_short_dimension
      unit: cm
      value: 20
      basis: Layout is 30 × 20 cm; source does not label axes in this bullet.
  - id: establishment-water
    kind: descriptive
    statement: Water regularly with a watering-can rose until plants establish in the field.
    applicability:
      conditions: Kashmir April 2025 advisory for nursery-grown field transplants; dated local guidance,
        not a perennial national calendar.
    evidence:
    - source_id: skuast-k-april-2025
      relation: supports
      locator: Printed p. 6, Cabbage, Knol khol and Kale — transplanting impact points
  - id: local-purpose
    kind: descriptive
    statement: The Jammu manual records culinary use of both knol-khol leaves and swollen stems.
    applicability:
      conditions: SKUAST Jammu 2020 knol-khol chapter; subtropical Jammu calendar where specified, not
        the Kashmir Valley.
    evidence:
    - source_id: skuast-j-vegetables-2020
      relation: supports
      locator: Printed p. 64, introductory paragraph
  - id: direct-sowing
    kind: descriptive
    statement: For subtropical Jammu, the manual permits end-of-August direct sowing in rows 30 cm apart.
    applicability:
      conditions: SKUAST Jammu 2020 knol-khol chapter; subtropical Jammu calendar where specified, not
        the Kashmir Valley.
    evidence:
    - source_id: skuast-j-vegetables-2020
      relation: supports
      locator: Printed p. 64, note after sowing-time table
    quantity:
      property: row_spacing
      unit: cm
      value: 30
      basis: Direct-sown subtropical Jammu branch.
  - id: direct-thinning
    kind: descriptive
    statement: For that direct-sown crop, thin to 20 cm between plants after one month.
    applicability:
      conditions: SKUAST Jammu 2020 knol-khol chapter; subtropical Jammu calendar where specified, not
        the Kashmir Valley.
    evidence:
    - source_id: skuast-j-vegetables-2020
      relation: supports
      locator: Printed p. 64, note after sowing-time table
    quantity:
      property: plant_spacing
      unit: cm
      value: 20
      basis: Final stand after one month; not seed spacing.
  - id: harvest
    kind: descriptive
    statement: The Jammu harvest cue is a soft, non-fibrous swollen stem 5–7.5 cm in diameter.
    applicability:
      conditions: SKUAST Jammu 2020 knol-khol chapter; subtropical Jammu calendar where specified, not
        the Kashmir Valley.
    evidence:
    - source_id: skuast-j-vegetables-2020
      relation: supports
      locator: Printed p. 65, Harvesting
    quantity:
      property: harvest_stem_diameter
      unit: cm
      min: 5
      max: 7.5
      basis: Regional chapter cue; cultivar suitability still requires selection.
---

# Knol-khol in Jammu and Kashmir

Knol-khol is the name used by these regional sources for [kohlrabi](../crops/kohlrabi.md). This guide preserves two contexts: a dated Kashmir transplant advisory and a Jammu production manual. Their calendars are not interchangeable, and neither establishes a schedule for all South Asian climates.

## Kashmir nursery transplants

<a id="seedling-selection"></a>
The Kashmir advisory excludes weak, lanky, over-aged or diseased seedlings.[^skuast-k-april-2025]

<a id="harden-and-lift"></a>
Harden seedlings before transplanting and lift healthy plants while the nursery bed is moist.[^skuast-k-april-2025]

<a id="kashmir-spacing"></a>
The advisory specifies a 30 × 20 cm layout for knol-khol.[^skuast-k-april-2025]

<a id="establishment-water"></a>
Water regularly with a watering-can rose until plants establish in the field.[^skuast-k-april-2025]

This is an April 2025 extension message, not a forecast or current-season instruction. Select a locally suitable cultivar and establish the actual nursery sowing date, seedling stage and planting conditions before applying it. The advisory does not specify transplant depth here; the [German shallow-planting branch](../procedures/transplant-kohlrabi-german.md#plant-depth) is a possible reference transfer, not a locally validated prescription. Irrigation volume, feeding and local pest investigation remain incomplete.

## Subtropical Jammu direct sowing

<a id="local-purpose"></a>
The Jammu manual records culinary use of both knol-khol leaves and swollen stems.[^skuast-j-vegetables-2020]

<a id="direct-sowing"></a>
For subtropical Jammu, the manual permits end-of-August direct sowing in rows 30 cm apart.[^skuast-j-vegetables-2020]

<a id="direct-thinning"></a>
For that direct-sown crop, thin to 20 cm between plants after one month.[^skuast-j-vegetables-2020]

Keep the Jammu schedule separate from [UK direct sowing](../procedures/sow-kohlrabi.md). The manual’s note supplies row and final plant spacing, but not a seed-depth value in that passage. Do not combine a UK depth with this calendar without labeling the adaptation. Packet-specific seed depth, current local season advice and a full care plan are still needed for a stand-alone route.

## Harvest and next decisions

<a id="harvest"></a>
The Jammu harvest cue is a soft, non-fibrous swollen stem 5–7.5 cm in diameter.[^skuast-j-vegetables-2020]

For physical removal, the existing [pull-or-cut action](../procedures/harvest-kohlrabi.md#cut) is an explicit Illinois transfer. Culinary use of leaves does not establish repeated leaf picking while the stem grows, and no pickle or preservation recipe is provided. Record stem size, texture and any prior leaf removal if observing a crop.

Before expanding this into a regional procedure, inspect a named local cultivar’s packet or trial and complete nursery, nutrient, irrigation and diagnostic inputs. These sources do not establish performance in hydroponics, aquaponics, aeroponics or containers. [Source inspection and exclusions](../sources/kohlrabi-research.md).


[^skuast-k-april-2025]: [SKUAST Kashmir Directorate of Extension — Message for the Month of April (2025)](https://skuastkashmir.ac.in/frmPDF.aspx?FN=April+02042025.pdf).
[^skuast-j-vegetables-2020]: [SKUAST Jammu — Package of Practices: Vegetable Crops (2020)](https://skuast.org/admin/backend/news/1693218037POP%20Vegetable%20POP%202020.pdf.pdf).
