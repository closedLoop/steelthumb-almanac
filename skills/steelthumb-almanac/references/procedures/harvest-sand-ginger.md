---
type: Procedure
title: Collect sand ginger leaves and rhizomes
description: Separate repeated fresh picking and regional mature-rhizome endpoints.
status: draft
sources:
- id: tay-gingers
  title: Pauline Tay — Growing Gingers for the Asian Kitchen, NParks, November 19, 2024
  resource: https://www.nparks.gov.sg/publications-resources/articles/growing-gingers-for-the-asian-kitchen
- id: sg-sand
  title: GardeningSG — Sand Ginger, July 18, 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/sand-ginger/
- id: kau-harvest
  title: 'KAU Agri-Infotech — Kacholam: harvesting'
  resource: https://www.celkau.in/Crops/medicinal/Kacholam/harvesting.php
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: singapore-timing
    kind: recommendation
    statement: Tay describes leaf harvest around four months and rhizome harvest around ten months from
      planting.
    applicability:
      conditions: Singapore establishment expectations, not universal minimum safe ages.
    evidence:
    - source_id: tay-gingers
      relation: supports
      locator: Cekur, final paragraph
    quantity:
      property: time_to_rhizome_harvest
      unit: month
      value: 10
      basis: Approximate from planting; leaf interval four months.
  - id: lift
    kind: recommendation
    statement: Uncover the rhizomes gently and lift with a small spade.
    applicability:
      conditions: Physical rhizome harvest.
    evidence:
    - source_id: tay-gingers
      relation: supports
      locator: Cekur, final paragraph
  - id: repeat
    kind: recommendation
    statement: GardeningSG describes repeated young-leaf picking and continuous rhizome harvest by division.
    applicability:
      conditions: Established tropical plants; no fixed harvest fraction.
    evidence:
    - source_id: sg-sand
      relation: supports
      locator: Harvesting
  - id: kerala-maturity
    kind: recommendation
    statement: KAU gives seven months after planting and drying leaves as maturity cues for its rhizome
      crop.
    applicability:
      conditions: Kerala mature crop entering curing; not an averaged Singapore calendar.
    evidence:
    - source_id: kau-harvest
      relation: supports
      locator: Harvesting & Curing
    quantity:
      property: time_to_mature_rhizome_harvest
      unit: month
      value: 7
      basis: From planting in KAU regional route.
  relations:
  - predicate: applies_to
    target: /crops/sand-ginger.md
---

# Collect sand ginger leaves and rhizomes

<a id="singapore-timing"></a>
Tay describes leaf harvest around four months and rhizome harvest around ten months from planting.[^tay-gingers]

<a id="lift"></a>
Uncover the rhizomes gently and lift with a small spade.[^tay-gingers]

<a id="repeat"></a>
GardeningSG describes repeated young-leaf picking and continuous rhizome harvest by division.[^sg-sand]

<a id="kerala-maturity"></a>
KAU gives seven months after planting and drying leaves as maturity cues for its rhizome crop.[^kau-harvest]

Choose the endpoint before cutting. For fresh leaves, editorial hand method: snip selected young leaves cleanly, retaining foliage and the rooted clump. Observe replacement growth before repeating. For a partial rhizome harvest, expose the clump, separate a usable portion and replant retained healthy divisions; no exact retained fraction or regrowth guarantee is established.

For the mature Kerala crop, inspect rhizome development as well as foliage. Drying caused by stress or disease is not by itself evidence of maturity. Lift carefully and retain the identity of each batch. Record planting and harvest dates and whether the whole crop or only a division was taken.

The different calendars describe different regional guidance; neither overrides actual crop condition. Fresh collection is not a validated drying, storage or food-safety process. KAU's curing description was inspected, but a contemporary moisture endpoint and handling validation are needed before it becomes a preservation procedure here.

[Container care](grow-sand-ginger-in-pots.md) · [Kerala establishment](establish-kacholam-in-kerala-beds.md) · [Crop hub](../crops/sand-ginger.md).


[^tay-gingers]: [Pauline Tay — Growing Gingers for the Asian Kitchen, NParks, November 19, 2024](https://www.nparks.gov.sg/publications-resources/articles/growing-gingers-for-the-asian-kitchen).
[^sg-sand]: [GardeningSG — Sand Ginger, July 18, 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/sand-ginger/).
[^kau-harvest]: [KAU Agri-Infotech — Kacholam: harvesting](https://www.celkau.in/Crops/medicinal/Kacholam/harvesting.php).
