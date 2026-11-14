---
type: Procedure
title: Plant finger millet in rows
description: Establish a scoped Ugandan grain crop while retaining unresolved seed-rate and depth inputs.
status: draft
sources:
- id: nasarri-finger
  title: Wanyera et al. — NaSARRI Finger Millet Production Guide (Zenodo record dated 2021)
  resource: https://zenodo.org/records/13889222
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: NaSARRI recommends sowing at the start of rains.
    applicability:
      conditions: NaSARRI Uganda field guide; rain-onset, direct-sown grain crop.
    evidence:
    - source_id: nasarri-finger
      relation: supports
      locator: PDF page 2, Planting/sowing
  - id: rows
    kind: recommendation
    statement: Use 30 cm furrow spacing and cover sown seed with loose soil.
    applicability:
      conditions: NaSARRI Uganda field guide; rain-onset, direct-sown grain crop.
    evidence:
    - source_id: nasarri-finger
      relation: supports
      locator: PDF page 2, Planting/sowing
    quantity:
      property: row_spacing
      unit: cm
      value: 30
      basis: Between sowing furrows; not final in-row plant spacing.
  - id: fertilizer
    kind: recommendation
    statement: The guide specifies 50 kg/acre of 20:20:0 compound fertilizer along the furrows.
    applicability:
      conditions: NaSARRI Uganda field guide; rain-onset, direct-sown grain crop.
    evidence:
    - source_id: nasarri-finger
      relation: supports
      locator: PDF page 2, Planting/sowing
    quantity:
      property: fertilizer_product_rate
      unit: kg/acre
      value: 50
      basis: Product mass with source analysis 20:20:0; not kilograms of elemental nitrogen.
  - id: seed-rate-heading
    kind: descriptive
    statement: Its Seed rate section gives 5–10 kg/ha.
    applicability:
      conditions: NaSARRI Uganda field guide; rain-onset, direct-sown grain crop.
    evidence:
    - source_id: nasarri-finger
      relation: supports
      locator: PDF page 2, Seed rate
    quantity:
      property: seed_mass_rate
      unit: kg/ha
      min: 5
      max: 10
      basis: Source statement, unresolved against the same guide’s sowing paragraph.
  - id: seed-rate-paragraph
    kind: descriptive
    statement: Its sowing paragraph instead gives 1 kg/acre.
    applicability:
      conditions: NaSARRI Uganda field guide; rain-onset, direct-sown grain crop.
    evidence:
    - source_id: nasarri-finger
      relation: supports
      locator: PDF page 2, Planting/sowing
    quantity:
      property: seed_mass_rate
      unit: kg/acre
      value: 1
      basis: Conflicting source statement; not selected as the recommended rate.
  relations:
  - predicate: applies_to
    target: /crops/finger-millet.md
---

# Plant finger millet in rows

Before sowing: obtain identified grain seed, a local season decision, soil/fertilizer advice and access to harvest drying and threshing. Prepare and mark the plot; the guide calls for ploughing and harrowing before rains.[^nasarri-finger] Using hand tools on a small plot is an editorial scale adaptation, not a validated tillage equivalence.

<a id="season"></a>
NaSARRI recommends sowing at the start of rains.[^nasarri-finger]

<a id="rows"></a>
Use 30 cm furrow spacing and cover sown seed with loose soil.[^nasarri-finger]

<a id="fertilizer"></a>
The guide specifies 50 kg/acre of 20:20:0 compound fertilizer along the furrows.[^nasarri-finger]

<a id="seed-rate-heading"></a>
Its Seed rate section gives 5–10 kg/ha.[^nasarri-finger]

<a id="seed-rate-paragraph"></a>
Its sowing paragraph instead gives 1 kg/acre.[^nasarri-finger]

<a id="seed-rate-conflict"></a>
## Resolve the seed-lot decision

The two rates above are not unit equivalents: converting the per-acre statement gives approximately 2.47 kg/ha (editorial unit conversion). Do not average them. Obtain the actual cultivar/lot's row-sowing recommendation from the seed provider or local extension service before measuring the batch. The guide gives no numerical sowing depth. Its loose-soil cover is the supported action; a requested precise depth remains a local instruction to obtain, not a value borrowed from pearl millet or nursery transplant depth.

The fertilizer rate is a source-specific product direction, not a prescription for every soil. Confirm the local product analysis, plot area and appropriateness before measuring it. The guide's handful/step estimates are not adopted as calibrated measures. Its manure alternative lacks a quantity; this page therefore does not silently replace the compound fertilizer with a manure dose. Chemical seed-dressing instructions are not reproduced.

Sow the agreed seed quantity along marked rows, cover, label cultivar/lot/date and inspect emergence distribution. Suggested investigation for patchy emergence: compare sowing depth, exposed seed, crusting and wet/dry patches; record the observations before deciding to resow. Irrigation volumes and rescue sowing dates require local evidence. Final spacing is established during the [care procedure](care-for-finger-millet.md). [Crop](../crops/finger-millet.md).


[^nasarri-finger]: [Wanyera et al. — NaSARRI Finger Millet Production Guide (Zenodo record dated 2021)](https://zenodo.org/records/13889222).
