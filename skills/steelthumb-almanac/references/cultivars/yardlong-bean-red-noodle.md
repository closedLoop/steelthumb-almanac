---
type: Cultivar
title: Yardlong bean Red Noodle
description: A red-podded selection that requires cultivar-specific harvest interpretation.
status: draft
sources:
- id: np-red
  title: NParks — Red Noodle Bean, updated 12 February 2022
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/6/5/6518
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: name
    kind: descriptive
    statement: NParks lists Chinese Red Noodle as a synonym of its Red Noodle Bean cultivar record.
    applicability:
      conditions: Named NParks cultivar record; not proof of every supplier lot identity.
    evidence:
    - source_id: np-red
      relation: supports
      locator: Name, Synonyms
  - id: pods
    kind: descriptive
    statement: Red Noodle has dark red pods used as a cooked vegetable.
    applicability:
      conditions: Cultivar-specific pod color; color alone is not a maturity test.
    evidence:
    - source_id: np-red
      relation: supports
      locator: Description and Ethnobotany, Fruit and Food
  relations:
  - predicate: cultivar_of
    target: /crops/yardlong-bean.md
---

# Yardlong bean Red Noodle

<a id="name"></a>
NParks lists Chinese Red Noodle as a synonym of its Red Noodle Bean cultivar record.[^np-red]

<a id="pods"></a>
Red Noodle has dark red pods used as a cooked vegetable.[^np-red]

This is a [yardlong-bean](../crops/yardlong-bean.md) selection. Buy labeled stock and inspect the actual packet for sowing depth, local timing and harvest stage. The record's conflicting height fields do not provide a single engineering limit for the trellis. Claims of superior flavor and texture are not adopted as trial results.

Use the crop's [regional routes](../crops/yardlong-bean.md#quick-reference), [care](../procedures/care-for-yardlong-bean.md) and [immature-pod harvest](../procedures/harvest-yardlong-bean-pods.md) as explicitly general guidance. Applying them to a particular seed lot is an editorial adaptation. Do not wait for red pods to turn green. Current stock availability, emergence, harvest timing and performance by region/system remain unestablished. [Source context](../sources/yardlong-bean-research.md).


[^np-red]: [NParks — Red Noodle Bean, updated 12 February 2022](https://www.nparks.gov.sg/florafaunaweb/flora/6/5/6518).
