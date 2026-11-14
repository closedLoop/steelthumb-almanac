---
type: Procedure
title: Harvest mature endive heads
description: Select the intended head endpoint and cut above the root attachment.
status: draft
sources:
- id: johnny-endive
  title: 'Johnny’s Selected Seeds — Chicory: Endive & Escarole, Key Growing Information'
  resource: https://www.johnnyseeds.com/growers-library/vegetables/chicory/chicory-endive-escarole-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cut
    kind: recommendation
    statement: Cut the whole head with a knife just above the root attachment.
    applicability:
      conditions: Cichorium endivia mature-head production; UK RHS route where calendar is specified,
        with separately labeled supplier alternatives.
    evidence:
    - source_id: johnny-endive
      relation: supports
      locator: HARVEST
  - id: maturity-basis
    kind: descriptive
    statement: Johnny’s maturity figures are from transplanting; its direct-sown adjustment adds 14–21
      days.
    applicability:
      conditions: Cichorium endivia mature-head production; UK RHS route where calendar is specified,
        with separately labeled supplier alternatives.
    evidence:
    - source_id: johnny-endive
      relation: supports
      locator: DAYS TO MATURITY
    quantity:
      property: direct_sown_maturity_adjustment
      unit: day
      min: 14
      max: 21
      basis: Add to an actual named cultivar transplant-based estimate; none selected here.
  relations:
  - predicate: applies_to
    target: /crops/endive.md
---

# Harvest mature endive heads

Identify the [endive/escarole cultivar](../crops/endive.md) and its intended mature-head endpoint. Have a sharp knife and clean harvest container. If choosing blanched heads, use the [pale/tender readiness cue](blanch-endive.md#ready) and harvest promptly; otherwise use the packet’s mature-head description and inspect quality.

<a id="cut"></a>
Cut the whole head with a knife just above the root attachment.[^johnny-endive]

<a id="maturity-basis"></a>
Johnny’s maturity figures are from transplanting; its direct-sown adjustment adds 14–21 days.[^johnny-endive]

Named references now include [Benefine](../cultivars/endive-benefine.md) and [Eros](../cultivars/escarole-eros.md). Use their actual product-specific maturity bases and adjustments; Benefine has unresolved supplier disagreement, and its Johnny’s page differs from the general adjustment above. This is a supplier cutting action used with the UK growing/blanching route, a disclosed source combination. Record size, stage, date and any flowering, decay or pest injury. A baby-leaf repeated-cutting method, second head crop, cooling/washing process and storage duration require their own evidence; none is implied by this fresh-harvest action. [Sources](../sources/endive-research.md).


[^johnny-endive]: [Johnny’s Selected Seeds — Chicory: Endive & Escarole, Key Growing Information](https://www.johnnyseeds.com/growers-library/vegetables/chicory/chicory-endive-escarole-key-growing-information.html).
