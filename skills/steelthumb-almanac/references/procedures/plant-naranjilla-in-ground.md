---
type: Procedure
title: Plant naranjilla in ground and check establishment
description: A field-transplanting task with explicit material, climate, nutrient and drainage prerequisites.
status: draft
sources:
- id: iniap-establishment
  title: Pablo Viteri, Juan León, Wilson Vásquez, Jorge Revelo, Manuel Posso and Milton Hinojosa — chapter
    4, Manual del cultivo ecológico de la naranjilla, INIAP Manual Técnico 77, first edition 2010
  resource: https://repositorio.iniap.gob.ec/bitstreams/031aa62d-0df7-4d3e-bff0-a6330b743a1e/download
- id: entresemillas-lulo-blog
  title: EntreSemillas — Cómo sembrar semillas de lulo o naranjilla paso a paso; 1 March 2026
  resource: https://entresemillas.com/blog/como-sembrar-semillas-de-lulo-o-naranjilla-paso-a-paso/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: hole
    kind: recommendation
    statement: INIAP describes a planting hole measuring 30 cm in each of its three dimensions.
    applicability:
      conditions: 2010 Ecuadorian field transplanting method; a source layout, not a hole size for every
        nursery root ball.
    evidence:
    - source_id: iniap-establishment
      relation: supports
      locator: Hoyado y fertilización, printed p. 51 / PDF p. 23
    quantity:
      property: source_cubic_planting_hole_side
      unit: cm
      value: 30
      basis: Width, length and depth of the source hole; do not confuse with final collar burial.
  - id: remove-bag
    kind: recommendation
    statement: INIAP removes the nursery bag before placing the plant in the hole.
    applicability:
      conditions: 2010 Ecuadorian field method for nursery plants in removable bags.
    evidence:
    - source_id: iniap-establishment
      relation: supports
      locator: Plantación, printed p. 51 / PDF p. 23
  - id: firm
    kind: recommendation
    statement: INIAP firms the returned soil by hand around the roots to avoid air spaces.
    applicability:
      conditions: 2010 Ecuadorian field transplanting method.
    evidence:
    - source_id: iniap-establishment
      relation: supports
      locator: Plantación, printed p. 51 / PDF p. 23
  - id: water
    kind: recommendation
    statement: EntreSemillas recommends regular watering that keeps lulo soil moist without waterlogging.
    applicability:
      conditions: Supplier general lulo care guidance; no universal water volume, interval or moisture-sensor
        threshold.
    evidence:
    - source_id: entresemillas-lulo-blog
      relation: supports
      locator: Riego
  relations:
  - predicate: applies_to
    target: /crops/naranjilla.md
---

# Plant naranjilla in ground and check establishment

Use for identified, healthy nursery [naranjilla / lulo](../crops/naranjilla.md) in an already cultivated, suitable garden or field site. The physical planting method comes from INIAP's Ecuadorian manual; the moisture goal is supplier guidance. Combining them is an editorial adaptation, not a trial. This task ends with a planted, supported, monitored transplant; it does not promise fruiting or establish every site's suitability.

## Resolve prerequisites before digging

- Retain species/selection, seed versus cutting origin, and rootstock/scion identity if grafted. Use the [material-specific field layout](../guides/naranjilla-material-and-establishment.md#layout-factors), not a single spacing for all material.
- Complete the [nursery and acclimation transition](pot-on-naranjilla-seedlings.md). Check its outdoor eligibility against actual local conditions; a warm afternoon does not establish a suitable season.
- Select a draining site with appropriate local shelter and exposure. The manual favors [rainy-period, cloudy-day planting](../guides/naranjilla-material-and-establishment.md#planting-weather), which does not permit planting into saturated ground.
- Obtain a [soil-informed nutrient and amendment plan](../guides/naranjilla-nutrition-decisions.md) applicable to this material and soil. Know whether any input belongs in the planting operation, its placement and its current product directions. An unreviewed historical dose is not a substitute; a plan can specify that no planting-time input is needed.
- Have water, planting tools and the selected [plant support](support-naranjilla.md) available. Do not begin a planting that cannot be maintained afterward.

These are task inputs, not claims that a universal soil, climate or feed recipe has been established. If a prerequisite is unresolved, keep the plant in suitable nursery care while obtaining it.

## Prepare the position and transfer the plant

<a id="hole"></a>
INIAP describes a planting hole measuring 30 cm in each of its three dimensions.[^iniap-establishment]

Mark the layout and open the hole. Compare it with the actual root mass before removing the container. If the roots cannot fit without folding or compression, obtain an appropriate adjustment rather than forcing the plant into the source dimensions; this root-fit check is editorial. Prepare soil and any amendments according to the site plan. The manual's separate historical nematicide prescription is not part of this procedure.

<a id="remove-bag"></a>
INIAP removes the nursery bag before placing the plant in the hole.[^iniap-establishment]

<a id="firm"></a>
INIAP firms the returned soil by hand around the roots to avoid air spaces.[^iniap-establishment]

Support the root mass while removing the bag or pot, lower the plant into position and return soil around it. For pots, removal without tearing the roots is an editorial adaptation of the bag method. Follow the owning [collar-position instruction](../guides/naranjilla-material-and-establishment.md#collar). Do not interpret hole depth as permission to bury the stem deeply; for a grafted plant, retain the [graft and earthing-up distinction](../guides/naranjilla-maintenance-decisions.md#grafted).

Install the selected support during planting using its procedure. Check that the plant is held without a tight stem tie or damaged branch.

## Water and inspect establishment

<a id="water"></a>
EntreSemillas recommends regular watering that keeps lulo soil moist without waterlogging.[^entresemillas-lulo-blog]

Inspect the nursery root mass and adjacent soil, then water gently as needed to leave both moist and draining. This root-ball/soil check is an editorial implementation of the moisture goal. Do not add water to an already saturated position merely to complete a calendar task. If water ponds or drainage fails, investigate the site before routine irrigation continues.

Recheck moisture and plant condition as weather changes. No fixed litres-per-plant or days-between-waterings is supplied: root-ball medium, soil, rain, plant size and exposure must inform a local schedule. If wilting occurs, distinguish a drying root ball from wet soil, visible injury or a loose support before changing irrigation. Persistent wilting in wet ground, collar damage or unexplained decline needs diagnosis; extra water is not a diagnosis.

After watering or rain, check collar position, soil settlement and support stability. Avoid heaping soil onto a buried graft as a repair for leaning. Record the planting date, material, layout, nutrient inputs, deviations and subsequent growth. These are proposed observations, not supplied outcomes.

## Completion and ongoing work

The task is complete when the container is removed, roots fit the planting position, the collar and graft are appropriately positioned, support is secure, moisture/drainage have been checked and follow-up shows continued growth without unresolved decline. An elapsed day count alone does not establish success.

Continue the [maintenance checks](../guides/naranjilla-maintenance-decisions.md), [nutrient investigation](../guides/naranjilla-nutrition-decisions.md) and [market-stage harvest task](harvest-naranjilla.md) when relevant. Full pruning, local disease management, reproductive suitability and irrigation calibration remain further work. Neither protected nursery culture nor this field method establishes a greenhouse, container or hydro/aqua/aeroponic fruit-production route.

[INIAP source audit](../sources/naranjilla-establishment-research.md) · [Supplier source audit](../sources/naranjilla-seed-research.md).


[^iniap-establishment]: [Pablo Viteri, Juan León, Wilson Vásquez, Jorge Revelo, Manuel Posso and Milton Hinojosa — chapter 4, Manual del cultivo ecológico de la naranjilla, INIAP Manual Técnico 77, first edition 2010](https://repositorio.iniap.gob.ec/bitstreams/031aa62d-0df7-4d3e-bff0-a6330b743a1e/download).
[^entresemillas-lulo-blog]: [EntreSemillas — Cómo sembrar semillas de lulo o naranjilla paso a paso; 1 March 2026](https://entresemillas.com/blog/como-sembrar-semillas-de-lulo-o-naranjilla-paso-a-paso/).
