---
type: Cultivar
title: Duborskian upland rice
description: Named northern-growing example with attributed seed lineage and limited Maine observations.
status: draft
sources:
- id: fedco-duborskian
  title: Fedco Seeds — Duborskian Rice, product identity and Rice culture guidance
  resource: https://fedcoseeds.com/seeds/duborskian-eco-rice-4312
- id: bailey-rice2010
  title: 'Roberta Bailey — Harvest Kitchen: Growing Rice in Central Maine, MOFGA, Winter 2010–2011'
  resource: https://www.mofga.org/resources/recipes/growing-rice-in-central-maine/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: seed-lineage
    kind: descriptive
    statement: Fedco credits Roberta Bailey with obtaining Duborskian from Seed Savers Exchange member
      Anpetu Oihankesni of Colorado.
    applicability:
      conditions: Fedco Duborskian supplier listing inspected 2026-09-28; named selection, not all rice
        or all upland systems.
    evidence:
    - source_id: fedco-duborskian
      relation: supports
      locator: Product description
  - id: maine-heads
    kind: descriptive
    statement: In her central Maine 2010 garden, Bailey reported Duborskian heading on August 5 and subsequently
      developing hard yellow grains.
    applicability:
      conditions: Single published grower account, central Maine, 2010; rich heavy clay soil. Historical
        observation, not an Almanac field report or replicated trial.
    evidence:
    - source_id: bailey-rice2010
      relation: supports
      locator: Paragraphs beginning On August 5 and Over the next two months
  - id: yellowing
    kind: descriptive
    statement: Bailey observed yellowing after transplanting, followed by greening; she considered transplant
      disturbance and mulch effects without establishing a cause.
    applicability:
      conditions: Central Maine garden, 2010, multiple rice varieties; interpretation remained uncertain.
    evidence:
    - source_id: bailey-rice2010
      relation: supports
      locator: Paragraph beginning The transplants seemed to settle in fine
  relations:
  - predicate: cultivar_of
    target: /crops/upland-rice.md
---

# Duborskian upland rice

<a id="seed-lineage"></a>
Fedco credits Roberta Bailey with obtaining Duborskian from Seed Savers Exchange member Anpetu Oihankesni of Colorado.[^fedco-duborskian]

<a id="maine-heads"></a>
In her central Maine 2010 garden, Bailey reported Duborskian heading on August 5 and subsequently developing hard yellow grains.[^bailey-rice2010]

<a id="yellowing"></a>
Bailey observed yellowing after transplanting, followed by greening; she considered transplant disturbance and mulch effects without establishing a cause.[^bailey-rice2010]

See [crop identity](../crops/upland-rice.md#named-example) and the [supplier transplant branch](../procedures/establish-upland-rice.md#fedco-start). The Maine account supports a particular attempt, not universal maturity or yield. Do not assign its nutrient amendments to every soil. Yellowing alone does not diagnose transplant shock; record root handling, moisture, timing and later recovery before selecting a cause.

Exact sowing depth, local season fit, drying and dehulling remain unresolved for this branch. Nigeria’s dibbling settings are not Duborskian instructions. [Source notes](../sources/upland-rice-research.md).


[^fedco-duborskian]: [Fedco Seeds — Duborskian Rice, product identity and Rice culture guidance](https://fedcoseeds.com/seeds/duborskian-eco-rice-4312).
[^bailey-rice2010]: [Roberta Bailey — Harvest Kitchen: Growing Rice in Central Maine, MOFGA, Winter 2010–2011](https://www.mofga.org/resources/recipes/growing-rice-in-central-maine/).
