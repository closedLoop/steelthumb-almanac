---
type: Cultivar
title: Urdbean IPU 17-1
description: An institute-described regional urdbean selection for dal.
status: draft
sources:
- id: iipr-var
  title: ICAR-Indian Institute of Pulses Research — New varieties, IPU 17-1 entry
  resource: https://www.icar-iipr.org.in/new-varieties/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: region
    kind: descriptive
    statement: ICAR describes IPU 17-1 as a 2021 release recommended for Madhya Pradesh.
    applicability:
      conditions: Breeder/institute description, not independently inspected trial results.
    evidence:
    - source_id: iipr-var
      relation: supports
      locator: Entry 14, Urdbean variety IPU 17-1
  - id: food
    kind: descriptive
    statement: ICAR describes IPU 17-1 as suitable for dal.
    applicability:
      conditions: Attributed culinary description; not a preparation recipe.
    evidence:
    - source_id: iipr-var
      relation: supports
      locator: Entry 14, Salient feature
  relations:
  - predicate: cultivar_of
    target: /crops/urdbean.md
---

# Urdbean IPU 17-1

<a id="region"></a>
ICAR describes IPU 17-1 as a 2021 release recommended for Madhya Pradesh.[^iipr-var]

<a id="food"></a>
ICAR describes IPU 17-1 as suitable for dal.[^iipr-var]

Confirm actual seed identity, local planting season and seed availability. The institute also lists duration, yield potential, protein and disease-resistance traits, but the underlying trials and measurement conditions were not inspected, so those values are not adopted here as performance claims. The description alone cannot choose this cultivar for a different region or controlled system.

Start with the [crop hub](../crops/urdbean.md). The [sowing procedure](../procedures/plant-urdbean.md) contains separate advisory routes, not a tested IPU 17-1 package. Local cultivar-specific establishment, fertility and disease advice remains necessary.


[^iipr-var]: [ICAR-Indian Institute of Pulses Research — New varieties, IPU 17-1 entry](https://www.icar-iipr.org.in/new-varieties/).
