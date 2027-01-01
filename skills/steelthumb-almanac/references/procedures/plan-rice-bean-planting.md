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
    Kharif Crops of Assam, 2009
  resource: https://static.vikaspedia.in/media/files_en/agriculture/crop-production/kharif-crops-assam.pdf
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
      locator: PDF page 46, printed page 80, Rice bean — varieties and sowing time
  - id: assam-soil
    kind: descriptive
    statement: The Assam grain package prefers sandy loam and surface drains that remove excess water.
    applicability:
      conditions: Central Brahmaputra Valley Zone; distinguish from flooded rice cultivation.
    evidence:
    - source_id: assam-rice-2009
      relation: supports
      locator: PDF page 46, printed page 80, Soil Type and Land Preparation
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

[^assam-rice-2009]: [Assam Agricultural University and Department of Agriculture, Assam — Package of Practices for Kharif Crops of Assam, 2009](https://static.vikaspedia.in/media/files_en/agriculture/crop-production/kharif-crops-assam.pdf).

<a id="assam-season"></a>
Assam’s 2009 grain package lists mid-August to mid-September sowing for RBL 4, RBL 5 and Beziamah.[^assam-rice-2009]

<a id="assam-soil"></a>
The Assam grain package prefers sandy loam and surface drains that remove excess water.[^assam-rice-2009]

[^prota-rice]: [R. Rajerison — Vigna umbellata, PROTA, 2006; Pl@ntUse hosted monograph](https://plantuse.plantnet.org/en/Vigna_umbellata_(PROTA)).

<a id="frost"></a>
PROTA describes rice bean as frost-susceptible.[^prota-rice]

## Apply regional evidence without merging packages

For the Central Brahmaputra Valley branch, first confirm that the named material is available and still locally recommended. Record the selected sowing window, drainage and seasonal frost exposure. The Nepal branch's photoperiod discussion does not prove that any Nepal landrace follows Assam's calendar. PROTA's general Indian kharif calendar also cannot replace a zone-specific recommendation.

The Assam original supplies spacing and seed-rate tables, but these numerical PDF settings remain pending visual verification and are not adopted here. It does not supply sowing depth. The [Tehri experiment](../guides/rice-bean-tehri-establishment.md) now supplies measured depth and layout for two named stocks, but did not test their optimality or applicability to Assam. Obtain a locally supported establishment plan from a grain-purpose supplier or regional agronomist. Keep the planning task partial until the remaining establishment inputs are recorded.
