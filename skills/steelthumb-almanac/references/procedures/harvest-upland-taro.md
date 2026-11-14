---
type: Procedure
title: Assess and harvest upland taro corms
description: Regional maturity cues and an explicitly editorial home-garden lifting method.
status: draft
sources:
- id: ctahr-upland-taro
  title: Ramon S. de la Peña — Upland Taro, CTAHR HGV-18, January 1997
  resource: https://www.ctahr.hawaii.edu/oc/freepubs/pdf/Taro.pdf
- id: ctahr-taro-post
  title: 'Robert E. Paull and Ching Cheng Chen — Taro: Postharvest Quality-Maintenance Guidelines, VC-5,
    January 2015'
  resource: https://www.ctahr.hawaii.edu/oc/freepubs/pdf/VC-5.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: time
    kind: descriptive
    statement: HGV-18 gives an upland-taro harvest estimate of 8–10 months after planting, varying with
      cultivar and conditions.
    applicability:
      conditions: Hawaiʻi upland crop; not a universal maturity range.
    evidence:
    - source_id: ctahr-upland-taro
      relation: supports
      locator: Page 2, Harvesting
    quantity:
      property: harvest_estimate
      unit: month
      min: 8
      max: 10
      basis: After planting; variety, location, soil and water affect maturity.
  - id: ready
    kind: descriptive
    statement: Approaching harvest, leaves yellow, leaf stalks shorten and corms protrude from the soil.
    applicability:
      conditions: Upland main-corm branch; disease can also cause decline.
    evidence:
    - source_id: ctahr-upland-taro
      relation: supports
      locator: Page 2, Harvesting
  - id: market
    kind: descriptive
    statement: VC-5 relates harvest to required market size, commonly after growth slows and leaves begin
      dying back.
    applicability:
      conditions: Market-oriented guidance; no home-garden minimum corm weight adopted.
    evidence:
    - source_id: ctahr-taro-post
      relation: supports
      locator: Page 1, Horticultural Maturity Indices
  relations:
  - predicate: applies_to
    target: /crops/taro.md
---

# Assess and harvest upland taro corms

For labeled [taro](../crops/taro.md), retain cultivar, planting date and recent growing conditions. Have a digging fork or spade and a collection surface ready. This task covers the main corm; a cormel-focused type requires its own maturity assessment.

<a id="time"></a>
HGV-18 gives an upland-taro harvest estimate of 8–10 months after planting, varying with cultivar and conditions.[^ctahr-upland-taro]

<a id="ready"></a>
Approaching harvest, leaves yellow, leaf stalks shorten and corms protrude from the soil.[^ctahr-upland-taro]

<a id="market"></a>
VC-5 relates harvest to required market size, commonly after growth slows and leaves begin dying back.[^ctahr-taro-post]

Editorial physical sequence: inspect a sample plant against its age and growth history, loosen soil beside and beneath the corm, and support it while lifting to limit cuts and bruising. The inspected publications describe maturity and postharvest handling but do not prescribe this hand-tool sequence. Record usable development and damage before lifting the remainder; declining foliage alone is not proof of readiness or food quality.

Keep cultivar identities separate. No storage duration, sanitizing dip or raw tasting test is supplied. Follow the [cooking requirement](../crops/taro.md#cook) and the scoped [corm-piece preparation](boil-taro-corm-pieces.md). Confirm the identified stock fits that culinary route. Young-leaf harvest and its effect on corm yield remain separate work. [Growing route](plant-care-upland-taro-hawaii.md) · [Evidence](../sources/taro-research.md).


[^ctahr-upland-taro]: [Ramon S. de la Peña — Upland Taro, CTAHR HGV-18, January 1997](https://www.ctahr.hawaii.edu/oc/freepubs/pdf/Taro.pdf).
[^ctahr-taro-post]: [Robert E. Paull and Ching Cheng Chen — Taro: Postharvest Quality-Maintenance Guidelines, VC-5, January 2015](https://www.ctahr.hawaii.edu/oc/freepubs/pdf/VC-5.pdf).
