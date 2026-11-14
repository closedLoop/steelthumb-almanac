---
type: Procedure
title: Care for and investigate okra
description: Separate soil and pot moisture/nutrition, with mite and poor-cropping checks.
status: draft
sources:
- id: uga-okra
  title: Bob Westerfield — Home Garden Okra, UGA Circular 941 (2022 review)
  resource: https://fieldreport.caes.uga.edu/publications/C941/home-garden-okra/
- id: rhs-okra
  title: RHS Advice Team — How to grow okra
  resource: https://www.rhs.org.uk/vegetables/okra/grow-your-own
- id: rhs-mite
  title: RHS Advice Team — Glasshouse red spider mite
  resource: https://www.rhs.org.uk/biodiversity/glasshouse-red-spider-mite
- id: osu-okra
  title: Brandenberger, Damicone, Shrefler and Rebek — Okra Production, OSU HLA-6025 (2018)
  resource: https://extension.okstate.edu/fact-sheets/okra-production
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: soil-water
    kind: recommendation
    statement: During extended Georgia dry spells, the guide gives a deep watering of 1–1.5 inches every
      7–10 days, with particular attention at flowering and pod development.
    applicability:
      conditions: Georgia home-garden okra; outdoor soil route, cultivar and local warm season must be
        selected.
    evidence:
    - source_id: uga-okra
      relation: supports
      locator: Watering
    quantity:
      property: irrigation_depth
      unit: in
      min: 1
      max: 1.5
      basis: Prolonged dry-period example; interval 7–10 days, not a fixed schedule regardless of rain.
  - id: soil-feed
    kind: recommendation
    statement: Use a soil test to select ground fertilizer; excess nitrogen can favor vegetative growth
      over pods.
    applicability:
      conditions: Georgia home-garden okra; outdoor soil route, cultivar and local warm season must be
        selected.
    evidence:
    - source_id: uga-okra
      relation: supports
      locator: Fertilization
  - id: pot-water
    kind: recommendation
    statement: Check protected pots twice daily in hot weather and keep the medium consistently moist,
      especially during flowering and fruiting.
    applicability:
      conditions: RHS UK okra in protected pots; not a greenhouse engineering or universal cultivar specification.
    evidence:
    - source_id: rhs-okra
      relation: supports
      locator: Watering
    quantity:
      property: hot_weather_moisture_check_frequency
      unit: check/day
      value: 2
      basis: Inspection frequency, not automatic irrigation frequency.
  - id: pot-feed
    kind: recommendation
    statement: Feed container plants weekly from first flowers with a high-potassium liquid fertilizer.
    applicability:
      conditions: RHS UK okra in protected pots; not a greenhouse engineering or universal cultivar specification.
    evidence:
    - source_id: rhs-okra
      relation: supports
      locator: Feeding
    quantity:
      property: container_feed_interval
      unit: week
      value: 1
      basis: Product concentration remains an actual label input.
  - id: support
    kind: recommendation
    statement: Use canes and tie stems in as protected plants grow.
    applicability:
      conditions: RHS UK okra in protected pots; not a greenhouse engineering or universal cultivar specification.
    evidence:
    - source_id: rhs-okra
      relation: supports
      locator: Supporting plants
  - id: mite-check
    kind: descriptive
    statement: Fine pale leaf mottling with tiny mites, cast skins or eggs underneath suggests spider
      mites; heavy infestations may produce webbing.
    applicability:
      conditions: Suspected glasshouse red spider mite; confirm organisms rather than diagnosing from
        yellow leaves alone.
    evidence:
    - source_id: rhs-mite
      relation: supports
      locator: Symptoms
  - id: mite-response
    kind: recommendation
    statement: Remove severely mite-affected plants from the greenhouse; biological controls are available,
      while raising humidity alone will not control the infestation.
    applicability:
      conditions: Confirmed glasshouse red spider mite; biological-control selection needs supplier conditions.
    evidence:
    - source_id: rhs-mite
      relation: supports
      locator: Management
  - id: disease-wetness
    kind: recommendation
    statement: Drip irrigation and wider plant spacing can shorten canopy wetness and help reduce okra
      foliar disease.
    applicability:
      conditions: Oklahoma foliar-disease guidance; not a diagnosis or cure for every wilt.
    evidence:
    - source_id: osu-okra
      relation: supports
      locator: Diseases
  relations:
  - predicate: applies_to
    target: /crops/okra.md
---

# Care for and investigate okra

Start with established [okra](../crops/okra.md), its sowing/transplant record, recent rain and irrigation records, and the selected fertilizer label. Have ties/supports for the protected-pot route and a hand lens for suspect leaves.

<a id="soil-water"></a>
During extended Georgia dry spells, the guide gives a deep watering of 1–1.5 inches every 7–10 days, with particular attention at flowering and pod development.[^uga-okra]

<a id="soil-feed"></a>
Use a soil test to select ground fertilizer; excess nitrogen can favor vegetative growth over pods.[^uga-okra]

<a id="pot-water"></a>
Check protected pots twice daily in hot weather and keep the medium consistently moist, especially during flowering and fruiting.[^rhs-okra]

<a id="pot-feed"></a>
Feed container plants weekly from first flowers with a high-potassium liquid fertilizer.[^rhs-okra]

<a id="support"></a>
Use canes and tie stems in as protected plants grow.[^rhs-okra]

<a id="mite-check"></a>
Fine pale leaf mottling with tiny mites, cast skins or eggs underneath suggests spider mites; heavy infestations may produce webbing.[^rhs-mite]

<a id="mite-response"></a>
Remove severely mite-affected plants from the greenhouse; biological controls are available, while raising humidity alone will not control the infestation.[^rhs-mite]

<a id="disease-wetness"></a>
Drip irrigation and wider plant spacing can shorten canopy wetness and help reduce okra foliar disease.[^osu-okra]

## Checks and follow-up

For soil crops, consider rain and actual root-zone moisture before using the dry-spell example. For pots, use the product label to determine feed concentration and inspect drainage before watering. The source frequency does not define a universal nutrient recipe.

For poor cropping, distinguish plants with few flowers from flowers followed by tough or damaged pods. Review nitrogen applications, moisture history, local warmth and whether pods were left too long. These are candidate checks, not proof of cause. Stop unneeded nitrogen additions and use the soil-test/label route; compare later flowers and pods. Persistent unexplained failure needs local assessment.

For mottling, inspect leaf undersides and compare living mites/eggs with webs and damage; do not use mite color alone. Where biological control is selected, obtain the exact supplier’s temperature, humidity, release and compatibility instructions. Those inputs are not supplied by the generic advice. Record surviving colonies and new-leaf condition after intervention; damaged leaves need not recover.

The mite advice about humidity does not justify prolonged wet foliage where disease is suspected. The canopy-wetness claim is retained beside it to expose that management tradeoff. No single humidity target resolves both problems in all greenhouses.

[Harvest](harvest-okra.md) · [Regional limits](../guides/okra-regional-evidence.md) · [Source notes](../sources/okra-research.md).


[^uga-okra]: [Bob Westerfield — Home Garden Okra, UGA Circular 941 (2022 review)](https://fieldreport.caes.uga.edu/publications/C941/home-garden-okra/).
[^rhs-okra]: [RHS Advice Team — How to grow okra](https://www.rhs.org.uk/vegetables/okra/grow-your-own).
[^rhs-mite]: [RHS Advice Team — Glasshouse red spider mite](https://www.rhs.org.uk/biodiversity/glasshouse-red-spider-mite).
[^osu-okra]: [Brandenberger, Damicone, Shrefler and Rebek — Okra Production, OSU HLA-6025 (2018)](https://extension.okstate.edu/fact-sheets/okra-production).
