---
type: Procedure
title: Plan rice-bean planting
description: Resolve local grain-purpose material and missing establishment inputs before sowing.
status: draft
sources:
- id: libird-rice
  title: Kamal Khadka and Barun Dev Acharya — Cultivation Practices of Ricebean, LI-BIRD, 2009
  resource: https://libird.org/wp-content/uploads/2022/04/Ricebean_Booklet_English.pdf
- id: assam-rice-2009
  title: Assam Agricultural University and Department of Agriculture, Assam — Package of Practices for
    Kharif Crops of Assam, 2009; KVK Dibrugarh-hosted copy
  resource: https://kvkdibrugarh.aau.ac.in/pp/kharif.pdf
- id: prota-rice
  title: R. Rajerison — Vigna umbellata, PROTA, 2006; Pl@ntUse hosted monograph
  resource: https://plantuse.plantnet.org/en/Vigna_umbellata_(PROTA)
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: daylength
    kind: descriptive
    statement: The Nepal guide describes most varieties as photoperiod-sensitive and late-flowering.
    applicability:
      conditions: Nepal practices described in 2009; local landrace and season matter.
    evidence:
    - source_id: libird-rice
      relation: supports
      locator: Printed pages 12–13, Climatic Conditions
  - id: exposure
    kind: recommendation
    statement: Choose an unshaded site for the Nepal branch.
    applicability:
      conditions: Nepal practices described in 2009; local landrace and season matter.
    evidence:
    - source_id: libird-rice
      relation: supports
      locator: Printed page 13, Land Selection
  - id: assam-season
    kind: descriptive
    statement: Assam’s 2009 grain package lists mid-August to mid-September sowing for RBL 4, RBL 5 and
      Beziamah.
    applicability:
      conditions: Central Brahmaputra Valley Zone only; historical recommendation requiring current local
        confirmation.
    evidence:
    - source_id: assam-rice-2009
      relation: supports
      locator: KVK copy, PDF page 44, printed p. 79, Varieties and Sowing Time
  - id: assam-soil
    kind: descriptive
    statement: The Assam grain package prefers sandy loam and surface drains that remove excess water.
    applicability:
      conditions: Central Brahmaputra Valley Zone; distinguish from flooded rice cultivation.
    evidence:
    - source_id: assam-rice-2009
      relation: supports
      locator: KVK copy, PDF page 44, printed p. 79, Soil Type and Land Preparation
  - id: frost
    kind: descriptive
    statement: PROTA describes rice bean as frost-susceptible.
    applicability:
      conditions: Species-level ecological account; does not establish a cultivar-specific temperature
        threshold.
    evidence:
    - source_id: prota-rice
      relation: supports
      locator: Ecology
  - id: assam-rows
    kind: descriptive
    statement: The 2009 Assam package specifies 30 cm between rice-bean rows.
    applicability:
      conditions: Historical 2009 grain package, Central Brahmaputra Valley Zone only; RBL 4, RBL 5 and
        Beziamah context, requiring current local confirmation.
    evidence:
    - source_id: assam-rice-2009
      relation: supports
      locator: KVK copy, printed p. 80 / PDF page 45, Spacing
    quantity:
      property: historical_row_spacing
      unit: cm
      basis: Grain rice bean in the stated zone; not the separate fodder package.
      value: 30
  - id: assam-plants
    kind: descriptive
    statement: It specifies 10 cm between plants.
    applicability:
      conditions: Historical 2009 grain package, Central Brahmaputra Valley Zone only; RBL 4, RBL 5 and
        Beziamah context, requiring current local confirmation.
    evidence:
    - source_id: assam-rice-2009
      relation: supports
      locator: KVK copy, printed p. 80 / PDF page 45, Spacing
    quantity:
      property: historical_within_row_spacing
      unit: cm
      basis: Plant interval, not seeds per station or a thinning stage.
      value: 10
  - id: assam-rbl-rate
    kind: descriptive
    statement: Its seed rate for RBL 4 and RBL 5 is 22–27 kg/ha.
    applicability:
      conditions: Historical 2009 grain package, Central Brahmaputra Valley Zone only; RBL 4, RBL 5 and
        Beziamah context, requiring current local confirmation.
    evidence:
    - source_id: assam-rice-2009
      relation: supports
      locator: KVK copy, printed p. 80 / PDF page 45, Seed Rate
    quantity:
      property: historical_seed_rate
      unit: kg/ha
      basis: Area seed mass for named RBL varieties; not a seed-count or germination guarantee.
      min: 22
      max: 27
  - id: assam-beziamah-rate
    kind: descriptive
    statement: Its seed rate for Beziamah is 15–20 kg/ha.
    applicability:
      conditions: Historical 2009 grain package, Central Brahmaputra Valley Zone only; RBL 4, RBL 5 and
        Beziamah context, requiring current local confirmation.
    evidence:
    - source_id: assam-rice-2009
      relation: supports
      locator: KVK copy, printed p. 80 / PDF page 45, Seed Rate
    quantity:
      property: historical_seed_rate
      unit: kg/ha
      basis: Area seed mass for Beziamah; not interchangeable with the RBL rate.
      min: 15
      max: 20
  relations:
  - predicate: applies_to
    target: /crops/rice-bean.md
---

# Plan rice-bean planting

<a id="daylength"></a>
The Nepal guide describes most varieties as photoperiod-sensitive and late-flowering.[^libird-rice]

<a id="exposure"></a>
Choose an unshaded site for the Nepal branch.[^libird-rice]

## Planning task

Obtain labeled grain-purpose seed and record origin, growth habit and local maturity experience. Ask the supplier or regional extension whether that material flowers and ripens within the available season. A common name or successful vegetative growth does not complete that decision.

Editorial planning sequence: map the available plot and access, record exposure and drainage, then obtain a locally supported sowing date, depth, row and within-row placement, germination expectation, seed treatment/inoculation decision and soil-test nutrition plan. Specify how moisture will be checked during establishment. Do not execute a purported complete sowing protocol from this page: those settings remain missing.

Keep sole-crop and intercrop plans separate. Fodder instructions cannot supply grain-purpose spacing by assumption. A rice-bund reference does not establish flooded-root suitability. Retain local names alongside botanical identity; do not assign a named landrace's maturity to an unidentified seed lot. Document any later garden adaptation and its evidence.

Continue [care](care-for-rice-bean.md) and [harvest](harvest-rice-bean.md); return to the [crop hub](../crops/rice-bean.md).


[^libird-rice]: [Kamal Khadka and Barun Dev Acharya — Cultivation Practices of Ricebean, LI-BIRD, 2009](https://libird.org/wp-content/uploads/2022/04/Ricebean_Booklet_English.pdf).

[^assam-rice-2009]: [Assam Agricultural University and Department of Agriculture, Assam — Package of Practices for Kharif Crops of Assam, 2009; KVK Dibrugarh-hosted copy](https://kvkdibrugarh.aau.ac.in/pp/kharif.pdf).

<a id="assam-season"></a>
Assam’s 2009 grain package lists mid-August to mid-September sowing for RBL 4, RBL 5 and Beziamah.[^assam-rice-2009]

<a id="assam-soil"></a>
The Assam grain package prefers sandy loam and surface drains that remove excess water.[^assam-rice-2009]

[^prota-rice]: [R. Rajerison — Vigna umbellata, PROTA, 2006; Pl@ntUse hosted monograph](https://plantuse.plantnet.org/en/Vigna_umbellata_(PROTA)).

<a id="frost"></a>
PROTA describes rice bean as frost-susceptible.[^prota-rice]

## Apply regional evidence without merging packages

For the Central Brahmaputra Valley branch, first confirm that the named material is available and still locally recommended. Record the selected sowing window, drainage and seasonal frost exposure. The Nepal branch's photoperiod discussion does not prove that any Nepal landrace follows Assam's calendar. PROTA's general Indian kharif calendar also cannot replace a zone-specific recommendation.

The KVK-hosted 2009 original has now been visually checked; the historical spacing and variety-specific seed rates appear below. It still does not supply sowing depth. The [Tehri experiment](../guides/rice-bean-tehri-establishment.md) now supplies measured depth and layout for two named stocks, but did not test their optimality or applicability to Assam. Obtain a locally supported establishment plan from a grain-purpose supplier or regional agronomist. Keep the planning task partial until the remaining establishment inputs are recorded.

## Historical Assam layout and seed budgeting

<a id="assam-rows"></a>The 2009 Assam package specifies 30 cm between rice-bean rows.[^assam-rice-2009]

<a id="assam-plants"></a>It specifies 10 cm between plants.[^assam-rice-2009]

<a id="assam-rbl-rate"></a>Its seed rate for RBL 4 and RBL 5 is 22–27 kg/ha.[^assam-rice-2009]

<a id="assam-beziamah-rate"></a>Its seed rate for Beziamah is 15–20 kg/ha.[^assam-rice-2009]

Use the named stock when discussing a local grain plan; do not combine the seed mass for one variety with an unidentified landrace. Keep measured plot area, germination and actual stand separate from the seed budget. These historical figures supply neither seeds per station nor a thinning cue. Obtain those and current seasonal advice before sowing. The [Tehri layout](../guides/rice-bean-tehri-establishment.md) used other varieties and conditions; its settings are not averaged with this package. Confirm access for weeding and picking when adapting a field layout to a bed.
