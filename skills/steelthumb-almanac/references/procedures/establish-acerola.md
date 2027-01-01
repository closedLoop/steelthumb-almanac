---
type: Procedure
title: Transplant nursery-grown acerola into prepared ground
description: Brazilian field-transplant steps for acclimated nursery plants, with local spacing, soil preparation
  and long-term care as explicit prerequisites.
status: draft
tags:
- procedure
- establishment
- acerola
- malpighiaceae
sources:
- id: embrapa-doc253
  title: Ana Lúcia Borges (technical editor) and coauthors — Boas práticas agrícolas para produção orgânica de acerola,
    Documentos 253 (June 2022)
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1144495/1/Documento253-AnaLucia-2022-AINFO-1-1.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/acerola.md
  claims:
  - id: brazil-nursery-height
    kind: recommendation
    statement: Use nursery plants 25–40 cm high.
    applicability:
      conditions: Embrapa Documentos 253 (2022), Brazilian organic acerola ground plantings; prepared site and nursery
        stock, not containers.
    evidence:
    - source_id: embrapa-doc253
      relation: supports
      locator: Printed p. 45, Preparo da muda para plantio
    quantity:
      property: nursery_plant_height_at_transplant
      unit: cm
      min: 25
      max: 40
  - id: brazil-sun-acclimation
    kind: recommendation
    statement: Start gradually removing nursery shade 3–4 weeks before transplanting.
    applicability:
      conditions: Embrapa Documentos 253 (2022), Brazilian organic acerola ground plantings; prepared site and nursery
        stock, not containers.
    evidence:
    - source_id: embrapa-doc253
      relation: supports
      locator: Printed p. 45, Preparo da muda para plantio
    quantity:
      property: shade_reduction_start_before_transplant
      unit: week
      min: 3
      max: 4
  - id: brazil-planting-weather
    kind: recommendation
    statement: Prefer rainy-season planting on cloudy days or cooler hours.
    applicability:
      conditions: Embrapa Documentos 253 (2022), Brazilian organic acerola ground plantings; prepared site and nursery
        stock, not containers.
    evidence:
    - source_id: embrapa-doc253
      relation: supports
      locator: Printed p. 45, Plantio
  - id: brazil-hole-side
    kind: recommendation
    statement: Prepare cubical planting holes with 40–60 cm sides, depending on soil.
    applicability:
      conditions: Embrapa Documentos 253 (2022), Brazilian organic acerola ground plantings; prepared site and nursery
        stock, not containers.
    evidence:
    - source_id: embrapa-doc253
      relation: supports
      locator: Printed p. 46, planting-hole dimensions
    quantity:
      property: cubical_planting_hole_side_length
      unit: cm
      min: 40
      max: 60
  - id: brazil-break-hardened-walls
    kind: recommendation
    statement: Break hardened inner hole walls left by augering.
    applicability:
      conditions: Embrapa Documentos 253 (2022), Brazilian organic acerola ground plantings; prepared site and nursery
        stock, not containers.
    evidence:
    - source_id: embrapa-doc253
      relation: supports
      locator: Printed p. 46, final sentence
  - id: brazil-collar-position
    kind: recommendation
    statement: Remove the container; center the plant with its collar level with or slightly above ground.
    applicability:
      conditions: Embrapa Documentos 253 (2022), Brazilian organic acerola ground plantings; prepared site and nursery
        stock, not containers.
    evidence:
    - source_id: embrapa-doc253
      relation: supports
      locator: Printed p. 49, Plantio; p. 50 Figure 26
  - id: brazil-backfill-and-basin
    kind: recommendation
    statement: Firm surrounding soil, form a watering basin and add plant mulch.
    applicability:
      conditions: Embrapa Documentos 253 (2022), Brazilian organic acerola ground plantings; prepared site and nursery
        stock, not containers.
    evidence:
    - source_id: embrapa-doc253
      relation: supports
      locator: Printed p. 49, Plantio
  - id: brazil-initial-water
    kind: recommendation
    statement: Apply 10–20 L per plant immediately after planting; continue watering if subsequent days lack rain.
    applicability:
      conditions: Embrapa Documentos 253 (2022), Brazilian organic acerola ground plantings; prepared site and nursery
        stock, not containers.
    evidence:
    - source_id: embrapa-doc253
      relation: supports
      locator: Printed p. 49, final two sentences
    quantity:
      property: initial_postplant_water_per_plant
      unit: L
      min: 10
      max: 20
---

# Transplant nursery-grown acerola into prepared ground

For known cultivated [acerola](../crops/acerola.md), following Embrapa's Brazilian field method. This task moves nursery stock into **already prepared ground**. It is not a cutting, grafting, container or complete orchard-management recipe. [Identity and propagation checks](../guides/acerola-identity-and-propagation.md) come first.

## Prerequisites

Have a nursery-acclimated plant, an approved local layout, prepared soil, a site-specific amendment plan, plant mulch, digging tools and measured irrigation water. Confirm site suitability with local extension before using this warm-season field route. Stop if drainage, fertility, rootstock health or cultivar identity remains unresolved; a universal lime or fertilizer dose is not supplied here. The [source record](../sources/acerola-research.md) identifies the relevant next evidence.

<a id="rootstock-and-cuttings"></a>
<a id="brazil-nursery-height"></a>
<a id="brazil-sun-acclimation"></a>
1. Confirm **25–40 cm nursery height** and gradual shade removal **starting 3–4 weeks before planting**.[^embrapa-doc253] Ask the nursery for the acclimation history; height alone is not proof of readiness.

<a id="brazil-planting-weather"></a>
2. Prefer the rainy season and cloudy/cooler planting hours.[^embrapa-doc253] This page supplies no winter planting or frost-survival rule.

<a id="soil-ph-liming"></a>
<a id="spacing-and-bees"></a>
<a id="brazil-hole-side"></a>
<a id="brazil-break-hardened-walls"></a>
3. At the planned location, prepare a **40–60 cm-sided cubical hole**, soil-dependent. Break any auger-hardened walls.[^embrapa-doc253] Hole depth is not burial depth. Complete the site-specific soil preparation before positioning the plant.

<a id="brazil-collar-position"></a>
4. Remove the pot/bag and center the plant; set the **collar level with or slightly above the ground**.[^embrapa-doc253]

<a id="feeding-and-pruning"></a>
<a id="brazil-backfill-and-basin"></a>
5. Firm soil around it, form a basin and add plant mulch.[^embrapa-doc253]

<a id="brazil-initial-water"></a>
6. Water with **10–20 L per plant initially**; continue watering if rain does not follow.[^embrapa-doc253] This is an initial field application, not a daily rate or a container volume.

<a id="diagnostics-nematodes-flies"></a>
## Follow-up and unresolved care

Editorial follow-up: inspect collar position after settling. If it has sunk, compare it with the original ground level and ask the grower to correct the placement before further backfilling. For slow infiltration, check whether hole walls remained compacted and obtain a drainage assessment; do not keep adding the initial water volume blindly. Record the condition after correction and the next irrigation/rain.

Persistent wilting, yellowing, root lesions or galls need a diagnostic assessment. These observations do not identify a nematode species, and a grafted plant is not automatically resistant. Obtain a local nursery/diagnostic-laboratory sampling plan before choosing treatment or replacement material.

Continue with the site's irrigation and nutrient plans. The [low-canopy training task](train-acerola-low-canopy.md) adds one framework option for established young plants; mature pruning remains separate work. This source excerpt does not specify their complete operating inputs. Later picking links to the [separate harvest task](harvest-acerola.md); the two regional references are an editorial connection, not one validated growing trial.

[^embrapa-doc253]: [Ana Lúcia Borges (technical editor) and coauthors — Boas práticas agrícolas para produção orgânica de acerola, Documentos 253 (June 2022)](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1144495/1/Documento253-AnaLucia-2022-AINFO-1-1.pdf).
