---
type: Procedure
title: Prune a gooseberry bush or single cordon
description: Separate UK bush methods, Ontario shoot renewal and RHS single-cordon stages, with bounded
  mildew checks.
status: draft
sources:
- id: rhs_gooseberry_prune
  title: 'Royal Horticultural Society (RHS) — Gooseberries: Pruning and Training'
  resource: https://www.rhs.org.uk/fruit/gooseberries/gooseberry-pruning-and-training
- id: rhs-red-prune
  title: 'RHS Advice Team — Redcurrants and whitecurrants: pruning and training'
  resource: https://www.rhs.org.uk/fruit/redcurrants/redcurrant-pruning-and-training
- id: omafra_22_033
  title: OMAFRA (Publication 22-033) — Growing Currants and Gooseberries for Home Gardens
  resource: https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf
- id: rhs_gooseberry_mildew
  title: Royal Horticultural Society (RHS) — Gooseberry Mildew (Podosphaera mors-uvae)
  resource: https://www.rhs.org.uk/disease/gooseberry-mildew
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/gooseberry.md
  claims:
  - id: uk-timing
    kind: recommendation
    statement: Prune dormant plants in late winter or early spring, before growth starts.
    applicability:
      conditions: RHS UK gooseberry guidance; ordinary open-centred bush unless a different form is explicitly
        named.
    evidence:
    - source_id: rhs_gooseberry_prune
      relation: supports
      locator: When to prune
  - id: uk-first
    kind: recommendation
    statement: After planting, select up to five strong, spaced shoots; shorten them by one-half to three-quarters
      and remove the others. Keep the short stem clear.
    applicability:
      conditions: RHS UK gooseberry guidance; ordinary open-centred bush unless a different form is explicitly
        named.
    evidence:
    - source_id: rhs_gooseberry_prune
      relation: supports
      locator: Bushes — initial pruning, Year 1
  - id: uk-second
    kind: recommendation
    statement: 'In the second late winter, build eight to ten main branches: shorten selected shoots by
      up to one-quarter, remove badly positioned surplus growth and reduce remaining shoots to three or
      four buds.'
    applicability:
      conditions: RHS UK gooseberry guidance; ordinary open-centred bush unless a different form is explicitly
        named.
    evidence:
    - source_id: rhs_gooseberry_prune
      relation: supports
      locator: Bushes — initial pruning, Year 2
  - id: uk-buds
    kind: recommendation
    statement: Cut above an outward bud, or an upward bud where a branch is nearly horizontal.
    applicability:
      conditions: RHS UK gooseberry guidance; ordinary open-centred bush unless a different form is explicitly
        named.
    evidence:
    - source_id: rhs_gooseberry_prune
      relation: supports
      locator: Bushes — initial pruning, opening paragraph
  - id: uk-renewal
    kind: recommendation
    statement: For established branch-renewal bushes, remove dead/damaged growth, then one to three older
      branches annually or biennially, or cut to replacement side-shoots; remove low branches and stem
      shoots.
    applicability:
      conditions: RHS UK gooseberry guidance; ordinary open-centred bush unless a different form is explicitly
        named.
    evidence:
    - source_id: rhs_gooseberry_prune
      relation: supports
      locator: Established plants — Branch renewal pruning
  - id: uk-spur
    kind: recommendation
    statement: For bush spur pruning, shorten last season’s main-branch growth to three or four buds and
      side growth to two in winter; in mid-June–July reduce new side growth to five leaves, sparing replacement
      shoots.
    applicability:
      conditions: RHS UK gooseberry guidance; ordinary open-centred bush unless a different form is explicitly
        named.
    evidence:
    - source_id: rhs_gooseberry_prune
      relation: supports
      locator: Established plants — Spur pruning, winter and summer
  - id: ontario-renewal
    kind: recommendation
    statement: OMAFRA prunes dormant bushes in late winter or early spring, retaining three or four shoots
      of each of ages one, two and three years; remove older shoots and low branches.
    applicability:
      conditions: Ontario home-garden gooseberry renewal bush; not a grafted standard or cordon.
    evidence:
    - source_id: omafra_22_033
      relation: supports
      locator: Printed pp. 3–4, Pruning
  - id: cordon-initial
    kind: recommendation
    statement: For a one-year-old cordon in its first winter, shorten last season’s leader growth by one-quarter
      to one-half, tie it to support, reduce other shoots to one bud and clear the lower 15–20 cm of shoots.
    applicability:
      conditions: 'UK gooseberry single cordon: RHS gooseberry page explicitly directs readers to the
        redcurrant cordon method; check whether nursery stock was already pruned.'
    evidence:
    - source_id: rhs-red-prune
      relation: supports
      locator: Single-stemmed vertical cordon — Year 1 winter
    - source_id: rhs_gooseberry_prune
      relation: supports
      locator: Cordons — explicit direction to prune and train as redcurrant cordons
  - id: cordon-summer
    kind: recommendation
    statement: Keep tying in the leader; once laterals have seven or eight leaves, shorten them to five.
      Reduce lateral regrowth to one leaf; at the intended height, summer leader growth is shortened to
      five buds.
    applicability:
      conditions: UK gooseberry single cordon via the explicit RHS cross-crop referral; summer branch.
    evidence:
    - source_id: rhs-red-prune
      relation: supports
      locator: Single-stemmed vertical cordon — Year 1 summer and following Year 2 winter
    - source_id: rhs_gooseberry_prune
      relation: supports
      locator: Cordons — explicit direction to prune and train as redcurrant cordons
  - id: cordon-winter
    kind: recommendation
    statement: From the second winter, shorten leader growth by one-quarter, or one-half if weak, above
      a bud opposite the previous cut; at final height retain one bud of new leader growth. Shorten summer-pruned
      laterals to one or two buds.
    applicability:
      conditions: UK gooseberry single cordon via the explicit RHS cross-crop referral; winter branch.
    evidence:
    - source_id: rhs-red-prune
      relation: supports
      locator: Single-stemmed vertical cordon — Year 2 winter
    - source_id: rhs_gooseberry_prune
      relation: supports
      locator: Cordons — explicit direction to prune and train as redcurrant cordons
  - id: mildew-check
    kind: descriptive
    statement: Grey-white patches turning brown, together with twisted or dying shoot tips, are signs
      described for American gooseberry mildew; they require distinguishing from other damage.
    applicability:
      conditions: RHS gooseberry mildew guidance; symptom match is not laboratory identification.
    evidence:
    - source_id: rhs_gooseberry_mildew
      relation: supports
      locator: Symptoms — Gooseberries
  - id: mildew-response
    kind: recommendation
    statement: Remove affected shoot ends when noticed and dispose of them; also clear fallen leaves in
      autumn. RHS includes shredding and composting among its disposal options.
    applicability:
      conditions: RHS UK gooseberry mildew guidance; obtain the linked disposal method and local requirements
        rather than assume raw infected debris beneath the bush is suitable.
    evidence:
    - source_id: rhs_gooseberry_mildew
      relation: supports
      locator: Non-chemical control
---

# Prune a gooseberry bush or single cordon

Choose the existing architecture before cutting a [gooseberry](../crops/gooseberry.md): ordinary bush, single cordon, or another trained form. Have pruning tools and a way to identify last season’s extension, branch age and replacement shoots. If these are uncertain, obtain a nursery demonstration before making irreversible cuts. RHS recommends thorn-proof gloves.[^rhs_gooseberry_prune]

## UK bush: initial training

<a id="uk-timing"></a>
Prune dormant plants in late winter or early spring, before growth starts.[^rhs_gooseberry_prune]

<a id="uk-first"></a>
After planting, select up to five strong, spaced shoots; shorten them by one-half to three-quarters and remove the others. Keep the short stem clear.[^rhs_gooseberry_prune]

<a id="uk-second"></a>
In the second late winter, build eight to ten main branches: shorten selected shoots by up to one-quarter, remove badly positioned surplus growth and reduce remaining shoots to three or four buds.[^rhs_gooseberry_prune]

<a id="uk-buds"></a>
Cut above an outward bud, or an upward bud where a branch is nearly horizontal.[^rhs_gooseberry_prune]

Keep the short stem clear as the framework develops. These fractions describe growth removed, not the fraction retained. Ontario initial planting cuts remain in [establishment](establish-gooseberry.md#ontario-followup); do not add both initial methods.

## Established bush: choose one method

<a id="uk-renewal"></a>
For established branch-renewal bushes, remove dead/damaged growth, then one to three older branches annually or biennially, or cut to replacement side-shoots; remove low branches and stem shoots.[^rhs_gooseberry_prune]

<a id="uk-spur"></a>
For bush spur pruning, shorten last season’s main-branch growth to three or four buds and side growth to two in winter; in mid-June–July reduce new side growth to five leaves, sparing replacement shoots.[^rhs_gooseberry_prune]

<a id="ontario-renewal"></a>
OMAFRA prunes dormant bushes in late winter or early spring, retaining three or four shoots of each of ages one, two and three years; remove older shoots and low branches.[^omafra_22_033]

Branch-renewal and spur-pruning instructions are alternatives. The Ontario age balance concerns shoots, while the UK branch framework uses a different management description; do not enforce both counts on one bush. Ask for help identifying old wood if no age record exists; bark color alone is not a verified age test here.

## UK single cordon

This branch follows the RHS gooseberry page's explicit referral to its redcurrant cordon instructions. Use an already established support system and confirm whether purchased stock has been pruned. It does not transfer redcurrant spacing to gooseberries or cover fan/double-cordon conversion.

<a id="cordon-initial"></a>
For a one-year-old cordon in its first winter, shorten last season’s leader growth by one-quarter to one-half, tie it to support, reduce other shoots to one bud and clear the lower 15–20 cm of shoots.[^rhs-red-prune][^rhs_gooseberry_prune]

<a id="cordon-summer"></a>
Keep tying in the leader; once laterals have seven or eight leaves, shorten them to five. Reduce lateral regrowth to one leaf; at the intended height, summer leader growth is shortened to five buds.[^rhs-red-prune][^rhs_gooseberry_prune]

<a id="cordon-winter"></a>
From the second winter, shorten leader growth by one-quarter, or one-half if weak, above a bud opposite the previous cut; at final height retain one bud of new leader growth. Shorten summer-pruned laterals to one or two buds.[^rhs-red-prune][^rhs_gooseberry_prune]

The source also keeps the stem base clear and thins overcrowded older spur sections.[^rhs-red-prune] The final-height summer and winter leader cuts differ; record the season before cutting. Exact support and plant layout must come from the selected gooseberry establishment plan.

## Inspect affected growth and follow up

<a id="mildew-check"></a>
Grey-white patches turning brown, together with twisted or dying shoot tips, are signs described for American gooseberry mildew; they require distinguishing from other damage.[^rhs_gooseberry_mildew]

<a id="mildew-response"></a>
Remove affected shoot ends when noticed and dispose of them; also clear fallen leaves in autumn. RHS includes shredding and composting among its disposal options.[^rhs_gooseberry_mildew]

Editorial follow-up: mark or photograph the affected area before removal, note whether symptoms recur on new shoots and whether branches still touch the soil under fruit load. Persistent decline or an uncertain symptom match needs nursery/extension diagnosis; this task supplies no fungicide program. No universal disinfection chemical, cutback-to-healthy-bud distance or mildew-free outcome is inferred.

[Harvest](harvest-gooseberry.md) and [source scope](../sources/gooseberry-research.md). Grafted standards, fan establishment and severe neglected-bush renovation require separate guidance. The source's printed short-stem unit inconsistency is recorded in the source notes rather than silently repaired.

[^rhs_gooseberry_prune]: [Royal Horticultural Society (RHS) — Gooseberries: Pruning and Training](https://www.rhs.org.uk/fruit/gooseberries/gooseberry-pruning-and-training).

[^rhs-red-prune]: [RHS Advice Team — Redcurrants and whitecurrants: pruning and training](https://www.rhs.org.uk/fruit/redcurrants/redcurrant-pruning-and-training).

[^omafra_22_033]: [OMAFRA (Publication 22-033) — Growing Currants and Gooseberries for Home Gardens](https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf).

[^rhs_gooseberry_mildew]: [Royal Horticultural Society (RHS) — Gooseberry Mildew (Podosphaera mors-uvae)](https://www.rhs.org.uk/disease/gooseberry-mildew).
