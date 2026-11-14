---
type: Cultivar
title: Sree Nakshathra arrowroot
description: Named Indian clonal selection with region-specific breeder guidance.
status: draft
sources:
- id: ctcri-nakshathra
  title: ICAR-CTCRI — Sree Nakshathra
  resource: https://www.ctcri.org/en/node/1161
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: origin
    kind: descriptive
    statement: Sree Nakshathra is a clonal selection from Karnataka material M-8, IC650786.
    applicability:
      conditions: ICAR-CTCRI Sree Nakshathra breeder page; regional cultivar description, not a trial
        replicated in all climates.
    evidence:
    - source_id: ctcri-nakshathra
      relation: supports
      locator: Pedigree
  - id: region
    kind: descriptive
    statement: CTCRI lists Chhattisgarh and Jharkhand as suitable growing regions for Sree Nakshathra.
    applicability:
      conditions: ICAR-CTCRI Sree Nakshathra breeder page; regional cultivar description, not a trial
        replicated in all climates.
    evidence:
    - source_id: ctcri-nakshathra
      relation: supports
      locator: Suitable growing region
  - id: maturity
    kind: descriptive
    statement: CTCRI lists Sree Nakshathra maturity as 9–10 months.
    applicability:
      conditions: ICAR-CTCRI Sree Nakshathra breeder page; regional cultivar description, not a trial
        replicated in all climates.
    evidence:
    - source_id: ctcri-nakshathra
      relation: supports
      locator: Maturity
    quantity:
      property: reported_maturity
      unit: month
      min: 9
      max: 10
      basis: Breeder listing; planting-material stage and starting event are not explicitly defined.
  relations:
  - predicate: cultivar_of
    target: /crops/arrowroot.md
---

# Sree Nakshathra arrowroot

<a id="origin"></a>
Sree Nakshathra is a clonal selection from Karnataka material M-8, IC650786.[^ctcri-nakshathra]

<a id="region"></a>
CTCRI lists Chhattisgarh and Jharkhand as suitable growing regions for Sree Nakshathra.[^ctcri-nakshathra]

<a id="maturity"></a>
CTCRI lists Sree Nakshathra maturity as 9–10 months.[^ctcri-nakshathra]

Obtain labeled clonal planting material and retain its supplier and batch. The pedigree does not establish equivalence of unlabeled arrowroot or seed-derived offspring. Current stock availability was not checked.

The [crop-level field method](../procedures/grow-arrowroot-india.md) is general guidance predating this cultivar's listed release. Combining them is an editorial starting point, not a cultivar-specific trial protocol. Confirm local season, propagation stage, depth reference and fertility before applying it. The maturity interval is not a global harvest guarantee or a substitute for observing the crop.

Comparative yield, starch content, disease resistance, containers and controlled systems need separate evidence. Record actual development and harvest outcomes if the method is attempted; no field report is implied here. [Crop](../crops/arrowroot.md) · [Source review](../sources/arrowroot-research.md).


[^ctcri-nakshathra]: [ICAR-CTCRI — Sree Nakshathra](https://www.ctcri.org/en/node/1161).
