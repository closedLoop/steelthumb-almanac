---
type: Guide
title: Choose a cowpea leaf-harvest strategy
description: Separate leaf and grain goals, harvest operations and evidence limits.
status: draft
sources:
- id: saidi-cowpea-2010
  title: Saidi, Itulya, Aguyoh and Ngouajio — Leaf Harvesting Time and Frequency Affect
    Vegetative and Grain Yield of Cowpea (2010)
  resource: https://acsess.onlinelibrary.wiley.com/doi/abs/10.2134/agronj2009.0421
- id: masinde-cowpea-2025
  title: Masinde, Omami and Rop — Effect of Harvesting Frequency on Cowpea Growth
    and Leaf Yield in Trans Nzoia County, Kenya (2025)
  resource: https://ajfand.net/Volume25/No9/Masinde25470.pdf
- id: kudum-cowpea-article-2022
  title: Kudum, Chemining’wa, Kinama and Mac — Effect of intensity and frequency of
    leaf harvesting on growth, nodulation, and yield of selected cowpea varieties
    (2022)
  resource: https://eajsti.org/index.php/EAJSTI/article/download/366/124
- id: kudum-cowpea-thesis-2022
  title: Ayor Elizabeth Kudum — Effects of Leaf Harvesting Intensity and Frequency
    on Growth, Nodulation and Yield of Three Cowpea Varieties in Bor and Awerial County,
    South Sudan (MSc thesis, University of Nairobi, 2022)
  resource: https://erepository.uonbi.ac.ke/server/api/core/bitstreams/f8a15066-eed6-42d8-a53d-6d54920f93d7/content
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: dual-purpose
    kind: descriptive
    statement: The K80 study abstract associates weekly picking with more leaves and
      fortnightly picking with more grain.
    applicability:
      conditions: Four seasons at Katumani; sole cowpea and maize intercrop. Abstract-only
        evidence; removal intensity not inspected.
    evidence:
    - source_id: saidi-cowpea-2010
      relation: supports
      locator: Abstract, treatment and yield paragraphs
  - id: harvest-operation
    kind: descriptive
    statement: The Kitale trial compared repeated shoot capping with destructive whole-plant
      harvest.
    applicability:
      conditions: Kitale 2014/2015 trial; cultivar not established in inspected methods.
    evidence:
    - source_id: masinde-cowpea-2025
      relation: supports
      locator: Methods p.27711; Table 2 p.27719; yield discussion p.27716
  - id: interval-comparison
    kind: descriptive
    statement: Kitale weekly and fortnightly cumulative leaf yields were not significantly
      different.
    applicability:
      conditions: Reported LSD comparison; absence of significance does not establish
        equivalence.
    evidence:
    - source_id: masinde-cowpea-2025
      relation: supports
      locator: Results p.27715; Figure 6 and caption p.27716
  - id: south-sudan-material
    kind: descriptive
    statement: The Bor/Awerial study tested Kunde M66, Lubia and Areng, beginning
      leaf harvest four weeks after sowing.
    applicability:
      conditions: South Sudan field experiment; experimental starting event, not universal
        harvest readiness.
    evidence:
    - source_id: kudum-cowpea-article-2022
      relation: supports
      locator: PDF pp.2–3, Experimental procedure and Data collection
    quantity:
      property: experimental_first_leaf_harvest
      unit: week
      value: 4
      basis: After sowing in this experiment; not after emergence or a prescribed
        start for another cultivar/site.
  - id: south-sudan-site-response
    kind: descriptive
    statement: In thesis Table 4.10, the 20% and 40% treatments exceeded the unpicked
      control in grain yield at Awerial; the control ranked highest at Bor.
    applicability:
      conditions: Reported treatment means for the studied material; percentage denominator
        unresolved, not a removal prescription.
    evidence:
    - source_id: kudum-cowpea-thesis-2022
      relation: supports
      locator: Printed p.29 / PDF p.38, Table 4.10 grain-yield columns and accompanying
        text
---

# Choose a cowpea leaf-harvest strategy

Choose the intended output before using a harvest calendar: [cowpea](../crops/cowpea.md) leaves, seeds, or both. The [existing harvest task](../procedures/harvest-cowpea.md) retains its regional readiness cues and conservative picking limits. This guide explains why trial intervals alone do not settle the amount to remove.

## Grain and leaf goals

<a id="dual-purpose"></a>
The K80 study abstract associates weekly picking with more leaves and fortnightly picking with more grain.[^saidi-cowpea-2010]

Scope: four Katumani seasons, sole crop and maize intercrop. Only the abstract was accessible; no physical removal prescription is derived. Editorial decision: a leaf-priority recommendation must not be treated as a promise to preserve grain output. Keep the intended food part in the garden record.

## A different harvest operation

<a id="harvest-operation"></a>
The Kitale trial compared repeated shoot capping with destructive whole-plant harvest.[^masinde-cowpea-2025]

<a id="interval-comparison"></a>
Kitale weekly and fortnightly cumulative leaf yields were not significantly different.[^masinde-cowpea-2025]

This does not prove the intervals equivalent. More importantly for applying the result, plucking individual leaves, removing shoot tips and uprooting plants are different tasks. Do not substitute one for another under the same calendar. This guide adopts no new cutting height, foliage percentage, yield forecast or claim of universal optimum.

## South Sudan: material and site matter

<a id="south-sudan-material"></a>
The Bor/Awerial study tested Kunde M66, Lubia and Areng, beginning leaf harvest four weeks after sowing.[^kudum-cowpea-article-2022]

<a id="south-sudan-site-response"></a>
In thesis Table 4.10, the 20% and 40% treatments exceeded the unpicked control in grain yield at Awerial; the control ranked highest at Bor.[^kudum-cowpea-thesis-2022]

Those percentages name experimental treatments; they are not instructions to remove that fraction of a garden plant. The inspected methods do not establish whether to measure leaf count, area or another basis, nor a reproducible leaf-selection rule. Consequently, the result cannot resolve the missing picking dose in the existing Procedure.

The opposite site responses also prevent a universal assertion that leaf picking either preserves or necessarily reduces grain yield. Keep source-specific results attached to the material, operation and environment. [South Sudan source inspection](../sources/cowpea-south-sudan-research.md) records the remaining method and cross-publication differences.

## Make the next decision

Use the supported [harvest route](../procedures/harvest-cowpea.md#leaf-action) for physical picking and initial handling. Before repeat picking, inspect the remaining canopy and new growth. If recovery is weak, defer the next removal and use [cowpea care checks](../procedures/care-for-cowpea.md) to examine water stress, damage and crop condition; record what changes afterward. This is editorial linkage, not an outcome of the cited experiments.

For a locally calibrated schedule, obtain cultivar-specific guidance specifying the starting event, actual plant stage, leaves or shoot length removed, retained canopy, endpoint and production purpose. A weekly reminder is an inspection opportunity, not a command to strip a stressed plant. Named material and a reproducible removal method remain required before either experiment becomes a new home-garden procedure.

[Source access, reporting conflicts and next evidence](../sources/cowpea-harvest-trials-research.md). No controlled-system transfer or field success is asserted.

[^saidi-cowpea-2010]: [Saidi et al., 2010](https://acsess.onlinelibrary.wiley.com/doi/abs/10.2134/agronj2009.0421).
[^masinde-cowpea-2025]: [Masinde et al., 2025](https://ajfand.net/Volume25/No9/Masinde25470.pdf).

[^kudum-cowpea-article-2022]: [Kudum et al., 2022 article](https://eajsti.org/index.php/EAJSTI/article/download/366/124).
[^kudum-cowpea-thesis-2022]: [Kudum, 2022 thesis](https://erepository.uonbi.ac.ke/server/api/core/bitstreams/f8a15066-eed6-42d8-a53d-6d54920f93d7/content).
