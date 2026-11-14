---
type: Procedure
title: Care for pigeon pea and investigate wilt or pod damage
description: Early weed control, stage-aware moisture and preliminary symptom differentiation.
status: draft
sources:
- id: kalro-timps
  title: KALRO TIMPs — Pigeonpea, undated HTML
  resource: https://kalrotimps.com/timps/17
- id: tnau-redgram
  title: 'Tamil Nadu Agricultural University — Crop Production: Pulses: Redgram, undated'
  resource: https://agritech.tnau.ac.in/agriculture/CropProduction/Pulses/pulses_redgram.html
- id: elrp-2023
  title: ELRP — Sustainable Agricultural Livelihood Restoration, Rehabilitation and Resilience in Kenya,
    February 2023
  resource: https://kalro.org/elrp/docfiles/ELRP-Training-Manual-Final.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: weeds
    kind: recommendation
    statement: KALRO advises keeping pigeon pea free of weeds during the first six weeks after establishment.
    applicability:
      conditions: Kenyan early-growth guidance.
    evidence:
    - source_id: kalro-timps
      relation: supports
      locator: Weed management paragraph before Maturity
    quantity:
      property: early_weed_control_period
      unit: week
      value: 6
      basis: After establishment; not six weeks between weedings.
  - id: moisture-stage
    kind: recommendation
    statement: TNAU includes bud initiation, flowering and pod development among irrigation stages and
      warns against water stagnation.
    applicability:
      conditions: Tamil Nadu field redgram guidance; no universal irrigation volume.
    evidence:
    - source_id: tnau-redgram
      relation: supports
      locator: 7. WATER MANAGEMENT
  - id: wilt
    kind: descriptive
    statement: ELRP describes sudden yellowing, leaf fall and basal darkening, sometimes on one side,
      in its pigeon-pea wilt account.
    applicability:
      conditions: Reported symptom combination; not a confirmed diagnosis from visual signs.
    evidence:
    - source_id: elrp-2023
      relation: supports
      locator: Printed p.54 / PDF p.69, Diseases, Fusarium Wilt
  - id: pods
    kind: descriptive
    statement: ELRP distinguishes shrivelled, dark-patched seeds associated with sucking bugs from holes
      and seed feeding associated with pod borers.
    applicability:
      conditions: Damage categories only; source insect names are not adopted.
    evidence:
    - source_id: elrp-2023
      relation: supports
      locator: Printed p.53 / PDF p.68, Pod sucking bugs and Pod borer
  relations:
  - predicate: applies_to
    target: /crops/pigeon-pea.md
---

# Care for pigeon pea and investigate wilt or pod damage

Start with the chosen regional and cultivar route, actual nutrition plan and access to the root zone. This sequence combines Kenyan and Tamil Nadu references editorially; it is not a trial of a single global routine.

<a id="weeds"></a>
KALRO advises keeping pigeon pea free of weeds during the first six weeks after establishment.[^kalro-timps]

<a id="moisture-stage"></a>
TNAU includes bud initiation, flowering and pod development among irrigation stages and warns against water stagnation.[^tnau-redgram]

<a id="wilt"></a>
ELRP describes sudden yellowing, leaf fall and basal darkening, sometimes on one side, in its pigeon-pea wilt account.[^elrp-2023]

<a id="pods"></a>
ELRP distinguishes shrivelled, dark-patched seeds associated with sucking bugs from holes and seed feeding associated with pod borers.[^elrp-2023]

Editorial checks: for wilting, record whether soil is dry, persistently wet or draining normally, whether only one side is affected, and whether the stem base is dark. Restore the supported water/drainage conditions where deficient, then inspect subsequent symptoms. Persistent unilateral decline or basal lesions require local plant-health diagnosis; drought tolerance is not proof that a wilted plant has sufficient water, and a symptom pattern is not pathogen identification.

For pod damage, open representative affected pods separately from the harvest and look for feeding holes, larvae, shrivelling and dark patches. Record the growth stage and progression; bring samples or images to a local adviser to distinguish sucking injury, borer feeding and other causes before a treatment. Do not transfer the source's uncertain insect names, branded mixtures or pesticide schedules into a diagnosis.

Keep new growth and later pods under observation after a management change. Fertility advice differs between the Kenyan documents: resolve it through [site-specific establishment decisions](plant-pigeon-pea-kenya.md) rather than routine additional nitrogen. [BSR 1 branch](grow-pigeon-pea-bsr-1.md) · [Green harvest](harvest-green-pigeon-peas.md) · [Dry harvest](harvest-dry-pigeon-peas.md) · [Crop hub](../crops/pigeon-pea.md).


[^kalro-timps]: [KALRO TIMPs — Pigeonpea, undated HTML](https://kalrotimps.com/timps/17).
[^tnau-redgram]: [Tamil Nadu Agricultural University — Crop Production: Pulses: Redgram, undated](https://agritech.tnau.ac.in/agriculture/CropProduction/Pulses/pulses_redgram.html).
[^elrp-2023]: [ELRP — Sustainable Agricultural Livelihood Restoration, Rehabilitation and Resilience in Kenya, February 2023](https://kalro.org/elrp/docfiles/ELRP-Training-Manual-Final.pdf).
