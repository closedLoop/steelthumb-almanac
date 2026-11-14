---
type: Procedure
title: Harvest tender culinary bottle gourds
description: Young-fruit picking, clean cuts and exclusion of unexpectedly bitter fruit.
status: draft
sources:
- id: tnau-bottle-gourd
  title: TNAU — Bottle Gourd, updated November 2022
  resource: https://agritech.tnau.ac.in/horticulture/horti_vegetables_bottlegourd.html
- id: rareseeds-thai-bottle
  title: Baker Creek — Thai Bottle (round), ED101
  resource: https://www.rareseeds.com/gourd-seeds-thai-bottle-round
- id: nparks-harvest-hygiene
  title: NParks — Growing Edibles for Eating and Harvest Hygiene, July 28, 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/harvesting-hygiene/
- id: cfs-cucurbit-bitterness
  title: Hong Kong Centre for Food Safety — Bitterness in Angled Loofah and Other Cucurbit Fruits and
    Vegetables, November 2020
  resource: https://www.cfs.gov.hk/english/multimedia/multimedia_pub/multimedia_pub_fsf_172_04.html
- id: nparks-bottle-gourd
  title: NParks GardeningSG — Bottle Gourd, August 16, 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/bottle-gourd/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: Harvest bottle gourds for food while the fruits are tender and immature.
    applicability:
      conditions: Culinary fruit route, not mature dried shells.
    evidence:
    - source_id: tnau-bottle-gourd
      relation: supports
      locator: Harvest
  - id: named-size
    kind: recommendation
    statement: Baker Creek describes picking Thai Bottle (round) small, at 4–6 inches.
    applicability:
      conditions: Named fruit-size cue; source does not specify measurement axis.
    evidence:
    - source_id: rareseeds-thai-bottle
      relation: supports
      locator: Description
    quantity:
      property: harvest_fruit_size
      unit: in
      min: 4
      max: 6
      basis: Supplier size cue; axis unspecified, not a universal bottle-gourd length.
  - id: cut
    kind: recommendation
    statement: Use clean secateurs or scissors to harvest edible plants.
    applicability:
      conditions: General edible-harvest hygiene applied to the fruit stalk.
    evidence:
    - source_id: nparks-harvest-hygiene
      relation: supports
      locator: Harvesting hygiene
  - id: bitter
    kind: recommendation
    statement: Do not consume cucurbit fruit that tastes unexpectedly bitter or different from its usual
      taste.
    applicability:
      conditions: Food-safety exclusion; no tasting protocol or detoxification method supplied.
    evidence:
    - source_id: cfs-cucurbit-bitterness
      relation: supports
      locator: Concluding paragraph
  relations:
  - predicate: applies_to
    target: /crops/bottle-gourd.md
---

# Harvest tender culinary bottle gourds

Start with correctly labeled [culinary bottle gourds](../crops/bottle-gourd.md), clean cutting tools and a clean collection container. Keep food and craft harvest purposes distinct.

<a id="stage"></a>
Harvest bottle gourds for food while the fruits are tender and immature.[^tnau-bottle-gourd]

<a id="named-size"></a>
Baker Creek describes picking Thai Bottle (round) small, at 4–6 inches.[^rareseeds-thai-bottle]

<a id="cut"></a>
Use clean secateurs or scissors to harvest edible plants.[^nparks-harvest-hygiene]

<a id="bitter"></a>
Do not consume cucurbit fruit that tastes unexpectedly bitter or different from its usual taste.[^cfs-cucurbit-bitterness]

Support the selected fruit and cut its stalk with the clean tool. Editorial follow-up: record picking stage, separate damaged or deteriorating fruit for assessment and inspect the vines again as further fruit develops. Do not wait for a hard brown shell or frost for this food route. The named size is an aid, not proof of edibility or a substitute for known culinary identity.

NParks describes cooking young fruit by boiling, steaming, stewing or frying; no processing time or preservation method is supplied here.[^nparks-bottle-gourd] Unexpected bitterness is not resolved by this cooking list. Follow the source’s advice to seek medical attention if unwell after consumption.[^cfs-cucurbit-bitterness]

[Growing checks](grow-culinary-bottle-gourd.md#investigate) · [Sources](../sources/bottle-gourd-research.md). Shelf life, raw juice, mature seed processing and craft curing are outside this task.


[^tnau-bottle-gourd]: [TNAU — Bottle Gourd, updated November 2022](https://agritech.tnau.ac.in/horticulture/horti_vegetables_bottlegourd.html).
[^rareseeds-thai-bottle]: [Baker Creek — Thai Bottle (round), ED101](https://www.rareseeds.com/gourd-seeds-thai-bottle-round).
[^nparks-harvest-hygiene]: [NParks — Growing Edibles for Eating and Harvest Hygiene, July 28, 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/harvesting-hygiene/).
[^cfs-cucurbit-bitterness]: [Hong Kong Centre for Food Safety — Bitterness in Angled Loofah and Other Cucurbit Fruits and Vegetables, November 2020](https://www.cfs.gov.hk/english/multimedia/multimedia_pub/multimedia_pub_fsf_172_04.html).

[^nparks-bottle-gourd]: [NParks GardeningSG — Bottle Gourd, August 16, 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/bottle-gourd/).
