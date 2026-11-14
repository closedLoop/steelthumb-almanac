---
type: Procedure
title: Harvest green allspice berries
description: Stage selection and small-batch collection before measured processing.
status: draft
sources:
- id: tnau-allspice
  title: TNAU — Allspice
  resource: https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_allspice.html
- id: nparks-allspice
  title: NParks — Pimenta dioica
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/6/0/6085
- id: jacra-pimento
  title: JACRA — Growing of Pimento Trees
  resource: https://jacra.org/wp-content/uploads/2022/10/Pimento-Training-Material_April4.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: Harvest fully developed berries while they are still green.
    applicability:
      conditions: Dry-spice endpoint, before full fruit ripening.
    evidence:
    - source_id: tnau-allspice
      relation: supports
      locator: Harvesting
  - id: ripening
    kind: descriptive
    statement: Allspice berries turn purple to black as they ripen.
    applicability:
      conditions: Distinguish full ripening from the green spice-harvest stage.
    evidence:
    - source_id: nparks-allspice
      relation: supports
      locator: Description and Ethnobotany — Fruit
  - id: drying-weather
    kind: recommendation
    statement: During sun drying, turn berries regularly and protect them from rain and heavy dew.
    applicability:
      conditions: Handling principle only; not a complete validated drying process.
    evidence:
    - source_id: jacra-pimento
      relation: supports
      locator: PDF page 11 — Curing of Berries
  relations:
  - predicate: applies_to
    target: /crops/allspice.md
---

# Harvest green allspice berries

Use an authenticated bearing tree, clean containers and safe access to reachable clusters. Arrange a processing destination before harvest. The tree's age or a calendar month alone is not a berry-readiness test.

<a id="stage"></a>
Harvest fully developed berries while they are still green.[^tnau-allspice]

<a id="ripening"></a>
Allspice berries turn purple to black as they ripen.[^nparks-allspice]

Editorial small-batch collection: inspect several clusters, select full-sized green fruit, support the twig and detach clusters with clean hand tools without tearing major branches. This practical handling proposal is not a tested harvesting-device protocol. Keep fallen, damaged or decayed material separate. Label the batch with tree identity, date and observed stage. High-canopy harvesting needs a separately planned access method.

## Processing handoff

<a id="drying-weather"></a>
During sun drying, turn berries regularly and protect them from rain and heavy dew.[^jacra-pimento]

The JACRA guide describes Jamaican sun curing and an export moisture target, but does not establish a measurement method, household drying control or validated shelf life. Do not declare a batch shelf-stable from elapsed days, color or sound. Drying, moisture verification, packaging and storage require a complete researched procedure. No rescue method for moldy berries is supplied.

Record harvested mass separately from finished dry mass; neither is inferred from the other here. [Care](establish-and-care-for-allspice.md) · [Crop](../crops/allspice.md).


[^tnau-allspice]: [TNAU — Allspice](https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_allspice.html).
[^nparks-allspice]: [NParks — Pimenta dioica](https://www.nparks.gov.sg/florafaunaweb/flora/6/0/6085).
[^jacra-pimento]: [JACRA — Growing of Pimento Trees](https://jacra.org/wp-content/uploads/2022/10/Pimento-Training-Material_April4.pdf).
