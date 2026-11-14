---
type: Procedure
title: Hand-harvest sesame seed
description: TNAU capsule-readiness, plant recovery and drying method with storage limits.
status: draft
sources:
- id: tnau-sesame
  title: Tamil Nadu Agricultural University — Gingelly / Sesame crop management (March 2014)
  resource: https://agritech.tnau.ac.in/agriculture/2/oilseeds_gingelly.html
- id: sudan-sesame-extension
  title: Sudan Ministry of Agriculture and Forests, Agricultural Extension and Technology Transfer — الحزم
    التقنيه لمحصول السمسم (مروي - مطري), revision unspecified
  resource: https://ttea.gov.sd/sesame.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: readiness
    kind: recommendation
    statement: For the TNAU hand-harvest route, harvest before bottom capsules brown; check the tenth
      capsule from the bottom for the cultivar’s full seed color.
    applicability:
      conditions: Tamil Nadu field-grown sesame; confirm local cultivar, season and water regime. Not
        a container or global calendar.
    evidence:
    - source_id: tnau-sesame
      relation: supports
      locator: 13. Harvesting, a
    quantity:
      property: sample_capsule_position
      unit: count
      value: 10
      basis: Count from the bottom; a maturity sample, not a required number of capsules.
  - id: recover
    kind: recommendation
    statement: Pull plants, stack in a circle with stems outward and tops inward, and cover with straw;
      after three days shake out seed, then dry plants one more day and shake again.
    applicability:
      conditions: Tamil Nadu field-grown sesame; confirm local cultivar, season and water regime. Not
        a container or global calendar.
    evidence:
    - source_id: tnau-sesame
      relation: supports
      locator: 13. Harvesting, b, first five bullets
    quantity:
      property: initial_curing_duration
      unit: day
      value: 3
      basis: TNAU regional stack-curing interval; not a food-storage moisture endpoint.
  - id: clean
    kind: recommendation
    statement: Winnow recovered seed, then sun-dry for three days, stirring every three hours.
    applicability:
      conditions: Tamil Nadu field-grown sesame; confirm local cultivar, season and water regime. Not
        a container or global calendar.
    evidence:
    - source_id: tnau-sesame
      relation: supports
      locator: 13. Harvesting, b, winnowing/drying bullet
    quantity:
      property: seed_drying_duration
      unit: day
      value: 3
      basis: Source drying schedule; actual final moisture is not specified.
  - id: sudan-cut
    kind: recommendation
    statement: In the irrigated hand-harvest branch, cut when plants yellow, most leaves fall and some
      bottom capsules crack.
    applicability:
      conditions: Undated Sudan ministry extension guidance; confirm current local cultivar and season
        before use.
    evidence:
    - source_id: sudan-sesame-extension
      relation: supports
      locator: الحصاد اليدوي — السمسم المروي, first paragraph
  - id: sudan-recover
    kind: recommendation
    statement: Tie small bundles upright for one to two weeks, depending on temperature; invert and shake
      over a sheet or burlap, then sieve and winnow.
    applicability:
      conditions: Sudan irrigated hand-harvest branch; rainfed section refers back to this recovery method.
    evidence:
    - source_id: sudan-sesame-extension
      relation: supports
      locator: الحصاد اليدوي — السمسم المروي, second paragraph
    quantity:
      property: bundle_drying_duration
      unit: week
      min: 1
      max: 2
      basis: Temperature-dependent upright drying; not a verified final seed moisture.
  relations:
  - predicate: applies_to
    target: /crops/sesame.md
---

# Hand-harvest sesame seed

Confirm that the seed cultivar and regional harvest method fit this route. Have a collection surface and suitable drying space; use of a clean sheet/tray to catch released seed is an editorial handling adaptation. Shatter-resistant mechanical-harvest cultivars require their own procedure.

<a id="readiness"></a>
For the TNAU hand-harvest route, harvest before bottom capsules brown; check the tenth capsule from the bottom for the cultivar’s full seed color.[^tnau-sesame]

<a id="recover"></a>
Pull plants, stack in a circle with stems outward and tops inward, and cover with straw; after three days shake out seed, then dry plants one more day and shake again.[^tnau-sesame]

<a id="clean"></a>
Winnow recovered seed, then sun-dry for three days, stirring every three hours.[^tnau-sesame]

Record capsule stage and whether seed is being lost before handling. If pods are spilling, compare the actual cultivar and harvest timing before repeating the same schedule. Inspect recovery after each shake rather than assuming a guaranteed percentage. Preventing collection losses is distinct from proving food-storage suitability.

This historical field method includes humid stack curing. The source does not supply a measured endpoint or a home food-safety validation for that step. Obtain locally applicable postharvest guidance before scaling or storing the seed; the calendar drying schedule alone is insufficient for a storage claim. Contamination, mold assessment, storage moisture measurement, oil pressing and culinary preparation remain unresolved. No yield or shelf life is promised.

[Crop hub](../crops/sesame.md) · [Source scope](../sources/sesame-research.md).


[^tnau-sesame]: [Tamil Nadu Agricultural University — Gingelly / Sesame crop management (March 2014)](https://agritech.tnau.ac.in/agriculture/2/oilseeds_gingelly.html).

## Sudan: separate upright-bundle route

<a id="sudan-cut"></a>
In the irrigated hand-harvest branch, cut when plants yellow, most leaves fall and some bottom capsules crack.[^sudan-sesame-extension]

<a id="sudan-recover"></a>
Tie small bundles upright for one to two weeks, depending on temperature; invert and shake over a sheet or burlap, then sieve and winnow.[^sudan-sesame-extension]

Use this as a separate regional method. Its lower-capsule cue differs from the TNAU cue above; do not combine the two into a single harvest rule. The guide does not establish a measured household storage endpoint. Rainfed harvest readiness needs its own source-specific interpretation before using the shared recovery steps. [Regional context](../guides/sesame-sudan.md).

[^sudan-sesame-extension]: [Sudan Ministry of Agriculture and Forests, Agricultural Extension and Technology Transfer — الحزم التقنيه لمحصول السمسم (مروي - مطري), revision unspecified](https://ttea.gov.sd/sesame.html).

[Commercial postharvest moisture evidence](../guides/sesame-postharvest-evidence.md) distinguishes regional cutting/storage targets and the remaining measurement gaps.
