---
type: GrowingSystem
title: Unheated greenhouses
description: General light, ventilation and monitoring requirements for a covered growing space.
status: draft
sources:
- id: lwg-greenhouse
  title: LWG Bayerische Gartenakademie — Kleingewächshäuser, Infoschrift 1151
  resource: https://www.lwg.bayern.de/gartenakademie/gartendokumente/infoschriften/091216/index.php
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: winter-sun
    kind: recommendation
    statement: Choose a sunny site that remains unshaded by buildings or evergreen trees under low winter
      sun.
    applicability:
      conditions: LWG small-greenhouse home-garden guidance; general unheated structure, not a crop-specific
        climate recipe or engineering design.
    evidence:
    - source_id: lwg-greenhouse
      relation: supports
      locator: Standort und Größe
  - id: freeze
    kind: descriptive
    statement: An unheated greenhouse can freeze during colder weather; extended frost may require an
      additional cover.
    applicability:
      conditions: LWG small-greenhouse home-garden guidance; general unheated structure, not a crop-specific
        climate recipe or engineering design.
    evidence:
    - source_id: lwg-greenhouse
      relation: supports
      locator: 'Nutzung des Gewächshauses: Kalt, temperiert oder warm'
  - id: vents
    kind: recommendation
    statement: Use roof vents where possible; if roof ventilation is unavailable, provide another ventilation
      opening opposite the door.
    applicability:
      conditions: LWG small-greenhouse home-garden guidance; general unheated structure, not a crop-specific
        climate recipe or engineering design.
    evidence:
    - source_id: lwg-greenhouse
      relation: supports
      locator: Lüftungsklappen und Türe
  - id: measure
    kind: recommendation
    statement: Use a minimum/maximum thermometer and hygrometer; a soil thermometer provides additional
      useful measurement.
    applicability:
      conditions: LWG small-greenhouse home-garden guidance; general unheated structure, not a crop-specific
        climate recipe or engineering design.
    evidence:
    - source_id: lwg-greenhouse
      relation: supports
      locator: Zubehör
---

# Unheated greenhouses

This system reference concerns a greenhouse without continuous winter heating. It describes an enclosure, not a root medium: crops may need separate soil-bed, container or water-system instructions. Crop suitability and operating settings must be established independently.

<a id="winter-sun"></a>
Choose a sunny site that remains unshaded by buildings or evergreen trees under low winter sun.[^lwg-greenhouse]

<a id="freeze"></a>
An unheated greenhouse can freeze during colder weather; extended frost may require an additional cover.[^lwg-greenhouse]

<a id="vents"></a>
Use roof vents where possible; if roof ventilation is unavailable, provide another ventilation opening opposite the door.[^lwg-greenhouse]

<a id="measure"></a>
Use a minimum/maximum thermometer and hygrometer; a soil thermometer provides additional useful measurement.[^lwg-greenhouse]

## Before assigning a crop

Editorial setup record: structure and covering material, usable bed area, vent locations, inside/outside temperature observations, relative humidity and crop/root-zone conditions. Distinguish air measurements from soil or water measurements. The presence of glazing does not establish a frost-free environment or a crop-appropriate temperature.

The source’s broad temperature and vent-area rules are not adopted as universal crop setpoints or structural sizing standards. The four claims above are limited horticultural orientation. Structure/load design, local permissions, heater sizing and electrical installation remain outside this reference; follow the actual equipment and local requirements when those tasks are undertaken.

[Mâche’s Bavarian guide](../guides/mache-bavaria.md) currently provides outdoor seasonal evidence only. Before claiming a greenhouse route, resolve sowing/transplant stage, crop density, ventilation decisions, moisture/feeding, winter protection and physical harvest for the chosen crop and site. Do not copy lettuce hydroponic solution settings into a greenhouse soil bed. No complete operating protocol, cost comparison or measured greenhouse performance is claimed.


[^lwg-greenhouse]: [LWG Bayerische Gartenakademie — Kleingewächshäuser, Infoschrift 1151](https://www.lwg.bayern.de/gartenakademie/gartendokumente/infoschriften/091216/index.php).
