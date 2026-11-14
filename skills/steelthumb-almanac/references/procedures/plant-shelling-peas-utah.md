---
type: Procedure
title: 'Plant shelling peas: Utah ground route'
description: Spring direct sowing with a complete source layout and site-specific nutrient input.
status: draft
sources:
- id: usu-peas
  title: Dan Drost — How to Grow Peas in Your Garden, May 2020
  resource: https://extension.usu.edu/yardandgarden/research/peas-in-the-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use full sun and well-drained soil.
    applicability:
      conditions: Utah outdoor garden route.
    evidence:
    - source_id: usu-peas
      relation: supports
      locator: Opening summary and Soil
  - id: fertility
    kind: recommendation
    statement: Base preplant fertilizer on a soil test.
    applicability:
      conditions: Use actual report recommendations, not an assumed universal product rate.
    evidence:
    - source_id: usu-peas
      relation: supports
      locator: Soil Preparation
  - id: season
    kind: recommendation
    statement: Begin spring sowing when soil is workable and above 40°F.
    applicability:
      conditions: Utah spring route; soil temperature.
    evidence:
    - source_id: usu-peas
      relation: supports
      locator: Opening summary; Plants
    quantity:
      property: soil_temperature_threshold
      unit: degF
      value: 40
      basis: Sow above this threshold in source guidance.
  - id: layout
    kind: recommendation
    statement: Sow ½–1 inch deep, 1–2 inches apart, in rows 12–24 inches apart.
    applicability:
      conditions: Utah direct-sown garden peas.
    evidence:
    - source_id: usu-peas
      relation: supports
      locator: Planting and Spacing
    quantity:
      property: sowing_depth
      unit: in
      min: 0.5
      max: 1
      basis: Seed depth; in-row and between-row settings retained in statement.
  relations:
  - predicate: applies_to
    target: /crops/shelling-pea.md
---

# Plant shelling peas: Utah ground route

Have identified garden-pea seed, cultivar height information, a prepared bed, water, labels and a soil thermometer. Obtain a soil test and follow its amendment instructions before sowing. Select a local spring window; do not export Utah calendar dates to other climates.

<a id="site"></a>
Use full sun and well-drained soil.[^usu-peas]

<a id="fertility"></a>
Base preplant fertilizer on a soil test.[^usu-peas]

<a id="season"></a>
Begin spring sowing when soil is workable and above 40°F.[^usu-peas]

<a id="layout"></a>
Sow ½–1 inch deep, 1–2 inches apart, in rows 12–24 inches apart.[^usu-peas]

Editorial sequence: mark rows, distribute seed at the chosen spacing within the source range, cover evenly, label and establish moisture. Record the exact chosen settings rather than only the available range. Arrange [support and care](care-for-shelling-peas.md) for the cultivar.

Check emergence and compare gaps with seed condition, soil moisture and temperature. Persistent losses need local diagnosis before reseeding under identical conditions. Seed pretreatment and inoculant product/strain are not prescribed. Check the packet and local extension advice for those decisions. Continue to [harvest](harvest-shelling-peas.md); [crop](../crops/shelling-pea.md).


[^usu-peas]: [Dan Drost — How to Grow Peas in Your Garden, May 2020](https://extension.usu.edu/yardandgarden/research/peas-in-the-garden).
