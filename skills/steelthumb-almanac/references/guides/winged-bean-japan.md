---
type: Guide
title: 'Winged bean in Japan: Okinawa and Nara routes'
description: Regional season and training guidance without conflating cultivar or climate.
status: draft
sources:
- id: jircas-urizun
  title: JIRCAS — Winged bean cultivar Urizun, undated cultivar record
  resource: https://www.jircas.go.jp/ja/patent/plant/urizun
- id: nara-wing
  title: Nara Prefecture Agricultural Research Center — Grow winged beans, page updated 14 April 2026
  resource: https://www.pref.nara.lg.jp/n128/43314.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: okinawa
    kind: recommendation
    statement: JIRCAS places Okinawa outdoor Urizun sowing in late March to early April, around 20°C air
      temperature.
    applicability:
      conditions: Okinawa outdoor cultivar route; not seed-zone temperature.
    evidence:
    - source_id: jircas-urizun
      relation: supports
      locator: Characteristics, second bullet
    quantity:
      property: season_air_temperature
      unit: degC
      value: 20
      basis: Approximate air temperature associated with regional sowing window.
  - id: nara-season
    kind: recommendation
    statement: Nara advises sowing from early May to mid-June after sufficient warming.
    applicability:
      conditions: Nara regional advice, cultivar unspecified.
    evidence:
    - source_id: nara-wing
      relation: supports
      locator: Growing paragraph beginning 種まき時期
  - id: pinch
    kind: recommendation
    statement: Nara pinches the main shoot near ten true leaves, then side shoots after retaining four
      or five leaves.
    applicability:
      conditions: Green-curtain growing route; not a yield comparison.
    evidence:
    - source_id: nara-wing
      relation: supports
      locator: Paragraph beginning 植え付け後
    quantity:
      property: main_shoot_pinching_stage
      unit: true_leaf
      value: 10
      basis: Approximate main-shoot stage; side-shoot instruction retained in statement.
---

# Winged bean in Japan: Okinawa and Nara routes

<a id="okinawa"></a>
JIRCAS places Okinawa outdoor Urizun sowing in late March to early April, around 20°C air temperature.[^jircas-urizun]

<a id="nara-season"></a>
Nara advises sowing from early May to mid-June after sufficient warming.[^nara-wing]

<a id="pinch"></a>
Nara pinches the main shoot near ten true leaves, then side shoots after retaining four or five leaves.[^nara-wing]

Choose the actual seed selection and region before using a calendar. Nara's general green-curtain advice is not a cultivar trial of Urizun. Its named stages can guide training of an established plant; record which shoot was pinched and inspect subsequent growth. Full local sowing depth, stand density, soil nutrition and irrigation still need a region-specific package. The [supplier sowing route](../procedures/plant-winged-bean.md) remains separately labeled.

For the original Urizun cultivar, use its [breeder evidence](../cultivars/winged-bean-urizun.md#tested-photoperiod) when assessing flowering response, while verifying seed identity. Do not apply a north-temperate calendar to Okinawa or assume the same calendar throughout Japan.

Use the [Japanese pod-harvest branch](../procedures/harvest-winged-bean-pods.md#urizun-stage) where its cultivar scope fits. [Protected-cultivation findings](winged-bean-protected-japan.md) preserve trial outcomes, including failures. Containers still need dimensions, medium and feeding evidence. [Japanese source inspection](../sources/winged-bean-japan-research.md) · [Crop](../crops/winged-bean.md).


[^jircas-urizun]: [JIRCAS — Winged bean cultivar Urizun, undated cultivar record](https://www.jircas.go.jp/ja/patent/plant/urizun).
[^nara-wing]: [Nara Prefecture Agricultural Research Center — Grow winged beans, page updated 14 April 2026](https://www.pref.nara.lg.jp/n128/43314.html).
