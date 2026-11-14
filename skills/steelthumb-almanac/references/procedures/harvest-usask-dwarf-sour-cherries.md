---
type: Procedure
title: Harvest USask dwarf sour cherries
description: Combine named-cultivar colour with flavour before picking.
status: draft
sources:
- id: usask-garden
  title: Gardening at USask — Dwarf Sour Cherries
  resource: https://gardening.usask.ca/gardening-advice/gardenline-nested-pages/food-plant-pages/fruit/sour-cherries.php
- id: juliet-card
  title: USask Fruit Program — Juliet ripeness card; observations from 2010
  resource: https://research-groups.usask.ca/fruit/images/cherry-ripeness-cards/juliet-ripeness-card.jpg
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: maturity
    kind: recommendation
    statement: Do not harvest USask dwarf sour cherries merely when first red; assess deeper cultivar-appropriate
      colour and taste.
    applicability:
      conditions: Named USask dwarf cherries; colour differs among cultivars.
    evidence:
    - source_id: usask-garden
      relation: supports
      locator: Harvest
  - id: pick
    kind: recommendation
    statement: Hand-pick during cool morning or evening conditions and refrigerate promptly.
    applicability:
      conditions: Household harvest; no holding-life claim adopted.
    evidence:
    - source_id: usask-garden
      relation: supports
      locator: Harvest
  - id: card-limit
    kind: descriptive
    statement: Juliet’s ripeness card reports a cold, wet 2010 season and explicitly warns that dates,
      Brix and fruit weight vary.
    applicability:
      conditions: Illustrative observed progression, not universal harvest targets.
    evidence:
    - source_id: juliet-card
      relation: supports
      locator: Bottom note beneath six colour samples
  relations:
  - predicate: applies_to
    target: /crops/dwarf-hybrid-sour-cherry.md
---

# Harvest USask dwarf sour cherries

For identified [USask dwarf sour cherries](../crops/dwarf-hybrid-sour-cherry.md), confirm the [cultivar](../cultivars/juliet-dwarf-sour-cherry.md), bring clean containers and work within safe reach. Have refrigeration available for picked fruit.

<a id="maturity"></a>
Do not harvest USask dwarf sour cherries merely when first red; assess deeper cultivar-appropriate colour and taste.[^usask-garden]

<a id="pick"></a>
Hand-pick during cool morning or evening conditions and refrigerate promptly.[^usask-garden]

<a id="card-limit"></a>
Juliet’s ripeness card reports a cold, wet 2010 season and explicitly warns that dates, Brix and fruit weight vary.[^juliet-card]

For Juliet, open the original [ripeness card](https://research-groups.usask.ca/fruit/images/cherry-ripeness-cards/juliet-ripeness-card.jpg). Editorial application: compare sound fruit under lighting where glare does not hide colour, and taste samples from the intended picking area. Screen colour is a comparison aid, not a calibrated measurement. Do not select a calendar column and assume its associated sugar reading is a required threshold.

Pick gently in manageable batches, separating damaged or decaying fruit. Revisit remaining fruit according to observed maturity. Record cultivar, date, appearance, flavour and handling damage. If stock identity or ripe appearance is uncertain, obtain supplier confirmation rather than waiting indefinitely for every cultivar to become black.

This task does not specify mechanical shaking, storage duration, preservation, pitting or kernel use. Follow-up is an editorial recording workflow; no new field outcomes are asserted. [Evidence scope](../sources/usask-dwarf-sour-cherry-research.md).


[^usask-garden]: [Gardening at USask — Dwarf Sour Cherries](https://gardening.usask.ca/gardening-advice/gardenline-nested-pages/food-plant-pages/fruit/sour-cherries.php).
[^juliet-card]: [USask Fruit Program — Juliet ripeness card; observations from 2010](https://research-groups.usask.ca/fruit/images/cherry-ripeness-cards/juliet-ripeness-card.jpg).
