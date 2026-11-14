---
type: Procedure
title: Root French tarragon stem cuttings
description: A source-supported cutting sequence with unresolved rooting-environment and product inputs.
status: draft
sources:
- id: usu-tarragon
  title: Benjamin Hudson and Dan Drost — French Tarragon in the Garden, USU, May 2020
  resource: https://extension.usu.edu/yardandgarden/research/french-tarragon-in-the-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cut
    kind: recommendation
    statement: Collect young stems early in the morning; cut 4–6 inches just below a node and remove the
      lower third of leaves.
    applicability:
      conditions: French tarragon, Utah State University garden guidance.
    evidence:
    - source_id: usu-tarragon
      relation: supports
      locator: 'Propagation: stem cuttings'
    quantity:
      property: cutting_length
      unit: in
      min: 4
      max: 6
      basis: Young stem cutting; lower-third leaf removal preserved in statement.
  - id: root
    kind: recommendation
    statement: Dip the cut end in rooting hormone, insert into warm, moist potting medium and mist periodically;
      transplant after roots form.
    applicability:
      conditions: French tarragon, Utah State University garden guidance.
    evidence:
    - source_id: usu-tarragon
      relation: supports
      locator: 'Propagation: stem cuttings'
  relations:
  - predicate: applies_to
    target: /crops/tarragon.md
---

# Root French tarragon stem cuttings

Use a correctly labeled healthy French-tarragon parent, a clean cutting tool, a container with suitable potting medium and a rooting-hormone product whose label covers the intended use. Resolve that product's preparation and application directions before starting. Exact hormone formulation/concentration, insertion depth, temperature, humidity and mist frequency are not established by the inspected crop article; this is a partial rooting protocol.

<a id="cut"></a>
Collect young stems early in the morning; cut 4–6 inches just below a node and remove the lower third of leaves.[^usu-tarragon]

<a id="root"></a>
Dip the cut end in rooting hormone, insert into warm, moist potting medium and mist periodically; transplant after roots form.[^usu-tarragon]

Editorial follow-up: label parent identity and cutting date, record medium moisture and look for root development rather than assuming that retained leaves prove rooting. Distinguish drying from persistent wetness when a cutting declines. The source gives no rooting duration, success percentage or rescue treatment; seek nursery guidance for persistent failure.

Once rooted, resolve hardening and nursery handling before the [regional planting route](grow-french-tarragon.md). Do not transplant an unrooted cutting merely because a fixed number of days has elapsed. Root division is a separate task and is not supplied by this stem-cutting sequence.

[Crop](../crops/tarragon.md) · [Source scope](../sources/tarragon-research.md).


[^usu-tarragon]: [Benjamin Hudson and Dan Drost — French Tarragon in the Garden, USU, May 2020](https://extension.usu.edu/yardandgarden/research/french-tarragon-in-the-garden).
