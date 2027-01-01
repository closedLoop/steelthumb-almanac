---
type: Cultivar
title: Whitecurrant — Lepaan Valkea
description: Finnish denomination identity and Swedish regional trial observations with unresolved duration
  differences.
status: draft
sources:
- id: slu-fruit-2026
  title: Kimmo Rumpunen, Ann-Kristin Isaksson and Robert Johansson — Säkra val av frukt- och bärsorter
    för odling i Sverige (SLU report 2026:2)
  resource: https://research.slu.se/ws/portalfiles/portal/19075769/fulltext.pdf
- id: fin-variety-2026-1
  title: Finnish Food Authority — Finnish Plant Variety Journal 2026:1 (9 April 2026)
  resource: https://www.ruokavirasto.fi/globalassets/kasvit/lajikkeet-ja-alkuperaiskasvit/kasvilajikelautakunta_tiedote_2026_1.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: name
    kind: descriptive
    statement: The Finnish Plant Variety Journal dated 9 April 2026 lists the denomination Lepaan Valkea
      under Ribes rubrum.
    applicability:
      conditions: Dated Finnish denomination record; used for name identity, not current legal status
        or performance.
    evidence:
    - source_id: fin-variety-2026-1
      relation: supports
      locator: Printed/PDF page 13, Red and white currant table
  - id: regional-start
    kind: descriptive
    statement: For 2012 plantings, SLU lists harvest starts of 6 July at Balsgård and 6 August at Öjebyn.
    applicability:
      conditions: Swedish trial-site summaries in SLU 2026 report, appendix observation window 2014–2024
        with unequal coverage. Not a household forecast, storage life or days from planting.
    evidence:
    - source_id: slu-fruit-2026
      relation: supports
      locator: Appendix 1, printed/PDF page 52, Lepaan Valkea rows
  - id: duration-difference
    kind: descriptive
    statement: SLU’s narrative gives a 4–6-week harvest period; appendix durations are 24 days at Balsgård
      and 23 at Öjebyn.
    applicability:
      conditions: Swedish trial-site summaries in SLU 2026 report, appendix observation window 2014–2024
        with unequal coverage. Not a household forecast, storage life or days from planting.
    evidence:
    - source_id: slu-fruit-2026
      relation: supports
      locator: Section 2.11, printed/PDF page 28, versus Appendix 1 page 52
  relations:
  - predicate: cultivar_of
    target: /crops/whitecurrant.md
---

# Whitecurrant — Lepaan Valkea

SLU places this selection in its whitecurrant group.[^slu-fruit-2026] Keep the nursery label with local growing records.

<a id="name"></a>
The Finnish Plant Variety Journal dated 9 April 2026 lists the denomination Lepaan Valkea under Ribes rubrum.[^fin-variety-2026-1]

<a id="regional-start"></a>
For 2012 plantings, SLU lists harvest starts of 6 July at Balsgård and 6 August at Öjebyn.[^slu-fruit-2026]

<a id="duration-difference"></a>
SLU’s narrative gives a 4–6-week harvest period; appendix durations are 24 days at Balsgård and 23 at Öjebyn.[^slu-fruit-2026]

The spelling used here follows the Finnish record and SLU’s heading/table; the report also uses “Leepan Valkea” in prose. That spelling variation does not establish a second cultivar.

The narrative and table belong to the same report. Their difference remains unexplained; do not combine the numbers into a single maturity window. The report's [methods and limits](../sources/currant-slu-2026-research.md) apply. Ask for annual records and the definition of harvest duration before using these entries for production scheduling.

A separately scoped [Finnish supplier planting task](../procedures/plant-whitecurrant-finnish-supplier.md) supplies ground placement for matching nursery stock; it does not come from the trial.

Use the [whitecurrant crop hub](../crops/whitecurrant.md) to find separately scoped planting, care and picking guidance. Confirm nursery stock history, local planting depth, training and winter conditions. The crop's Blanka-specific whole-truss harvest branch is not automatically validated for this selection. Observe actual ripeness and within-truss uniformity, and obtain cultivar-specific picking guidance if they do not match the existing route.

Editorial follow-up: record local flowering, fruit set, first ripe fruit and final picking separately. If fruit fails to develop, distinguish missing flowers, failed set and later fruit loss before changing nutrition or pruning. These trial summaries do not diagnose the failure. Request local advice with those observations. No complete Finnish or Swedish production method, container geometry, aquaponic/hydroponic settings, guaranteed yield or nutrient composition is established here.

[^slu-fruit-2026]: [Kimmo Rumpunen, Ann-Kristin Isaksson and Robert Johansson — Säkra val av frukt- och bärsorter för odling i Sverige (SLU report 2026:2)](https://research.slu.se/ws/portalfiles/portal/19075769/fulltext.pdf).

[^fin-variety-2026-1]: [Finnish Food Authority — Finnish Plant Variety Journal 2026:1 (9 April 2026)](https://www.ruokavirasto.fi/globalassets/kasvit/lajikkeet-ja-alkuperaiskasvit/kasvilajikelautakunta_tiedote_2026_1.pdf).

