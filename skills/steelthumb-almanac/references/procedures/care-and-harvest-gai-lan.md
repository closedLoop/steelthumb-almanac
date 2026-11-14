---
type: Procedure
title: Care for and harvest gai lan
description: Moisture, caterpillar checks and distinct baby-leaf, floret and stalk harvest branches.
status: draft
sources:
- id: rhs-gai-lan
  title: RHS Advice Team — How to Grow Chinese broccoli
  resource: https://www.rhs.org.uk/vegetables/chinese-broccoli/grow-your-own
- id: rhs-caterpillars
  title: RHS Advice Team — Cabbage caterpillars
  resource: https://www.rhs.org.uk/biodiversity/cabbage-caterpillars
- id: uc-gai-lan
  title: UC Master Gardeners of Santa Clara County — Gailon
  resource: https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/gailon
- id: ontario-gai-lan
  title: OMAFRA Specialty Cropportunities — Chinese broccoli
  resource: https://omafra.gov.on.ca/CropOp/en/spec_veg/brassicas/chinb.html
- id: afcd-jade-kale
  title: Hong Kong AFCD Horticulture Section — 玉芥蘭栽培 (Jade Chinese kale cultivation)
  resource: https://www.afcd.gov.hk/tc_chi/agriculture/agr_useful/agr_useful_spe/jade_chinese_kale_cult.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Keep soil consistently moist; water young plants regularly and check containers frequently.
    applicability:
      conditions: RHS UK Chinese-broccoli guidance; calendar not generalized to other climates.
    evidence:
    - source_id: rhs-gai-lan
      relation: supports
      locator: Watering
  - id: caterpillars
    kind: recommendation
    statement: Brassica leaf holes with caterpillars or their droppings warrant inspection of both leaf
      surfaces; remove identified pest eggs and caterpillars.
    applicability:
      conditions: RHS brassica caterpillar guidance; holes alone do not identify the cause.
    evidence:
    - source_id: rhs-caterpillars
      relation: supports
      locator: Symptoms; Management; Biology
  - id: exclude
    kind: recommendation
    statement: Keep fine protective netting clear of foliage so adult butterflies and moths cannot lay
      eggs through it.
    applicability:
      conditions: RHS edible-brassica protection; no mesh-size specification adopted.
    evidence:
    - source_id: rhs-caterpillars
      relation: supports
      locator: Management
  - id: leaf-harvest
    kind: recommendation
    statement: At 8–10 cm plant height, snip a few outer leaves from each plant.
    applicability:
      conditions: RHS UK Chinese-broccoli guidance; calendar not generalized to other climates.
    evidence:
    - source_id: rhs-gai-lan
      relation: supports
      locator: Harvesting, baby salad leaves
    quantity:
      property: baby_leaf_harvest_plant_height
      unit: cm
      min: 8
      max: 10
      basis: Whole plant height; not leaf length or cutting height.
  - id: floret-harvest
    kind: recommendation
    statement: Knife-cut the top few centimetres before the first white flowers open.
    applicability:
      conditions: RHS UK Chinese-broccoli guidance; calendar not generalized to other climates.
    evidence:
    - source_id: rhs-gai-lan
      relation: supports
      locator: Harvesting, tender young florets
  - id: stalk-harvest
    kind: recommendation
    statement: At about 18-inch stalk height before buds open, cut 6–8 inches from the top, retaining
      one or two leaf nodes.
    applicability:
      conditions: UC Santa Clara County gai lan guidance; local timing and stem-harvest branch.
    evidence:
    - source_id: uc-gai-lan
      relation: supports
      locator: Harvesting
    quantity:
      property: harvest_stalk_height
      unit: in
      value: 18
      basis: Approximate standing stalk height; cut portion and retained nodes separately stated.
  - id: cold-bolting
    kind: descriptive
    statement: Ontario guidance identifies early low temperatures as one possible trigger for premature
      seedstalk development.
    applicability:
      conditions: OMAFRA Ontario Chinese-broccoli production guidance; cultivar unspecified.
    evidence:
    - source_id: ontario-gai-lan
      relation: supports
      locator: Special Notes
  - id: jade-harvest
    kind: recommendation
    statement: Harvest 玉芥蘭 when flowering begins, retaining three older basal leaves when taking the main
      stalk.
    applicability:
      conditions: AFCD Hong Kong instructions specifically for 玉芥蘭 (Jade Chinese kale); not all gai lan
        seed or global seasons.
    evidence:
    - source_id: afcd-jade-kale
      relation: supports
      locator: 採收 (harvest)
    quantity:
      property: retained_basal_leaves
      unit: leaf
      value: 3
      basis: Older leaves at base after main-stalk harvest, not three nodes or cutting centimetres.
  relations:
  - predicate: applies_to
    target: /crops/gai-lan.md
---

# Care for and harvest gai lan

Start with an [established, labeled planting](sow-gai-lan.md). Retain its soil-test or compost nutrient plan; this page adds no universal fertilizer schedule. Have water, scissors or a knife and a means to record the selected harvest purpose.

<a id="water"></a>
Keep soil consistently moist; water young plants regularly and check containers frequently.[^rhs-gai-lan]

<a id="caterpillars"></a>
Brassica leaf holes with caterpillars or their droppings warrant inspection of both leaf surfaces; remove identified pest eggs and caterpillars.[^rhs-caterpillars]

<a id="exclude"></a>
Keep fine protective netting clear of foliage so adult butterflies and moths cannot lay eggs through it.[^rhs-caterpillars]

<a id="leaf-harvest"></a>
At 8–10 cm plant height, snip a few outer leaves from each plant.[^rhs-gai-lan]

<a id="floret-harvest"></a>
Knife-cut the top few centimetres before the first white flowers open.[^rhs-gai-lan]

<a id="stalk-harvest"></a>
At about 18-inch stalk height before buds open, cut 6–8 inches from the top, retaining one or two leaf nodes.[^uc-gai-lan]

<a id="cold-bolting"></a>
Ontario guidance identifies early low temperatures as one possible trigger for premature seedstalk development.[^ontario-gai-lan]

## Investigate before intervening

Editorial observation sequence: when leaves develop holes, look for the animal and fresh droppings, not merely an old damaged leaf. Use the supported removal/exclusion steps when the pest is identified. If no caterpillar is found, examine the growing point and undersides again and seek local diagnosis for continuing losses. Note whether new leaves remain intact after intervention; old holes will not measure recovery. When using netting, inspect beneath it rather than assuming the enclosure is pest-free.

A flowering shoot is part of this crop's intended harvest. Distinguish an adequately developed tender shoot from a small plant running prematurely to seed. Record cultivar, planting date, cold exposure, moisture and nutrient history before assigning a cause. The Ontario cold association does not prove the explanation for an individual plant. Adjust the next planting's locally supported season or cultivar choice with local advice; no reversal treatment is claimed for a prematurely reproductive plant.

## Choose the cut and follow up

The RHS baby-leaf and floret branches are separate from UC's longer-stalk branch. Select the intended product before applying a length. Use the named source's complete branch; do not average cut lengths or interpret the longer-stalk cue as a baby-leaf plant height. The retained nodes in the UC branch are the regrowth provision, not a guarantee of a particular second yield.

After cutting, record which plant parts were removed, whether the growing center or nodes remain, and subsequent new growth. Continue the moisture plan and repeat pest inspection. If stems become unsuitable for the intended dish, review harvest stage and the named selection before changing fertility. No storage duration, validated preservation process or repeated-harvest mass is established here.

[Crop](../crops/gai-lan.md) · [Source differences](../sources/gai-lan-research.md).


[^rhs-gai-lan]: [RHS Advice Team — How to Grow Chinese broccoli](https://www.rhs.org.uk/vegetables/chinese-broccoli/grow-your-own).
[^rhs-caterpillars]: [RHS Advice Team — Cabbage caterpillars](https://www.rhs.org.uk/biodiversity/cabbage-caterpillars).
[^uc-gai-lan]: [UC Master Gardeners of Santa Clara County — Gailon](https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/gailon).
[^ontario-gai-lan]: [OMAFRA Specialty Cropportunities — Chinese broccoli](https://omafra.gov.on.ca/CropOp/en/spec_veg/brassicas/chinb.html).

## Hong Kong named-selection harvest

For the [AFCD selection branch](sow-gai-lan.md#jade-season), the cue below differs from the earlier pre-opening harvest choices. Select by planting material and intended product; do not declare one flowering cue universal. Scissor cutting above the retained foliage is an editorial physical implementation of “taking the main stalk”; the source specifies retained leaves rather than tool or numeric cut height. Observe subsequent side-shoot development without promising a second yield.

<a id="jade-harvest"></a>
Harvest 玉芥蘭 when flowering begins, retaining three older basal leaves when taking the main stalk.[^afcd-jade-kale]

[^afcd-jade-kale]: [Hong Kong AFCD Horticulture Section — 玉芥蘭栽培 (Jade Chinese kale cultivation)](https://www.afcd.gov.hk/tc_chi/agriculture/agr_useful/agr_useful_spe/jade_chinese_kale_cult.html).
