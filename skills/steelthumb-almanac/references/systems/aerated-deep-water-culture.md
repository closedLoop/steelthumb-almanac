---
type: GrowingSystem
title: Aerated deep-water culture
description: Home floating-support hydroponics with continuous mechanical aeration.
status: draft
sources:
- id: cornell-home-hydro
  title: A Guide to Home Hydroponics for Leafy Greens — Ryan Ronzoni and Neil Mattson (May 2020)
  resource: https://cpb-us-e1.wpmucdn.com/blogs.cornell.edu/dist/8/8824/files/2020/05/Guide-To-Home-Hydroponics-For-Leafy-Greens.pdf
- id: umn-small-hydro
  title: Small-scale hydroponics — University of Minnesota Extension
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/small-scale-hydroponics
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: arrangement
    kind: descriptive
    statement: Aerated deep-water culture uses a nutrient reservoir, a floating plant support, an air
      pump with airstone, and a light source.
    applicability:
      conditions: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
        Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
    evidence:
    - source_id: cornell-home-hydro
      relation: supports
      locator: Printed p. 45, Deep Water Culture
  - id: reservoir
    kind: recommendation
    statement: For the home system, Cornell gives about one gallon of nutrient solution per plant as a
      starting reservoir allowance; larger volumes buffer changes better.
    applicability:
      conditions: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
        Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
    evidence:
    - source_id: cornell-home-hydro
      relation: supports
      locator: Printed pp. 46 and 51, DIY Materials; Deep Water Culture Quick Guide
    quantity:
      property: solution_volume_per_plant
      unit: US gal/plant
      value: 1
      basis: Approximate home allowance, not total container capacity or lifetime water consumption; US
        gallon inferred from source liter conversion.
  - id: material
    kind: recommendation
    statement: Choose a clean food-safe reservoir made of material that does not leach harmful chemicals
      into the water.
    applicability:
      conditions: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
        Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
    evidence:
    - source_id: umn-small-hydro
      relation: supports
      locator: Basic components — Growing systems
  - id: light-exclusion
    kind: recommendation
    statement: Use an opaque reservoir and fit the floating cover to limit light reaching the solution;
      leave enough clearance for it to descend without wedging in a tapered container.
    applicability:
      conditions: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
        Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
    evidence:
    - source_id: cornell-home-hydro
      relation: supports
      locator: Printed pp. 47–48, DIY Materials; DIY Construction
  - id: cube-fit
    kind: recommendation
    statement: For one-inch rockwool cubes, Cornell suggests testing a hole between ⅞ and 1 inch across
      so the wet cube is supported securely.
    applicability:
      conditions: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
        Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
    evidence:
    - source_id: cornell-home-hydro
      relation: supports
      locator: Printed p. 48, DIY Construction, item c
    quantity:
      property: support_hole_diameter
      unit: in
      min: 0.875
      max: 1
      basis: Trial fit for a one-inch wet cube; not a net-pot opening specification.
  - id: aeration
    kind: recommendation
    statement: Place the airstone in the nutrient reservoir and run its air pump continuously; check the
      stone and tubing for clogs each week.
    applicability:
      conditions: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
        Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
    evidence:
    - source_id: cornell-home-hydro
      relation: supports
      locator: Printed p. 50, DIY Construction, step 3
    quantity:
      property: aeration_inspection_interval
      unit: week
      value: 1
      basis: Inspect pump tubing and stone for blockage; aeration itself runs continuously.
  - id: lighting
    kind: recommendation
    statement: Cornell’s home leafy-green guide uses a daily light integral of 12–17 mol/m²/day; choose
      lamp height and run time from light reaching the plant canopy.
    applicability:
      conditions: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
        Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
    evidence:
    - source_id: cornell-home-hydro
      relation: supports
      locator: Printed pp. 3–4; 8; 20, Lighting and Lighting Quick Guide
    quantity:
      property: daily_light_integral
      unit: mol/m2/day
      min: 12
      max: 17
      basis: Daily photosynthetically active light at plant canopy; not lamp wattage or total emitted
        photon flux.
---

# Aerated deep-water culture

<a id="arrangement"></a>
Aerated deep-water culture uses a nutrient reservoir, a floating plant support, an air pump with airstone, and a light source.[^cornell-home-hydro]

<a id="reservoir"></a>
For the home system, Cornell gives about one gallon of nutrient solution per plant as a starting reservoir allowance; larger volumes buffer changes better.[^cornell-home-hydro]

<a id="material"></a>
Choose a clean food-safe reservoir made of material that does not leach harmful chemicals into the water.[^umn-small-hydro]

<a id="light-exclusion"></a>
Use an opaque reservoir and fit the floating cover to limit light reaching the solution; leave enough clearance for it to descend without wedging in a tapered container.[^cornell-home-hydro]

<a id="cube-fit"></a>
For one-inch rockwool cubes, Cornell suggests testing a hole between ⅞ and 1 inch across so the wet cube is supported securely.[^cornell-home-hydro]

<a id="aeration"></a>
Place the airstone in the nutrient reservoir and run its air pump continuously; check the stone and tubing for clogs each week.[^cornell-home-hydro]

<a id="lighting"></a>
Cornell’s home leafy-green guide uses a daily light integral of 12–17 mol/m²/day; choose lamp height and run time from light reaching the plant canopy.[^cornell-home-hydro]

## Assemble the supported arrangement

Use a stable reservoir, a fitted floating support compatible with the chosen food-growing setup, fresh seed cubes, an air pump/tubing/airstone, and an adjustable lamp with a timer. Confirm electrical installation and pump backflow protection against the actual equipment instructions before filling. Cornell’s construction examples use insulation board; they are not a certification of every foam product for prolonged food-growing contact. Obtain suitable material information from the supplier.

Choose enough surface area for the mature cultivar’s spacing, not just enough liquid volume. [The lettuce route](../procedures/grow-lettuce-aerated-dwc.md) owns crop selection, seed starting, nutrient mixing, monitoring and harvest. The approximate per-plant water allowance is a home design starting point; this system is topped up as needed and is not a sealed one-fill crop.

For constant artificial light intensity, the source’s calculation is DLI = canopy PPFD × hours lit × 3600 / 1,000,000, using PPFD in µmol/m²/s. Measure across the planted area or obtain the fixture’s canopy-level distribution at the actual mounting height. A total PPF rating in µmol/s cannot substitute for that measurement. Sunlight, if present, contributes to the total; a fixed timer alone does not prove the DLI target is met.[^cornell-home-hydro]

## Distinct methods and failure checks

A floating support tracks a falling water surface. A rigid lid does not; Cornell explicitly warns that fixed-lid roots can lose contact with solution. Fixed-lid systems therefore need their own level checks and fit decisions. This collection uses the floating-support branch.[^cornell-home-hydro]

Check for a jammed float, dry seed cubes and an interrupted bubble stream. Restore the intended support movement and aeration before attributing a wilted plant to fertilizer. Equipment sizing and dissolved-oxygen performance are not established merely by seeing bubbles; confirm pump suitability for the chosen water depth and volume with its specifications. Record any outage and subsequent root/new-leaf condition. Persistent decline needs the crop investigation route.

This is not an NFT, aeroponic or aquaponic design. Passive noncirculating root-air-space rules are different; see the [source comparison](../sources/home-hydroponic-lettuce-research.md). No global energy-cost or year-round climate feasibility claim is made.


[^cornell-home-hydro]: [A Guide to Home Hydroponics for Leafy Greens — Ryan Ronzoni and Neil Mattson (May 2020)](https://cpb-us-e1.wpmucdn.com/blogs.cornell.edu/dist/8/8824/files/2020/05/Guide-To-Home-Hydroponics-For-Leafy-Greens.pdf).
[^umn-small-hydro]: [Small-scale hydroponics — University of Minnesota Extension](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/small-scale-hydroponics).
