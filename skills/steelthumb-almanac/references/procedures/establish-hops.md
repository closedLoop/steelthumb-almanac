---
type: Procedure
title: Establish and train hops on a trellis
description: Plant virus-free female hop rhizomes or potted stock, space cultivars to prevent mixing, contain runners if needed, and train clockwise bines.
status: draft
sources:
- id: osu-hops
  title: OSU Extension EM 9115 — Growing hops in the home garden
  resource: https://extension.oregonstate.edu/catalog/pub/em9115
- id: cornell-hops
  title: Cornell CCE Madison — Growing hops at home
  resource: https://ccemadison.org/agriculture/hops-program/growing-hops-at-home
- id: psu-hops
  title: Penn State Extension — Growing hops at home
  resource: https://extension.psu.edu/growing-hops-at-home
- id: usu-hops
  title: Utah State University Extension — Hops in the garden (Apr 2020)
  resource: https://extension.usu.edu/yardandgarden/research/hops-in-the-garden.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: virus-free-planting
    kind: recommendation
    statement: Plant certified virus-free female rhizomes or potted transplants, placing Oregon winter rhizomes (Jan–Feb) vertically with the crown bud just under the soil surface or eastern/mountain spring rhizomes ~1 inch deep under loose mounded soil; separate hills by 3 ft within a cultivar and 5 ft between distinct cultivars so underground runners do not mix varieties.
    quantity:
      property: cultivar_separation_spacing
      value: 5
      unit: ft
    applicability:
      conditions: Oregon winter vertical method versus spring northern/mountain planting; also disinfect knives between hills to limit incurable virus/viroid transfer.
    evidence:
    - source_id: osu-hops
      relation: supports
      locator: Propagating hops / Planting and watering / Disease control
    - source_id: cornell-hops
      relation: supports
      locator: Planting and spacing
    - source_id: usu-hops
      relation: supports
      locator: Planting
  - id: containment-option
    kind: recommendation
    statement: Where spreading rhizomes must be restricted in a small yard, sink a perforated 5-gallon bucket with bottom drainage holes to ground level, plant the rhizome inside, and periodically sever any roots escaping over or under the rim.
    quantity:
      property: containment_bucket_volume
      value: 5
      unit: gal
    applicability:
      conditions: Optional root-containment adaptation for small home gardens.
    evidence:
    - source_id: psu-hops
      relation: supports
      locator: Containment / Container considerations
  - id: clockwise-training
    kind: recommendation
    statement: Install rough coir, sisal, or hemp twine (about 14 to 15 ft for home trellises) anchored to stakes; during year one let foliage grow undisturbed up a roughly 4 ft stake to build roots, and in established years gently wrap 2 to 6 selected shoots clockwise once 1 to 3 ft tall, wearing long sleeves and gloves to avoid stiff-hair skin rash.
    quantity:
      property: home_trellis_height
      min: 14
      max: 15
      unit: ft
    applicability:
      conditions: Year-one establishment versus established year-two-plus training; strip lower 1 to 4 ft leaves later in season to improve airflow against mildew.
    evidence:
    - source_id: osu-hops
      relation: supports
      locator: Trellis and training
    - source_id: cornell-hops
      relation: supports
      locator: Training bines / Safety
    - source_id: psu-hops
      relation: supports
      locator: Trellis construction
  - id: drip-water-spring-n
    kind: recommendation
    statement: Water consistently at the root zone with drip or soaker irrigation rather than overhead sprinklers so foliage stays dry, and complete spring nitrogen feeding (such as 1 tbsp urea 46-0-0 or balanced 16-16-16 biweekly from April to mid-July in Oregon guidance) by mid-July so growth matures before autumn.
    applicability:
      conditions: Irrigated temperate beds; fertilizer rate is Oregon garden example, adjust to local soil test.
    evidence:
    - source_id: osu-hops
      relation: supports
      locator: Planting and watering / Fertilizing
  relations:
  - predicate: applies_to
    target: /crops/hops.md
---

# Establish and train hops on a trellis

Install strong support and prepare well-drained sunny ground before planting certified female [hops](../crops/hops.md) stock.

## Planting, spacing, and root containment

<a id="virus-free-planting"></a>
Plant certified virus-free female rhizomes or potted transplants, placing Oregon winter rhizomes (Jan–Feb) vertically with the crown bud just under the soil surface[^osu-hops] or eastern/mountain spring rhizomes ~1 inch deep under loose mounded soil;[^cornell-hops][^usu-hops] separate hills by 3 ft within a cultivar and 5 ft between distinct cultivars so underground runners do not mix varieties.[^cornell-hops]

<a id="containment-option"></a>
Where spreading rhizomes must be restricted in a small yard, sink a perforated 5-gallon bucket with bottom drainage holes to ground level, plant the rhizome inside, and periodically sever any roots escaping over or under the rim.[^psu-hops]

## Trellis training, skin protection, and feeding

<a id="clockwise-training"></a>
Install rough coir, sisal, or hemp twine (about 14 to 15 ft for home trellises)[^osu-hops][^psu-hops] anchored to stakes; during year one let foliage grow undisturbed up a roughly 4 ft stake to build roots, and in established years gently wrap 2 to 6 selected shoots clockwise once 1 to 3 ft tall, wearing long sleeves and gloves to avoid stiff-hair skin rash.[^osu-hops][^cornell-hops]

<a id="drip-water-spring-n"></a>
Water consistently at the root zone with drip or soaker irrigation rather than overhead sprinklers so foliage stays dry, and complete spring nitrogen feeding (such as 1 tbsp urea 46-0-0 or balanced 16-16-16 biweekly from April to mid-July in Oregon guidance) by mid-July so growth matures before autumn.[^osu-hops]

[^osu-hops]: [OSU Extension EM 9115 — Growing hops in the home garden](https://extension.oregonstate.edu/catalog/pub/em9115).
[^cornell-hops]: [Cornell CCE Madison — Growing hops at home](https://ccemadison.org/agriculture/hops-program/growing-hops-at-home).
[^psu-hops]: [Penn State Extension — Growing hops at home](https://extension.psu.edu/growing-hops-at-home).
[^usu-hops]: [Utah State University Extension — Hops in the garden (Apr 2020)](https://extension.usu.edu/yardandgarden/research/hops-in-the-garden.pdf).
