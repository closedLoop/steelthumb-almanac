---
type: Procedure
title: Renew USask dwarf sour-cherry shrubs by pruning
description: Selectively replace old branches while retaining shrub structure.
status: draft
sources:
- id: usask-sheet
  title: Gardening at USask — Sour Cherry, Grow with USask
  resource: https://gardening.usask.ca/documents/grow-with-us-pdfs/sourcherry_website2025.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Prune in early spring before the shrubs leave dormancy.
    applicability:
      conditions: Routine renewal of established, own-root USask dwarf sour-cherry shrubs in the prairie
        context; not grafted sweet cherries or severe rehabilitation.
    evidence:
    - source_id: usask-sheet
      relation: supports
      locator: PDF page 2, Pruning, first bullet
  - id: cut-type
    kind: recommendation
    statement: Prefer selective whole-branch thinning to routine shortening of branch tips.
    applicability:
      conditions: Routine renewal of established, own-root USask dwarf sour-cherry shrubs in the prairie
        context; not grafted sweet cherries or severe rehabilitation.
    evidence:
    - source_id: usask-sheet
      relation: supports
      locator: PDF page 2, Pruning, second bullet
  - id: renew
    kind: recommendation
    statement: Remove some older branches each year so younger branches gradually replace them.
    applicability:
      conditions: Routine renewal of established, own-root USask dwarf sour-cherry shrubs in the prairie
        context; not grafted sweet cherries or severe rehabilitation.
    evidence:
    - source_id: usask-sheet
      relation: supports
      locator: PDF page 2, Pruning, fourth bullet
  - id: limit
    kind: recommendation
    statement: Remove no more than 25% of the wood in one season.
    applicability:
      conditions: Routine renewal of established, own-root USask dwarf sour-cherry shrubs in the prairie
        context; not grafted sweet cherries or severe rehabilitation.
    evidence:
    - source_id: usask-sheet
      relation: supports
      locator: PDF page 2, Pruning, third bullet
    quantity:
      property: maximum_seasonal_wood_removal
      unit: '%'
      value: 25
      basis: Upper limit, not a required target; source does not define a branch-count or biomass measurement
        method.
  relations:
  - predicate: applies_to
    target: /crops/dwarf-hybrid-sour-cherry.md
---

# Renew USask dwarf sour-cherry shrubs by pruning

## Before cutting

Confirm [crop and own-root identity](../crops/dwarf-hybrid-sour-cherry.md), shrub form and local seasonal suitability. This is routine maintenance of an established shrub. Obtain a demonstration if you cannot distinguish older branches, replacement growth or a sound whole-branch cut. Have suitable sharp tools and safe ground-level access. Diagnose extensive dieback, cankers or structural damage before treating them as normal ageing.

<a id="season"></a>
Prune in early spring before the shrubs leave dormancy.[^usask-sheet]

<a id="cut-type"></a>
Prefer selective whole-branch thinning to routine shortening of branch tips.[^usask-sheet]

<a id="renew"></a>
Remove some older branches each year so younger branches gradually replace them.[^usask-sheet]

<a id="limit"></a>
Remove no more than 25% of the wood in one season.[^usask-sheet]

## Execution and stopping point

Editorial sequence: inspect the whole shrub, identify useful younger replacement branches and mark a limited set of older branches for removal. Confirm each planned cut before making it, retaining the younger structure. The percentage limit is not permission to remove one-quarter of the branches by count: a few large branches may contain much more wood than many small ones. If the planned removal or cut placement is uncertain, reduce the work and seek an experienced grower's assessment.

Do not shear the entire shrub or import the [productive-rootstock sweet-cherry heading recipe](prune-productive-rootstock-sweet-cherries-pnw.md). These procedures apply to different plant material and growth systems. This task does not prescribe drastic conversion from tree form or removal of every old branch at once.

## Follow-up

Record pruning date, selected branches, observed condition and departures from the plan. During subsequent growth, observe replacement shoots, remaining canopy and fruiting. Compare weak regrowth with moisture, root condition and disease before cutting more. Seek local help for progressive dieback; record any corrective action separately from its outcome. Return to [care](../guides/usask-sour-cherry-early-care.md) and [harvest](harvest-usask-dwarf-sour-cherries.md).

Exact cut geometry, a measured wood-removal protocol, diseased-wood sanitation and cultivar-specific renewal rates remain unresolved. [Source inspection](../sources/usask-sour-cherry-pruning-research.md). Editorial execution and monitoring steps are not documented field results.


[^usask-sheet]: [Gardening at USask — Sour Cherry, Grow with USask](https://gardening.usask.ca/documents/grow-with-us-pdfs/sourcherry_website2025.pdf).
