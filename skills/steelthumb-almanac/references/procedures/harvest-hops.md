---
type: Procedure
title: Diagnose bine decline and harvest and dry hop cones
description: Distinguish downy mildew spikes from Verticillium wilt and herbicide residue, pick cones when papery and lupulin-rich, dry safely, and exclude pets.
status: draft
sources:
- id: osu-hops
  title: OSU Extension EM 9115 — Growing hops in the home garden
  resource: https://extension.oregonstate.edu/catalog/pub/em9115
- id: cornell-hops
  title: Cornell CCE Madison — Growing hops at home
  resource: https://ccemadison.org/agriculture/hops-program/growing-hops-at-home
- id: usu-hops
  title: Utah State University Extension — Hops in the garden (Apr 2020)
  resource: https://extension.usu.edu/yardandgarden/research/hops-in-the-garden.pdf
- id: aspca-hops
  title: 'ASPCA — Dogs + Beer: Getting to the Bottom of Hops Toxicity'
  resource: https://www.aspca.org/news/dogs-beer-getting-bottom-hops-toxicity
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: investigate
    kind: recommendation
    statement: Distinguish downy mildew spikes (stunted, brittle, pale shoots unable to climb, often with dark gray-black spores beneath leaves in wet spring weather) from Verticillium wilt (one-sided foliar wilting paired with brown vascular streaking inside a cut stem) and legacy organochlorine herbicide residue (rough, scaly, deeply cracked brittle lower bines) before stripping healthy foliage or treating indiscriminately.
    applicability:
      conditions: Spring and summer diagnostic triage on established hop hills.
    evidence:
    - source_id: cornell-hops
      relation: supports
      locator: Pest and disease management
    - source_id: osu-hops
      relation: supports
      locator: Disease and pest management
  - id: cone-maturity-cues
    kind: recommendation
    statement: Sample upper-canopy cones around late summer (mid-August to mid-September in Oregon); pick when cones turn dry and papery, spring back when compressed, split to reveal rich golden-yellow lupulin dust, and release a strong pleasant hop aroma rather than grassy green scent.
    applicability:
      conditions: Fresh cone maturity assessment prior to drying.
    evidence:
    - source_id: osu-hops
      relation: supports
      locator: Harvesting and drying
  - id: controlled-drying
    kind: recommendation
    statement: Dry picked cones in thin layers on breathable screens—either shaded well-ventilated air drying, USU outdoor screen drying out of hot scorching sun, or gentle forced warm air kept at or below 140 degrees Fahrenheit (ideally 125 degrees Fahrenheit or lower to preserve volatile oils)—until the central cone stem (strig) snaps cleanly rather than bending when folded.
    quantity:
      property: maximum_drying_air_temperature
      min: 125
      max: 140
      unit: degF
    applicability:
      conditions: OSU warns higher heat drives off aromatic oils; damp under-dried cones mold or turn rancid in storage.
    evidence:
    - source_id: osu-hops
      relation: supports
      locator: Harvesting and drying
    - source_id: usu-hops
      relation: supports
      locator: Harvesting and curing
    - source_id: cornell-hops
      relation: supports
      locator: Harvesting, drying and storage
  - id: freezer-storage-pet-lock
    kind: recommendation
    statement: Seal completely snapped-dry cones into airtight freezer bags with excess air pressed out, store in a cold freezer (protecting resin and excluding dogs from dried cones and spent brewing mash), and label harvest date and cultivar.
    applicability:
      conditions: Domestic brewing storage; mature hills commonly yield around 1 to 2.5 lb dried cones per plant.
    evidence:
    - source_id: cornell-hops
      relation: supports
      locator: Harvesting, drying and storage
    - source_id: aspca-hops
      relation: supports
      locator: ASPCA prevention advice
  relations:
  - predicate: applies_to
    target: /crops/hops.md
---

# Diagnose bine decline and harvest and dry hop cones

Inspect diseased shoots before harvesting cones from [hops](../crops/hops.md), and manage drying temperatures and storage hygiene carefully.

## Distinguishing shoot & stem problems

<a id="investigate"></a>
Distinguish downy mildew spikes (stunted, brittle, pale shoots unable to climb, often with dark gray-black spores beneath leaves in wet spring weather) from *Verticillium* wilt (one-sided foliar wilting paired with brown vascular streaking inside a cut stem) and legacy organochlorine herbicide residue (rough, scaly, deeply cracked brittle lower bines) before stripping healthy foliage or treating indiscriminately.[^cornell-hops][^osu-hops]

## Picking, drying, and safe storage

<a id="cone-maturity-cues"></a>
Sample upper-canopy cones around late summer (mid-August to mid-September in Oregon); pick when cones turn dry and papery, spring back when compressed, split to reveal rich golden-yellow lupulin dust, and release a strong pleasant hoppy aroma rather than grassy green scent.[^osu-hops]

<a id="controlled-drying"></a>
Dry picked cones in thin layers on breathable screens—either shaded well-ventilated air drying, USU outdoor screen drying out of hot scorching sun,[^usu-hops] or gentle forced warm air kept at or below 140 degrees Fahrenheit (ideally 125 degrees Fahrenheit or lower to preserve volatile oils)[^osu-hops]—until the central cone stem (strig) snaps cleanly rather than bending when folded.[^cornell-hops][^usu-hops]

<a id="freezer-storage-pet-lock"></a>
Seal completely snapped-dry cones into airtight freezer bags with excess air pressed out, store in a cold freezer (protecting resin and excluding dogs from dried cones and spent brewing mash),[^cornell-hops][^aspca-hops] and label harvest date and cultivar.

[^osu-hops]: [OSU Extension EM 9115 — Growing hops in the home garden](https://extension.oregonstate.edu/catalog/pub/em9115).
[^cornell-hops]: [Cornell CCE Madison — Growing hops at home](https://ccemadison.org/agriculture/hops-program/growing-hops-at-home).
[^usu-hops]: [Utah State University Extension — Hops in the garden (Apr 2020)](https://extension.usu.edu/yardandgarden/research/hops-in-the-garden.pdf).
[^aspca-hops]: [ASPCA — Dogs + Beer: Getting to the Bottom of Hops Toxicity](https://www.aspca.org/news/dogs-beer-getting-bottom-hops-toxicity).
