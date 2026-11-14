---
type: Procedure
title: Prune redcurrant and whitecurrant bushes
description: Separate Ontario renewal and RHS short-stem framework methods; not blackcurrant pruning.
status: draft
sources:
- id: rhs-red-prune
  title: 'RHS Advice Team — Redcurrants and whitecurrants: pruning and training'
  resource: https://www.rhs.org.uk/fruit/redcurrants/redcurrant-pruning-and-training
- id: ontario-currant
  title: OMAFRA (November 2022), factsheet 22-033 — Growing Currants and Gooseberries for Home Gardens
  resource: https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: fruiting
    kind: descriptive
    statement: Redcurrants and whitecurrants flower at the bases of last season’s shoots and on older
      short fruiting spurs.
    applicability:
      conditions: RHS UK guidance for cultivated redcurrant and whitecurrant ordinary bushes.
    evidence:
    - source_id: rhs-red-prune
      relation: supports
      locator: Before you start — Fruiting
  - id: ontario-initial
    kind: recommendation
    statement: Ontario advises cutting branches to 10–15 cm at planting; for fall planting, defer that
      cut until spring.
    applicability:
      conditions: OMAFRA Ontario home-garden redcurrant guidance; ground-grown nursery plants.
    evidence:
    - source_id: ontario-currant
      relation: supports
      locator: Setting Plants, PDF page 3
    quantity:
      property: initial_branch_length
      unit: cm
      min: 10
      max: 15
      basis: Remaining branch length at establishment, not a depth.
  - id: ontario-renewal
    kind: recommendation
    statement: For dormant Ontario bushes, retain 3–4 shoots in each age class of one, two and three years;
      remove older shoots.
    applicability:
      conditions: OMAFRA Ontario home-garden redcurrant guidance; ground-grown nursery plants.
    evidence:
    - source_id: ontario-currant
      relation: supports
      locator: Pruning, PDF pages 3–4
    quantity:
      property: retained_shoots_per_age_class
      unit: shoot
      min: 3
      max: 4
      basis: Each of three age classes; not the total per bush.
  - id: uk-initial
    kind: recommendation
    statement: After planting a UK bush, clear shoots from its short main stem; retain up to five strong,
      spaced branches cut to 15–20 cm.
    applicability:
      conditions: RHS UK guidance for cultivated redcurrant and whitecurrant ordinary bushes.
    evidence:
    - source_id: rhs-red-prune
      relation: supports
      locator: Bushes – initial pruning and training, Year 1
    quantity:
      property: initial_branch_length
      unit: cm
      min: 15
      max: 20
      basis: RHS bush framework route; alternative to Ontario establishment cut.
  - id: uk-second
    kind: recommendation
    statement: Next late winter, halve last year’s growth on original framework branches and selected
      additional branches; reduce unwanted shoots to one outward bud. Aim for 8–10 main branches.
    applicability:
      conditions: RHS UK guidance for cultivated redcurrant and whitecurrant ordinary bushes.
    evidence:
    - source_id: rhs-red-prune
      relation: supports
      locator: Bushes – initial pruning and training, Year 2
    quantity:
      property: framework_branch_count
      unit: branch
      min: 8
      max: 10
      basis: Target open-centred bush framework after formative pruning.
  - id: uk-established
    kind: recommendation
    statement: While dormant, remove dead/damaged and low branches; shorten main-branch new growth by
      one-quarter to one-half and laterals to 1–2 buds, preserving replacement shoots. Renew 1–2 old unproductive
      branches annually or biennially.
    applicability:
      conditions: RHS UK guidance for cultivated redcurrant and whitecurrant ordinary bushes.
    evidence:
    - source_id: rhs-red-prune
      relation: supports
      locator: Bushes – pruning and training established plants, Winter pruning
    quantity:
      property: main_branch_new_growth_removed
      unit: fraction
      min: 0.25
      max: 0.5
      basis: Fraction of previous-season extension removed, not fraction of whole bush.
  relations:
  - predicate: applies_to
    target: /crops/redcurrant.md
  - predicate: applies_to
    target: /crops/whitecurrant.md
---

# Prune redcurrant and whitecurrant bushes

Confirm that the plant is a redcurrant or whitecurrant bush, not a cordon, fan or standard. Have pruning tools and identify branch age or the framework and last season’s extension before cutting. If age/form cannot be determined, obtain a nursery or extension demonstration rather than combine these alternatives.

<a id="fruiting"></a>
Redcurrants and whitecurrants flower at the bases of last season’s shoots and on older short fruiting spurs.[^rhs-red-prune]

The RHS branch below also applies to [whitecurrants](../crops/whitecurrant.md). The Ontario branch remains redcurrant-only.

## Ontario renewal route

<a id="ontario-initial"></a>
Ontario advises cutting branches to 10–15 cm at planting; for fall planting, defer that cut until spring.[^ontario-currant]

<a id="ontario-renewal"></a>
For dormant Ontario bushes, retain 3–4 shoots in each age class of one, two and three years; remove older shoots.[^ontario-currant]

## RHS framework route

Schedule the winter cuts while dormant, from late winter to early spring before new growth.[^rhs-red-prune]

<a id="uk-initial"></a>
After planting a UK bush, clear shoots from its short main stem; retain up to five strong, spaced branches cut to 15–20 cm.[^rhs-red-prune]

<a id="uk-second"></a>
Next late winter, halve last year’s growth on original framework branches and selected additional branches; reduce unwanted shoots to one outward bud. Aim for 8–10 main branches.[^rhs-red-prune]

<a id="uk-established"></a>
While dormant, remove dead/damaged and low branches; shorten main-branch new growth by one-quarter to one-half and laterals to 1–2 buds, preserving replacement shoots. Renew 1–2 old unproductive branches annually or biennially.[^rhs-red-prune]

Editorial interpretation: formative years describe stages after planting, not the nursery plant’s age. Select additional branches to reach the stated framework target; do not add a full new set to an already complete framework. Make formative cuts above outward buds, using upward buds for nearly horizontal branches as directed by the RHS source.[^rhs-red-prune]

Keep these regional systems separate. Do not follow Ontario whole-shoot renewal and then apply every RHS framework cut to the same bush. Summer restriction, neglected-bush renovation and trained forms require their own complete instructions and remain outside this task.

Follow-up record: retain a sketch or photograph of the selected structure, cuts and date. At growth and fruiting, check where new shoots and fruit develop before deciding the next renewal. Unexpected dieback needs diagnosis, not an automatic second pruning pass. [Care](care-for-redcurrant.md) · [Crop](../crops/redcurrant.md).


[^rhs-red-prune]: [RHS Advice Team — Redcurrants and whitecurrants: pruning and training](https://www.rhs.org.uk/fruit/redcurrants/redcurrant-pruning-and-training).
[^ontario-currant]: [OMAFRA (November 2022), factsheet 22-033 — Growing Currants and Gooseberries for Home Gardens](https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf).
