---
type: Crop
title: Snake gourd for immature fruit
description: Culinary snake gourd with scoped Tamil Nadu and Singapore guidance.
status: draft
sources:
- id: kew-snake
  title: Royal Botanic Gardens, Kew — Trichosanthes anguina, POWO
  resource: https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:294148-1
- id: nparks-snake
  title: NParks GardeningSG — Snake Gourd, August 18, 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/snake-gourd/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: name
    kind: descriptive
    statement: Kew treats Trichosanthes anguina as a synonym of Trichosanthes cucumerina subsp. cucumerina.
    applicability:
      conditions: Current POWO treatment inspected September 28, 2026; retain supplier names.
    evidence:
    - source_id: kew-snake
      relation: supports
      locator: Taxon heading and synonym statement
  - id: pot
    kind: recommendation
    statement: NParks describes a preferred pot branch with loamy soil at least 30 cm deep.
    applicability:
      conditions: Singapore snake gourd; width, count and complete feeding plan unspecified.
    evidence:
    - source_id: nparks-snake
      relation: supports
      locator: Sun and soil needs
    quantity:
      property: pot_depth
      unit: cm
      value: 30
      basis: Preferred minimum depth, not pot volume.
---

# Snake gourd for immature fruit

<a id="name"></a>
Kew treats Trichosanthes anguina as a synonym of Trichosanthes cucumerina subsp. cucumerina.[^kew-snake]

<a id="pot"></a>
NParks describes a preferred pot branch with loamy soil at least 30 cm deep.[^nparks-snake]

This collection concerns labeled culinary planting stock, not identification of wild or ornamental vines. Keep the supplier name and cultivar with the planting record.

## Quick reference

| Decision | Owner or unresolved input |
| --- | --- |
| Establishment | [Tamil Nadu pit branch](../procedures/establish-snake-gourd-pits.md) requires local season and packet depth |
| Care and support | [Moisture, trellis and flower checks](../procedures/establish-snake-gourd-pits.md#care) |
| Harvest | [Immature fruit and stalk cut](../procedures/harvest-snake-gourd.md) |
| Containers | Depth alone does not resolve width, plant count or nutrition |
| Protected / hydro / aqua / aeroponic | Complete protocols unresearched |

[Inspected evidence and withheld settings](../sources/snake-gourd-research.md). Regional guidance does not establish suitability in every climate or named cultivar performance.


[^kew-snake]: [Royal Botanic Gardens, Kew — Trichosanthes anguina, POWO](https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:294148-1).
[^nparks-snake]: [NParks GardeningSG — Snake Gourd, August 18, 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/snake-gourd/).
