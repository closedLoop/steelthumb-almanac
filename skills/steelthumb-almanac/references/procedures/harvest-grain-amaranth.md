---
type: Procedure
title: Harvest and separate grain amaranth
description: Peruvian hand method and Ontario mechanical-harvest context with processing gaps.
status: draft
sources:
- id: inia-kiwicha2022
  title: Manual de manejo agronómico de kiwicha — Escalante Ortiz, Eugenio Leiva, Santa Cruz Padilla and
    Vásquez Orrillo, INIA, November 2022
  resource: https://repositorio.inia.gob.pe/server/api/core/bitstreams/3b953ff3-46cb-45b5-b3f9-f054ae28232b/content
- id: ontario-amaranth
  title: 'Specialty Cropportunities: Grain Amaranth — Ontario Ministry of Agriculture, Food and Rural
    Affairs, modified 17 October 2012'
  resource: https://www.omafra.gov.on.ca/CropOp/en/field_grain/spec_grains/gama.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ready
    kind: descriptive
    statement: The manual uses drying leaves and hard grain as harvest cues.
    applicability:
      conditions: INIA 2022 Peruvian kiwicha manual; general guidance, not an INIA 430-specific trial.
    evidence:
    - source_id: inia-kiwicha2022
      relation: supports
      locator: Printed p. 59, 10. Cosecha
  - id: cut
    kind: recommendation
    statement: Cut in the morning, about 20 cm above ground, and gather sheaves.
    applicability:
      conditions: INIA 2022 Peruvian kiwicha manual; general guidance, not an INIA 430-specific trial.
    evidence:
    - source_id: inia-kiwicha2022
      relation: supports
      locator: Printed p. 59, 10.1 Corte o siega
    quantity:
      property: cut_height
      unit: cm
      value: 20
      basis: Approximate height above soil in general kiwicha manual; not below panicle.
  - id: thresh
    kind: recommendation
    statement: Beat dry heads over cloth or tarp; small lots can be rubbed against rough material.
    applicability:
      conditions: INIA 2022 Peruvian kiwicha manual; general guidance, not an INIA 430-specific trial.
    evidence:
    - source_id: inia-kiwicha2022
      relation: supports
      locator: Printed p. 63, 11.1 Trilla o azotado
  - id: clean
    kind: recommendation
    statement: Separate debris with air or screens, cleaning screens between different grain lots.
    applicability:
      conditions: INIA 2022 Peruvian kiwicha manual; general guidance, not an INIA 430-specific trial.
    evidence:
    - source_id: inia-kiwicha2022
      relation: supports
      locator: Printed p. 65, 11.2 Limpieza y venteado
  - id: ontario-frost-harvest
    kind: recommendation
    statement: For its mechanical-harvest route, Ontario advises harvesting within 10 days after a killing
      frost.
    applicability:
      conditions: Ontario government field profile, last modified 2012; limited local experience, cultivar
        and local conditions require confirmation.
    evidence:
    - source_id: ontario-amaranth
      relation: supports
      locator: Additional Harvest Notes
    quantity:
      property: post_frost_harvest_limit
      unit: day
      value: 10
      basis: Maximum elapsed interval after frost kill in Ontario profile; not days after sowing or a
        requirement to wait for frost.
  relations:
  - predicate: applies_to
    target: /crops/grain-amaranth.md
---

# Harvest and separate grain amaranth

Prepare cutting tools, clean collection surfaces, drying space and lot labels for identified [grain amaranth](../crops/grain-amaranth.md). This hand method comes from the general kiwicha manual; pairing it with the INIA 430 establishment branch is an editorial combination, not a tested cultivar-specific system.

## Readiness and cutting

<a id="ready"></a>
The manual uses drying leaves and hard grain as harvest cues.[^inia-kiwicha2022]

<a id="cut"></a>
Cut in the morning, about 20 cm above ground, and gather sheaves.[^inia-kiwicha2022]

Examine seed and whole plants; foliage drying alone may need investigation. Compare maturity across heads and seek a grower's confirmation when grain condition is uncertain. Retain lot identity and separate abnormal material for assessment. Arrange protected drying and inspect air movement and heating; elapsed days alone do not establish a measured endpoint.

## Ontario mechanical-harvest context

<a id="ontario-frost-harvest"></a>
For its mechanical-harvest route, Ontario advises harvesting within 10 days after a killing frost.[^ontario-amaranth]

This does not make a mild frost a maturity test or establish that every cultivar will finish before local frost. Confirm actual crop condition and suitable harvesting equipment with a local grower. The profile does not close hand-harvest, drying calibration or food-processing decisions for an Ontario garden.

## Separate and inspect

<a id="thresh"></a>
Beat dry heads over cloth or tarp; small lots can be rubbed against rough material.[^inia-kiwicha2022]

<a id="clean"></a>
Separate debris with air or screens, cleaning screens between different grain lots.[^inia-kiwicha2022]

Trial a small portion, inspect heads for unremoved grain and discarded debris for seed losses, and adjust handling with an experienced operator. Source prose does not supply a screen aperture or machine speed here.

Before storage, obtain an appropriate moisture measurement method, calibration and lot-specific storage conditions. Neither the manual's percentage nor the cultivar sheet's range establishes a complete household food-storage protocol without those inputs. Cooking, popping and milling need their own preparation instructions; the crop's documented food uses do not make freshly threshed seed ready to eat. [Source review](../sources/grain-amaranth-research.md) retains these gaps.


[^inia-kiwicha2022]: [Manual de manejo agronómico de kiwicha — Escalante Ortiz, Eugenio Leiva, Santa Cruz Padilla and Vásquez Orrillo, INIA, November 2022](https://repositorio.inia.gob.pe/server/api/core/bitstreams/3b953ff3-46cb-45b5-b3f9-f054ae28232b/content).

[^ontario-amaranth]: [Specialty Cropportunities: Grain Amaranth — Ontario Ministry of Agriculture, Food and Rural Affairs, modified 17 October 2012](https://www.omafra.gov.on.ca/CropOp/en/field_grain/spec_grains/gama.html).

## After producing edible cleaned grain

[Boiling](boil-grain-amaranth.md) and [small-batch popping](pop-grain-amaranth.md) are separately sourced household methods. They do not close the drying/storage or food-suitability checks for harvested grain.
