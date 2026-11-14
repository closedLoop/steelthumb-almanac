---
type: Procedure
title: Grow and lift achira in the Huila field route
description: Initial Colombian field establishment, maintenance and manual rhizome harvest for starch
  production.
status: draft
sources:
- id: corpoica-achira2003
  title: 'Caicedo Díaz, Rozo Wilches and Rengifo Benítez — La achira: alternativa agroindustrial para
    áreas de economía campesina (2003)'
  resource: https://repository.agrosavia.co/server/api/core/bitstreams/e6bf880d-1c6a-4a2d-9abe-b5f3fdce06d4/content
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stock
    kind: recommendation
    statement: Choose young lateral rhizomes with vigorous buds from healthy plants.
    applicability:
      conditions: CORPOICA/PRONATTA 2003 Huila, Colombia, field achira for rhizome starch; local ecotype
        and conditions required.
    evidence:
    - source_id: corpoica-achira2003
      relation: supports
      locator: Section 7.4, printed p.40
  - id: layout
    kind: recommendation
    statement: Use 1 m rows with plants 0.5, 0.75 or 1 m apart for low, medium or tall cultivars respectively.
    applicability:
      conditions: CORPOICA/PRONATTA 2003 Huila, Colombia, field achira for rhizome starch; local ecotype
        and conditions required.
    evidence:
    - source_id: corpoica-achira2003
      relation: supports
      locator: Section 7.7, printed pp.40–41
    quantity:
      property: row_spacing
      unit: m
      value: 1
      basis: Huila layout; plant spacing 0.5/0.75/1 m follows cultivar stature.
  - id: plant
    kind: recommendation
    statement: Plant rhizomes 10 cm below soil level and cover completely.
    applicability:
      conditions: CORPOICA/PRONATTA 2003 Huila, Colombia, field achira for rhizome starch; local ecotype
        and conditions required.
    evidence:
    - source_id: corpoica-achira2003
      relation: supports
      locator: Sections 7.7 and 7.9, printed p.41
    quantity:
      property: reported_planting_depth
      unit: cm
      value: 10
      basis: Source says below soil level without defining top-versus-base datum; not a hole-depth measurement.
  - id: water
    kind: recommendation
    statement: Provide irrigation when rainfall is absent or low during establishment and growth.
    applicability:
      conditions: CORPOICA/PRONATTA 2003 Huila, Colombia, field achira for rhizome starch; local ecotype
        and conditions required.
    evidence:
    - source_id: corpoica-achira2003
      relation: supports
      locator: Section 8.4, printed p.44
  - id: drain
    kind: recommendation
    statement: Provide well-drained soil and assess the need for drainage works.
    applicability:
      conditions: CORPOICA/PRONATTA 2003 Huila, Colombia, field achira for rhizome starch; local ecotype
        and conditions required.
    evidence:
    - source_id: corpoica-achira2003
      relation: supports
      locator: Section 8.5, printed p.44
  - id: weed
    kind: recommendation
    statement: Prioritize weed control during the first 60 days.
    applicability:
      conditions: CORPOICA/PRONATTA 2003 Huila, Colombia, field achira for rhizome starch; local ecotype
        and conditions required.
    evidence:
    - source_id: corpoica-achira2003
      relation: supports
      locator: Section 8.1, printed p.43
    quantity:
      property: priority_weed_control_period
      unit: day
      value: 60
      basis: Early crop period; depends on agroecological conditions.
  - id: ready
    kind: descriptive
    statement: The manual associates rhizome maturity with completed development, dried capsules and seeds,
      and declining stems.
    applicability:
      conditions: CORPOICA/PRONATTA 2003 Huila, Colombia, field achira for rhizome starch; local ecotype
        and conditions required.
    evidence:
    - source_id: corpoica-achira2003
      relation: supports
      locator: Section 11.1, printed p.49
  - id: lift
    kind: recommendation
    statement: Lift with a spade or digging bar, shake off soil, then cut at stem bases to separate rhizomes.
    applicability:
      conditions: CORPOICA/PRONATTA 2003 Huila, Colombia, field achira for rhizome starch; local ecotype
        and conditions required.
    evidence:
    - source_id: corpoica-achira2003
      relation: supports
      locator: Section 11.2, printed p.49
  - id: clean
    kind: recommendation
    statement: Remove soil and dry debris before transport to processing.
    applicability:
      conditions: CORPOICA/PRONATTA 2003 Huila, Colombia, field achira for rhizome starch; local ecotype
        and conditions required.
    evidence:
    - source_id: corpoica-achira2003
      relation: supports
      locator: Section 11.2, printed p.49
  - id: seed-exception
    kind: descriptive
    statement: The manual reports absent seed formation in Nativa 1 and Verde o Lisa.
    applicability:
      conditions: Named ecotype observations in the Colombian manual, not proof of universal sterility.
    evidence:
    - source_id: corpoica-achira2003
      relation: supports
      locator: Sections 5.3 and 5.4, printed pp.29–30
  relations:
  - predicate: applies_to
    target: /crops/achira.md
---

# Grow and lift achira in the Huila field route


## Scope and prerequisites

For identified [achira](../crops/achira.md) planting rhizomes in conditions comparable to the source region. Choose the ecotype and seasonal window with local advice. Have prepared soil, irrigation access, tools and a destination for the intended harvested material. Resolve stock preparation, orientation, the planting-depth reference point and a soil-test-based fertility plan before planting. This draft does not supply a starch extraction or edible-product release method.

## Establish

<a id="stock"></a>
Choose young lateral rhizomes with vigorous buds from healthy plants.[^corpoica-achira2003]

<a id="layout"></a>
Use 1 m rows with plants 0.5, 0.75 or 1 m apart for low, medium or tall cultivars respectively.[^corpoica-achira2003]

<a id="plant"></a>
Plant rhizomes 10 cm below soil level and cover completely.[^corpoica-achira2003]

The layout requires a known mature plant stature. Ask the stock supplier rather than assigning a class from the current size of a small propagule. Record the actual geometry and depth reference used. Soil slope and fertility require local layout judgment; no density optimum is claimed outside the manual's setting.

## Maintain and investigate

<a id="water"></a>
Provide irrigation when rainfall is absent or low during establishment and growth.[^corpoica-achira2003]

<a id="drain"></a>
Provide well-drained soil and assess the need for drainage works.[^corpoica-achira2003]

<a id="weed"></a>
Prioritize weed control during the first 60 days.[^corpoica-achira2003]

Choose irrigation amounts from local soil and weather observations; the source does not establish a fixed home-garden volume. Record delayed emergence, dry soil, standing water and damaged propagules separately. Investigate the observed cause before replanting; seek local diagnosis for unexplained decay. These are editorial observation prompts, not validated disease-identification rules.

## Assess and harvest

<a id="ready"></a>
The manual associates rhizome maturity with completed development, dried capsules and seeds, and declining stems.[^corpoica-achira2003]

<a id="lift"></a>
Lift with a spade or digging bar, shake off soil, then cut at stem bases to separate rhizomes.[^corpoica-achira2003]

<a id="clean"></a>
Remove soil and dry debris before transport to processing.[^corpoica-achira2003]

<a id="seed-exception"></a>
The manual reports absent seed formation in Nativa 1 and Verde o Lisa.[^corpoica-achira2003]

Editorial consequence: seed drying is not a required harvest criterion for [Nativa 1](../cultivars/achira-nativa-1.md) or [Verde o Lisa](../cultivars/achira-verde-o-lisa.md). Resolve maturity from local ecotype guidance and rhizome development instead.

Interpret decline alongside planting date, ecotype and recent weather. A single wilting plant does not establish maturity. This draft does not use blue coloration in a cut rhizome or a flowering count as a universal test, and supplies no fixed months-to-harvest promise.

Record rhizome condition, mechanical damage and the actual lifting date. Harvesting ends here; lifting and cleaning alone do not establish a food-ready product. Before production intended for consumption, obtain a separately supported cooking or starch-processing method; the [food-route guide](../guides/achira-food-pathways.md) identifies missing inputs. [Source boundaries](../sources/achira-research.md) retain unreviewed processing and cultivar work.


[^corpoica-achira2003]: [Caicedo Díaz, Rozo Wilches and Rengifo Benítez — La achira: alternativa agroindustrial para áreas de economía campesina (2003)](https://repository.agrosavia.co/server/api/core/bitstreams/e6bf880d-1c6a-4a2d-9abe-b5f3fdce06d4/content).
