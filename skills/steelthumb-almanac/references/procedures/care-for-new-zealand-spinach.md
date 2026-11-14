---
type: Procedure
title: Care for New Zealand spinach
description: Moisture, fertility decisions, containment and leaf-damage investigation.
status: draft
sources:
- id: rhs-nz
  title: RHS — Tetragonia tetragonoides
  resource: https://www.rhs.org.uk/plants/161521/tetragonia-tetragonoides/details
- id: usu-nz
  title: Jill Samuelson and Dan Drost — New Zealand Spinach in the Garden; USU Extension (April 2020)
  resource: https://extension.usu.edu/yardandgarden/research/new-zealand-spinach-in-the-garden
- id: seedcollection-nz
  title: The Seed Collection — How to Grow Warrigal Greens, Guide 2343
  resource: https://www.theseedcollection.com.au/growguide/warrigal-greens
- id: anpsa-nz
  title: Australian Native Plants Society (Australia) — Tetragonia tetragonioides
  resource: https://anpsa.org.au/plant_profiles/tetragonia-tetragonioides/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: RHS recommends moderately fertile, moist but well-drained soil in full sun and protection
      from frost.
    applicability:
      conditions: RHS growing guidance; no numeric light integral or frost tolerance established.
    evidence:
    - source_id: rhs-nz
      relation: supports
      locator: How to Grow — Cultivation
  - id: water
    kind: recommendation
    statement: USU recommends consistent moisture for best flavor despite the crop’s drought tolerance.
    applicability:
      conditions: Utah ground-grown crop; no irrigation volume or schedule specified.
    evidence:
    - source_id: usu-nz
      relation: supports
      locator: Water
  - id: fertility
    kind: recommendation
    statement: Use a soil test to determine fertilizer needs and follow its recommendations before planting.
    applicability:
      conditions: USU ground-bed preparation; no universal nutrient dose adopted.
    evidence:
    - source_id: usu-nz
      relation: supports
      locator: Soil Preparation
  - id: container
    kind: recommendation
    statement: The Seed Collection recommends at least 20 litres of container volume with quality potting
      mix.
    applicability:
      conditions: Supplier minimum volume; plant count and pot geometry unspecified.
    evidence:
    - source_id: seedcollection-nz
      relation: supports
      locator: Preparation — containers
    quantity:
      property: minimum_container_volume
      unit: L
      value: 20
      basis: Container volume, not a per-plant allowance or bed depth.
  - id: slugs
    kind: recommendation
    statement: For leaf damage with slime trails, inspect at night for slugs or snails; remove hiding
      places and collect observed animals.
    applicability:
      conditions: Supplier nonchemical response; holes alone do not identify the pest.
    evidence:
    - source_id: seedcollection-nz
      relation: supports
      locator: Common Problems — Slugs and Snails
  - id: volunteers
    kind: recommendation
    statement: ANPSA notes self-seeding and recommends removing unwanted seedlings when necessary.
    applicability:
      conditions: Containment in cultivated beds; no current legal weed-status claim.
    evidence:
    - source_id: anpsa-nz
      relation: supports
      locator: General Description — self-seeding paragraph
  relations:
  - predicate: applies_to
    target: /crops/new-zealand-spinach.md
---

# Care for New Zealand spinach

## Establish the care routine

Begin with [established plants](sow-new-zealand-spinach.md), access to water, local weather information and a soil-test result for the ground route. Combining the site and care sources below is an editorial adaptation; no comparative trial of that package is claimed.

<a id="site"></a>
RHS recommends moderately fertile, moist but well-drained soil in full sun and protection from frost.[^rhs-nz]

<a id="water"></a>
USU recommends consistent moisture for best flavor despite the crop’s drought tolerance.[^usu-nz]

<a id="fertility"></a>
Use a soil test to determine fertilizer needs and follow its recommendations before planting.[^usu-nz]

<a id="container"></a>
The Seed Collection recommends at least 20 litres of container volume with quality potting mix.[^seedcollection-nz]

<a id="slugs"></a>
For leaf damage with slime trails, inspect at night for slugs or snails; remove hiding places and collect observed animals.[^seedcollection-nz]

<a id="volunteers"></a>
ANPSA notes self-seeding and recommends removing unwanted seedlings when necessary.[^anpsa-nz]

## Check changes and follow up

Inspect soil before watering and after rain. Record wet versus dry conditions when growth declines; drainage and moisture observations help distinguish a water problem from an assumed nutrient shortage. Use local crop advice for persistent decline rather than feeding solely because leaves look poor. The numerical Utah side-dressing product is not transferred to unspecified media, products or climates.

After collecting observed slugs/snails, inspect new leaves for fresh damage and look again at night if it continues. Without confirming animals or trails, retain other chewing pests as possibilities and seek local identification. Remove unwanted seedlings while checking the original planting’s spread.

## Container boundary

The supported volume is a starting constraint, not a complete layout. Obtain plant count, usable surface spacing and mature spread for the chosen container. Select potting mix and feeding from the actual product instructions; irrigation must respond to its drainage and moisture. Ground spacing cannot silently become plants-per-pot. Fabric bags and soilless systems need separate evidence. [Harvest](harvest-new-zealand-spinach.md) · [Crop hub](../crops/new-zealand-spinach.md).


[^rhs-nz]: [RHS — Tetragonia tetragonoides](https://www.rhs.org.uk/plants/161521/tetragonia-tetragonoides/details).
[^usu-nz]: [Jill Samuelson and Dan Drost — New Zealand Spinach in the Garden; USU Extension (April 2020)](https://extension.usu.edu/yardandgarden/research/new-zealand-spinach-in-the-garden).
[^seedcollection-nz]: [The Seed Collection — How to Grow Warrigal Greens, Guide 2343](https://www.theseedcollection.com.au/growguide/warrigal-greens).
[^anpsa-nz]: [Australian Native Plants Society (Australia) — Tetragonia tetragonioides](https://anpsa.org.au/plant_profiles/tetragonia-tetragonioides/).
