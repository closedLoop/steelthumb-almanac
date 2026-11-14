---
type: Procedure
title: 'Blanch and harvest myoga-take: Sapporo branch'
description: Light-excluded young-shoot production with a regional finishing stage and first-year restriction.
status: draft
sources:
- id: takii-myoga-qa441
  title: Takii — Myoga harvest Q&A, question 441; date unspecified, inspected September 28, 2026
  resource: https://shop.takii.co.jp/qa/detail/441
- id: sapporo-myoga2011
  title: Sapporo City Parks and Greenery Association, Toyohira Park Green Center — newsletter No. 144,
    March 1, 2011, ミョウガの栽培
  resource: https://www.sapporo-park.or.jp/toyohira/control-panel/wp-content/uploads/2011/03/tayori144.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: shoot-purpose
    kind: descriptive
    statement: Myoga-take is the blanched young-stem crop, distinct from the young inflorescences harvested
      as flower myoga.
    applicability:
      conditions: Takii distinction between young shoots and unopened inflorescences; not edible botanical
        seedlings.
    evidence:
    - source_id: takii-myoga-qa441
      relation: supports
      locator: Opening answer paragraph
  - id: first-year
    kind: recommendation
    statement: Do not harvest myoga-take in the planting year; allow stems and leaves to develop the clump.
    applicability:
      conditions: Takii establishment restriction, used here as a prerequisite for a Sapporo harvest branch.
    evidence:
    - source_id: takii-myoga-qa441
      relation: supports
      locator: Opening answer paragraph
  - id: exclude-light
    kind: recommendation
    statement: In early spring, cover the clump with a box such as an apple crate to exclude light.
    applicability:
      conditions: Toyohira Park Green Center Sapporo-area guidance, March 2011, section 6 Myoga-take;
        established identified myoga, not flower-bud harvesting or heated commercial forcing.
    evidence:
    - source_id: sapporo-myoga2011
      relation: supports
      locator: PDF page 2, section 6 収穫, ミョウガ竹
  - id: height
    kind: recommendation
    statement: Begin the light-finishing stage when young shoots are about 10 cm tall.
    applicability:
      conditions: Toyohira Park Green Center Sapporo-area guidance, March 2011, section 6 Myoga-take;
        established identified myoga, not flower-bud harvesting or heated commercial forcing.
    evidence:
    - source_id: sapporo-myoga2011
      relation: supports
      locator: PDF page 2, section 6 収穫, ミョウガ竹
    quantity:
      property: shoot_height_at_light_finishing
      unit: cm
      value: 10
      basis: Approximate Sapporo stage, not Takii’s longer shoot target.
  - id: finish
    kind: recommendation
    statement: Admit weak light for two to three days to develop a slight reddish tint.
    applicability:
      conditions: Toyohira Park Green Center Sapporo-area guidance, March 2011, section 6 Myoga-take;
        established identified myoga, not flower-bud harvesting or heated commercial forcing.
    evidence:
    - source_id: sapporo-myoga2011
      relation: supports
      locator: PDF page 2, section 6 収穫, ミョウガ竹
    quantity:
      property: weak_light_finishing_duration
      unit: day
      min: 2
      max: 3
      basis: Sapporo finishing interval after the approximate shoot-height cue; light intensity unspecified.
  - id: cut
    kind: recommendation
    statement: At that stage, cut the above-ground shoot growth for harvest.
    applicability:
      conditions: Toyohira Park Green Center Sapporo-area guidance, March 2011, section 6 Myoga-take;
        established identified myoga, not flower-bud harvesting or heated commercial forcing.
    evidence:
    - source_id: sapporo-myoga2011
      relation: supports
      locator: PDF page 2, section 6 収穫, ミョウガ竹
  relations:
  - predicate: applies_to
    target: /crops/myoga.md
---

# Blanch and harvest myoga-take: Sapporo branch

Use an established, identified [myoga](../crops/myoga.md) clump. This task starts with the perennial plant already established through an appropriate [bed](plant-myoga-bed.md) or [planter](plant-myoga-planter.md) route. “Blanch” here means growing shoots with light excluded, not briefly boiling food.

## Choose the harvest purpose and eligible clump

<a id="shoot-purpose"></a>
Myoga-take is the blanched young-stem crop, distinct from the young inflorescences harvested as flower myoga.[^takii-myoga-qa441]

<a id="first-year"></a>
Do not harvest myoga-take in the planting year; allow stems and leaves to develop the clump.[^takii-myoga-qa441]

The first-year restriction is from Takii; the following physical sequence is from Sapporo. This is a disclosed cross-source combination, not an observed joint trial. Exact clump vigor criteria, the fraction of shoots that can be removed, and the effect on later flower-bud yield remain unresolved. Obtain local advice for weak or recently divided material rather than treating elapsed age alone as proof of readiness.

## Exclude light and finish the shoots

<a id="exclude-light"></a>
In early spring, cover the clump with a box such as an apple crate to exclude light.[^sapporo-myoga2011]

<a id="height"></a>
Begin the light-finishing stage when young shoots are about 10 cm tall.[^sapporo-myoga2011]

<a id="finish"></a>
Admit weak light for two to three days to develop a slight reddish tint.[^sapporo-myoga2011]

Editorial setup record: label the clump, record covering date, cover dimensions, shoot height and any light leaks. The source supplies no cover height, air-exchange, humidity or temperature limits; choose a cover with room for the stated shoot stage and resolve those operating details for the actual site. The instruction to exclude light is not a requirement to seal the plant airtight. Early spring is the source's seasonal context, not a global calendar date.

## Harvest and follow up

<a id="cut"></a>
At that stage, cut the above-ground shoot growth for harvest.[^sapporo-myoga2011]

Editorial implementation: use a clean cutting tool on the above-ground shoots; do not infer a below-ground rhizome harvest. The source specifies neither residual stub length nor repeated-cutting schedule. Record harvested shoots and remaining growth. If shoots are green rather than blanched, inspect light exclusion before changing fertilizer; if they collapse or deteriorate, stop harvesting and seek diagnosis rather than interpreting all decline as light leakage. Observe subsequent clump growth before planning further shoot harvest. These are editorial monitoring/referral steps, not a tested rescue protocol.

## Distinct alternative and remaining coverage

Takii describes a longer light-excluded shoot route followed by light finishing. Its stage and duration are not averaged with the Sapporo method. The [source notes](../sources/myoga-research.md) retain that alternative for further research. The [flower-bud procedure](harvest-myoga-buds.md) remains a different harvest task.

Washing, preparation, storage, preservation, commercial heated forcing, cultivar response and quantitative harvest limits need additional evidence. This horticultural light-exclusion procedure does not establish a food-safety treatment or convert myoga into a microgreen seedling crop.


[^takii-myoga-qa441]: [Takii — Myoga harvest Q&A, question 441; date unspecified, inspected September 28, 2026](https://shop.takii.co.jp/qa/detail/441).
[^sapporo-myoga2011]: [Sapporo City Parks and Greenery Association, Toyohira Park Green Center — newsletter No. 144, March 1, 2011, ミョウガの栽培](https://www.sapporo-park.or.jp/toyohira/control-panel/wp-content/uploads/2011/03/tayori144.pdf).
