---
type: Crop
title: Einkorn for food grain
description: Hulled wheat with an initial German field-production branch.
status: draft
sources:
- id: ltz-einkorn
  title: LTZ Augustenberg — Einkorn
  resource: https://ltz.landwirtschaft-bw.de/,Lde/Startseite/Kulturpflanzen/Einkorn
- id: cultivari-einkorn
  title: 'Cultivari / Getreidezüchtungsforschung Darzau — Einkorn: ein Korn vom Feinsten'
  resource: https://www.cultivari.de/projekte/einkorn/einkornzuechtung
- id: slowfood-siyez
  title: Slow Food Foundation — Siyez Wheat Bulgur, Kastamonu Presidium
  resource: https://www.fondazioneslowfood.com/en/slow-food-presidia/siyez-wheat-bulgur/
- id: turkpatent-siyez413
  title: Türk Patent ve Marka Kurumu — Kastamonu Siyez Bulguru, specification no. 413, registered 11 February
    2019
  resource: https://ci.turkpatent.gov.tr/Files/GeographicalSigns/117e52f4-3c92-4e4f-a8a0-2498cea7cdbf.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: LTZ identifies einkorn as Triticum monococcum, a hulled cereal.
    applicability:
      conditions: LTZ Augustenberg field guidance, Baden-Württemberg, undated page inspected 2026-09-28;
        named cultivar and local season need confirmation. Not a home-container or soilless trial.
    evidence:
    - source_id: ltz-einkorn
      relation: supports
      locator: Subtitle; Allgemein
  - id: food
    kind: descriptive
    statement: LTZ lists flour, bread, pastries, pasta and beer as einkorn uses.
    applicability:
      conditions: LTZ Augustenberg field guidance, Baden-Württemberg, undated page inspected 2026-09-28;
        named cultivar and local season need confirmation. Not a home-container or soilless trial.
    evidence:
    - source_id: ltz-einkorn
      relation: supports
      locator: Verwertung
  - id: hull-variation
    kind: descriptive
    statement: Cultivari describes einkorn forms whose hulls detach during threshing, alongside forms
      harvested with hulls attached.
    applicability:
      conditions: Cultivari/Darzau breeder account, Germany, undated page inspected 2026-09-28. Describes
        einkorn diversity and regional organic field experience; not a guarantee for an unidentified seed
        lot.
    evidence:
    - source_id: cultivari-einkorn
      relation: supports
      locator: Einkorn — mehr als nur ein Korn!, hull characteristics paragraph
  - id: siyez
    kind: descriptive
    statement: Slow Food identifies the Kastamonu wheat used for Siyez bulgur as Triticum monococcum,
      or einkorn.
    applicability:
      conditions: Slow Food’s Kastamonu province Presidium account, Turkey, undated page inspected 2026-09-28.
        Regional food tradition, not a universal einkorn recipe or verified household storage protocol.
    evidence:
    - source_id: slowfood-siyez
      relation: supports
      locator: Opening description
  - id: siyez-pilaf
    kind: descriptive
    statement: The account describes Siyez bulgur served as pilaf, cooked in broth with onion sautéed
      in butter or oil.
    applicability:
      conditions: Slow Food’s Kastamonu province Presidium account, Turkey, undated page inspected 2026-09-28.
        Regional food tradition, not a universal einkorn recipe or verified household storage protocol.
    evidence:
    - source_id: slowfood-siyez
      relation: supports
      locator: Food-use paragraph following drying description
  - id: siyez-grades
    kind: descriptive
    statement: The specification distinguishes pilaf-oriented Sinek kanadı from smaller soup pieces and
      the finest pıs fraction used for köfte or kısır.
    applicability:
      conditions: Kastamonu Siyez Bulgur specification no. 413, Turkey, original document inspected 2026-09-28.
        Describes this regional product’s method, not all bulgur or a validated home food-storage protocol.
    evidence:
    - source_id: turkpatent-siyez413
      relation: supports
      locator: PDF page 4, product-shape descriptions 2–4 above Üretim Metodu
---

# Einkorn for food grain

<a id="identity"></a>
LTZ identifies einkorn as Triticum monococcum, a hulled cereal.[^ltz-einkorn]

<a id="food"></a>
LTZ lists flour, bread, pastries, pasta and beer as einkorn uses.[^ltz-einkorn]

This profile covers mature food grain. Select named einkorn planting material and establish its seasonal habit and local suitability; labels such as ancient wheat or farro are insufficient for this decision. Other wheat profiles do not supply einkorn-specific settings.

## Match the processing route to the seed lot

<a id="hull-variation"></a>
Cultivari describes einkorn forms whose hulls detach during threshing, alongside forms harvested with hulls attached.[^cultivari-einkorn]

The initial LTZ procedures here concern hulled material. Obtain the actual cultivar’s threshing characteristics before arranging dehulling; the breeder account does not establish current availability of a suitable free-threshing cultivar.

## Kastamonu Siyez bulgur

<a id="siyez"></a>
Slow Food identifies the Kastamonu wheat used for Siyez bulgur as Triticum monococcum, or einkorn.[^slowfood-siyez]

<a id="siyez-pilaf"></a>
The account describes Siyez bulgur served as pilaf, cooked in broth with onion sautéed in butter or oil.[^slowfood-siyez]

This names a regional food destination for the crop. [Bulgur processing](../procedures/harvest-and-dehull-einkorn.md#siyez-processing) is a separate preparation from simply milling raw cleaned grain; a complete home recipe and drying method remain to be established.

## Siyez grain fractions

<a id="siyez-grades"></a>
The specification distinguishes pilaf-oriented Sinek kanadı from smaller soup pieces and the finest pıs fraction used for köfte or kısır.[^turkpatent-siyez413]

These food-use distinctions explain why [milling and sieving](../procedures/harvest-and-dehull-einkorn.md#siyez-milling-separation) matter. No particle-size threshold or full recipe is established here.

## Quick reference

| Decision | Supported reference |
| --- | --- |
| Seed form / rate | [80–120 kg/ha hulled material](../procedures/establish-food-einkorn.md#rate); calibrate the actual seed lot |
| Depth | [Carinthian 2–4 cm reference](../procedures/establish-food-einkorn.md#austrian-depth) |
| Row layout | [16–25 cm according to hoeing equipment](../procedures/establish-food-einkorn.md#rows) |
| Seedbed / delivery | [Fine seedbed](../procedures/establish-food-einkorn.md#seedbed) and [drill blockage prevention](../procedures/establish-food-einkorn.md#delivery) |
| Seasonal habit / weeds | [Cultivar winter suitability](../procedures/establish-food-einkorn.md#seasonal-habit), [late closure](../procedures/establish-food-einkorn.md#weed-risk) and [harrowing stage](../procedures/establish-food-einkorn.md#harrow-stage) |
| Colorado spring trial | [Planting and weeding](../procedures/establish-food-einkorn.md#colorado-spring); [reported weed failures](../procedures/establish-food-einkorn.md#mountain-west-failures) retained |
| Water | [Even supply through flowering](../procedures/establish-food-einkorn.md#water); no volume established |
| Harvest cue | [Full maturity and brittle awns](../procedures/harvest-and-dehull-einkorn.md#maturity) |
| Loss risk | [Delayed harvest and brittle ear axis](../procedures/harvest-and-dehull-einkorn.md#loss) |
| Processing | [Clean and remove hulls](../procedures/harvest-and-dehull-einkorn.md#dehull) |
| Unresolved | Locally applicable calendar, complete care, home tools, measured drying and storage |

[Establish einkorn](../procedures/establish-food-einkorn.md) · [Harvest and dehull](../procedures/harvest-and-dehull-einkorn.md) · [Sources](../sources/einkorn-research.md).

Regional cultivars, cultural preparations, greenhouse and container production, microgreens and hydroponic/aquaponic/aeroponic systems need separate evidence. This first field reference is incomplete and does not establish global coverage.


[^ltz-einkorn]: [LTZ Augustenberg — Einkorn](https://ltz.landwirtschaft-bw.de/,Lde/Startseite/Kulturpflanzen/Einkorn).

[^cultivari-einkorn]: [Cultivari / Getreidezüchtungsforschung Darzau — Einkorn: ein Korn vom Feinsten](https://www.cultivari.de/projekte/einkorn/einkornzuechtung).

[^slowfood-siyez]: [Slow Food Foundation — Siyez Wheat Bulgur, Kastamonu Presidium](https://www.fondazioneslowfood.com/en/slow-food-presidia/siyez-wheat-bulgur/).

[^turkpatent-siyez413]: [Türk Patent ve Marka Kurumu — Kastamonu Siyez Bulguru, specification no. 413, registered 11 February 2019](https://ci.turkpatent.gov.tr/Files/GeographicalSigns/117e52f4-3c92-4e4f-a8a0-2498cea7cdbf.pdf).
