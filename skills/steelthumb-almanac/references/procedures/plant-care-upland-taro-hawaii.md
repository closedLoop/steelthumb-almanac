---
type: Procedure
title: Plant and care for upland taro in Hawaiʻi
description: Prepared-huli route in unflooded soil, with local nutrient and planting inputs.
status: draft
sources:
- id: ctahr-taro-county
  title: CTAHR Hawaiʻi County — Vegetable Production, Taro section
  resource: https://www3.ctahr.hawaii.edu/hawaii/Vegetable.aspx
- id: ctahr-upland-taro
  title: Ramon S. de la Peña — Upland Taro, CTAHR HGV-18, January 1997
  resource: https://www.ctahr.hawaii.edu/oc/freepubs/pdf/Taro.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stock
    kind: recommendation
    statement: 'Select healthy hulis: planting pieces comprising lower leaf stalks attached to the upper
      corm.'
    applicability:
      conditions: Prepared food-crop hulis; dimensions vary between CTAHR sources, so obtain stock-specific
        preparation guidance.
    evidence:
    - source_id: ctahr-taro-county
      relation: supports
      locator: Taro — To obtain propagating materials
  - id: soil
    kind: recommendation
    statement: Use deep, friable, well-drained soil and avoid rocky ground that obstructs corm development
      and harvest.
    applicability:
      conditions: Hawaiʻi upland route.
    evidence:
    - source_id: ctahr-upland-taro
      relation: supports
      locator: Page 1, Soil
  - id: layout
    kind: recommendation
    statement: Space plants 18–24 inches apart within rows also 18–24 inches apart.
    applicability:
      conditions: HGV-18 home-garden layout; not the wider mechanized-field layout.
    evidence:
    - source_id: ctahr-upland-taro
      relation: supports
      locator: Page 1, Soil preparation
    quantity:
      property: plant_spacing
      unit: in
      min: 18
      max: 24
      basis: Within rows; row spacing also 18–24 inches.
  - id: depth
    kind: recommendation
    statement: Plant prepared hulis 3–4 inches deep with a hand planting tool.
    applicability:
      conditions: HGV-18 source depth; reference point not defined, so confirm placement with stock supplier.
    evidence:
    - source_id: ctahr-upland-taro
      relation: supports
      locator: Page 1, Propagation
    quantity:
      property: planting_depth
      unit: in
      min: 3
      max: 4
      basis: HGV-18 planting depth; not total burial of leaf stalks.
  - id: water
    kind: recommendation
    statement: Maintain moist but fully drained soil during growth, supplementing rainfall where needed.
    applicability:
      conditions: Unflooded route; do not generalize waterlogging tolerance across corm/cormel types.
    evidence:
    - source_id: ctahr-upland-taro
      relation: supports
      locator: Page 1, Climate; page 2, Irrigation
  - id: nutrition
    kind: recommendation
    statement: Obtain soil analysis and a fertilizer recommendation appropriate to the site.
    applicability:
      conditions: Published example fertilizer rates were for relatively infertile soils and are not adopted
        universally.
    evidence:
    - source_id: ctahr-upland-taro
      relation: supports
      locator: Page 2, Fertilizers continuation
  - id: weeds
    kind: recommendation
    statement: Control weeds while the canopy establishes; minimize later cultivation to avoid root and
      corm injury.
    applicability:
      conditions: Qualitative home-garden management, not an herbicide protocol.
    evidence:
    - source_id: ctahr-upland-taro
      relation: supports
      locator: Page 2, Weed control
  relations:
  - predicate: applies_to
    target: /crops/taro.md
---

# Plant and care for upland taro in Hawaiʻi

Gather labeled [taro](../crops/taro.md) hulis from a food-crop supplier, a hand planting tool, measuring line and reliable water. Confirm cultivar, planting season, huli preparation and depth reference with that supplier. Do not substitute an unidentified ornamental or a dormant cormel for the prepared-huli starting material. Obtain the soil recommendation before adding fertilizer.

<a id="stock"></a>
Select healthy hulis: planting pieces comprising lower leaf stalks attached to the upper corm.[^ctahr-taro-county]

<a id="soil"></a>
Use deep, friable, well-drained soil and avoid rocky ground that obstructs corm development and harvest.[^ctahr-upland-taro]

<a id="layout"></a>
Space plants 18–24 inches apart within rows also 18–24 inches apart.[^ctahr-upland-taro]

<a id="depth"></a>
Plant prepared hulis 3–4 inches deep with a hand planting tool.[^ctahr-upland-taro]

<a id="water"></a>
Maintain moist but fully drained soil during growth, supplementing rainfall where needed.[^ctahr-upland-taro]

<a id="nutrition"></a>
Obtain soil analysis and a fertilizer recommendation appropriate to the site.[^ctahr-upland-taro]

<a id="weeds"></a>
Control weeds while the canopy establishes; minimize later cultivation to avoid root and corm injury.[^ctahr-upland-taro]

Editorial sequence: prepare a bed where the stated moisture condition can be maintained, mark rows and plants, place hulis using the confirmed stock instructions, and record cultivar and date. Observe establishment and water availability, keep early competition low and avoid damaging developing corms during later care. This does not include manufacturing hulis from uninspected plants or designing an irrigation system.

## Investigate decline before harvest

Distinguish gradual late-cycle leaf decline from early patchy lesions, collapse or persistently dry root zones. Check water supply, drainage and planting-material health. For disease-like symptoms, obtain current local diagnosis; historical disease-control advice is not adopted as a current treatment. Document the symptoms and any subsequent response separately. [Harvest cues](harvest-upland-taro.md) alone cannot diagnose disease.

The field nutrient schedule in Santos differs from HGV-18; no universal blended schedule is inferred. Named cultivars, adequate local growing season, cold-climate containers and complete flooded/protected/soilless systems remain open. [Sources](../sources/taro-research.md).


[^ctahr-taro-county]: [CTAHR Hawaiʻi County — Vegetable Production, Taro section](https://www3.ctahr.hawaii.edu/hawaii/Vegetable.aspx).
[^ctahr-upland-taro]: [Ramon S. de la Peña — Upland Taro, CTAHR HGV-18, January 1997](https://www.ctahr.hawaii.edu/oc/freepubs/pdf/Taro.pdf).
