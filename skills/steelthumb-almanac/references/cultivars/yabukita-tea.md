---
type: Cultivar
title: Yabukita tea
description: Named Japanese material with explicitly preliminary Hawai‘i applicability.
status: draft
sources:
- id: hawaii-tea
  title: Zee, Sato, Keith, Follett and Hamasaki — Small-scale Tea Growing and Processing in Hawaii, NPH-9,
    September 2003
  resource: https://www.ctahr.hawaii.edu/oc/freepubs/pdf/NPH-9.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: named
    kind: descriptive
    statement: Yabukita is a Japanese tea cultivar described for green tea and lightly oxidized oolong
      in the Hawai‘i guide.
    applicability:
      conditions: Hawai‘i small-scale production guidance, September 2003; regional context.
    evidence:
    - source_id: hawaii-tea
      relation: supports
      locator: PDF p. 5 — Yabukita
  - id: trial-scope
    kind: descriptive
    statement: The Hawai‘i guide proposes Yabukita for testing in relatively dry sites above 1500 ft elevation.
    applicability:
      conditions: Hawai‘i small-scale production guidance, September 2003; regional context.
    evidence:
    - source_id: hawaii-tea
      relation: supports
      locator: PDF p. 5 — Yabukita
    quantity:
      property: trial_site_minimum_elevation
      unit: ft
      value: 1500
      basis: Source proposes sites above this elevation; not a global climatic threshold.
  relations:
  - predicate: cultivar_of
    target: /crops/tea.md
---

# Yabukita tea

<a id="named"></a>
Yabukita is a Japanese tea cultivar described for green tea and lightly oxidized oolong in the Hawai‘i guide.[^hawaii-tea]

<a id="trial-scope"></a>
The Hawai‘i guide proposes Yabukita for testing in relatively dry sites above 1500 ft elevation.[^hawaii-tea]

The 2003 guide describes candidate material for further local testing. It does not prove performance in every Japanese region, an arbitrary high-altitude garden, or a pot. Elevation is a local proxy for environment, not a substitute for temperature, rainfall and exposure records.

Retain nursery identity and propagation method. Inspect original Japanese registration and regional trials before adding origin, frost tolerance, harvest calendar, resistance or comparative quality claims. [Tea](../crops/tea.md) · [Field route](../procedures/establish-tea-hawaii.md) · [Source context](../sources/tea-research.md).


[^hawaii-tea]: [Zee, Sato, Keith, Follett and Hamasaki — Small-scale Tea Growing and Processing in Hawaii, NPH-9, September 2003](https://www.ctahr.hawaii.edu/oc/freepubs/pdf/NPH-9.pdf).
