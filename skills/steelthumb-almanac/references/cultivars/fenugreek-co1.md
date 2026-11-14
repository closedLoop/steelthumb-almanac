---
type: Cultivar
title: Fenugreek CO 1
description: A TNAU dual-purpose fenugreek selection.
status: draft
sources:
- id: tnau-varieties
  title: TNAU — Varieties of spice crops, Fenugreek
  resource: https://agritech.tnau.ac.in/horticulture/horti_TNAU_varieties_spicecrops.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: origin
    kind: descriptive
    statement: TNAU describes CO 1 as a reselection from TG 2336, introduced from North India.
    applicability:
      conditions: TNAU CO 1 fenugreek identity.
    evidence:
    - source_id: tnau-varieties
      relation: supports
      locator: Fenugreek — CO 1 (1982)
  - id: purpose
    kind: descriptive
    statement: CO 1 is described as suitable for both greens and grain.
    applicability:
      conditions: Named CO 1 selection; not all fenugreek material.
    evidence:
    - source_id: tnau-varieties
      relation: supports
      locator: Fenugreek — CO 1 (1982)
  relations:
  - predicate: cultivar_of
    target: /crops/fenugreek.md
---

# Fenugreek CO 1

<a id="origin"></a>
TNAU describes CO 1 as a reselection from TG 2336, introduced from North India.[^tnau-varieties]

<a id="purpose"></a>
CO 1 is described as suitable for both greens and grain.[^tnau-varieties]

A selection of [fenugreek](../crops/fenugreek.md). Retain the CO 1 label and supplier lot; no currently stocked seed source has been inspected. The variety record establishes purpose and origin, not guaranteed success outside its regional context.

Choose [leaf harvest](../procedures/harvest-fenugreek-leaves.md) or [seed harvest](../procedures/harvest-fenugreek-seed.md) deliberately. “Dual purpose” does not establish that repeated cutting has no effect on seed production. The [regional guide](../guides/fenugreek-regional-evidence.md) explains why leaf and seed maturity should not be conflated. No disease-resistance, numerical yield or universal maturity claim is adopted from the catalog.


[^tnau-varieties]: [TNAU — Varieties of spice crops, Fenugreek](https://agritech.tnau.ac.in/horticulture/horti_TNAU_varieties_spicecrops.html).
