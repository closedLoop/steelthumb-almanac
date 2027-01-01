---
type: Procedure
title: Inoculate prepared oyster straw bags
description: Field & Forest wet-mass spawn dosing and bag packing, conditional on
  compatible preparation and care.
status: draft
sources:
- id: fieldforest-straw
  title: How to Grow Oyster Mushrooms on Straw — Field & Forest Products
  resource: https://fieldforest.net/how-to-grow-oyster-mushrooms-on-straw/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cool
    kind: recommendation
    statement: Cool heat-treated straw below 75°F internally before inoculating.
    applicability:
      conditions: Field & Forest straw-compatible oyster spawn; prepared wet straw.
    evidence:
    - source_id: fieldforest-straw
      relation: supports
      locator: 1. Prepare the substrate — cooling paragraph
  - id: dose
    kind: descriptive
    statement: Spawn rate is 5–10% of wet straw mass; beginners are advised at least
      10%.
    applicability:
      conditions: Field & Forest straw-compatible oyster spawn; prepared wet straw.
    evidence:
    - source_id: fieldforest-straw
      relation: supports
      locator: 2. Inoculate — opening paragraph and starred beginner note
  - id: pack
    kind: recommendation
    statement: Indoors in a clean, low-traffic area, layer straw and spawn, pack tightly,
      close and label.
    applicability:
      conditions: Field & Forest straw-compatible oyster spawn; prepared wet straw.
    evidence:
    - source_id: fieldforest-straw
      relation: supports
      locator: 2. Inoculate — working area, packing and alternative layering paragraphs
  - id: holes
    kind: recommendation
    statement: Immediately make holes 4–6 inches apart in a diamond pattern.
    applicability:
      conditions: Field & Forest straw-compatible oyster spawn; prepared wet straw.
    evidence:
    - source_id: fieldforest-straw
      relation: supports
      locator: 2. Inoculate — final paragraph
  relations:
  - predicate: applies_to
    target: /crops/oyster-mushroom.md
---

# Inoculate prepared oyster straw bags

Use supplier-confirmed straw-compatible cultivated oyster spawn and prepared, drained straw. Confirm the label's species/strain, spawn type, substrate compatibility and subsequent care instructions first. This task begins after treatment; it does not authorize substituting untreated straw or a different substrate.

Have a scale, clean handling space, suitable sleeves and closures, labels, and the provider's hole-size and incubation instructions. Container dimensions and hole diameter remain decisions for that compatible protocol; no size is invented here.

## Check readiness and weigh

<a id="cool"></a>
For heat-treated straw, confirm an internal temperature **below 75°F** before inoculating.[^fieldforest-straw]

<a id="dose"></a>
The supplier gives **5–10% of wet straw mass**, with **at least 10%** for beginners.[^fieldforest-straw]

Editorial selection: use 10% for this beginner calculation, the shared endpoint of those statements. Weigh the prepared, drained straw without its container; multiply that mass by 0.10 to calculate spawn mass in the same unit. This is a calculation from the stated basis, not a new trial result. Do not use dry straw mass or total final mixture mass as the denominator. Retain both measured masses in the batch record. This does not retrospectively resolve another source's unspecified denominator.

## Pack and identify

<a id="pack"></a>
In a clean indoor area with little traffic, layer straw and spawn, pack tightly, close and label.[^fieldforest-straw]

<a id="holes"></a>
Immediately make holes **4–6 inches apart in a diamond pattern**.[^fieldforest-straw]

Record the actual bag dimensions, hole specification, strain and lot, preparation method and inoculation date. Labeling content and records here are editorial documentation suggestions. If the batch mass, treatment history or material identity is uncertain, resolve it before calculating or packing; no retrospective salvage method is supplied.

## Handoff

Obtain the provider's complete incubation and fruiting protocol before making a batch. The [UF/IFAS bag-care page](incubate-oyster-straw-bags.md) is a separately scoped method, not a validated continuation of this supplier route. Likewise, the [thermal alternatives](heat-treat-oyster-straw.md) do not constitute a tested combined protocol with these instructions. Confirm compatibility rather than silently stitching parameters together.

Monitor the subsequent batch and record actual colonization and contamination separately from the source instructions. [Source notes](../sources/oyster-mushroom-research.md) preserve the supplier's unresolved fruiting-humidity discrepancy. [Crop hub](../crops/oyster-mushroom.md).

[^fieldforest-straw]: [Field & Forest Products](https://fieldforest.net/how-to-grow-oyster-mushrooms-on-straw/), preparation and inoculation sections.
