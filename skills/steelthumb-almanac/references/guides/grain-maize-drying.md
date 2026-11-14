---
type: Guide
title: Understand grain-maize drying decisions
description: Separate grain moisture, regional bin drying and home-scale drying gaps.
status: draft
sources:
- id: umn-air-drying2018
  title: William Wilcke and R. Vance Morey — Natural-air corn drying, University of Minnesota Extension,
    reviewed 2018
  resource: https://extension.umn.edu/agriculture/crop-production/corn/natural-air-corn-drying
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: system
    kind: descriptive
    statement: Minnesota’s natural-air method uses a fan, grain bin and air-distribution system; drying
      time depends on initial moisture, airflow per bushel and weather.
    applicability:
      conditions: Minnesota and neighboring-state natural-air drying of shelled field corn in engineered
        fan/bin systems, reviewed 2018. Wet-basis grain moisture; not a home jar, hanging-ear protocol,
        universal shelf life or human-food acceptance criterion.
    evidence:
    - source_id: umn-air-drying2018
      relation: supports
      locator: Equipment; About natural-air drying — How long it takes
  - id: endpoint
    kind: recommendation
    statement: The guide usually finishes drying when grain at the top reaches 14–15% moisture, checked
      at several surface locations because drying can be uneven.
    applicability:
      conditions: Minnesota and neighboring-state natural-air drying of shelled field corn in engineered
        fan/bin systems, reviewed 2018. Wet-basis grain moisture; not a home jar, hanging-ear protocol,
        universal shelf life or human-food acceptance criterion.
    evidence:
    - source_id: umn-air-drying2018
      relation: supports
      locator: Guidelines — When is drying finished?
    quantity:
      property: grain_moisture
      unit: '%'
      min: 14
      max: 15
      basis: Wet-basis shelled-corn moisture at the top of the natural-air drying bin; regional drying
        endpoint, not universal food storage acceptance.
  - id: equilibrium
    kind: descriptive
    statement: Equilibrium moisture describes what shelled corn approaches after prolonged exposure to
      a particular air temperature and relative humidity.
    applicability:
      conditions: Minnesota and neighboring-state natural-air drying of shelled field corn in engineered
        fan/bin systems, reviewed 2018. Wet-basis grain moisture; not a home jar, hanging-ear protocol,
        universal shelf life or human-food acceptance criterion.
    evidence:
    - source_id: umn-air-drying2018
      relation: supports
      locator: Adding heat, prose introducing Table 6
---

# Understand grain-maize drying decisions

## Start with the actual grain and system

[Physiological maturity](../procedures/assess-grain-maize-maturity.md) and qualitative husk cues do not establish storage readiness. Identify cultivar, lot, whether kernels are shelled, drying equipment and intended storage conditions. Use a suitable [grain-moisture method](../methods/measure-grain-moisture.md) before comparing a reading with any target.

## Minnesota commercial-bin reference

<a id="system"></a>
Minnesota’s natural-air method uses a fan, grain bin and air-distribution system; drying time depends on initial moisture, airflow per bushel and weather.[^umn-air-drying2018]

<a id="endpoint"></a>
The guide usually finishes drying when grain at the top reaches 14–15% moisture, checked at several surface locations because drying can be uneven.[^umn-air-drying2018]

<a id="equilibrium"></a>
Equilibrium moisture describes what shelled corn approaches after prolonged exposure to a particular air temperature and relative humidity.[^umn-air-drying2018]

This is a scoped reference for interpreting a regional system, not a complete dryer operating procedure. Fan sizing, grain depth, safe sampling/access and the operating plan must be resolved from the full equipment/site instructions. The linked source’s temporary cold-season holding options are distinct from its final drying endpoint.

## Smallholder sheet method and remaining home-scale work

The [shelling and winnowing task](../procedures/shell-and-winnow-grain-maize.md) removes kernels and loose debris after drying. Its household fan is used for separation, not a validated drying setup. Hanging ears, a household container and an engineered bin do not share an established airflow or drying schedule here.

The [FAO sheet-drying procedure](../procedures/sun-dry-shelled-grain-maize.md) supplies layer depth, movement and night protection for partially dried shelled maize in an East/Southern African extension context. It does not close local weather or storage-endpoint decisions.

Before claiming a complete home route, establish air conditions and loading, a representative moisture-sampling plan, endpoint appropriate to storage temperature/duration, packaging and monitoring, and food-quality assessment. No numerical drying time or home shelf life is inferred from this commercial reference. [Crop](../crops/maize-grain.md) · [Sources](../sources/maize-grain-research.md).


[^umn-air-drying2018]: [William Wilcke and R. Vance Morey — Natural-air corn drying, University of Minnesota Extension, reviewed 2018](https://extension.umn.edu/agriculture/crop-production/corn/natural-air-corn-drying).
