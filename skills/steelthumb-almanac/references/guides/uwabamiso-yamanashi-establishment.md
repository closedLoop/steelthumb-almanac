---
type: Guide
title: 'Uwabamiso: Yamanashi establishment decisions'
description: Separate nursery and food bulbils while retaining missing inputs and the source calendar
  conflict.
status: draft
sources:
- id: ffpri-uwabamiso2011
  title: 山梨森林総合研究所 — ウワバミソウ; FFPRI regional forest-production manual, January 2011, pp. 37–38
  resource: https://www.ffpri.go.jp/pubs/various/documents/tokuyou-manual.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: bulbil-stock
    kind: descriptive
    statement: For propagation the manual selects dark mature autumn bulbils that separate, removes leaves,
      and plants them in seed-starting medium.
    applicability:
      conditions: Historical Yamanashi forest-soil production, FFPRI 2011; not a tested container or soilless
        recipe.
    evidence:
    - source_id: ffpri-uwabamiso2011
      relation: supports
      locator: Printed p. 37, section 2-2
  - id: nursery-transition
    kind: descriptive
    statement: After frost-free overwintering, emerging shoots approximately 5 cm long are moved into
      pots.
    applicability:
      conditions: Historical Yamanashi forest-soil production, FFPRI 2011; not a tested container or soilless
        recipe.
    evidence:
    - source_id: ffpri-uwabamiso2011
      relation: supports
      locator: Printed p. 37, section 2-2
    quantity:
      property: shoot_length_at_potting
      value: 5
      unit: cm
      basis: Approximate emerging shoot length, not planting depth.
  - id: site-season
    kind: descriptive
    statement: The prose specifies moist forest soil and transplanting around May; the calendar instead
      marks approximately March–April.
    applicability:
      conditions: Historical Yamanashi forest-soil production, FFPRI 2011; not a tested container or soilless
        recipe.
    evidence:
    - source_id: ffpri-uwabamiso2011
      relation: supports
      locator: Printed p. 37 calendar; p. 38 section 2-3
  - id: drying
    kind: descriptive
    statement: The manual associates drying sites with earlier stem hardening and a shorter harvest period.
    applicability:
      conditions: Historical Yamanashi forest-soil production, FFPRI 2011; not a tested container or soilless
        recipe.
    evidence:
    - source_id: ffpri-uwabamiso2011
      relation: supports
      locator: Printed p. 38, section 2-3
  - id: bulbil-purposes
    kind: descriptive
    statement: Food bulbils are harvested before complete ripeness, earlier than propagation bulbils;
      planting expansion requires reserving propagation material.
    applicability:
      conditions: Historical Yamanashi forest-soil production, FFPRI 2011; not a tested container or soilless
        recipe.
    evidence:
    - source_id: ffpri-uwabamiso2011
      relation: supports
      locator: Printed p. 38, section 2-4
---

# Uwabamiso: Yamanashi establishment decisions

Use this decision aid for [uwabamiso](../crops/uwabamiso.md); obtain a locally specified nursery and planting plan before starting.

<a id="bulbil-stock"></a>
For propagation, the manual selects **dark mature autumn bulbils that separate**, removes leaves and uses seed-starting medium.[^ffpri-uwabamiso2011] Insertion depth, nursery spacing and stock sanitation are unresolved.

<a id="nursery-transition"></a>
It overwinters without freezing and pots emerging shoots at approximately **5 cm**.[^ffpri-uwabamiso2011] That is shoot length, not burial depth. Pot size and subsequent readiness are missing.

<a id="site-season"></a>
The prose uses **moist forest soil** and **around May** transplanting; the calendar marks approximately **March–April**.[^ffpri-uwabamiso2011] Do not silently choose between them or export those months to another hemisphere. Confirm season, stock readiness, planting geometry and water supply locally.

<a id="drying"></a>
The chapter associates drying with earlier stem hardening and a shorter harvest period.[^ffpri-uwabamiso2011] Editorial follow-up: inspect moisture and recent weather alongside stem condition. Hardness alone does not diagnose drought or disease. Seek locally matched watering guidance; no volume or interval is established here.

<a id="bulbil-purposes"></a>
**Food bulbils precede full ripeness; propagation bulbils are later.** Reserve propagation stock when expanding planting.[^ffpri-uwabamiso2011] Keep those purposes separate when planning autumn collection. This is not a bulbil cooking or preservation procedure.

See [stem harvest](../procedures/harvest-uwabamiso-stems.md) and [source limitations](../sources/uwabamiso-research.md). Nutrition, pest management and complete nursery inputs remain open.

[^ffpri-uwabamiso2011]: [山梨森林総合研究所 — ウワバミソウ; FFPRI regional forest-production manual, January 2011, pp. 37–38](https://www.ffpri.go.jp/pubs/various/documents/tokuyou-manual.pdf).
