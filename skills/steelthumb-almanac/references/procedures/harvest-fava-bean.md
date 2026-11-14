---
type: Procedure
title: Harvest fresh or dry fava beans
description: Separate fresh-shell readiness from dry-seed collection and postharvest gaps.
status: draft
sources:
- id: uc-fava
  title: UC Master Gardeners of Santa Clara County — Fava Beans
  resource: https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/fava-beans
- id: rhs-grow
  title: RHS Advice Team — How to grow broad beans
  resource: https://www.rhs.org.uk/vegetables/broad-beans/grow-your-own
- id: wcs-windsor
  title: West Coast Seeds — Windsor, BN150
  resource: https://www.westcoastseeds.com/products/windsor
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: fresh
    kind: recommendation
    statement: For fresh shelling, UC uses plump beans in green, thick, glossy pods as the harvest cue.
    applicability:
      conditions: Fresh shelled food-purpose fava beans.
    evidence:
    - source_id: uc-fava
      relation: supports
      locator: Harvesting
  - id: cut
    kind: recommendation
    statement: Detach pods with scissors or secateurs to avoid damaging the plant.
    applicability:
      conditions: RHS UK home-garden broad beans; soil or specifically identified container branch.
    evidence:
    - source_id: rhs-grow
      relation: supports
      locator: Harvesting
  - id: dry
    kind: recommendation
    statement: For dry beans, UC leaves pods on the stalk until dry, then shells them.
    applicability:
      conditions: Dry-seed harvest endpoint; not a measured safe-storage moisture specification.
    evidence:
    - source_id: uc-fava
      relation: supports
      locator: Harvesting
  relations:
  - predicate: applies_to
    target: /crops/fava-bean.md
---

# Harvest fresh or dry fava beans

Choose fresh shelling or dry seed before picking; have clean scissors or secateurs and a harvest container. Check the [crop-specific favism information](../crops/fava-bean.md#favism) before planning food use.

<a id="fresh"></a>
For fresh shelling, UC uses plump beans in green, thick, glossy pods as the harvest cue.[^uc-fava]

<a id="cut"></a>
Detach pods with scissors or secateurs to avoid damaging the plant.[^rhs-grow]

<a id="dry"></a>
For dry beans, UC leaves pods on the stalk until dry, then shells them.[^uc-fava]

Inspect successive pods and open a sample to compare bean development with the chosen endpoint. Record harvest date, cultivar, sowing date and fresh versus dry stage. Do not treat the supplier maturity estimate as a replacement for pod inspection.

The Windsor supplier directs shelling and cooking fresh beans.[^wcs-windsor] This collection does not prescribe cooking times, certify safety for G6PD deficiency, or establish home-canning, dehydration or storage conditions. Dry-looking pods alone are not a measured storage-moisture test. Research drying and pest/storage controls before producing a stored staple supply.

If pod formation is poor, follow the [care investigation](care-for-fava-bean.md#aphid-sign). A cover-crop instruction to cut plants at flowering ends the food-pod route; keep the intended harvest explicit. [Regional guide](../guides/fava-regional-evidence.md) · [Crop](../crops/fava-bean.md).


[^uc-fava]: [UC Master Gardeners of Santa Clara County — Fava Beans](https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/fava-beans).
[^rhs-grow]: [RHS Advice Team — How to grow broad beans](https://www.rhs.org.uk/vegetables/broad-beans/grow-your-own).

[^wcs-windsor]: [West Coast Seeds — Windsor, BN150](https://www.westcoastseeds.com/products/windsor).
