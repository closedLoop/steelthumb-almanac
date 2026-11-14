---
type: Guide
title: Endive in German home gardens
description: Season and seedling-stage guidance from a German seed supplier, with remaining transplant
  decisions.
status: draft
sources:
- id: bingenheimer-endive
  title: Franziska Körner, Bingenheimer Saatgut — Endivien, 21 June 2022
  resource: https://blog.bingenheimersaatgut.de/endivien-frischer-herbst-und-wintersalat
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: For a late-summer/autumn crop, sow from mid-June through late July.
    applicability:
      conditions: Bingenheimer Saatgut German-language home-garden advice for late-summer/autumn endive;
        cultivar and local weather remain inputs.
    evidence:
    - source_id: bingenheimer-endive
      relation: supports
      locator: Endivien-Salat aussäen, first bullet
  - id: leaf-stage
    kind: recommendation
    statement: Prick out seedlings after the second true leaf appears.
    applicability:
      conditions: Bingenheimer Saatgut German-language home-garden advice for late-summer/autumn endive;
        cultivar and local weather remain inputs.
    evidence:
    - source_id: bingenheimer-endive
      relation: supports
      locator: Endivien-Salat aussäen, final bullet
    quantity:
      property: pricking_out_true_leaf_count
      unit: leaf
      value: 2
      basis: Second true leaf appearance; cotyledons excluded.
  - id: planting
    kind: recommendation
    statement: Plant about four weeks after sowing, from mid-July to mid-August; avoid delaying until
      taproots are injured during moving.
    applicability:
      conditions: Bingenheimer Saatgut German-language home-garden advice for late-summer/autumn endive;
        cultivar and local weather remain inputs.
    evidence:
    - source_id: bingenheimer-endive
      relation: supports
      locator: Endivien-Salate pflanzen, first bullet
    quantity:
      property: nursery_interval
      unit: week
      value: 4
      basis: Approximate sowing-to-planting interval in this seasonal route.
  - id: watering
    kind: recommendation
    statement: Water in well after planting; in hot dry weather, shade with fleece or another light material.
    applicability:
      conditions: Bingenheimer Saatgut German-language home-garden advice for late-summer/autumn endive;
        cultivar and local weather remain inputs.
    evidence:
    - source_id: bingenheimer-endive
      relation: supports
      locator: Endivien-Salate pflanzen, final bullet
  - id: readiness
    kind: recommendation
    statement: Assess harvest readiness by a filled rosette and the variety’s typical head size.
    applicability:
      conditions: Bingenheimer Saatgut German-language home-garden advice for late-summer/autumn endive;
        cultivar and local weather remain inputs.
    evidence:
    - source_id: bingenheimer-endive
      relation: supports
      locator: Endivien-Salat ernten, second bullet
---

# Endive in German home gardens

This regional reference preserves the supplier’s summer-to-autumn calendar. It does not establish performance throughout Germany, Poland or Sweden. Match the intended head form and local season before using it.

<a id="season"></a>
For a late-summer/autumn crop, sow from mid-June through late July.[^bingenheimer-endive]

<a id="leaf-stage"></a>
Prick out seedlings after the second true leaf appears.[^bingenheimer-endive]

<a id="planting"></a>
Plant about four weeks after sowing, from mid-July to mid-August; avoid delaying until taproots are injured during moving.[^bingenheimer-endive]

<a id="watering"></a>
Water in well after planting; in hot dry weather, shade with fleece or another light material.[^bingenheimer-endive]

<a id="readiness"></a>
Assess harvest readiness by a filled rosette and the variety’s typical head size.[^bingenheimer-endive]

## Keep the alternatives visible

The [Johnny’s nursery procedure](../procedures/raise-endive-transplants.md) gives an approximate elapsed-time cue for potting on; the true-leaf cue here comes from a different source. Record both age and leaf stage rather than assuming they always coincide. This guide does not settle final planting depth or row geometry. Its source’s between-plant spacing does not explicitly name both layout axes, so no row setting is invented here.

For physical cutting, consult [harvest](../procedures/harvest-endive.md), retaining that supplier attribution. The German article’s approximate ten-week harvest statement has no explicit starting basis and is not used as a maturity count. Its cold-protection and storage passages do not supply a complete controlled winter or postharvest protocol. Medical and digestive-benefit statements are excluded. Cultivar trials, protected winter management and seedling field depth remain the next evidence needs.

[Crop hub](../crops/endive.md) · [Sources](../sources/endive-research.md).


[^bingenheimer-endive]: [Franziska Körner, Bingenheimer Saatgut — Endivien, 21 June 2022](https://blog.bingenheimersaatgut.de/endivien-frischer-herbst-und-wintersalat).
