---
type: Procedure
title: Care for outdoor popcorn
description: Nutrient planning, water and weed management with a stage-specific drying transition.
status: draft
sources:
- id: isu-popcorn
  title: Mark Widrlechner, Aaron Steil and Cynthia Haynes, Iowa State University — Growing and Harvesting
    Popcorn in the Home Garden (reviewed July 2024)
  resource: https://yardandgarden.extension.iastate.edu/how-to/growing-and-harvesting-popcorn-home-garden
- id: umn-popcorn
  title: University of Minnesota Extension — Growing popcorn in home gardens (date not established in
    this inspection)
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-popcorn
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: soil-test
    kind: recommendation
    statement: Use a soil test to guide fertilizer inputs before planting.
    applicability:
      conditions: US Upper Midwest outdoor popcorn for mature kernels; not fresh sweet corn, shoots or
        a container recipe.
    evidence:
    - source_id: isu-popcorn
      relation: supports
      locator: Growing, Care
  - id: water
    kind: recommendation
    statement: Iowa supplies about 1 inch of water weekly from rain and irrigation combined, stopping
      once ears are filled and fully mature.
    applicability:
      conditions: US Upper Midwest outdoor popcorn for mature kernels; not fresh sweet corn, shoots or
        a container recipe.
    evidence:
    - source_id: isu-popcorn
      relation: supports
      locator: Growing, Care
    quantity:
      property: weekly_total_water
      unit: in/week
      value: 1
      basis: Approximate combined rainfall and irrigation before full ear maturity.
  - id: weeds
    kind: recommendation
    statement: Use shallow cultivation to cut weeds without deep hoeing.
    applicability:
      conditions: US Upper Midwest outdoor popcorn for mature kernels; not fresh sweet corn, shoots or
        a container recipe.
    evidence:
    - source_id: umn-popcorn
      relation: supports
      locator: Watering and weeding, Controlling weeds
  relations:
  - predicate: applies_to
    target: /crops/popcorn.md
---

# Care for outdoor popcorn

Start with an established block and its planting record. Obtain local nitrogen and fertilizer-product instructions; the soil-test step alone is not a complete product dose. Iowa's weekly water amount is a regional starting guide, not a container timer or a reason to irrigate already saturated soil.

<a id="soil-test"></a>
Use a soil test to guide fertilizer inputs before planting.[^isu-popcorn]

<a id="water"></a>
Iowa supplies about 1 inch of water weekly from rain and irrigation combined, stopping once ears are filled and fully mature.[^isu-popcorn]

<a id="weeds"></a>
Use shallow cultivation to cut weeds without deep hoeing.[^umn-popcorn]

Editorial observation sequence: record rainfall, applied irrigation, soil moisture and growth stage. Distinguish mature ear drying from a young crop declining before grain fill. For unfilled ears, compare block layout and flowering overlap; for visibly chewed kernels or clipped silks, retain photographs and seek local pest identification. The [sweet-corn investigation](care-for-sweet-corn.md#poor-fill) is a related editorial transfer, not a popcorn-specific treatment trial.

Recheck later growth and ear filling after correcting an identified input. Refer unexplained symptoms with planting, weather and fertilizer records rather than applying an unselected pesticide. Disease diagnosis, wildlife exclusion and region-specific irrigation/nutrition remain follow-up research. [Harvest](harvest-popcorn.md) · [Crop hub](../crops/popcorn.md).


[^isu-popcorn]: [Mark Widrlechner, Aaron Steil and Cynthia Haynes, Iowa State University — Growing and Harvesting Popcorn in the Home Garden (reviewed July 2024)](https://yardandgarden.extension.iastate.edu/how-to/growing-and-harvesting-popcorn-home-garden).
[^umn-popcorn]: [University of Minnesota Extension — Growing popcorn in home gardens (date not established in this inspection)](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-popcorn).
