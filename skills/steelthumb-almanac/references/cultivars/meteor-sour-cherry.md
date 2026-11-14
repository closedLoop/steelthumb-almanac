---
type: Cultivar
title: Meteor sour cherry
description: Named pie cherry with no required second cultivar.
status: draft
sources:
- id: umn-meteor
  title: Minnesota Hardy — Cherries
  resource: https://mnhardy.umn.edu/cherries
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Meteor is a University of Minnesota semidwarf pie cherry with large bright-red fruit.
    applicability:
      conditions: Named nursery cultivar; tree size still depends on supplied stock and conditions.
    evidence:
    - source_id: umn-meteor
      relation: supports
      locator: Meteor bullet list
  - id: fertility
    kind: descriptive
    statement: Meteor does not require a different cultivar for cross-pollination.
    applicability:
      conditions: Breeder description; does not remove the need for pollen transfer or suitable flowering
        weather.
    evidence:
    - source_id: umn-meteor
      relation: supports
      locator: Meteor bullet list
  relations:
  - predicate: cultivar_of
    target: /crops/sour-cherry.md
---

# Meteor sour cherry

<a id="identity"></a>
Meteor is a University of Minnesota semidwarf pie cherry with large bright-red fruit.[^umn-meteor]

<a id="fertility"></a>
Meteor does not require a different cultivar for cross-pollination.[^umn-meteor]

Before purchase, ask for the rootstock or own-root status, local winter/bloom experience and expected mature spacing. The breeder's calendar and early-bearing description are not adopted as universal predictions. Follow the [sour-cherry hub](../crops/sour-cherry.md) for establishment, care and harvest. A tree surviving winter does not prove that flowers escaped spring frost.

Container performance, regional yield and disease resistance are not established here. Record the supplied label and judge harvest by the [maturity task](../procedures/harvest-sour-cherries.md), not a generic July date. [Source limits](../sources/sour-cherry-research.md).


[^umn-meteor]: [Minnesota Hardy — Cherries](https://mnhardy.umn.edu/cherries).
