---
type: Guide
title: Shum establishment decisions
description: Leaf-purpose layout and moisture context without an invented nursery recipe.
status: draft
sources:
- id: prota-shum2004
  title: R. N. Lester and A. Seck (2004) — Solanum aethiopicum L., PROTA4U
  resource: https://prota.prota4u.org/protav8.asp?p=Solanum+aethiopicum
- id: naro-nakati-seed-guide
  title: 'National Agricultural Research Organisation — Nakati (Solanum aethiopicum): Seed Production
    Guide; repository dated 2017'
  resource: https://naroinfohub.naro.go.ug/LoadPDF/repPDF.ashx?Id=1698&download=1
- id: ecoagric-nakati2020
  title: EcoAgric Uganda (1 March 2020) — GAP training of Nakatii
  resource: https://ecoagricuganda.wordpress.com/2020/03/01/gap-training-of-nakatii/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: layout
    kind: recommendation
    statement: PROTA gives Shum spacing of 20–30 cm within rows and 60–75 cm between rows.
    applicability:
      conditions: Cultivated Solanum aethiopicum Shum Group for leafy shoots, PROTA tropical African account;
        no transfer to Gilo fruit, gboma or unlabeled wild plants.
    evidence:
    - source_id: prota-shum2004
      relation: supports
      locator: Propagation and planting
    quantity:
      property: within_row_spacing
      unit: cm
      min: 20
      max: 30
      basis: Young-shoot crop; between-row spacing separately stated as 60–75 cm.
  - id: moisture
    kind: descriptive
    statement: Shum favors warm humid conditions and may shed leaves when dry; waterlogging is not tolerated.
    applicability:
      conditions: Cultivated Solanum aethiopicum Shum Group for leafy shoots, PROTA tropical African account;
        no transfer to Gilo fruit, gboma or unlabeled wild plants.
    evidence:
    - source_id: prota-shum2004
      relation: supports
      locator: Ecology
  - id: seed-layout
    kind: descriptive
    statement: NARO specifies 45 cm between rows and 30 cm between plants for nakati seed production.
    applicability:
      conditions: NARO Uganda seed-production layout only; not a recommendation for repeated leafy-shoot
        harvest.
    evidence:
    - source_id: naro-nakati-seed-guide
      relation: supports
      locator: PDF p. 2 right column, Seed spacing
    quantity:
      property: seed_crop_row_spacing
      unit: cm
      value: 45
      basis: Between rows; within-row plant spacing separately stated as 30 cm.
  - id: nursery-water
    kind: recommendation
    statement: EcoAgric advises watering immediately after sowing and continuing regular watering and
      bed monitoring.
    applicability:
      conditions: EcoAgric Uganda kitchen-garden nakati training, 2020; cultivar and precise site unspecified.
        Qualitative nursery guidance, not a complete sowing or transplant protocol.
    evidence:
    - source_id: ecoagric-nakati2020
      relation: supports
      locator: Nursery practices, paragraph beginning After sowing
  - id: nursery-cover
    kind: recommendation
    statement: The training advises a grass cover to reduce moisture loss before its post-germination
      shade stage.
    applicability:
      conditions: EcoAgric Uganda kitchen-garden nakati training, 2020; cultivar and precise site unspecified.
        Qualitative nursery guidance, not a complete sowing or transplant protocol.
    evidence:
    - source_id: ecoagric-nakati2020
      relation: supports
      locator: Nursery practices, bed covering and post-germination paragraphs
  - id: nursery-shade
    kind: recommendation
    statement: After germination, EcoAgric advises shade arranged east–west to protect seedlings from
      direct sunlight.
    applicability:
      conditions: EcoAgric Uganda kitchen-garden nakati training, 2020; cultivar and precise site unspecified.
        Qualitative nursery guidance, not a complete sowing or transplant protocol.
    evidence:
    - source_id: ecoagric-nakati2020
      relation: supports
      locator: Nursery practices, paragraph beginning After seed germination
  - id: nursery-harden
    kind: recommendation
    statement: EcoAgric advises gradual hardening as seedlings grow before moving them to field conditions.
    applicability:
      conditions: EcoAgric Uganda kitchen-garden nakati training, 2020; cultivar and precise site unspecified.
        Qualitative nursery guidance, not a complete sowing or transplant protocol.
    evidence:
    - source_id: ecoagric-nakati2020
      relation: supports
      locator: Nursery practices, paragraph beginning As the seedlings grow
---

# Shum establishment decisions

<a id="layout"></a>
PROTA gives Shum spacing of 20–30 cm within rows and 60–75 cm between rows.[^prota-shum2004]

<a id="moisture"></a>
Shum favors warm humid conditions and may shed leaves when dry; waterlogging is not tolerated.[^prota-shum2004]

For the [Shum crop](../crops/shum-eggplant-leaves.md), choose named leaf-purpose material and a suitable local planting window. The cited spacing is guidance, not a density optimum tested across all cultivars.

Missing inputs before sowing: covering depth, seed-starting medium, nursery temperature, irrigation amount and triggers, seedling readiness, handling and fertility. Qualitative nursery care is recorded below; it does not resolve these inputs. A seed-production guide may use a different final density and mature-fruit endpoint. Do not fill the leaf-crop gaps from that purpose without checking applicability.

For leaf loss, inspect root-zone moisture, drainage and timing relative to weather; dry soil and persistently wet soil require different investigations. This is an editorial observation plan. Persistent decline or abnormal stems/roots needs local diagnosis before a chemical or fertilizer response. Do not infer that a swamp reference permits prolonged waterlogging.

Established plants can follow [shoot picking or whole-plant harvest](../procedures/harvest-shum-shoots.md). [Source boundaries](../sources/shum-research.md).


[^prota-shum2004]: [R. N. Lester and A. Seck (2004) — Solanum aethiopicum L., PROTA4U](https://prota.prota4u.org/protav8.asp?p=Solanum+aethiopicum).


## Seed-purpose branch

<a id="seed-layout"></a>
NARO specifies 45 cm between rows and 30 cm between plants for nakati seed production.[^naro-nakati-seed-guide]

The retrieved leaflet describes direct field sowing, so it does not resolve the missing leaf-crop nursery inputs. Retain its seed purpose when comparing this layout with the leaf-purpose spacing above. [Mature-fruit seed collection](../procedures/collect-nakati-seed.md) is now documented separately; parent selection and isolation still require a complete seed plan.

[^naro-nakati-seed-guide]: [National Agricultural Research Organisation — Nakati (Solanum aethiopicum): Seed Production Guide; repository dated 2017](https://naroinfohub.naro.go.ug/LoadPDF/repPDF.ashx?Id=1698&download=1).


For genotype selection and interpretation of another field layout, see [Ugandan preference evidence](shum-variety-selection.md). It does not supply a full nursery method.


## Ugandan nursery care evidence

<a id="nursery-water"></a>
EcoAgric advises watering immediately after sowing and continuing regular watering and bed monitoring.[^ecoagric-nakati2020]

<a id="nursery-cover"></a>
The training advises a grass cover to reduce moisture loss before its post-germination shade stage.[^ecoagric-nakati2020]

<a id="nursery-shade"></a>
After germination, EcoAgric advises shade arranged east–west to protect seedlings from direct sunlight.[^ecoagric-nakati2020]

<a id="nursery-harden"></a>
EcoAgric advises gradual hardening as seedlings grow before moving them to field conditions.[^ecoagric-nakati2020]

These directions belong to a training account for nakati kitchen gardens, without a named cultivar. They supply care principles, not a complete nursery specification: cover thickness/removal timing, shade transmission and height, water volume and a hardening schedule are absent. Obtain these details from the planting-stock supplier or local nursery adviser before implementing the route. Inspect emergence, surface moisture and seedling condition when reviewing care; persistently wet soil, drying and seedling collapse need separate investigation, not a fixed watering increase.

The report's two-week transplant interval has no clear starting event or readiness stage, so it is not adopted. Its two field spacings depend on unspecified variety/fertility decisions and do not replace the PROTA layout above. Unspecified fertilizer and pesticide directions are also excluded. No seedling-survival or yield result is inferred from participants' stated readiness to start gardens.

[^ecoagric-nakati2020]: [EcoAgric Uganda (1 March 2020) — GAP training of Nakatii](https://ecoagricuganda.wordpress.com/2020/03/01/gap-training-of-nakatii/).
