---
type: Cultivar
title: Arka Anamika okra
description: Breeder-scoped pod and disease-tolerance description; regional growing settings unresolved.
status: draft
sources:
- id: iihr-anamika
  title: ICAR-IIHR — Okra, Arka Anamika
  resource: https://api-dev.iihr.res.in/okra-arka-anamika
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pods
    kind: descriptive
    statement: ICAR-IIHR describes Arka Anamika as a fresh-market okra with green, long, tender, spineless
      pods.
    applicability:
      conditions: Breeder description; named Arka Anamika material, not all okra.
    evidence:
    - source_id: iihr-anamika
      relation: supports
      locator: Description
  - id: tolerance
    kind: descriptive
    statement: ICAR-IIHR describes Arka Anamika as field tolerant to yellow vein mosaic virus (YVMV).
    applicability:
      conditions: Breeder description without site, strain or trial conditions on the inspected page;
        not immunity.
    evidence:
    - source_id: iihr-anamika
      relation: supports
      locator: Description
  relations:
  - predicate: cultivar_of
    target: /crops/okra.md
---

# Arka Anamika okra

<a id="pods"></a>
ICAR-IIHR describes Arka Anamika as a fresh-market okra with green, long, tender, spineless pods.[^iihr-anamika]

<a id="tolerance"></a>
ICAR-IIHR describes Arka Anamika as field tolerant to yellow vein mosaic virus (YVMV).[^iihr-anamika]

Cultivar of [okra](../crops/okra.md). Retain the seed supplier, lot and identity. The breeder page does not provide a complete home-pot route, exact sowing calendar, maturity interval or experimental conditions for its yield headline. No yield estimate is imported.

The linked [planting](../procedures/plant-okra.md), [care](../procedures/care-for-okra.md) and [harvest](../procedures/harvest-okra.md) pages describe their own regional scopes; they are not Arka Anamika trials. Obtain local cultivar-specific spacing and season instructions before claiming adaptation. [Regional guide](../guides/okra-regional-evidence.md) · [Source limits](../sources/okra-research.md).


[^iihr-anamika]: [ICAR-IIHR — Okra, Arka Anamika](https://api-dev.iihr.res.in/okra-arka-anamika).
