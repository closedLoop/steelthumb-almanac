---
type: Procedure
title: Plant aibika cuttings directly in a field bed
description: Historical Pacific field-cutting route with site, placement and sprouting follow-up.
status: draft
sources:
- id: prosea-aibika1993
  title: 'A. M. Gurnah — Abelmoschus manihot, in PROSEA 8: Vegetables, edited by J. S. Siemonsma and K.
    Piluek, 1993; database record 2131'
  resource: https://prosea.prota4u.org/view.aspx?id=2131
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose well-drained soil; PROSEA describes aibika as sensitive to waterlogging.
    applicability:
      conditions: Historical PROSEA account of direct-field aibika cuttings in Papua New Guinea and Irian
        Jaya; identified cultivated material, not the Green Harvest nursery route.
    evidence:
    - source_id: prosea-aibika1993
      relation: supports
      locator: Ecology
  - id: prepare
    kind: recommendation
    statement: Remove perennial weeds before planting.
    applicability:
      conditions: Historical PROSEA account of direct-field aibika cuttings in Papua New Guinea and Irian
        Jaya; identified cultivated material, not the Green Harvest nursery route.
    evidence:
    - source_id: prosea-aibika1993
      relation: supports
      locator: Propagation and planting
  - id: material
    kind: recommendation
    statement: The traditional field route uses cuttings 40–50 cm long.
    applicability:
      conditions: Historical PROSEA account of direct-field aibika cuttings in Papua New Guinea and Irian
        Jaya; identified cultivated material, not the Green Harvest nursery route.
    evidence:
    - source_id: prosea-aibika1993
      relation: supports
      locator: Propagation and planting
    quantity:
      property: cutting_length
      unit: cm
      min: 40
      max: 50
      basis: Traditional direct-field material, distinct from short nursery cuttings.
  - id: placement
    kind: recommendation
    statement: Plant directly in the field with about half the cutting buried, preferably at the start
      of the main rains.
    applicability:
      conditions: Historical PROSEA account of direct-field aibika cuttings in Papua New Guinea and Irian
        Jaya; identified cultivated material, not the Green Harvest nursery route.
    evidence:
    - source_id: prosea-aibika1993
      relation: supports
      locator: Propagation and planting
    quantity:
      property: buried_fraction
      unit: fraction
      value: 0.5
      basis: Approximate fraction of field cutting length; seasonal rainfall context retained.
  - id: layout
    kind: recommendation
    statement: PROSEA describes 25–100 cm between plants in rows 1 m apart.
    applicability:
      conditions: Historical PROSEA account of direct-field aibika cuttings in Papua New Guinea and Irian
        Jaya; identified cultivated material, not the Green Harvest nursery route.
    evidence:
    - source_id: prosea-aibika1993
      relation: supports
      locator: Propagation and planting
    quantity:
      property: within_row_spacing
      unit: cm
      min: 25
      max: 100
      basis: Historical range; row interval is separately stated, no optimum density inferred.
  - id: replacement
    kind: recommendation
    statement: Replace cuttings that have not sprouted three weeks after planting.
    applicability:
      conditions: Historical PROSEA account of direct-field aibika cuttings in Papua New Guinea and Irian
        Jaya; identified cultivated material, not the Green Harvest nursery route.
    evidence:
    - source_id: prosea-aibika1993
      relation: supports
      locator: Propagation and planting
    quantity:
      property: sprouting_check_time
      unit: week
      value: 3
      basis: Elapsed time after direct-field planting; not proof of rooting or a diagnosis of the failed
        cutting.
  relations:
  - predicate: applies_to
    target: /crops/aibika.md
---

# Plant aibika cuttings directly in a field bed

Use identified cultivated [aibika](../crops/aibika.md) planting material in a locally suitable warm growing period. This task skips the nursery stage; it does not fill the rooting-readiness gap in the [short-cutting nursery procedure](root-aibika-cuttings.md). Secure suitable stock and a site-specific soil and nutrient plan before planting; no universal fertilizer dose is prescribed here.

## Prepare the site and material

<a id="site"></a>
Choose well-drained soil; PROSEA describes aibika as sensitive to waterlogging.[^prosea-aibika1993]

<a id="prepare"></a>
Remove perennial weeds before planting.[^prosea-aibika1993]

<a id="material"></a>
The traditional field route uses cuttings 40–50 cm long.[^prosea-aibika1993]

## Place and record

<a id="placement"></a>
Plant directly in the field with about half the cutting buried, preferably at the start of the main rains.[^prosea-aibika1993]

<a id="layout"></a>
PROSEA describes 25–100 cm between plants in rows 1 m apart.[^prosea-aibika1993]

Editorial layout decision: choose and record a spacing within the reported range that fits the actual planting material and local cultivation plan; the source does not establish a best value for each cultivar. Its regional rainy-season timing is not a calendar for every tropical location. The [Fiji layout reference](../guides/aibika-fiji-layout.md) is a separate source branch.

## Check sprouting

<a id="replacement"></a>
Replace cuttings that have not sprouted three weeks after planting.[^prosea-aibika1993]

Editorial investigation: at the check date, distinguish an unsprouted cutting from one that sprouted and subsequently collapsed. Record rainfall, standing water, visible stem condition and the planting depth actually used. Replacement is the supported action for absent sprouting; its cause still needs diagnosis. If failures recur, obtain local propagation advice before repeating the same setup or adding treatment chemicals. Record the replacement date and subsequent sprouting separately.

After establishment, the [tip-harvest procedure](harvest-aibika-tips.md) supplies the harvest target and follow-up. Ongoing irrigation triggers, nutrient rates, pest management and harvest readiness for a young plant remain additional decisions. A sprouting check is not a complete production protocol.


[^prosea-aibika1993]: [A. M. Gurnah — Abelmoschus manihot, in PROSEA 8: Vegetables, edited by J. S. Siemonsma and K. Piluek, 1993; database record 2131](https://prosea.prota4u.org/view.aspx?id=2131).
