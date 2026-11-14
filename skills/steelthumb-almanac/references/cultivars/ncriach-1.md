---
type: Cultivar
title: NCRIACH 1 black fonio
description: NCRI-listed black-fonio selection and unresolved maturity interpretation.
status: draft
sources:
- id: ncri-acha
  title: National Cereals Research Institute — Acha Research Programme
  resource: https://ncribadeggi.org.ng/acha-programme/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: released-selection
    kind: descriptive
    statement: NCRI lists NCRIACH 1 as Digitaria iburua, released in Nigeria in 2021, with savanna adaptation
      and NCRI as seed source.
    applicability:
      conditions: Institute listing; current availability and suitability outside listed ecology unverified.
    evidence:
    - source_id: ncri-acha
      relation: supports
      locator: First Acha varieties paragraph and NCRIACH 1 attributes table
  relations:
  - predicate: cultivar_of
    target: /crops/black-fonio.md
---

# NCRIACH 1 black fonio

<a id="released-selection"></a>
NCRI lists NCRIACH 1 as Digitaria iburua, released in Nigeria in 2021, with savanna adaptation and NCRI as seed source.[^ncri-acha]

This named selection belongs to [black fonio](../crops/black-fonio.md). The table spells the genus “Digiteria”; the crop identity is normalized to Digitaria. Ask NCRI for authenticated planting seed and the current regional production sheet.

The listing supplies a days-to-maturity range without defining the starting event or operational maturity cue. It is not adopted as a planting-to-harvest deadline here. Potential yield and resistance claims lack the trial detail needed for a performance recommendation; no yield guarantee is imported.

Do not assign this selection the calendar of a farmer-named landrace. [Field planning](../procedures/plan-black-fonio-establishment.md) and [harvest decisions](../procedures/plan-black-fonio-harvest.md) retain those unresolved inputs. [Source review](../sources/black-fonio-research.md).


[^ncri-acha]: [National Cereals Research Institute — Acha Research Programme](https://ncribadeggi.org.ng/acha-programme/).
