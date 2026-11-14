---
type: Guide
title: Gboma establishment decisions
description: Keep leaf and fruit layouts distinct and identify missing nursery inputs.
status: draft
sources:
- id: prota-gboma2004
  title: R. Bukenya-Ziraba and K.O. Bonsu (2004) — Solanum macrocarpon L., PROTA4U
  resource: https://prota.prota4u.org/protav8.asp?h=M4&p=Solanum+macrocarpon&t=Solanum,macrocarpon
- id: inrab-gboma-oueme2017
  title: Armel C. G. Mensah, Françoise Assogba Komlan, Hyacinthe Eke, Rémi Agbozo, D. S. Narcisse Aholoukpe
    and Issa Amoussou (2017) — Deux (2) variétés de gboma pour la Vallée de l’Ouémé; INRAB/PAIA-VO
  resource: https://agritheque.chambreagri.bj/ebooks/6-livret_gboma/download/4d546b33
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: leaf-layout
    kind: recommendation
    statement: PROTA gives 50 cm between plants and rows for transplanted leafy cultivars.
    applicability:
      conditions: Cultivated Solanum macrocarpon; PROTA 2004 tropical African account. Select leaf- or
        fruit-purpose material; not S. aethiopicum or unidentified wild plants.
    evidence:
    - source_id: prota-gboma2004
      relation: supports
      locator: Propagation and planting
    quantity:
      property: leaf_crop_spacing
      unit: cm
      value: 50
      basis: Both between-row and within-row spacing for leafy cultivars.
  - id: fruit-layout
    kind: recommendation
    statement: PROTA gives approximately 1 m between plants and rows for fruit cultivars.
    applicability:
      conditions: Cultivated Solanum macrocarpon; PROTA 2004 tropical African account. Select leaf- or
        fruit-purpose material; not S. aethiopicum or unidentified wild plants.
    evidence:
    - source_id: prota-gboma2004
      relation: supports
      locator: Propagation and planting
    quantity:
      property: fruit_crop_spacing
      unit: m
      value: 1
      basis: Approximate square spacing for fruit cultivars.
  - id: oueme-water
    kind: descriptive
    statement: In the Ouémé Valley lowlands, the leaflet ties establishment timing to receding floodwater.
    applicability:
      conditions: INRAB 2017 Ouémé Valley Benin leaflet; regional named selections, not authentication
        of a current seed lot or worldwide comparative performance.
    evidence:
    - source_id: inrab-gboma-oueme2017
      relation: supports
      locator: Printed p. 4, III Période de production, prose before calendar
---

# Gboma establishment decisions

<a id="leaf-layout"></a>
PROTA gives 50 cm between plants and rows for transplanted leafy cultivars.[^prota-gboma2004]

<a id="fruit-layout"></a>
PROTA gives approximately 1 m between plants and rows for fruit cultivars.[^prota-gboma2004]

For the [gboma crop](../crops/gboma-eggplant.md), choose the harvest purpose and named planting stock before using a layout. These are reference recommendations, not demonstrated optima for every landrace. Do not substitute the DB3 field layout from another species.

Before sowing, obtain instructions for the actual seed lot: sowing depth, nursery medium, temperature, moisture, emergence expectations, seedling readiness and hardening. Confirm local planting season, field drainage, irrigation and nutrient plan. These decisions remain unresolved here; a spacing value alone is not an establishment procedure.

If emergence fails, retain the seed lot and record storage, sowing date, covering depth and nursery conditions. Seek a germination test and applicable nursery guidance before changing several inputs. Do not infer seed death from an unspecified emergence interval.

The secondary Infonet page offers conflicting spacing branches without a consistent harvest-purpose explanation. Its thinning text refers to nightshade. Those branches are withheld rather than combined into this route. [Source audit](../sources/gboma-research.md). Established leaf-purpose plants can proceed to the [shoot-harvest task](../procedures/harvest-gboma-leafy-shoots.md).


[^prota-gboma2004]: [R. Bukenya-Ziraba and K.O. Bonsu (2004) — Solanum macrocarpon L., PROTA4U](https://prota.prota4u.org/protav8.asp?h=M4&p=Solanum+macrocarpon&t=Solanum,macrocarpon).


## Benin nursery branch

The [Benin ground-nursery task](../procedures/start-gboma-benin-nursery.md) now supplies regional sowing geometry and a distinct field layout. Select a whole applicable route; this does not revise the PROTA values above. Nursery maintenance, transplant handling and local fertility still need completion.


For field movement, compare [INRAB readiness](../procedures/start-gboma-benin-nursery.md#inrab-ready) and the separate [GBioS transplant branch](../procedures/transplant-gboma-gbios.md). Their different stages and layouts need local route selection; neither establishes a universal optimum.


## Ouémé Valley planting context

<a id="oueme-water"></a>
In the Ouémé Valley lowlands, the leaflet ties establishment timing to receding floodwater.[^inrab-gboma-oueme2017]

Use this cue with [Kpinman](../cultivars/gboma-kpinman.md) and [Gboma Côte d’Ivoire](../cultivars/gboma-cote-divoire.md) as regional orientation. Confirm the actual site is ready for cultivation; the calendar is not a substitute for checking local flood conditions. This does not establish dates for other climates or a complete flood-management method.

[^inrab-gboma-oueme2017]: [Armel C. G. Mensah, Françoise Assogba Komlan, Hyacinthe Eke, Rémi Agbozo, D. S. Narcisse Aholoukpe and Issa Amoussou (2017) — Deux (2) variétés de gboma pour la Vallée de l’Ouémé; INRAB/PAIA-VO](https://agritheque.chambreagri.bj/ebooks/6-livret_gboma/download/4d546b33).
