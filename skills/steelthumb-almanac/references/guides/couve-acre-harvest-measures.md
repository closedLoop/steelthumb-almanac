---
type: Guide
title: Interpret Rio Branco couve support and harvest measurements
description: Phase-specific support and leaf measurement definitions without extrapolated yield or a complete
  slab protocol.
status: draft
sources:
- id: moura-couve2018
  title: Kelceane de Souza Azevedo Moura — Crescimento e produtividade da couve de folhas em sistema slab
    com diferentes substratos; UFAC doctoral thesis, 2018
  resource: https://www2.ufac.br/ppga/menu/dissertacoes/teses/2018/kelceane-moura.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: support
    kind: descriptive
    statement: Plants were supported with nylon cords when they reached 30–40 cm in height.
    applicability:
      conditions: Moura 2018 thesis, Rio Branco outdoor substrate-slab experiment conducted August–December
        2016; couve manteiga, unnamed clone.
    evidence:
    - source_id: moura-couve2018
      relation: supports
      locator: Printed p. 43, end of section 3.3
    quantity:
      property: plant_height_at_support
      min: 30
      max: 40
      unit: cm
      basis: Reported support stage in the Rio Branco slab experiment; not cord length or a tested failure
        threshold.
  - id: schedule
    kind: descriptive
    statement: Evaluations ran from day 30 to day 90 after transplanting at ten-day intervals, giving
      seven evaluations.
    applicability:
      conditions: Moura 2018 thesis, Rio Branco outdoor substrate-slab experiment conducted August–December
        2016; couve manteiga, unnamed clone.
    evidence:
    - source_id: moura-couve2018
      relation: supports
      locator: Printed p. 44, section 3.4
    quantity:
      property: evaluation_interval
      value: 10
      unit: day
      basis: Study assessments at 30–90 days after transplanting; not a universally recommended harvest
        interval.
  - id: total-count
    kind: descriptive
    statement: The total-leaf count excluded unexpanded leaves and leaves on side shoots.
    applicability:
      conditions: Moura 2018 thesis, Rio Branco outdoor substrate-slab experiment conducted August–December
        2016; couve manteiga, unnamed clone.
    evidence:
    - source_id: moura-couve2018
      relation: supports
      locator: Printed p. 46, section 3.4.5
  - id: commercial-count
    kind: descriptive
    statement: The commercial-leaf count included leaves larger than 15 cm without signs of senescence.
    applicability:
      conditions: Moura 2018 thesis, Rio Branco outdoor substrate-slab experiment conducted August–December
        2016; couve manteiga, unnamed clone.
    evidence:
    - source_id: moura-couve2018
      relation: supports
      locator: Printed p. 46, section 3.4.6
    quantity:
      property: commercial_leaf_size_boundary
      value: 15
      unit: cm
      basis: Strictly larger than this boundary; the short definition does not explicitly name the measurement
        axis. Not a food-safety threshold.
  - id: fresh-mass
    kind: descriptive
    statement: Fresh commercial-leaf mass summed the fresh leaf masses per plant across all harvest evaluations.
    applicability:
      conditions: Moura 2018 thesis, Rio Branco outdoor substrate-slab experiment conducted August–December
        2016; couve manteiga, unnamed clone.
    evidence:
    - source_id: moura-couve2018
      relation: supports
      locator: Printed p. 46, section 3.4.8
---

# Interpret support and leaf harvest in the Rio Branco couve study

For [collards and Brazilian couve](../crops/collard.md), this reference explains selected production and measurement methods after the [study nursery](couve-acre-shoot-nursery.md). It does not supply a commissioned slab system or a complete harvesting procedure. Retain stock, transplant date, substrate and actual management when comparing results.

## Support is a method, not a demonstrated benefit

<a id="support"></a>
Plants were supported with nylon cords when they reached 30–40 cm in height.[^moura-couve2018]

The method description does not establish a causal yield benefit, a safe cord tension, anchor design or a wind-load limit. Obtain a suitable support arrangement for the actual plants before installation. Do not infer fabrication dimensions from the source photograph.

Editorial observation: for a leaning plant, distinguish an intact bending stem from a broken stem or a whole plant losing support at its base. Inspect ties and anchors and seek a matched support method; do not diagnose wilt from leaning alone. Record damage and subsequent plant condition separately from the fact that support was installed.

## Keep measurement definitions with comparisons

<a id="schedule"></a>
Evaluations ran from day 30 to day 90 after transplanting at ten-day intervals, giving seven evaluations.[^moura-couve2018]

<a id="total-count"></a>
The total-leaf count excluded unexpanded leaves and leaves on side shoots.[^moura-couve2018]

<a id="commercial-count"></a>
The commercial-leaf count included leaves larger than 15 cm without signs of senescence.[^moura-couve2018]

<a id="fresh-mass"></a>
Fresh commercial-leaf mass summed the fresh leaf masses per plant across all harvest evaluations.[^moura-couve2018]

These variables answer different questions. Total leaves are not the commercial subset, and cumulative fresh mass is not one picking, dry matter or an annual yield. Preserve harvest dates and exclusions when comparing a garden record with published results; do not multiply cumulative mass by the number of evaluations again. No numerical outcome or performance ranking is adopted here.

The commercial-size sentence does not explicitly resolve blade length, width or petiole inclusion. Obtain the operational measurement definition before comparing it numerically with the [IAC market-length target](../procedures/grow-couve-sao-paulo.md#leaf-stage). Absence of senescence is a grading criterion, not proof that harvested leaves are safe to eat.

## Distinct harvest guidance and remaining inputs

The study's evaluation calendar is not substituted for [IAC repeat picking](../procedures/grow-couve-sao-paulo.md#repeat-harvest). Its measurement sections do not demonstrate a physical leaf-detachment technique. IAC's separately sourced technique can be consulted in its own context, without calling it the method used in this experiment.

Full slab preparation, nutrient solution, water delivery, diagnosis and food handling still require separately inspected operating guidance. The thesis also reports crop-protection treatments; none is adopted or treated as current authorization. Read these selected methods as context for the study, not an untreated or universally transferable home-growing package. [Source inspection and follow-up](../sources/couve-acre-research.md).

[^moura-couve2018]: [Kelceane de Souza Azevedo Moura — Crescimento e produtividade da couve de folhas em sistema slab com diferentes substratos; UFAC doctoral thesis, 2018](https://www2.ufac.br/ppga/menu/dissertacoes/teses/2018/kelceane-moura.pdf).
