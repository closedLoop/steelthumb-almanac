---
type: Procedure
title: Harvest lemon balm shoots
description: Fresh picking with a separate Cyprus fresh-top and drying-crop branch.
status: draft
sources:
- id: illinois-lemon-balm
  title: Illinois Extension — Lemon Balm; date unspecified
  resource: https://extension.illinois.edu/herbs/lemon-balm
- id: cyprus-lemon-balm-2021
  title: Ευστάθιος Ευαγγελίδης, Cyprus Department of Agriculture — Αρωματικά και φαρμακευτικά φυτά
    και η καλλιέργειά τους, 2021, printed page 17
  resource: https://publications.gov.cy/assets/user/publications/2021/2021_239/HTML/17/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cut
    kind: recommendation
    statement: Cut lemon-balm stems as needed during the growing season, preferably before flowering.
    applicability:
      conditions: Illinois culinary lemon-balm picking guidance.
    evidence:
    - source_id: illinois-lemon-balm
      relation: supports
      locator: Harvesting, first sentence
  - id: cyprus-fresh
    kind: recommendation
    statement: For the Cyprus fresh-product branch, harvest tops when they are 15–20 cm tall.
    applicability:
      conditions: Cyprus Department of Agriculture field guidance for lemon balm; no named cultivar
        or protected-system trial.
    evidence:
    - source_id: cyprus-lemon-balm-2021
      relation: supports
      locator: Printed page 17, Μέλισσα η Φαρμακευτική — Fresh-product harvest paragraph
    quantity:
      property: fresh_top_height
      unit: cm
      min: 15
      max: 20
      basis: Height at readiness; no fresh-product retained cutting height is given.
  - id: cyprus-dry
    kind: recommendation
    statement: For a Cyprus crop intended for drying, cut about 15 cm above ground shortly before
      flowering.
    applicability:
      conditions: Cyprus Department of Agriculture field guidance for lemon balm; no named cultivar
        or protected-system trial.
    evidence:
    - source_id: cyprus-lemon-balm-2021
      relation: supports
      locator: Printed page 17, Μέλισσα η Φαρμακευτική — Dry-product harvest paragraph
    quantity:
      property: retained_cut_height
      unit: cm
      value: 15
      basis: Approximate retained height above soil; not removed length or a drying endpoint.
  relations:
  - predicate: applies_to
    target: /crops/lemon-balm.md
---

# Harvest lemon balm shoots

Use labeled [lemon balm](../crops/lemon-balm.md) with suitable leafy growth and a clean cutting tool.

<a id="cut"></a>
Cut lemon-balm stems as needed during the growing season, preferably before flowering.[^illinois-lemon-balm]

Editorial implementation: select a leafy shoot, cut it cleanly and separate leaves for the intended fresh culinary use. Record the amount taken and inspect new growth before repeating a substantial picking. No exact harvest fraction, retained stem height, first-harvest age or yield is established by this Illinois fresh-picking branch.

If the plant recovers poorly, inspect moisture and season using the [container-care task](grow-lemon-balm-container.md). Picking and deliberate whole-plant renewal are different interventions; the latter needs its own timing and recovery instructions. Drying, storage and medicinal use are outside this fresh-picking route. [Sources](../sources/lemon-balm-research.md).


[^illinois-lemon-balm]: [Illinois Extension — Lemon Balm; date unspecified](https://extension.illinois.edu/herbs/lemon-balm).

## Cyprus field harvest products

Use established identified plants and choose the intended product before cutting. These regional field instructions do not replace the Illinois small-picking branch.

<a id="cyprus-fresh"></a>
For the Cyprus fresh-product branch, harvest tops when they are 15–20 cm tall.[^cyprus-lemon-balm-2021]

<a id="cyprus-dry"></a>
For a Cyprus crop intended for drying, cut about 15 cm above ground shortly before flowering.[^cyprus-lemon-balm-2021]

The fresh-top measurement is readiness, not the length to remove or the height to leave. A substantial fresh field cut still needs a retained-growth/recovery rule. For the drying-crop branch, an editorial hand implementation is to inspect the flower stage, measure upward from the soil, cut cleanly at the selected height and record retained growth. Do not transfer the flowering-end instruction from the separate marjoram crop to lemon balm.

Arrange processing before a substantial cut. “Intended for drying” does not supply drying conditions, endpoints or storage life. Inspect recovery before another cut; no repeated-cut interval is established. If growth weakens, suspend further substantial harvest and check moisture, drainage, damage and the local nutrition plan, seeking diagnosis when unresolved. These are editorial checks rather than a crop trial. [Cyprus field planning](../guides/lemon-balm-cyprus-field.md) · [Source interpretation](../sources/lemon-balm-cyprus-research.md).

[^cyprus-lemon-balm-2021]: [Ευστάθιος Ευαγγελίδης, Cyprus Department of Agriculture — Αρωματικά και φαρμακευτικά φυτά και η καλλιέργειά τους, 2021, printed page 17](https://publications.gov.cy/assets/user/publications/2021/2021_239/HTML/17/).
