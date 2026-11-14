---
type: Procedure
title: Grow culinary bottle gourd
description: Named seed settings with regional maintenance and unresolved container inputs.
status: draft
sources:
- id: rareseeds-thai-bottle
  title: Baker Creek — Thai Bottle (round), ED101
  resource: https://www.rareseeds.com/gourd-seeds-thai-bottle-round
- id: nparks-bottle-gourd
  title: NParks GardeningSG — Bottle Gourd, August 16, 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/bottle-gourd/
- id: tnau-bottle-gourd
  title: TNAU — Bottle Gourd, updated November 2022
  resource: https://agritech.tnau.ac.in/horticulture/horti_vegetables_bottlegourd.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: seed
    kind: recommendation
    statement: For Thai Bottle (round), Baker Creek specifies one-inch seed depth and 18–24-inch plant
      spacing.
    applicability:
      conditions: Named ED101 seed; no row interval supplied.
    evidence:
    - source_id: rareseeds-thai-bottle
      relation: supports
      locator: Description — seed depth and plant spacing
    quantity:
      property: sowing_depth
      unit: in
      value: 1
      basis: Seed cover; plant interval 18–24 inches.
  - id: site
    kind: recommendation
    statement: Baker Creek recommends full sun, warmth, rich soil, ample moisture and trellising for Thai
      Bottle (round).
    applicability:
      conditions: Named culinary selection; not a structural trellis design.
    evidence:
    - source_id: rareseeds-thai-bottle
      relation: supports
      locator: Growing Tips; Description
  - id: pot
    kind: recommendation
    statement: NParks describes loamy soil in pots at least 30 cm deep or planting in the ground.
    applicability:
      conditions: Singapore bottle-gourd guidance; pot width and plant count unspecified.
    evidence:
    - source_id: nparks-bottle-gourd
      relation: supports
      locator: Sun and soil needs
    quantity:
      property: pot_depth
      unit: cm
      value: 30
      basis: Minimum depth in the preferred pot branch, not total volume.
  - id: feed
    kind: recommendation
    statement: NParks suggests monthly feeding after the first flower with a fertilizer high in phosphorus
      and potassium.
    applicability:
      conditions: Singapore guidance; rate and formulation require product instructions.
    evidence:
    - source_id: nparks-bottle-gourd
      relation: supports
      locator: Growing
    quantity:
      property: feeding_interval
      unit: month
      value: 1
      basis: After first flower; regional suggestion with product rate unresolved.
  - id: train
    kind: recommendation
    statement: TNAU recommends training plants over bamboo or dry branches to reduce rainy-season fruit
      rot.
    applicability:
      conditions: Regional ground-crop recommendation; not quantified disease-control efficacy.
    evidence:
    - source_id: tnau-bottle-gourd
      relation: supports
      locator: After cultivation
  relations:
  - predicate: applies_to
    target: /crops/bottle-gourd.md
---

# Grow culinary bottle gourd

Use labeled [culinary bottle-gourd](../crops/bottle-gourd.md) seed, suitable soil, water, a planting label and a support plan. The initial supplier selection is not frost hardy; choose a warm frost-free growing period.[^rareseeds-thai-bottle] Final row geometry and a load-appropriate trellis require site planning before expansion.

<a id="seed"></a>
For Thai Bottle (round), Baker Creek specifies one-inch seed depth and 18–24-inch plant spacing.[^rareseeds-thai-bottle]

<a id="site"></a>
Baker Creek recommends full sun, warmth, rich soil, ample moisture and trellising for Thai Bottle (round).[^rareseeds-thai-bottle]

<a id="pot"></a>
NParks describes loamy soil in pots at least 30 cm deep or planting in the ground.[^nparks-bottle-gourd]

<a id="feed"></a>
NParks suggests monthly feeding after the first flower with a fertilizer high in phosphorus and potassium.[^nparks-bottle-gourd]

<a id="train"></a>
TNAU recommends training plants over bamboo or dry branches to reduce rainy-season fruit rot.[^tnau-bottle-gourd]

Sow and cover seed at the named depth, keep the seed zone damp and check emergence. Record losses and inspect for missing or damaged seedlings before resowing. During growth, check root-zone moisture and drainage rather than applying a borrowed fixed irrigation volume. Match any feed to the chosen medium and label; do not interpret a high-P/K suggestion as a deficiency diagnosis.

<a id="investigate"></a>
## Investigate low fruit set

NParks distinguishes plants with few flowers from plants flowering without fruit, and notes that simultaneous male and female flowers are needed for pollination.[^nparks-bottle-gourd] Editorial check: record which flowers are present, insect visits, water conditions and whether young fruit forms then fails. Seek local diagnosis for persistent decline or damaged fruit. Compare later flowers and fruit after correcting an identified constraint. A hand-pollination method and complete pest differential still need research.

Follow [tender-fruit harvest](harvest-culinary-bottle-gourd.md). Singapore pot depth is a partial container lead, not a complete Thai Bottle pot prescription. Width, count, support loading, product rate and mature-plant irrigation remain inputs. [Evidence boundaries](../sources/bottle-gourd-research.md).


[^rareseeds-thai-bottle]: [Baker Creek — Thai Bottle (round), ED101](https://www.rareseeds.com/gourd-seeds-thai-bottle-round).
[^nparks-bottle-gourd]: [NParks GardeningSG — Bottle Gourd, August 16, 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/bottle-gourd/).
[^tnau-bottle-gourd]: [TNAU — Bottle Gourd, updated November 2022](https://agritech.tnau.ac.in/horticulture/horti_vegetables_bottlegourd.html).
