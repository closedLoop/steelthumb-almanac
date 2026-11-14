---
type: Crop
title: Spelt for food grain
description: Hulled wheat with initial NSW field establishment and harvest guidance.
status: draft
sources:
- id: psu-spelt
  title: 'Penn State Plant Science — Ancient Grains: Spelt'
  resource: https://plantscience.psu.edu/research/projects/grains/heritage-grains/spelt
- id: slowfood-grunkern
  title: Slow Food Deutschland — Fränkischer Grünkern aus der Sorte Bauländer Spelz
  resource: https://www.slowfood.de/was-wir-tun/arche_des_geschmacks/die_arche_passagiere/fraenkischergruenkern/arche_web_fraenkischer-gruenkern_2018.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Spelt is a hulled, hexaploid wheat.
    applicability:
      conditions: Food-grain crop identity; spring and winter types require separate seasonal choices.
    evidence:
    - source_id: psu-spelt
      relation: supports
      locator: Opening paragraph
  - id: food
    kind: descriptive
    statement: Dehulled spelt can be milled into white or whole-grain flour for baking.
    applicability:
      conditions: Food-use description, not a recipe or nutritional comparison.
    evidence:
    - source_id: psu-spelt
      relation: supports
      locator: Opening paragraph
  - id: grunkern-purpose
    kind: descriptive
    statement: Slow Food describes Fränkischer Grünkern as Bauländer Spelz harvested at dough stage and
      traditionally dried over beechwood fire.
    applicability:
      conditions: Slow Food Deutschland’s regional Ark of Taste profile of Fränkischer Grünkern; cultural/product
        description for Bauländer Spelz, not a generic spelt production protocol or legal-name assessment.
    evidence:
    - source_id: slowfood-grunkern
      relation: supports
      locator: PDF page 1 — Beschreibung des Passagiers
  - id: grunkern-forms
    kind: descriptive
    statement: The profile describes retaining the hull during storage, removing it in a separate milling
      operation, and offering whole kernels, cracked grain, semolina and flour.
    applicability:
      conditions: Slow Food Deutschland’s regional Ark of Taste profile of Fränkischer Grünkern; cultural/product
        description for Bauländer Spelz, not a generic spelt production protocol or legal-name assessment.
    evidence:
    - source_id: slowfood-grunkern
      relation: supports
      locator: PDF page 1 — storage and product forms paragraph
  - id: grunkern-food
    kind: descriptive
    statement: The profile identifies soup additions and patties as traditional uses, with dumplings,
      stews and salads among later uses.
    applicability:
      conditions: Slow Food Deutschland’s regional Ark of Taste profile of Fränkischer Grünkern; cultural/product
        description for Bauländer Spelz, not a generic spelt production protocol or legal-name assessment.
    evidence:
    - source_id: slowfood-grunkern
      relation: supports
      locator: PDF page 1 — traditional and modern culinary uses
---

# Spelt for food grain

<a id="identity"></a>
Spelt is a hulled, hexaploid wheat.[^psu-spelt]

<a id="food"></a>
Dehulled spelt can be milled into white or whole-grain flour for baking.[^psu-spelt]

Choose named planting stock with a documented local season and hull condition. The production procedures concern mature food grain; the Grünkern section below introduces a separate immature-grain purpose. Forage and microgreens remain outside these routes. Do not inherit a free-threshing bread-wheat workflow without checking equipment and processing requirements.

## Quick reference

| Decision | Initial guidance |
| --- | --- |
| Establishment | [Weed-free seedbed](../procedures/establish-food-spelt.md#weeds) and [soil-specific depth](../procedures/establish-food-spelt.md#depth) |
| Western Sweden | [September sowing and source mass-rate reference](../procedures/establish-food-spelt.md#sweden-season); hull basis remains unspecified |
| Vermont trial | [Live-seed rate and leaf scouting](../procedures/establish-food-spelt.md#vermont-rate), documented winter-spelt methods rather than an optimum |
| Sowing equipment | [Check tubes for hulled-seed blockages](../procedures/establish-food-spelt.md#blockages) |
| Crop health | [Avoid continuous cereals](../procedures/establish-food-spelt.md#rotation); local diagnosis and inputs unresolved |
| Harvest | [Moisture reference](../procedures/harvest-and-process-spelt.md#moisture) and [trial machine run](../procedures/harvest-and-process-spelt.md#trial) |
| Food processing | [Dehulling before milling](../procedures/harvest-and-process-spelt.md#dehull); [hull removal, aspiration and separation](../procedures/harvest-and-process-spelt.md#dehull-stages) need distinct operations |
| Remaining decisions | Local cultivar/calendar, seed rate, water/nutrients, hand harvest, dehuller operation and storage method |

[Establishment](../procedures/establish-food-spelt.md) · [Harvest and processing](../procedures/harvest-and-process-spelt.md) · [Sources](../sources/spelt-research.md).

## Immature-grain food tradition: Grünkern

<a id="grunkern-purpose"></a>
Slow Food describes Fränkischer Grünkern as Bauländer Spelz harvested at dough stage and traditionally dried over beechwood fire.[^slowfood-grunkern]

<a id="grunkern-forms"></a>
The profile describes retaining the hull during storage, removing it in a separate milling operation, and offering whole kernels, cracked grain, semolina and flour.[^slowfood-grunkern]

<a id="grunkern-food"></a>
The profile identifies soup additions and patties as traditional uses, with dumplings, stews and salads among later uses.[^slowfood-grunkern]

This is a different harvest purpose from the mature milling-grain procedures linked above. Plan the processing route before choosing an immature harvest; the mature-grain moisture reference is not its harvest cue. A home method still needs supported cutting/readiness checks, drying equipment and endpoint, dehulling and cooking instructions. No smoke-drying temperature, shelf life or food-safety guarantee is inferred from this cultural description.

Broader European food traditions, complete North American and other regional production, spring types, greenhouse/container and hydroponic/aquaponic/aeroponic routes still need research. This is a partial field reference, not global crop completion.


[^psu-spelt]: [Penn State Plant Science — Ancient Grains: Spelt](https://plantscience.psu.edu/research/projects/grains/heritage-grains/spelt).

[^slowfood-grunkern]: [Slow Food Deutschland — Fränkischer Grünkern aus der Sorte Bauländer Spelz](https://www.slowfood.de/was-wir-tun/arche_des_geschmacks/die_arche_passagiere/fraenkischergruenkern/arche_web_fraenkischer-gruenkern_2018.pdf).
