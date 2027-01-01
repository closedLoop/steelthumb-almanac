---
type: Procedure
title: Harvest Malabar spinach leaves and stems
description: Repeated hand picking with visible growth-stage cues.
status: draft
sources:
- id: johnny-malabar
  title: Johnny’s Selected Seeds — Malabar Spinach Key Growing Information
  resource: https://www.johnnyseeds.com/growers-library/vegetables/greens/malabar-spinach-key-growing-information.html
- id: worldveg-basella2003
  title: Palada and Chang — Suggested Cultural Practices for Basella, AVRDC 03-553 (May 2003)
  resource: https://worldveg.tind.io/record/39500/files/e03421.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pick
    kind: recommendation
    statement: Pick young leaves and stems through the growing season; pinching shoot tips encourages
      branching.
    applicability:
      conditions: Cultivated Malabar spinach leaf/stem picking; no fixed harvest interval or retained
        node count.
    evidence:
    - source_id: johnny-malabar
      relation: supports
      locator: HARVEST
  - id: taiwan-repeat
    kind: recommendation
    statement: For multiple harvests, AVRDC picks young leaves and shoots weekly.
    applicability:
      conditions: Taiwan-lowland guidance, May 2003; established repeat-picked plants, not a once-over
        whole-crop cut.
    evidence:
    - source_id: worldveg-basella2003
      relation: supports
      locator: Page 4, Harvesting, multiple-harvest paragraph
  - id: taiwan-handling
    kind: recommendation
    statement: Harvest during a cooler part of the day and keep picked material cool and shaded.
    applicability:
      conditions: Taiwan-lowland harvest handling; no refrigerator temperature or shelf life specified.
    evidence:
    - source_id: worldveg-basella2003
      relation: supports
      locator: Page 4, Harvesting, final paragraph
  relations:
  - predicate: applies_to
    target: /crops/malabar-spinach.md
---

# Harvest Malabar spinach leaves and stems

## Select and pick

Use correctly labeled cultivated plants and identify young leaf and stem growth. Have a clean collection container and access to the climbing vine.

<a id="pick"></a>
Pick young leaves and stems through the growing season; pinching shoot tips encourages branching.[^johnny-malabar]

## Taiwan repeat-picking branch

<a id="taiwan-repeat"></a>
For multiple harvests, AVRDC picks young leaves and shoots weekly.[^worldveg-basella2003]

<a id="taiwan-handling"></a>
Harvest during a cooler part of the day and keep picked material cool and shaded.[^worldveg-basella2003]

This is the repeat-harvest branch from the recovered AVRDC guide, including plants established by the [field cutting method](plant-malabar-spinach-cuttings-taiwan.md). Confirm available young growth before each picking; the weekly interval is source guidance, not a recovery guarantee. The [Singapore planter method](plant-malabar-spinach-cuttings-singapore.md#harvest) instead provides its own height and retained-stem cue. Keep these methods separate.

## Follow up

Record the part picked and date; inspect subsequent branching and available young growth before another picking. The original supplier branch supplies no fixed cut height, harvest mass, days-to-first-pick or recovery interval. Check the [flowering and moisture branch](care-for-malabar-spinach.md#flowering) when leaf quality changes.

This task ends at picking. A separate [plain stir-fry task](stir-fry-malabar-spinach.md) now covers one preparation from identified food-purpose greens. Measured refrigeration, storage life, additional recipes and nutritional composition need their own evidence. Do not infer a refrigerator setting or shelf life from this growing procedure. [Crop card](../crops/malabar-spinach.md) · [Source boundaries](../sources/malabar-spinach-research.md).


[^johnny-malabar]: [Johnny’s Selected Seeds — Malabar Spinach Key Growing Information](https://www.johnnyseeds.com/growers-library/vegetables/greens/malabar-spinach-key-growing-information.html).


[^worldveg-basella2003]: [Palada and Chang — Suggested Cultural Practices for Basella, AVRDC 03-553 (May 2003)](https://worldveg.tind.io/record/39500/files/e03421.pdf).
