---
type: Procedure
title: Plant saffron corms
description: Establish labeled saffron corms using a regional soil layout.
status: draft
sources:
- id: rhs-saffron
  title: RHS Advice Team — How to grow saffron
  resource: https://www.rhs.org.uk/herbs/saffron
- id: uvm-questions
  title: Skinner, Parker and Ghalehgolabbehbahani — A Few Burning Questions about Growing Saffron, August
    2017
  resource: https://www.uvm.edu/~saffron/Old/Resources/Factsheets/SaffronQuestionsAug252017.pdf
- id: uvm-plant
  title: 'Skinner, Parker and Ghalehgolabbehbahani — Saffron Cultivation: Descriptions of Planting Methods,
    September 2021'
  resource: https://www.uvm.edu/~saffron/pages/factsheets/SaffronplantingSept2021.pdf
- id: uvm-cycle
  title: Skinner, Parker and Ghalehgolabbehbahani — Life Cycle of Saffron, June 2017
  resource: https://www.uvm.edu/~saffron/pages/factsheets/LifecycleJune62017.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose a sunny location with fertile, freely draining soil.
    applicability:
      conditions: RHS UK outdoor saffron route.
    evidence:
    - source_id: rhs-saffron
      relation: supports
      locator: Growing saffron
  - id: inspect
    kind: recommendation
    statement: Reject corms with black or soft disease-like spots; plant with the tapered tip upward and
      the broad base down.
    applicability:
      conditions: UVM northern Vermont saffron guidance; Crocus sativus, outdoor or protected soil as
        specified. Calendars are regional.
    evidence:
    - source_id: uvm-questions
      relation: supports
      locator: pp. 1–2, questions 3 and 5
  - id: planting-season
    kind: recommendation
    statement: Plant arriving corms promptly in August or September in the Vermont route; do not hold
      them until spring.
    applicability:
      conditions: UVM northern Vermont saffron guidance; Crocus sativus, outdoor or protected soil as
        specified. Calendars are regional.
    evidence:
    - source_id: uvm-plant
      relation: supports
      locator: p. 1, commercial-source paragraph
  - id: layers
    kind: recommendation
    statement: UVM’s raised bed starts with 4 inches of topsoil below the corms, then covers them with
      2 inches of topsoil and 4 inches of its specified perennial potting mix.
    applicability:
      conditions: UVM northern Vermont saffron guidance; Crocus sativus, outdoor or protected soil as
        specified. Calendars are regional.
    evidence:
    - source_id: uvm-plant
      relation: supports
      locator: p. 2, Vermont trials paragraph and Figure 5
    quantity:
      property: topsoil_below_corms
      unit: in
      value: 4
      basis: Layer below corms; covering layers stated separately, not a 6-inch hole-depth claim.
  - id: spacing
    kind: recommendation
    statement: For that Vermont layout, space corms 3–4 inches apart.
    applicability:
      conditions: UVM northern Vermont saffron guidance; Crocus sativus, outdoor or protected soil as
        specified. Calendars are regional.
    evidence:
    - source_id: uvm-plant
      relation: supports
      locator: p. 2, Vermont trials paragraph
    quantity:
      property: corm_spacing
      unit: in
      min: 3
      max: 4
      basis: Within the described soil layout; not a universal density optimum.
  - id: settle
    kind: recommendation
    statement: Cover planted corms and gently firm the soil for contact; water very dry soil before planting
      rather than soaking the corms.
    applicability:
      conditions: UVM northern Vermont saffron guidance; Crocus sativus, outdoor or protected soil as
        specified. Calendars are regional.
    evidence:
    - source_id: uvm-questions
      relation: supports
      locator: pp. 1–2, questions 4 and 6
  - id: water-in
    kind: recommendation
    statement: Water the planted bed at establishment.
    applicability:
      conditions: UVM northern Vermont saffron guidance; Crocus sativus, outdoor or protected soil as
        specified. Calendars are regional.
    evidence:
    - source_id: uvm-cycle
      relation: supports
      locator: p. 1, Vermont trial establishment paragraph
  - id: uk-layout
    kind: recommendation
    statement: RHS instead gives about 10 cm spacing and a planting depth of at least 10–15 cm for late-summer
      planting.
    applicability:
      conditions: RHS UK soil route; source does not define tip-versus-base depth.
    evidence:
    - source_id: rhs-saffron
      relation: supports
      locator: Growing saffron
    quantity:
      property: corm_spacing
      unit: cm
      value: 10
      basis: Approximate RHS spacing; retain its separate depth wording.
  relations:
  - predicate: applies_to
    target: /crops/saffron.md
---

# Plant saffron corms


## Purpose and prerequisites

Plant [saffron](../crops/saffron.md) for eventual stigma harvest. Obtain identified corms and retain supplier, size and delivery date. Have a drained bed, planting tool, ruler, water and the medium selected for the route. For the UVM layered bed, allow room for every layer and the corms themselves; do not infer that a nominal ten-inch-deep container provides sufficient internal space.

## Steps

<a id="site"></a>
Choose a sunny location with fertile, freely draining soil.[^rhs-saffron]

<a id="inspect"></a>
Reject corms with black or soft disease-like spots; plant with the tapered tip upward and the broad base down.[^uvm-questions]

<a id="planting-season"></a>
Plant arriving corms promptly in August or September in the Vermont route; do not hold them until spring.[^uvm-plant]

<a id="layers"></a>
UVM’s raised bed starts with 4 inches of topsoil below the corms, then covers them with 2 inches of topsoil and 4 inches of its specified perennial potting mix.[^uvm-plant]

<a id="spacing"></a>
For that Vermont layout, space corms 3–4 inches apart.[^uvm-plant]

<a id="settle"></a>
Cover planted corms and gently firm the soil for contact; water very dry soil before planting rather than soaking the corms.[^uvm-questions]

<a id="water-in"></a>
Water the planted bed at establishment.[^uvm-cycle]

<a id="uk-layout"></a>
RHS instead gives about 10 cm spacing and a planting depth of at least 10–15 cm for late-summer planting.[^rhs-saffron]

Choose one regional layout rather than averaging its numbers with another. UVM used a nutrient-containing perennial mix (compost/manure and other ingredients described in its source), not inert coir alone. A substitute medium needs its own nutrient assessment; no generic fertilizer dose is established. Its research team explicitly had not run replicated depth comparisons, so the layout is not a proven optimum.

## Container boundary

UVM's [home-gardener sheet](../sources/saffron-research.md) describes lined milk crates and square pots, but does not give a complete numeric pot depth or insulated winter assembly. This collection does not declare a complete pot/fabric route. Before choosing a container, resolve internal depth for the selected layers, drainage, medium and local winter protection with the supplier or regional extension; do not convert pot width into depth.

## Follow-up

Label the bed and check establishment under [seasonal care](care-for-saffron.md). If no growth appears, compare delivery/planting date, stock condition and actual soil moisture before changing depth or adding fertilizer. Record emergence and eventual flowers separately; a nonflowering first season does not establish that all corms died.


[^rhs-saffron]: [RHS Advice Team — How to grow saffron](https://www.rhs.org.uk/herbs/saffron).
[^uvm-questions]: [Skinner, Parker and Ghalehgolabbehbahani — A Few Burning Questions about Growing Saffron, August 2017](https://www.uvm.edu/~saffron/Old/Resources/Factsheets/SaffronQuestionsAug252017.pdf).
[^uvm-plant]: [Skinner, Parker and Ghalehgolabbehbahani — Saffron Cultivation: Descriptions of Planting Methods, September 2021](https://www.uvm.edu/~saffron/pages/factsheets/SaffronplantingSept2021.pdf).
[^uvm-cycle]: [Skinner, Parker and Ghalehgolabbehbahani — Life Cycle of Saffron, June 2017](https://www.uvm.edu/~saffron/pages/factsheets/LifecycleJune62017.pdf).
