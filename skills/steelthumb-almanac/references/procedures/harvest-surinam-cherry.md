---
type: Procedure
title: Harvest and prepare Surinam cherry
description: Abscission-stage harvesting, fruit-fly sanitation, seeding, chilling to reduce resinous flavor, and seed toxicity safeguards for Eugenia uniflora.
status: draft
tags:
- procedure
- harvest
- postharvest
- surinam-cherry
- food-safety
sources:
- id: morton-surinam
  title: 'Julia F. Morton — Surinam Cherry (Eugenia uniflora L.), Fruits of Warm Climates, 1987'
  resource: https://hort.purdue.edu/newcrop/morton/surinam_cherry.html
- id: nparks-uniflora
  title: 'Singapore NParks Flora & Fauna Web — Eugenia uniflora L.'
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/1/9/1996
- id: icraf-uniflora
  title: 'C. Orwa et al. — Agroforestree Database 4.0: Eugenia uniflora L. (World Agroforestry, 2009)'
  resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Eugenia_uniflora.PDF
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/surinam-cherry.md
  claims:
  - id: abscission-cue
    kind: recommendation
    statement: 'Harvest Surinam cherries approximately 3 weeks after flowering only when full deep scarlet or dark purple-black color has developed and the fruit falls cleanly into a cupped hand at the slightest touch.'
    applicability:
      conditions: 'Applies to both bright-red and dark-purple ("black") selections; early orange-red picking locks in bitter resinous flavor.'
    evidence:
    - source_id: morton-surinam
      relation: supports
      locator: Season and Harvesting
    - source_id: nparks-uniflora
      relation: supports
      locator: Ethnobotanical Uses
    quantity:
      property: bloom_to_ripeness_days
      unit: d
      value: 21
  - id: daily-pick
    kind: recommendation
    statement: 'Gather ripe berries daily or twice daily into shallow padded containers to prevent bruising, overripe drop, and bird or fruit-fly losses.'
    applicability:
      conditions: 'Peak spring (May–June) and fall (September–November) harvest waves in subtropical climates.'
    evidence:
    - source_id: morton-surinam
      relation: supports
      locator: Season and Harvesting
    - source_id: icraf-uniflora
      relation: supports
      locator: Tree Management, p. 4
  - id: fruit-fly-sanitation
    kind: recommendation
    statement: 'Inspect thin-skinned fruit for stings or larvae of Caribbean and Mediterranean fruit flies (Anastrepha and Ceratitis spp.) and promptly remove fallen culls before flies reproduce or seeds volunteer.'
    applicability:
      conditions: 'Fruit-fly-endemic tropical/subtropical gardens; infestation varies strongly by microsite.'
    evidence:
    - source_id: morton-surinam
      relation: supports
      locator: Origin and Distribution and Pests and Diseases
  - id: chilling-and-prep
    kind: recommendation
    statement: 'Slit ripe berries vertically down one rib, spread open to extract the 1–3 resinous seeds cleanly, and refrigerate for 2–3 hours (optionally dusted with sugar) to dispel aromatic resin before serving raw or cooking into jams, relishes, pies, or fermented vinegar/wine.'
    applicability:
      conditions: 'Culinary preparation for fresh dessert service; whole-seed ingestion must be avoided.'
    evidence:
    - source_id: morton-surinam
      relation: supports
      locator: Food Uses and Toxicity
    - source_id: nparks-uniflora
      relation: supports
      locator: Fruit and Ethnobotanical Uses
    quantity:
      property: pre_serving_chill_hours
      unit: h
      min: 2
      max: 3
---

# Harvest and prepare Surinam cherry

Applies to [Surinam cherry](../crops/surinam-cherry.md) (*Eugenia uniflora*).

## 1. Readiness cues: never pick by orange-red color alone

<a id="abscission-cue"></a>
Fruits swell and mature rapidly—about 21 days after anthesis.[^morton-surinam][^icraf-uniflora] Do not tug firm orange or bright-red fruit off the stem: unripe or barely colored berries carry high resin and taste sharply of turpentine.[^morton-surinam][^nparks-uniflora] Cup a hand beneath each berry and brush gently; ripe fruit (deep scarlet in red types, dark maroon-purple to nearly black in dark types) releases at the lightest touch.[^morton-surinam]

## 2. Daily harvest and fruit-fly sanitation

<a id="daily-pick"></a>
Because flowering spans 6–8 weeks across spring and fall flushes, harvest daily or twice daily into shallow trays so thin-skinned berries neither crush under their own weight nor drop into leaf litter.[^morton-surinam][^icraf-uniflora]

<a id="fruit-fly-sanitation"></a>
Surinam cherry is a preferred host of Caribbean and Mediterranean fruit flies.[^morton-surinam] Slice open any stung or weeping fruit, discard infested or fallen fruit in sealed compost/waste rather than leaving them beneath the shrub, and avoid letting discarded seeds germinate on-site.[^morton-surinam]

## 3. Seeding, chilling, and culinary use

<a id="chilling-and-prep"></a>
- **Remove seeds strictly:** Make one vertical slit along a rib, pop out the 1 round seed or 2–3 flat-sided seeds along with clinging fibers, and dispose safely away from pets (dogs eating whole seeded fruit have developed diarrhea).[^morton-surinam][^nparks-uniflora]
- **De-resinate before fresh eating:** Refrigerate seeded halves for 2–3 hours—sprinkling lightly with sugar draws out juice and markedly reduces residual aromatic resin for fresh fruit salads, shortcake, or ice cream.[^morton-surinam] Seeded pulp also processes well into jam, jelly, syrup preserves, pies, relishes, pickles, and fermented vinegar or wine.[^morton-surinam][^icraf-uniflora]

[^morton-surinam]: [Julia F. Morton — Surinam Cherry (Eugenia uniflora L.), Fruits of Warm Climates, 1987](https://hort.purdue.edu/newcrop/morton/surinam_cherry.html).
[^nparks-uniflora]: [Singapore NParks Flora & Fauna Web — Eugenia uniflora L.](https://www.nparks.gov.sg/florafaunaweb/flora/1/9/1996).
[^icraf-uniflora]: [C. Orwa et al. — Agroforestree Database 4.0: Eugenia uniflora L. (World Agroforestry, 2009)](https://apps.worldagroforestry.org/treedb/AFTPDFS/Eugenia_uniflora.PDF).
