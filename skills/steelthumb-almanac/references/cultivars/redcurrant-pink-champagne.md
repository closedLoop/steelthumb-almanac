---
type: Cultivar
title: Redcurrant — Pink Champagne
description: Swedish trial-site observations and a retained difference between narrative and tabulated
  harvest duration.
status: draft
sources:
- id: slu-fruit-2026
  title: Kimmo Rumpunen, Ann-Kristin Isaksson and Robert Johansson — Säkra val av frukt- och bärsorter
    för odling i Sverige (SLU report 2026:2)
  resource: https://research.slu.se/ws/portalfiles/portal/19075769/fulltext.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: habit
    kind: descriptive
    statement: SLU describes Pink Champagne as an upright, pink-fruited redcurrant that can suffer heavy
      leaf fall in some years.
    applicability:
      conditions: SLU 2026 report, Swedish trial observations; appendix covers 2014–2024 with differing
        observation coverage. Dates are reported site summaries, not annual forecasts or time from planting.
    evidence:
    - source_id: slu-fruit-2026
      relation: supports
      locator: Section 2.11.3, printed/PDF page 29
  - id: regional-start
    kind: descriptive
    statement: For 2012 plantings, the appendix lists harvest starts of 12 July at Balsgård and 13 August
      at Öjebyn.
    applicability:
      conditions: SLU 2026 report, Swedish trial observations; appendix covers 2014–2024 with differing
        observation coverage. Dates are reported site summaries, not annual forecasts or time from planting.
    evidence:
    - source_id: slu-fruit-2026
      relation: supports
      locator: Appendix 1, printed/PDF page 48, Pink Champagne rows
  - id: duration-difference
    kind: descriptive
    statement: The narrative gives a four-week harvest period; appendix harvest durations are 18 days
      at Balsgård and 19 at Öjebyn.
    applicability:
      conditions: SLU 2026 report, Swedish trial observations; appendix covers 2014–2024 with differing
        observation coverage. Dates are reported site summaries, not annual forecasts or time from planting.
    evidence:
    - source_id: slu-fruit-2026
      relation: supports
      locator: Section 2.11.3 page 29 versus Appendix 1 page 48
  relations:
  - predicate: cultivar_of
    target: /crops/redcurrant.md
---

# Redcurrant — Pink Champagne

Use this profile when discussing identified nursery stock with a local supplier. It adds site-specific evidence to the [redcurrant](../crops/redcurrant.md) collection; it does not specify a complete growing route.

<a id="habit"></a>
SLU describes Pink Champagne as an upright, pink-fruited redcurrant that can suffer heavy leaf fall in some years.[^slu-fruit-2026]

<a id="regional-start"></a>
For 2012 plantings, the appendix lists harvest starts of 12 July at Balsgård and 13 August at Öjebyn.[^slu-fruit-2026]

<a id="duration-difference"></a>
The narrative gives a four-week harvest period; appendix harvest durations are 18 days at Balsgård and 19 at Öjebyn.[^slu-fruit-2026]

Do not average the reported durations or reinterpret them as days from flowering. The report does not explain this difference sufficiently to select one household harvest window. Use actual fruit readiness through the separately scoped [harvest task](../procedures/harvest-redcurrant.md), recording local observations rather than treating the trial date as a picking command.

If leaves fall early, record timing, distribution and visible symptoms; this cultivar description does not identify a pathogen or justify a treatment. Use a local diagnostic service before changing management. Retain failed fruit set and missing observations as well as successful harvests.

The [Swedish planning guide](../guides/redcurrant-swedish-planning.md) distinguishes nursery-stock and pruning choices. Confirm local suitability, depth and care with the nursery. Container dimensions, winter root protection, soilless settings, yield guarantees and pollination compatibility are not established by this profile. [Evidence and trial limits](../sources/currant-slu-2026-research.md).

[^slu-fruit-2026]: [Kimmo Rumpunen, Ann-Kristin Isaksson and Robert Johansson — Säkra val av frukt- och bärsorter för odling i Sverige (SLU report 2026:2)](https://research.slu.se/ws/portalfiles/portal/19075769/fulltext.pdf).
