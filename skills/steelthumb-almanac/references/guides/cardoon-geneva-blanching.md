---
type: Guide
title: Geneva cardoon blanching branches
description: Field and protected light-exclusion methods with source-specific quality criteria.
status: draft
sources:
- id: ofag-cardon2020
  title: Swiss Federal Office for Agriculture — Cardon épineux genevois, cahier des charges (amended 8
    June 2020)
  resource: https://www.blw.admin.ch/dam/fr/sd-web/A1i7eA3ONcom/Cardon%20%C3%A9pineux%20genevois%20Cahier%20des%20charges.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: field
    kind: descriptive
    statement: For field blanching from September, the specification covers each plant with a black plastic
      bag for 10–30 days, depending on weather.
    applicability:
      conditions: OFAG 2020 Geneva cardoon product specification; Cardon argenté épineux de Plainpalais
        stock, regional production branches rather than universal optima.
    evidence:
    - source_id: ofag-cardon2020
      relation: supports
      locator: Article 12(2)(a), page 4
    quantity:
      property: field_blanching_duration
      unit: day
      min: 10
      max: 30
      basis: Geneva field branch beginning September; climate-dependent duration.
  - id: protected
    kind: descriptive
    statement: From November, its cellar, pit or plastic-shelter branch uses replanted or rootballed plants
      at 10–15°C for 15–25 days.
    applicability:
      conditions: OFAG 2020 Geneva cardoon product specification; Cardon argenté épineux de Plainpalais
        stock, regional production branches rather than universal optima.
    evidence:
    - source_id: ofag-cardon2020
      relation: supports
      locator: Article 12(2)(b), page 4
    quantity:
      property: protected_blanching_temperature
      unit: degC
      min: 10
      max: 15
      basis: Protected branch; duration 15–25 days, starting November in Geneva.
  - id: readiness
    kind: descriptive
    statement: The specification excludes underdeveloped plants before blanching.
    applicability:
      conditions: OFAG 2020 Geneva cardoon product specification; Cardon argenté épineux de Plainpalais
        stock, regional production branches rather than universal optima.
    evidence:
    - source_id: ofag-cardon2020
      relation: supports
      locator: Article 17(1), page 5
  - id: quality
    kind: descriptive
    statement: Finished stalks must be uniformly blanched and firm, without rot or slug damage; green
      portions and red ribs are removed.
    applicability:
      conditions: OFAG 2020 Geneva cardoon product specification; Cardon argenté épineux de Plainpalais
        stock, regional production branches rather than universal optima.
    evidence:
    - source_id: ofag-cardon2020
      relation: supports
      locator: Article 17(3), page 5
---

# Geneva cardoon blanching branches

Use this reference with [Cardon argenté épineux de Plainpalais](../cultivars/cardoon-argente-epineux-plainpalais.md) and the broader [cardoon hub](../crops/cardoon.md). It summarizes horticultural provisions of a dated regional product specification. These are prescribed production conditions, not trial results demonstrating optimal settings.

<a id="field"></a>
For field blanching from September, the specification covers each plant with a black plastic bag for 10–30 days, depending on weather.[^ofag-cardon2020]

<a id="protected"></a>
From November, its cellar, pit or plastic-shelter branch uses replanted or rootballed plants at 10–15°C for 15–25 days.[^ofag-cardon2020]

<a id="readiness"></a>
The specification excludes underdeveloped plants before blanching.[^ofag-cardon2020]

<a id="quality"></a>
Finished stalks must be uniformly blanched and firm, without rot or slug damage; green portions and red ribs are removed.[^ofag-cardon2020]

## Interpret the branches separately

The temperature range belongs to the protected branch; it is not supplied for the outdoor bag method. Do not average either duration with the [Porto Spineless task](../procedures/blanch-and-harvest-cardoon.md). The Geneva months also require local seasonal interpretation before any use elsewhere.

The quality criteria make elapsed time insufficient by itself. They do not supply an exact developmental size before treatment, a sampling frequency, or a guaranteed food-safety endpoint. Horticultural blanching remains distinct from cooking and preservation.

## Work needed before a complete procedure

Resolve lifting/root handling, replanting depth, substrate, irrigation, ventilation and the actual physical cutting step. Establish how the proposed structure would maintain its conditions and how deterioration would be detected during treatment. The inspected clauses do not justify a hydroponic or aquaponic recipe, nor do they prove that any dark household location reproduces the system.

Editorial records for a later documented attempt should include stock/strain, growing site, developmental condition, lifting date if applicable, method, temperatures and stalk condition. Record failures and discarded material separately from accepted harvest. The source's standards are not observed outcomes in this almanac.

[Source scope](../sources/cardoon-research.md#geneva). Food processing and product certification remain outside this horticultural reference.


[^ofag-cardon2020]: [Swiss Federal Office for Agriculture — Cardon épineux genevois, cahier des charges (amended 8 June 2020)](https://www.blw.admin.ch/dam/fr/sd-web/A1i7eA3ONcom/Cardon%20%C3%A9pineux%20genevois%20Cahier%20des%20charges.pdf).
