---
type: Procedure
title: 'Plant Puca and Quillu melloco: Ecuadorian release guidance'
description: Historical named-cultivar layout and seasonal cue, with current local inputs required.
status: draft
sources:
- id: iniap-melloco1994
  title: Carlos Caicedo V., Carlos Nieto C., Cecilia Monteros J., Carlos Yánez G., Marco Rivera M., Carlos
    Vimos N. and Milton Haro A. — Puca Melloco y Quillu Melloco, INIAP Plegable 140, May 1994
  resource: https://repositorio.iniap.gob.ec/bitstreams/6f11f2ff-25d6-4777-b34a-fc0b1c66f741/download
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stock
    kind: recommendation
    statement: Use sprouted planting tubers.
    applicability:
      conditions: INIAP 1994 release guidance for Puca Melloco and Quillu Melloco in Ecuador’s Sierra;
        historical source, not current stock availability or universal climate suitability.
    evidence:
    - source_id: iniap-melloco1994
      relation: supports
      locator: PDF page 5, Estado de semilla
  - id: season
    kind: descriptive
    statement: The bulletin gives October–December as the usual planting period.
    applicability:
      conditions: INIAP 1994 release guidance for Puca Melloco and Quillu Melloco in Ecuador’s Sierra;
        historical source, not current stock availability or universal climate suitability.
    evidence:
    - source_id: iniap-melloco1994
      relation: supports
      locator: PDF page 5, Época de siembra
  - id: rows
    kind: recommendation
    statement: Space furrows 80–100 cm apart.
    applicability:
      conditions: INIAP 1994 release guidance for Puca Melloco and Quillu Melloco in Ecuador’s Sierra;
        historical source, not current stock availability or universal climate suitability.
    evidence:
    - source_id: iniap-melloco1994
      relation: supports
      locator: PDF page 6, Distancia entre surcos
    quantity:
      property: furrow_spacing
      unit: cm
      min: 80
      max: 100
      basis: Historical named-cultivar Ecuadorian field guidance.
  - id: plants
    kind: recommendation
    statement: Space plants 30–50 cm apart.
    applicability:
      conditions: INIAP 1994 release guidance for Puca Melloco and Quillu Melloco in Ecuador’s Sierra;
        historical source, not current stock availability or universal climate suitability.
    evidence:
    - source_id: iniap-melloco1994
      relation: supports
      locator: PDF page 6, Distancia entre plantas
    quantity:
      property: plant_spacing
      unit: cm
      min: 30
      max: 50
      basis: Source says plants; tuber count per position is not specified.
  - id: depth
    kind: recommendation
    statement: The bulletin specifies a planting depth of 3–6 cm.
    applicability:
      conditions: INIAP 1994 release guidance for Puca Melloco and Quillu Melloco in Ecuador’s Sierra;
        historical source, not current stock availability or universal climate suitability.
    evidence:
    - source_id: iniap-melloco1994
      relation: supports
      locator: PDF page 6, Profundidad de siembra
    quantity:
      property: planting_depth
      unit: cm
      min: 3
      max: 6
      basis: Depth reference point is not defined; do not relabel as soil cover.
  - id: maturity
    kind: recommendation
    statement: Harvest when the foliage shows general senescence.
    applicability:
      conditions: INIAP 1994 release guidance for Puca Melloco and Quillu Melloco in Ecuador’s Sierra;
        historical source, not current stock availability or universal climate suitability.
    evidence:
    - source_id: iniap-melloco1994
      relation: supports
      locator: PDF page 7, Cosecha
  relations:
  - predicate: applies_to
    target: /crops/ulluco.md
---

# Plant Puca and Quillu melloco: Ecuadorian release guidance

First resolve [ulluco stock health and regional plant-health advice](../crops/ulluco.md#uk-advice). Obtain identified [Puca](../cultivars/ulluco-puca-melloco.md) or [Quillu](../cultivars/ulluco-quillu-melloco.md) stock; a matching tuber color alone is insufficient. Have prepared soil, labels, a water source and locally specified nutrition before planting. Confirm that the historic Sierra season fits the actual site and current stock.

<a id="stock"></a>
Use sprouted planting tubers.[^iniap-melloco1994]

<a id="season"></a>
The bulletin gives October–December as the usual planting period.[^iniap-melloco1994]

<a id="rows"></a>
Space furrows 80–100 cm apart.[^iniap-melloco1994]

<a id="plants"></a>
Space plants 30–50 cm apart.[^iniap-melloco1994]

<a id="depth"></a>
The bulletin specifies a planting depth of 3–6 cm.[^iniap-melloco1994]

<a id="maturity"></a>
Harvest when the foliage shows general senescence.[^iniap-melloco1994]

## Complete the local setup

Resolve the depth datum and tuber count per position with the supplier. Keep this layout separate from INIA’s grouped conservation planting; neither the four-tuber group nor its deeper soil cover belongs here by inheritance. Exact irrigation and a current soil-test-based fertilizer program remain missing. The historical nutrient formula and named pesticides are not supplied as present-day instructions.

Editorial implementation: mark the chosen spacing, plant to the clarified depth, retain the stock labels and record emergence and subsequent canopy growth. During care, distinguish dry soil from wilt persisting in moist soil; unexplained decline needs local diagnosis rather than automatic fertilizer addition. Record the intervention and later condition.

## Harvest follow-through

Check senescence against the expected local season and sample tubers before treating abnormal early yellowing as maturity. For the physical lifting and sorting sequence, the [Peruvian harvest task](harvest-ulluco-andes.md) is an explicitly editorial cross-source implementation; its regional maturity timing is not imported into this planting schedule. Follow the applicable stock-retention decision and resolve cooking or storage separately.

This remains a partial field route. Container geometry, fabric bags, protected production and nutrient-solution systems are unassessed. [Source notes](../sources/ulluco-research.md).


[^iniap-melloco1994]: [Carlos Caicedo V., Carlos Nieto C., Cecilia Monteros J., Carlos Yánez G., Marco Rivera M., Carlos Vimos N. and Milton Haro A. — Puca Melloco y Quillu Melloco, INIAP Plegable 140, May 1994](https://repositorio.iniap.gob.ec/bitstreams/6f11f2ff-25d6-4777-b34a-fc0b1c66f741/download).
