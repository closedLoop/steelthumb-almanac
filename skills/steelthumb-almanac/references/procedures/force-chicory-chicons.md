---
type: Procedure
title: Force and harvest chicory chicons
description: Dark pot forcing of prepared roots using the RHS home-garden branch.
status: draft
sources:
- id: rhs-chicory
  title: RHS Advice Team — How to Grow Chicory
  resource: https://www.rhs.org.uk/vegetables/chicory/grow-your-own
- id: johnny-witloof-pdf
  title: Johnny’s Selected Seeds — Belgian Endive Production, revision 3 April 2024
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw3f3a1c79/assets/information/belgian-endive-production.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pot
    kind: recommendation
    statement: Stand roots vertically in moist peat-free multipurpose compost, leaving crowns exposed;
      RHS fits about five in a 25 cm pot.
    applicability:
      conditions: RHS UK home-garden forcing chicory route; labeled forcing type, outdoor roots followed
        by dark indoor pot forcing.
    evidence:
    - source_id: rhs-chicory
      relation: supports
      locator: Plant Care — Forcing and blanching chicory, third bullet
    quantity:
      property: example_forcing_pot_width
      unit: cm
      value: 25
      basis: About five roots; container must accommodate actual roots, not a numeric depth recommendation.
  - id: dark
    kind: recommendation
    statement: Exclude light with an opaque cover and keep the forcing pot at 10–15°C.
    applicability:
      conditions: RHS UK home-garden forcing chicory route; labeled forcing type, outdoor roots followed
        by dark indoor pot forcing.
    evidence:
    - source_id: rhs-chicory
      relation: supports
      locator: Plant Care — Forcing and blanching chicory, fourth bullet
    quantity:
      property: forcing_temperature
      unit: degC
      min: 10
      max: 15
      basis: RHS home pot branch; not supplier seasonal soil/air table.
  - id: moisture
    kind: recommendation
    statement: Check the medium regularly and keep it damp, not saturated.
    applicability:
      conditions: Supplier medium-forcing moisture instruction; disclosed addition to RHS pot route.
    evidence:
    - source_id: johnny-witloof-pdf
      relation: supports
      locator: Page 4 — Root & Container Preparation, step 8
  - id: cut
    kind: recommendation
    statement: Cut chicons at the base when they reach 15 cm tall.
    applicability:
      conditions: RHS UK home-garden forcing chicory route; labeled forcing type, outdoor roots followed
        by dark indoor pot forcing.
    evidence:
    - source_id: rhs-chicory
      relation: supports
      locator: Plant Care — Forcing and blanching chicory, fifth bullet
    quantity:
      property: chicon_harvest_height
      unit: cm
      value: 15
      basis: RHS home route; measure shoot, not stored root.
  - id: check
    kind: recommendation
    statement: During forcing, inspect under the cover for slugs, snails and rot.
    applicability:
      conditions: RHS UK home-garden forcing chicory route; labeled forcing type, outdoor roots followed
        by dark indoor pot forcing.
    evidence:
    - source_id: rhs-chicory
      relation: supports
      locator: Problem Solving
  relations:
  - predicate: applies_to
    target: /crops/chicory-forcing.md
---

# Force and harvest chicory chicons

Use [prepared roots](prepare-chicory-for-forcing.md), moist peat-free multipurpose compost, a pot that accommodates the roots, an opaque cover with room for the shoots, a thermometer and a cutting tool. This is the RHS home route supplemented by Johnny’s medium-moisture advice. It is not the supplier’s commercial forcing schedule or a hydroponic design.

<a id="pot"></a>
Stand roots vertically in moist peat-free multipurpose compost, leaving crowns exposed; RHS fits about five in a 25 cm pot.[^rhs-chicory]

<a id="dark"></a>
Exclude light with an opaque cover and keep the forcing pot at 10–15°C.[^rhs-chicory]

<a id="moisture"></a>
Check the medium regularly and keep it damp, not saturated.[^johnny-witloof-pdf]

<a id="cut"></a>
Cut chicons at the base when they reach 15 cm tall.[^rhs-chicory]

<a id="check"></a>
During forcing, inspect under the cover for slugs, snails and rot.[^rhs-chicory]

## Inspect and respond

Editorial sequence: distinguish a loose or green head from visibly rotting tissue. Check light leaks, measured temperature and medium moisture before changing the setup. Correct deviations from the selected dark/moisture branch and record later head development; this does not promise damaged heads recover. Persistent rot or unidentified organisms require local diagnosis, not an invented fungicide treatment. Record root batch, start date, environment and harvest quality.

The supplier gives a different [temperature and maturity branch](../sources/chicory-forcing-research.md). Do not combine its elapsed-day expectation with the RHS height cue as a guaranteed schedule. Pot depth is determined by actual root fit; a tested numeric depth and market-scale density are not established here. Storage of harvested chicons, repeat harvest and water-forcing controls remain separate research tasks.

[Crop hub](../crops/chicory-forcing.md).


[^rhs-chicory]: [RHS Advice Team — How to Grow Chicory](https://www.rhs.org.uk/vegetables/chicory/grow-your-own).
[^johnny-witloof-pdf]: [Johnny’s Selected Seeds — Belgian Endive Production, revision 3 April 2024](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw3f3a1c79/assets/information/belgian-endive-production.pdf).
