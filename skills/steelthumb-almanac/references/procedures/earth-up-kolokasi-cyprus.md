---
type: Procedure
title: Earth up established kolokasi in the Cyprus field branch
description: A documented hoe-based operation with local soil and irrigation prerequisites.
status: draft
sources:
- id: kolokasi-single-document-2016
  title: Kolokasi Sotiras / Kolokasi-Poulles Sotiras — published application single
    document, OJ C 105, 19 March 2016, pp.12–15
  resource: https://eur-lex.europa.eu/legal-content/EN/TXT/?toc=OJ%3AC%3A2016%3A105%3AFULL&uri=uriserv%3AOJ.C_.2016.105.01.0012.01.ENG
- id: cyprus-kolokasi-2020
  title: Θέκλα Κωνσταντίνου (Thekla Konstantinou), Department of Agriculture — Η καλλιέργεια
    του κολοκασιού, Αγρότης 479 (2020), pp.10–11
  resource: https://www.moa.gov.cy/moa/da/da.nsf/All/D5EF3A461DC7484EC22588250023CE96/%24file/479.pdf?OpenElement=
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: descriptive
    statement: The 2016 account earths up plants at 70–80 cm tall.
    applicability:
      conditions: Historical Cyprus field practices; no current certification or worldwide
        applicability asserted.
    evidence:
    - source_id: kolokasi-single-document-2016
      relation: supports
      locator: Section 5, Human factors (b)
    quantity:
      property: plant_height_at_earthing_up
      unit: cm
      min: 70
      max: 80
      basis: Plant height, not added soil depth.
  - id: cover
    kind: descriptive
    statement: Soil is moved to the base, covering stems approximately 30–40 cm; a
      hoe is an alternative to machinery.
    applicability:
      conditions: Historical Cyprus field practices; no current certification or worldwide
        applicability asserted.
    evidence:
    - source_id: kolokasi-single-document-2016
      relation: supports
      locator: Section 5, Human factors (b)
    quantity:
      property: stem_height_covered
      unit: cm
      min: 30
      max: 40
      basis: Stem coverage during earthing up; not initial planting depth.
  - id: water
    kind: descriptive
    statement: The described earthing-up operation is followed immediately by thorough
      watering.
    applicability:
      conditions: Historical Cyprus field practices; no current certification or worldwide
        applicability asserted.
    evidence:
    - source_id: kolokasi-single-document-2016
      relation: supports
      locator: Section 5, Human factors (b)
  relations:
  - predicate: applies_to
    target: /crops/taro.md
---

# Earth up established kolokasi in the Cyprus field branch

Use on an established, identified culinary [taro](../crops/taro.md) crop after the [Cyprus planting task](plant-kolokasi-cyprus.md). This follows a cultivation practice described in the 2016 Sotira application, not a claim of current certification or an independently tested garden adaptation. Confirm suitable local soil condition and irrigation with an experienced grower before moving soil. Have a hoe, measuring tool and working irrigation; mechanical operation is outside this task.

## Check the stage and move soil

<a id="stage"></a>
The 2016 account earths up plants at 70–80 cm tall.[^kolokasi-single-document-2016]

<a id="cover"></a>
Soil is moved to the base, covering stems approximately 30–40 cm; a hoe is an alternative to machinery.[^kolokasi-single-document-2016]

Use soil from the furrow tops, as described by that source. Confirm the bed has enough suitable soil and that irrigation can still reach the planted ridge before starting. The stem-coverage dimension is separate from planting depth; do not bury planting stock to this depth at establishment. Working by hand is an expressly described option, although its performance in a particular garden remains untested.

<a id="water"></a>
The described earthing-up operation is followed immediately by thorough watering.[^kolokasi-single-document-2016]

Use the locally agreed irrigation amount; no volume per plant or emitter runtime is established here. Retain the [avoid-ponding instruction](plant-kolokasi-cyprus.md#water).

## Observe and follow up

Editorial checks: record date, plant height, stem coverage and irrigation. Inspect for runoff, displaced soil, exposed roots or persistent wilting. Stop further soil movement if roots are being damaged; ask a local grower to assess placement and moisture before repeating the operation. These checks are not a validated diagnosis or rescue treatment.

The 2020 article adds a week without irrigation before this operation and relocation of irrigation afterward.[^cyprus-kolokasi-2020] That preconditioning is not automatically transferred to every soil or weather pattern. Resolve it locally before starting; the 2016 description alone does not settle it. This task is conditional on that decision, not a complete water-management protocol.

[Regional harvest and handling distinctions](../guides/kolokasi-cyprus.md#later-season) remain important after this step. No yield, storage duration or global season is promised.

[^kolokasi-single-document-2016]: [2016 single document, section 5](https://eur-lex.europa.eu/legal-content/EN/TXT/?toc=OJ%3AC%3A2016%3A105%3AFULL&uri=uriserv%3AOJ.C_.2016.105.01.0012.01.ENG).
[^cyprus-kolokasi-2020]: [Konstantinou, Αγρότης 479 (2020), printed p.10](https://www.moa.gov.cy/moa/da/da.nsf/All/D5EF3A461DC7484EC22588250023CE96/%24file/479.pdf?OpenElement=).
