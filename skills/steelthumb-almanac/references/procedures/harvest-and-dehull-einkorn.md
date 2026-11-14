---
type: Procedure
title: Harvest and dehull einkorn
description: Field maturity cues and processing boundary, with household and storage gaps.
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
- id: rmsa-heritage2022
  title: 'Lee-Ann Hill and colleagues — Rocky Mountain Heritage Grain Trials: Heritage Grain Guidebook,
    September 2022'
  resource: https://projects.sare.org/media/pdf/g/r/a/grainGUIDEbook-webfinal.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: maturity
    kind: recommendation
    statement: LTZ places combine harvest at full maturity with sufficiently brittle awns.
    applicability:
      conditions: LTZ Augustenberg field guidance, Baden-Württemberg, undated page inspected 2026-09-28;
        named cultivar and local season need confirmation. Not a home-container or soilless trial.
    evidence:
    - source_id: ltz-einkorn
      relation: supports
      locator: Ernte
  - id: loss
    kind: descriptive
    statement: Delayed threshing can increase losses as the ear axis becomes brittle.
    applicability:
      conditions: LTZ Augustenberg field guidance, Baden-Württemberg, undated page inspected 2026-09-28;
        named cultivar and local season need confirmation. Not a home-container or soilless trial.
    evidence:
    - source_id: ltz-einkorn
      relation: supports
      locator: Ernte
  - id: dehull
    kind: recommendation
    statement: Clean and dehull the harvested einkorn before processing.
    applicability:
      conditions: LTZ Augustenberg field guidance, Baden-Württemberg, undated page inspected 2026-09-28;
        named cultivar and local season need confirmation. Not a home-container or soilless trial.
    evidence:
    - source_id: ltz-einkorn
      relation: supports
      locator: Verwertung
  - id: awn-blockage
    kind: descriptive
    statement: Cultivari explains that tough einkorn awns can interlock and obstruct the combine before
      they become sufficiently brittle.
    applicability:
      conditions: Cultivari/Darzau breeder account, Germany, undated page inspected 2026-09-28. Describes
        einkorn diversity and regional organic field experience; not a guarantee for an unidentified seed
        lot.
    evidence:
    - source_id: cultivari-einkorn
      relation: supports
      locator: Anbauhinweise zum Einkorn, harvest paragraph beginning Und weil die Grannen
  - id: siyez-processing
    kind: descriptive
    statement: Slow Food’s bulgur account describes hot-water treatment, cooling and sun drying, followed
      by repeated milling to clean and crush the grain and a further drying stage.
    applicability:
      conditions: Slow Food’s Kastamonu province Presidium account, Turkey, undated page inspected 2026-09-28.
        Regional food tradition, not a universal einkorn recipe or verified household storage protocol.
    evidence:
    - source_id: slowfood-siyez
      relation: supports
      locator: Production-process paragraphs before and after Salim Kabaca’s quoted description
  - id: siyez-hull-condition
    kind: descriptive
    statement: The specification starts traditional Siyez bulgur production by placing cleaned, still-hulled
      wheat in cold water and boiling it.
    applicability:
      conditions: Kastamonu Siyez Bulgur specification no. 413, Turkey, original document inspected 2026-09-28.
        Describes this regional product’s method, not all bulgur or a validated home food-storage protocol.
    evidence:
    - source_id: turkpatent-siyez413
      relation: supports
      locator: 'PDF page 4, Üretim Metodu: Geleneksel Yöntem, first paragraph'
  - id: siyez-milling-separation
    kind: descriptive
    statement: Its milling sequence removes hulls first, then aims to split kernels lengthwise; sieving
      separates smaller pieces and unbroken kernels return for further milling.
    applicability:
      conditions: Kastamonu Siyez Bulgur specification no. 413, Turkey, original document inspected 2026-09-28.
        Describes this regional product’s method, not all bulgur or a validated home food-storage protocol.
    evidence:
    - source_id: turkpatent-siyez413
      relation: supports
      locator: PDF page 3, opening milling-process paragraph
  - id: colorado-harvest
    kind: descriptive
    statement: The Colorado spring trial was harvested on August 12, 2021, using a Hege plot combine.
    applicability:
      conditions: Southwestern Colorado Research Center, Yellow Jacket, spring variety trial, 2021; included
        entries labeled Einkorn and Black Einkorn. Certified-organic field, randomized complete block
        design. Documented trial practice, not an optimized planting recommendation.
    evidence:
    - source_id: rmsa-heritage2022
      relation: supports
      locator: Printed page 42, Spring 2021
  relations:
  - predicate: applies_to
    target: /crops/einkorn.md
---

# Harvest and dehull einkorn

## Purpose and prerequisites

Collect mature einkorn for food processing. Arrange harvesting, cleaning, dehulling and grain-quality assessment before the crop reaches harvest. This initial source supports field decisions; it does not provide a complete hand-harvest or storage method.

## Supported decisions

<a id="maturity"></a>
LTZ places combine harvest at full maturity with sufficiently brittle awns.[^ltz-einkorn]

<a id="loss"></a>
Delayed threshing can increase losses as the ear axis becomes brittle.[^ltz-einkorn]

<a id="dehull"></a>
Clean and dehull the harvested einkorn before processing.[^ltz-einkorn]

## Interpret the harvest cue

<a id="awn-blockage"></a>
Cultivari explains that tough einkorn awns can interlock and obstruct the combine before they become sufficiently brittle.[^cultivari-einkorn]

Use this explanation alongside the [maturity cue](#maturity) and [delayed-harvest loss](#loss), not as permission to delay indefinitely. Confirm the cultivar’s [hull behavior](../crops/einkorn.md#hull-variation); the cleaning/dehulling route here applies to material retaining its hulls. No numerical combine setting or grain-moisture threshold is established by this addition.

## Kastamonu bulgur-processing context

<a id="siyez-processing"></a>
Slow Food’s bulgur account describes hot-water treatment, cooling and sun drying, followed by repeated milling to clean and crush the grain and a further drying stage.[^slowfood-siyez]

This documentary sequence is not an executable home drying or storage procedure. The English account’s term “husked” does not unambiguously establish hull condition at the initial water treatment. The [original specification below](#siyez-hull-condition) supplies an explicit hulled starting condition for its own route. Water ratios, drying endpoint, moisture measurement and storage acceptance remain unresolved; no processing duration is adopted here. See [the regional food use](../crops/einkorn.md#siyez-pilaf).

## Siyez specification: hull condition and milling

<a id="siyez-hull-condition"></a>
The specification starts traditional Siyez bulgur production by placing cleaned, still-hulled wheat in cold water and boiling it.[^turkpatent-siyez413]

<a id="siyez-milling-separation"></a>
Its milling sequence removes hulls first, then aims to split kernels lengthwise; sieving separates smaller pieces and unbroken kernels return for further milling.[^turkpatent-siyez413]

This resolves the starting hull condition for the specification’s route. It does not prove that every producer follows an identical sequence or reconcile all differences with Slow Food’s summary. The specification’s described drying durations lack a measured moisture endpoint here; they are not adopted as storage-readiness criteria. A household adaptation still needs water ratio, equipment settings, controlled cooling/drying and quality checks.

## Colorado trial harvest

<a id="colorado-harvest"></a>
The Colorado spring trial was harvested on August 12, 2021, using a Hege plot combine.[^rmsa-heritage2022]

A trial harvest date does not establish grain moisture, food acceptance or a household harvest method. This report passage supplies no einkorn dehuller settings or storage protocol. See the [trial context and failures](establish-food-einkorn.md#colorado-spring).

## Processing and follow-up

The maturity cue does not establish measured moisture or storage readiness. Resolve machinery settings for the actual equipment and cultivar, then inspect the output for losses, unremoved hulls and damaged kernels. Record adjustments and subsequent results separately.

Hand tools, drying conditions, moisture measurement/calibration, storage targets and food-quality acceptance remain unresolved. Do not infer food acceptance from appearance or successful hull removal. No household dehuller setting is inherited from emmer or spelt.

[Crop](../crops/einkorn.md) · [Establishment](establish-food-einkorn.md) · [Sources](../sources/einkorn-research.md).


[^ltz-einkorn]: [LTZ Augustenberg — Einkorn](https://ltz.landwirtschaft-bw.de/,Lde/Startseite/Kulturpflanzen/Einkorn).

[^cultivari-einkorn]: [Cultivari / Getreidezüchtungsforschung Darzau — Einkorn: ein Korn vom Feinsten](https://www.cultivari.de/projekte/einkorn/einkornzuechtung).

[^slowfood-siyez]: [Slow Food Foundation — Siyez Wheat Bulgur, Kastamonu Presidium](https://www.fondazioneslowfood.com/en/slow-food-presidia/siyez-wheat-bulgur/).

[^turkpatent-siyez413]: [Türk Patent ve Marka Kurumu — Kastamonu Siyez Bulguru, specification no. 413, registered 11 February 2019](https://ci.turkpatent.gov.tr/Files/GeographicalSigns/117e52f4-3c92-4e4f-a8a0-2498cea7cdbf.pdf).

[^rmsa-heritage2022]: [Lee-Ann Hill and colleagues — Rocky Mountain Heritage Grain Trials: Heritage Grain Guidebook, September 2022](https://projects.sare.org/media/pdf/g/r/a/grainGUIDEbook-webfinal.pdf).
