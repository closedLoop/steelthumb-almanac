---
type: Cultivar
title: Oca INIA 407 K’eny Rojo
description: Historical Puno cultivar identity and regional management settings.
status: draft
sources:
- id: inia-oca407
  title: INIA, Estación Experimental Agraria Illpa–Puno — INIA 407 K’eny Rojo, Plegable 17, October 2004
  resource: https://repositorio.inia.gob.pe/bitstreams/c35f3ef3-1e8e-4440-a810-87d662a41003/download
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: INIA 407 K’eny Rojo is a clonally selected Oxalis tuberosa cultivar released to growers
      in 2004.
    applicability:
      conditions: INIA 407 K’eny Rojo, historical 2004 Illpa–Puno rainfed cultivar guidance; not a current
        universal planting recommendation.
    evidence:
    - source_id: inia-oca407
      relation: supports
      locator: PDF page 1, Introducción and Origen
  - id: region
    kind: descriptive
    statement: The leaflet places its adaptation in the circumlacustrine zone of Puno.
    applicability:
      conditions: INIA 407 K’eny Rojo, historical 2004 Illpa–Puno rainfed cultivar guidance; not a current
        universal planting recommendation.
    evidence:
    - source_id: inia-oca407
      relation: supports
      locator: PDF page 2, Adaptación agroecológica
  - id: season
    kind: recommendation
    statement: The leaflet recommends planting by mid-September with enough soil moisture for establishment.
    applicability:
      conditions: INIA 407 K’eny Rojo, historical 2004 Illpa–Puno rainfed cultivar guidance; not a current
        universal planting recommendation.
    evidence:
    - source_id: inia-oca407
      relation: supports
      locator: PDF page 2, Época de siembra and Sistema de siembra
  - id: stations
    kind: recommendation
    statement: Its rainfed layout uses 0.30 m between planting stations.
    applicability:
      conditions: INIA 407 K’eny Rojo, historical 2004 Illpa–Puno rainfed cultivar guidance; not a current
        universal planting recommendation.
    evidence:
    - source_id: inia-oca407
      relation: supports
      locator: PDF page 2, Densidad de siembra
    quantity:
      property: planting_station_spacing
      unit: m
      value: 0.3
      basis: Distance between golpes (tuber planting stations); leaflet does not specify tubers per station.
  - id: rows
    kind: recommendation
    statement: Its furrows are spaced 0.80 m apart.
    applicability:
      conditions: INIA 407 K’eny Rojo, historical 2004 Illpa–Puno rainfed cultivar guidance; not a current
        universal planting recommendation.
    evidence:
    - source_id: inia-oca407
      relation: supports
      locator: PDF page 2, Densidad de siembra
    quantity:
      property: furrow_spacing
      unit: m
      value: 0.8
      basis: Historical named-cultivar rainfed field layout.
  - id: earth
    kind: recommendation
    statement: The leaflet schedules earthing up 60–70 days after planting.
    applicability:
      conditions: INIA 407 K’eny Rojo, historical 2004 Illpa–Puno rainfed cultivar guidance; not a current
        universal planting recommendation.
    evidence:
    - source_id: inia-oca407
      relation: supports
      locator: PDF page 2, Aporque
    quantity:
      property: earthing_up_time
      unit: day
      min: 60
      max: 70
      basis: Days after planting in the 2004 named-cultivar guidance.
  relations:
  - predicate: cultivar_of
    target: /crops/oca.md
---

# Oca INIA 407 K’eny Rojo

<a id="identity"></a>
INIA 407 K’eny Rojo is a clonally selected Oxalis tuberosa cultivar released to growers in 2004.[^inia-oca407]

<a id="region"></a>
The leaflet places its adaptation in the circumlacustrine zone of Puno.[^inia-oca407]

<a id="season"></a>
The leaflet recommends planting by mid-September with enough soil moisture for establishment.[^inia-oca407]

<a id="stations"></a>
Its rainfed layout uses 0.30 m between planting stations.[^inia-oca407]

<a id="rows"></a>
Its furrows are spaced 0.80 m apart.[^inia-oca407]

<a id="earth"></a>
The leaflet schedules earthing up 60–70 days after planting.[^inia-oca407]

This selection belongs to [oca](../crops/oca.md). Obtain true-to-name planting stock and current local guidance before using the historical schedule. A September date in Puno cannot be transplanted into a northern-hemisphere calendar. The source's adaptation zone is not proof of suitability for every high-elevation garden.

## Route decisions still needed

Confirm local rainfall, planting depth, planting-station contents, stock health, nutrients and seasonal management with the supplier or local adviser. The leaflet does not supply a complete operational route here. Its fertilizer amounts, yield tables and broad pest-tolerance statement are not adopted. Its food composition table has unclear fresh/dry bases and is not a food profile.

The later [INIA conservation harvest task](../procedures/harvest-oca-andes.md) is regional guidance, not a trial of this cultivar. Do not automatically transfer the [maritime field layout](../procedures/plant-care-oca-maritime.md) or a temperate frost calendar to this Puno entry. Containers, protected/soilless production and cultivar-specific cooking remain unassessed. [Source scope](../sources/oca-research.md).


[^inia-oca407]: [INIA, Estación Experimental Agraria Illpa–Puno — INIA 407 K’eny Rojo, Plegable 17, October 2004](https://repositorio.inia.gob.pe/bitstreams/c35f3ef3-1e8e-4440-a810-87d662a41003/download).
