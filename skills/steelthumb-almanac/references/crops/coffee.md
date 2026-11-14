---
type: Crop
title: Coffee
description: Species-aware coffee navigation with Florida landscape and UK protected arabica care.
status: draft
sources:
- id: uf-coffee
  title: Balerdi, Crane and Joyner — Coffee Growing in the Florida Home Landscape, UF/IFAS
  resource: https://ask.ifas.ufl.edu/publication/HS306
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Arabica is Coffea arabica; robusta is C. canephora.
    applicability:
      conditions: Florida home-landscape guidance; retain species and cultivar identity.
    evidence:
    - source_id: uf-coffee
      relation: supports
      locator: Scientific Name; Common Names
  - id: pollination
    kind: descriptive
    statement: Arabica is self-fertile; robusta requires cross-pollination.
    applicability:
      conditions: Florida home-landscape guidance; retain species and cultivar identity.
    evidence:
    - source_id: uf-coffee
      relation: supports
      locator: Pollination
  - id: fruit
    kind: descriptive
    statement: Coffee cherries contain the seeds used as beans; some cultivars ripen yellow.
    applicability:
      conditions: Florida home-landscape guidance; retain species and cultivar identity.
    evidence:
    - source_id: uf-coffee
      relation: supports
      locator: Fruit and Seeds
---

# Coffee

<a id="identity"></a>
Arabica is Coffea arabica; robusta is C. canephora.[^uf-coffee]

<a id="pollination"></a>
Arabica is self-fertile; robusta requires cross-pollination.[^uf-coffee]

<a id="fruit"></a>
Coffee cherries contain the seeds used as beans; some cultivars ripen yellow.[^uf-coffee]

Start with a reliably labeled nursery plant. Record species, cultivar if known, propagation source and intended product. A plant labeled only “coffee” leaves important fruit-set decisions unresolved. For robusta, obtain a supplier-confirmed compatible pollen source; the species distinction alone does not specify a planting ratio or establish compatibility between two purchased plants.

## Quick reference

| Decision | Supported task or next input |
| --- | --- |
| Starting material | [Inspect nursery stock](../procedures/establish-coffee-florida.md#stock); cultivar remains a supplier input |
| Ground | [Florida establishment](../procedures/establish-coffee-florida.md); obtain local spacing and nutrient plan |
| Protected pot | [UK arabica care](../procedures/care-for-arabica-under-glass.md); mature container geometry unresolved |
| Medium and water | [Protected medium](../procedures/care-for-arabica-under-glass.md#medium) and [seasonal watering](../procedures/care-for-arabica-under-glass.md#water) |
| Nutrition | [RHS feeding frequency](../procedures/care-for-arabica-under-glass.md#feed); concentration comes from the actual product |
| Harvest | [Select ripe cherries and pick](../procedures/pick-coffee-cherries.md#pick); confirm cultivar color |
| Failure check | [Ground decline](../procedures/establish-coffee-florida.md#investigate) or [protected decline](../procedures/care-for-arabica-under-glass.md#investigate) |
| Finished food | Processing, drying, hulling and roasting need a separate measured procedure |

This is a partial cultivation collection. Named cultivars, productive pruning, seed/cutting propagation, robusta pollination layout, local flowering management, bag geometry and soilless production need further evidence. Regional African, Asian and American production traditions are not represented by two horticultural sources. No yield, harvest date, caffeine amount or finished-bean shelf life is promised. [Source audit](../sources/coffee-research.md).


[^uf-coffee]: [Balerdi, Crane and Joyner — Coffee Growing in the Florida Home Landscape, UF/IFAS](https://ask.ifas.ufl.edu/publication/HS306).

## Hawaiian harvest and processing research

[Select cherries for wet processing](../procedures/collect-coffee-cherries-hawaii.md) adds yellow-fruit readiness and prompt transfer. [Check moisture measurements](../procedures/check-coffee-moisture-meter.md) distinguishes repeatability from calibration. [Processing decisions](../guides/coffee-wet-processing-decisions.md) and [source audit](../sources/hawaii-coffee-research.md) retain the missing endpoints and source differences.
