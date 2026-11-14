---
type: Crop
title: Smooth loofah for food
description: Immature-fruit Luffa aegyptiaca, separately scoped from ridge gourd and fiber production.
status: draft
sources:
- id: nparks-smooth-loofah
  title: NParks GardeningSG — Smooth Loofah, July 20, 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/smooth-loofah/
- id: rutgers-luffa
  title: Albert Ayeni and colleagues — Sponge Gourds or Luffas, Rutgers FS1111, October 2009
  resource: https://njaes.rutgers.edu/pubs/download.php?strPubID=FS1111
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: NParks identifies smooth loofah as Luffa aegyptiaca.
    applicability:
      conditions: Smooth loofah profile; Rutgers synonym wording separately cited in the body.
    evidence:
    - source_id: nparks-smooth-loofah
      relation: supports
      locator: Scientific name
  - id: purpose
    kind: descriptive
    statement: Young smooth-loofah fruit is used as food; mature fruit has fibrous flesh used as a sponge.
    applicability:
      conditions: Separate food and fiber purposes, not a craft-processing protocol.
    evidence:
    - source_id: nparks-smooth-loofah
      relation: supports
      locator: Introduction
  - id: pot
    kind: recommendation
    statement: NParks describes loamy soil at least 30 cm deep for its preferred pot branch.
    applicability:
      conditions: Singapore smooth loofah; pot width, plant count and full nutrient plan unspecified.
    evidence:
    - source_id: nparks-smooth-loofah
      relation: supports
      locator: Sun and soil needs
    quantity:
      property: pot_depth
      unit: cm
      value: 30
      basis: Preferred container branch minimum depth, not volume.
---

# Smooth loofah for food

<a id="identity"></a>
NParks identifies smooth loofah as Luffa aegyptiaca.[^nparks-smooth-loofah]

<a id="purpose"></a>
Young smooth-loofah fruit is used as food; mature fruit has fibrous flesh used as a sponge.[^nparks-smooth-loofah]

<a id="pot"></a>
NParks describes loamy soil at least 30 cm deep for its preferred pot branch.[^nparks-smooth-loofah]

Rutgers also uses L. cylindrica for smooth luffa.[^rutgers-luffa] Keep the supplier identity and food purpose recorded. [Ridge gourd](ridge-gourd.md) is L. acutangula and has different harvest observations; smooth-fruit color advice must not be copied across species.

## Quick reference

| Decision | Owner |
| --- | --- |
| Starting material | Labeled culinary smooth-loofah seed with locally suitable season/day-length information |
| Establishment | [Shared Rutgers luffa bed route](../procedures/grow-ridge-gourd.md) |
| Care | [Shared moisture, fertility and vine support](../procedures/grow-ridge-gourd.md#water) |
| Poor fruit set | [Cultivar, season, flowers and fertility checks](../procedures/grow-ridge-gourd.md#investigate) |
| Harvest | [Immature food stage and evaluated color cue](../procedures/harvest-smooth-loofah-food.md) |
| Containers | Depth above is a partial lead; width/count, trellis loads and complete feeding need evidence |
| Greenhouse / soilless | Complete hydroponic, aquaponic and aeroponic protocols remain open |

The shared procedure keeps its existing path for reference stability; its title and applicability now explicitly include both luffa crops. This is regional draft guidance, not a cultivar trial or a universal calendar. [Sources](../sources/smooth-loofah-research.md).


[^nparks-smooth-loofah]: [NParks GardeningSG — Smooth Loofah, July 20, 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/smooth-loofah/).

[^rutgers-luffa]: [Albert Ayeni and colleagues — Sponge Gourds or Luffas, Rutgers FS1111, October 2009](https://njaes.rutgers.edu/pubs/download.php?strPubID=FS1111).
