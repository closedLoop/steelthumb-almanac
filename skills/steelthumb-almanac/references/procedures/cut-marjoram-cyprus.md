---
type: Procedure
title: Choose and cut a Cyprus sweet-marjoram crop
description: Fresh-product readiness versus retained height for a crop intended for drying.
status: draft
sources:
- id: cyprus-marjoram-2021
  title: Ευστάθιος Ευαγγελίδης, Cyprus Department of Agriculture — Αρωματικά και φαρμακευτικά φυτά
    και η καλλιέργειά τους, 2021, printed page 15
  resource: https://publications.gov.cy/assets/user/publications/2021/2021_239/HTML/15/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: fresh-stage
    kind: recommendation
    statement: For the Cyprus fresh-product branch, harvest tops when they are 15–20 cm tall.
    applicability:
      conditions: Cyprus Department of Agriculture guidance for Origanum majorana; regional field
        crop, no named cultivar.
    evidence:
    - source_id: cyprus-marjoram-2021
      relation: supports
      locator: Printed page 15, Μαντζουράνα — Fresh-product harvest paragraph
    quantity:
      property: fresh_top_height
      unit: cm
      min: 15
      max: 20
      basis: Height at harvest readiness; source does not specify a retained cutting height for this
        branch.
  - id: dry-cut
    kind: recommendation
    statement: For a crop intended for drying, cut about 15 cm above the soil toward the end of flowering.
    applicability:
      conditions: Cyprus Department of Agriculture guidance for Origanum majorana; regional field
        crop, no named cultivar.
    evidence:
    - source_id: cyprus-marjoram-2021
      relation: supports
      locator: Printed page 15, Μαντζουράνα — Dry-product harvest paragraph
    quantity:
      property: retained_cut_height
      unit: cm
      value: 15
      basis: 'Cyprus dry-product branch: approximate height retained above ground, not removed length
        or a drying endpoint.'
  relations:
  - predicate: applies_to
    target: /crops/marjoram.md
---

# Choose and cut a Cyprus sweet-marjoram crop

Start with identified, established [sweet marjoram](../crops/marjoram.md), known treatment history and a clean cutting tool. Choose fresh use or a crop for drying before deciding where to cut. Arrange postharvest handling before collecting a substantial batch. This Cyprus field guidance is not a controlled-environment recipe.

## Fresh-product readiness

<a id="fresh-stage"></a>
For the Cyprus fresh-product branch, harvest tops when they are 15–20 cm tall.[^cyprus-marjoram-2021]

This is a readiness measurement, not permission to remove that length or cut at soil level. The source does not specify a retained height or maximum removal fraction for fresh tops. For a few culinary shoots, use the separately attributed [small fresh-picking task](harvest-sweet-marjoram.md); a substantial fresh field cut still needs stock-specific removal/recovery guidance.

## Crop intended for drying

<a id="dry-cut"></a>
For a crop intended for drying, cut about 15 cm above the soil toward the end of flowering.[^cyprus-marjoram-2021]

Editorial implementation: inspect flowering stage, measure upward from the soil and make the cut at the selected retained height. Record stage, actual cut height and remaining leafy growth. If a plant's condition makes retention doubtful, postpone the substantial cut and seek local crop advice; this source does not establish a universal minimum leaf-pair count. Check regrowth before considering another cut, without assuming a fixed repeat interval or yield.

The [Polish field method](cut-marjoram-poland.md) separates first and subsequent cuts and adds a leaf-retention constraint. It is a different regional branch; its stages and heights are not silently combined with this Cyprus method. Neither branch establishes superiority across climates.

If recovery weakens, suspend further substantial cutting and examine moisture, drainage, visible damage and the local nutrient plan; record the response to any correction and obtain diagnosis for persistent decline. These are editorial follow-up checks, not a validated diagnostic trial. The [care task](tend-sweet-marjoram.md) remains separately scoped general guidance.

Drying conditions, measured endpoints and storage life need a separate reviewed process. “For drying” describes the harvest purpose, not a claim that this cutting operation preserves the food. [Cyprus planting](plant-sweet-marjoram.md#cyprus-season) · [Source and limits](../sources/marjoram-cyprus-research.md).

[^cyprus-marjoram-2021]: [Ευστάθιος Ευαγγελίδης, Cyprus Department of Agriculture — Αρωματικά και φαρμακευτικά φυτά και η καλλιέργειά τους, 2021, printed page 15](https://publications.gov.cy/assets/user/publications/2021/2021_239/HTML/15/).
