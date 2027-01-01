---
type: Procedure
title: Cook Usui pea rice
description: JA Kishu rice-cooker method with explicit Japanese measures and appliance prerequisites.
status: draft
sources:
- id: maff-usui-rice
  title: MAFF — 豆ごはん 和歌山県; recipe credited to JA Kishu
  resource: https://www.maff.go.jp/j/keikaku/syokubunka/k_ryouri/search_menu/menu/mame_gohan_wakayama.html
- id: zojirushi-nwla-units
  title: Zojirushi NW-LA manual — cooking-note measures, printed page 26
  resource: https://www.zojirushi.co.jp/toiawase/TR_PDF/NWLA.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ingredients
    kind: recommendation
    statement: Use 3 gō rice, 200 g shelled Usui peas, 2 Japanese tablespoons sake and 1 Japanese teaspoon
      salt.
    applicability:
      conditions: JA Kishu recipe published by MAFF; fresh shelled peas and rice for washing, not dried
        peas.
    evidence:
    - source_id: maff-usui-rice
      relation: supports
      locator: 材料（4人分）
  - id: prepare
    kind: recommendation
    statement: Wash rice and drain in a sieve 30 minutes before cooking; shell and gently wash the peas.
    applicability:
      conditions: Same recipe; the rice stands drained, not submerged for a prescribed soak.
    evidence:
    - source_id: maff-usui-rice
      relation: supports
      locator: 作り方 1–2
  - id: cook
    kind: recommendation
    statement: Add rice and normal-cooking water to the cooker, stir in sake and salt, add peas, cook
      normally, then gently mix.
    applicability:
      conditions: Same recipe; water level and appliance compatibility must be resolved from the actual
        cooker instructions.
    evidence:
    - source_id: maff-usui-rice
      relation: supports
      locator: 作り方 3–6
  - id: measures
    kind: descriptive
    statement: The Zojirushi manual defines Japanese tablespoons as 15 ml, teaspoons as 5 ml and its white-rice
      cup as approximately 1 gō / 180 ml.
    applicability:
      conditions: Measurement reference only; the separate rinse-free-rice cup is not used here.
    evidence:
    - source_id: zojirushi-nwla-units
      relation: supports
      locator: Printed page 26, cooking-note units and white-rice measuring-cup row
  relations:
  - predicate: applies_to
    target: /crops/shelling-pea.md
---

# Cook Usui pea rice

Start with fresh food-purpose [Usui peas](../cultivars/pea-usui.md), rice intended for washing, potable water, sake and salt. Have a scale, sieve, bowl, rice paddle, calibrated Japanese rice measure and cooking spoons. Use a rice cooker whose instructions permit this quantity and ingredient combination with the specified cooking method. Resolve its capacity and water-mark instructions first; this is not a pressure-cooker model recommendation.

## Measure and prepare

<a id="ingredients"></a>
Use 3 gō rice, 200 g shelled Usui peas, 2 Japanese tablespoons sake and 1 Japanese teaspoon salt.[^maff-usui-rice]

<a id="measures"></a>
The Zojirushi manual defines Japanese tablespoons as 15 ml, teaspoons as 5 ml and its white-rice cup as approximately 1 gō / 180 ml.[^zojirushi-nwla-units]

<a id="prepare"></a>
Wash rice and drain in a sieve 30 minutes before cooking; shell and gently wash the peas.[^maff-usui-rice]

<a id="cook"></a>
Add rice and normal-cooking water to the cooker, stir in sake and salt, add peas, cook normally, then gently mix.[^maff-usui-rice]

The unit translation gives approximately 540 ml dry rice by volume, 30 ml sake and 5 ml salt. These are arithmetic conversions, not water quantities or ingredient weights. Do not substitute an unmarked household cup. Keep the recipe's water-then-seasoning sequence; if the actual appliance instructions require another method, obtain a compatible recipe rather than silently combining methods.

## Finish and record

The task ends with cooked rice mixed for serving. If rice remains hard, scorches or the cooker stops unexpectedly, record the rice type, measured quantities, water setting, appliance and program before changing a later attempt. No universal rescue-water dose or extra cycle is established here. The source provides no transferable cooking duration or food-core temperature.

For portions not eaten promptly, follow [cooling](cool-cooked-food-leftovers.md) and then [refrigerated storage and reheating](use-refrigerated-cooked-leftovers.md). These are separately sourced general handling tasks, not a pea-rice-specific shelf-life trial. No room-temperature holding, preservation, alcohol-removal guarantee, dried-pea substitution or no-wash-rice conversion is supplied.

[Harvest and shell](harvest-shelling-peas.md) · [Crop hub](../crops/shelling-pea.md) · [Recipe inspection](../sources/usui-pea-cooking-research.md).

[^maff-usui-rice]: [MAFF — 豆ごはん 和歌山県; recipe credited to JA Kishu](https://www.maff.go.jp/j/keikaku/syokubunka/k_ryouri/search_menu/menu/mame_gohan_wakayama.html).

[^zojirushi-nwla-units]: [Zojirushi NW-LA manual — cooking-note measures, printed page 26](https://www.zojirushi.co.jp/toiawase/TR_PDF/NWLA.pdf).
