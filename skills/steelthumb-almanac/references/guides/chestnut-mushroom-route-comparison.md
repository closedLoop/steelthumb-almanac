---
type: Guide
title: Choose a chestnut mushroom growing route
description: Product, stage and experimental boundaries for cultivated Pholiota methods.
status: draft
sources:
- id: ns-block
  title: North Spore — Organic Chestnut Fruiting Block, product instructions; undated
  resource: https://northspore.com/collections/chestnut/products/grow-your-own-chestnut-mushrooms
- id: hoplite
  title: Hoplite Farm — Chestnut, REF. HF-007; undated
  resource: https://hoplitefarm.com/library/chestnut
- id: sg-chestnut
  title: Spore Genetics — How to Cultivate Chestnut Mushrooms at Home; undated
  resource: https://sporegenetics.com/how-to-cultivate-chestnut-mushrooms-at-home/
- id: ns-booklet
  title: North Spore — Fruiting block instruction booklet, printed p.12; undated
  resource: https://cdn.shopify.com/s/files/1/2418/8179/files/FruitingBlockBookletUpdated.pdf?v=1675891153
- id: lou-2025
  title: 'Lou et al. — The Domestication and Cultivation of Pholiota adiposa and Its High-Temperature
    Adaptability: Enhancing the Utilization of Agricultural Residues and Grain Nutrition in Northeast
    China; Foods 14(10):1779, 16 May 2025'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12111476/
- id: sporebuddies
  title: 'SporeBuddies, admin — Why mushrooms crack caps: causes and how to fix it, 5 July 2026'
  resource: https://sporebuddies.com/why-mushrooms-crack-caps-causes-and-how-to-fix-it/
- id: ff-logs
  title: Field & Forest Products — How to Grow Chestnut Mushrooms on Logs; undated
  resource: https://fieldforest.net/how-to-grow-chestnut-mushrooms-on-logs/
- id: ns-spotlight
  title: 'North Spore — Chestnut Mushrooms: How to Identify, Grow & Cook Them; updated 13 October 2026'
  resource: https://northspore.com/blogs/the-black-trumpet/species-spotlight-chestnut
- id: outgrow
  title: Out-Grow — How to Grow Chestnut Mushrooms (Pholiota adiposa); undated
  resource: https://www.out-grow.com/pages/how-to-grow-chestnut-mushrooms-pholiota-adiposa
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ns-cooling
    kind: descriptive
    statement: North Spore’s product page specifies approximately eight hours of refrigeration before
      opening.
    applicability:
      conditions: North Spore prepared chestnut fruiting block; product page, not all cultivated Pholiota.
    evidence:
    - source_id: ns-block
      relation: supports
      locator: Growing Instructions — How to initiate fruiting
    quantity:
      property: refrigeration_duration
      unit: h
      basis: Product instruction; refrigerator temperature unspecified.
      value: 8
  - id: hoplite-cooling
    kind: descriptive
    statement: Hoplite specifies 48 hours at 40°F for cold induction.
    applicability:
      conditions: Hoplite HF-007 supplier description; no independently inspected strain trial.
    evidence:
    - source_id: hoplite
      relation: supports
      locator: Growing information
    quantity:
      property: cold_induction_duration
      unit: h
      basis: Hoplite HF-007; temperature remains in statement.
      value: 48
  - id: sg-cooling
    kind: descriptive
    statement: Spore Genetics’ home branch uses 35–41°F for about 3–5 days.
    applicability:
      conditions: Spore Genetics home method; not its separately described research treatment or another
        supplier’s block.
    evidence:
    - source_id: sg-chestnut
      relation: supports
      locator: Section 9 — Practical home cold treatment
    quantity:
      property: cold_induction_duration
      unit: day
      basis: Sealed fully colonized bag; home branch.
      min: 3
      max: 5
  - id: ns-pins
    kind: descriptive
    statement: North Spore lists 98–100% RH for chestnut primordia.
    applicability:
      conditions: North Spore chestnut block booklet; source-specific stage, not a universal requirement.
    evidence:
    - source_id: ns-booklet
      relation: supports
      locator: Printed p.12, Humidity
    quantity:
      property: primordia_relative_humidity
      unit: '%'
      basis: North Spore primordia stage.
      min: 98
      max: 100
  - id: ns-fruit
    kind: descriptive
    statement: North Spore lists 88–95% RH for chestnut fruitbody development.
    applicability:
      conditions: North Spore chestnut block booklet; source-specific stage, not a universal requirement.
    evidence:
    - source_id: ns-booklet
      relation: supports
      locator: Printed p.12, Humidity
    quantity:
      property: fruitbody_relative_humidity
      unit: '%'
      basis: North Spore fruitbody stage.
      min: 88
      max: 95
  - id: lou-sterilization
    kind: descriptive
    statement: Lou et al. report 90 minutes at 121°C for their cultivation materials.
    applicability:
      conditions: Lou et al. 2025 Northeast China study; laboratory cultivation methods, not a home pressure-cooker
        cycle.
    evidence:
    - source_id: lou-2025
      relation: supports
      locator: Methods 2.4–2.5
    quantity:
      property: reported_sterilization_duration
      unit: min
      basis: Experimental materials and apparatus; no household load validation.
      value: 90
---

# Choose a chestnut mushroom growing route

Match the labeled [cultivated Pholiota](../crops/chestnut-mushroom-cultivated-pholiota.md), starting material and equipment before using a setting. The maintained [Field & Forest prepared-block task](../procedures/establish-chestnut-mushroom-cultivated-pholiota.md) is one route. The comparisons below explain why values from other routes cannot fill its gaps automatically.

## Cold treatment depends on the source

<a id="ns-cooling"></a>
North Spore’s product page specifies approximately eight hours of refrigeration before opening.[^ns-block]

<a id="hoplite-cooling"></a>
Hoplite specifies 48 hours at 40°F for cold induction.[^hoplite]

<a id="sg-cooling"></a>
Spore Genetics’ home branch uses 35–41°F for about 3–5 days.[^sg-chestnut]

These are alternatives, not endpoints of a universal duration range. The North Spore booklet’s chestnut panel omits the cold step found on its current product page; obtain clarification for the supplied block rather than interpreting that omission as an experiment. Spore Genetics also distinguishes its home temperature band from a cited research treatment. The source study behind that supplier’s research summary has not been traced here.

## Keep humidity stages and products distinct

<a id="ns-pins"></a>
North Spore lists 98–100% RH for chestnut primordia.[^ns-booklet]

<a id="ns-fruit"></a>
North Spore lists 88–95% RH for chestnut fruitbody development.[^ns-booklet]

Compare these with the owning [Field & Forest humidity claim](../procedures/establish-chestnut-mushroom-cultivated-pholiota.md#ff-rh). They do not describe one interchangeable room program. Strain, bag opening, air movement and measurement location could matter, but the difference is unresolved; those explanations are hypotheses, not demonstrated reconciliation.

SporeBuddies’ general cracking article is not a Pholiota-specific threshold trial. Its cross-species claim does not establish a universal diagnostic floor for this crop.[^sporebuddies] Check measured conditions, specimen development and supplier instructions rather than diagnosing a cause from one number.

## Production routes still to complete

<a id="production"></a>
<a id="lou-sterilization"></a>
Lou et al. report 90 minutes at 121°C for their cultivation materials.[^lou-2025]

The paper’s pH screening uses plate media, and its cultivation section compares agricultural-residue formulations. Neither establishes the pH or process for an arbitrary household bag. Its laboratory sterilizer setting is not a verified heat-penetration endpoint for a larger home load.[^lou-2025]

The [Spore Genetics source](../sources/chestnut-mushroom-cultivated-pholiota-research.md) describes its own supplemented-substrate method. The listed ingredients, addition basis, load, inoculum and equipment need to remain together. Obtain a complete matched protocol before preparing substrate; do not substitute the Lou study for missing validation.

For outdoors, Field & Forest’s dedicated log guide is a distinct drill-and-fill route.[^ff-logs] North Spore describes partial burial after colonization.[^ns-spotlight] Do not infer that every log species, inoculation pattern, climate and burial treatment was tested together. Next work is to inspect the exact log diagram/tool dimensions, authenticate spawn and wood, and develop moisture and harvest handling for a stated locality. No comparative timber yield is established here.

For harvest, Out-Grow describes a later veil stage than North Spore’s before-break cue; their reset instructions also differ.[^outgrow][^ns-spotlight] Do not merge those cues or soaking durations. Use the selected block’s [harvest task](../procedures/harvest-chestnut-mushroom-cultivated-pholiota.md) and retain unresolved alternatives in the [source notes](../sources/chestnut-mushroom-cultivated-pholiota-research.md).


[^ns-block]: [North Spore — Organic Chestnut Fruiting Block, product instructions; undated](https://northspore.com/collections/chestnut/products/grow-your-own-chestnut-mushrooms).
[^hoplite]: [Hoplite Farm — Chestnut, REF. HF-007; undated](https://hoplitefarm.com/library/chestnut).
[^sg-chestnut]: [Spore Genetics — How to Cultivate Chestnut Mushrooms at Home; undated](https://sporegenetics.com/how-to-cultivate-chestnut-mushrooms-at-home/).
[^ns-booklet]: [North Spore — Fruiting block instruction booklet, printed p.12; undated](https://cdn.shopify.com/s/files/1/2418/8179/files/FruitingBlockBookletUpdated.pdf?v=1675891153).
[^lou-2025]: [Lou et al. — The Domestication and Cultivation of Pholiota adiposa and Its High-Temperature Adaptability: Enhancing the Utilization of Agricultural Residues and Grain Nutrition in Northeast China; Foods 14(10):1779, 16 May 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12111476/).
[^sporebuddies]: [SporeBuddies, admin — Why mushrooms crack caps: causes and how to fix it, 5 July 2026](https://sporebuddies.com/why-mushrooms-crack-caps-causes-and-how-to-fix-it/).
[^ff-logs]: [Field & Forest Products — How to Grow Chestnut Mushrooms on Logs; undated](https://fieldforest.net/how-to-grow-chestnut-mushrooms-on-logs/).
[^ns-spotlight]: [North Spore — Chestnut Mushrooms: How to Identify, Grow & Cook Them; updated 13 October 2026](https://northspore.com/blogs/the-black-trumpet/species-spotlight-chestnut).
[^outgrow]: [Out-Grow — How to Grow Chestnut Mushrooms (Pholiota adiposa); undated](https://www.out-grow.com/pages/how-to-grow-chestnut-mushrooms-pholiota-adiposa).
