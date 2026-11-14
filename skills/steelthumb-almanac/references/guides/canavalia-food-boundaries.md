---
type: Guide
title: 'Jack bean and sword bean: food evidence boundaries'
description: Distinguish crop production from a validated preparation pathway.
status: draft
sources:
- id: echo-jack
  title: ECHO — Canavalia ensiformis Plant Information Sheet
  resource: https://www.echocommunity.org/km/resources/4e11076f-7a5e-4ca6-a9be-7e1f3db0fd39.pdf
- id: echo-east
  title: Sophia Kasubi — Green Manure/Cover Crops, ECHO East Africa Notes 7, April 2021
  resource: https://assets.echocommunity.org/publication_issue/80760410-8314-4d7f-8ae4-234c8e942a20/en/ean-issue-7.pdf
- id: nparks-sword
  title: NParks — Canavalia gladiata, species record updated 20 March 2023
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/5/2/5203
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: jack-cooking
    kind: recommendation
    statement: ECHO’s plant sheet requires thorough cooking of very young jack-bean parts and discarding
      the cooking liquid.
    applicability:
      conditions: Reported advisory requirement; no validated time/temperature or serving is provided
        here.
    evidence:
    - source_id: echo-jack
      relation: supports
      locator: PDF page 2, food paragraph
  - id: east-africa
    kind: descriptive
    statement: ECHO East Africa restricts its immature jack-bean pod advice to small quantities as famine
      food.
    applicability:
      conditions: Sophia Kasubi’s cover-crop article; not a quantified safe serving.
    evidence:
    - source_id: echo-east
      relation: supports
      locator: PDF page 6, printed page 4 — Jack bean pods and seeds
  - id: sword-seeds
    kind: descriptive
    statement: NParks warns that mature or dried sword-bean seeds contain toxic protein.
    applicability:
      conditions: Canavalia gladiata; warning does not establish a processing endpoint.
    evidence:
    - source_id: nparks-sword
      relation: supports
      locator: Ethnobotanical Uses — Food
---

# Jack bean and sword bean: food evidence boundaries

<a id="jack-cooking"></a>
ECHO’s plant sheet requires thorough cooking of very young jack-bean parts and discarding the cooking liquid.[^echo-jack]

<a id="east-africa"></a>
ECHO East Africa restricts its immature jack-bean pod advice to small quantities as famine food.[^echo-east]

<a id="sword-seeds"></a>
NParks warns that mature or dried sword-bean seeds contain toxic protein.[^nparks-sword]

## What the reader can decide

Keep [jack bean](../crops/jack-bean.md) and [sword bean](../crops/sword-bean.md) separate, with cultivar, harvested organ and maturity attached to each lot. Growing instructions, a food-use description and an operational processing method answer different questions. Do not interpret the growing pages as permission to eat raw pods, shoots, sprouts or seeds.

The two ECHO publications differ materially in how broadly they frame food use. Neither supplies a quantified safe portion or a complete validated home method in the passages adopted here. The NParks processing description likewise does not establish the full timing, batch conditions and assessment required for a recipe. These gaps are not repaired by combining fragments across species or by applying ordinary common-bean cooking instructions.

For a food-production route, obtain identity-specific guidance from an appropriate regional food-safety or agricultural authority covering the exact organ, maturity, preparation steps and limits. Until that evidence is obtained, food processing remains an unresolved part of this collection. Do not use taste, disappearance of bitterness, seed colour or the label “vegetable” as a documented assessment method: none was established by this review.

Cover-crop, livestock-feed and fish-feed discussions do not establish human-food suitability, nor does fish-feed use establish aquaponic cultivation settings. No feeding recipe, nutrient profile, therapeutic use, home detoxification recipe or microgreen route is authored here. [Source passages and remaining research](../sources/canavalia-research.md).


[^echo-jack]: [ECHO — Canavalia ensiformis Plant Information Sheet](https://www.echocommunity.org/km/resources/4e11076f-7a5e-4ca6-a9be-7e1f3db0fd39.pdf).
[^echo-east]: [Sophia Kasubi — Green Manure/Cover Crops, ECHO East Africa Notes 7, April 2021](https://assets.echocommunity.org/publication_issue/80760410-8314-4d7f-8ae4-234c8e942a20/en/ean-issue-7.pdf).
[^nparks-sword]: [NParks — Canavalia gladiata, species record updated 20 March 2023](https://www.nparks.gov.sg/florafaunaweb/flora/5/2/5203).
