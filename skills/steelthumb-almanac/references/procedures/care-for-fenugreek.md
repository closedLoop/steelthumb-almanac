---
type: Procedure
title: Care for fenugreek and investigate seedling collapse
description: Regional nutrition/water guidance with a moisture and stem-base check.
status: draft
sources:
- id: pau-rabi
  title: Punjab Agricultural University — Package of Practices for Crops of Punjab, Rabi 2025–26, p. 94
  resource: https://www.pau.edu/content/ccil/pf/pp_rabi.pdf
- id: tnau-fenugreek
  title: TNAU Agritech — Fenugreek production guidance
  resource: https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_fenugreek.html
- id: nip-package
  title: 'NIPHM/DPPQ&S — AESA Based IPM Package: Fenugreek; author-uploaded full text under mismatched
    Horsegram catalog title'
  resource: https://www.researchgate.net/publication/350342894_AESA_BASED_IPM_PACKAGE_-_Horsegram
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: punjab-feed
    kind: recommendation
    statement: PAU’s sowing-time nutrient recommendation is 5 kg N and 8 kg P₂O₅ per acre.
    applicability:
      conditions: PAU Punjab, India, rabi 2025–26 fenugreek seed-crop guidance; not a universal leaf/microgreen
        layout.
    evidence:
    - source_id: pau-rabi
      relation: supports
      locator: p. 94, fertilizer paragraph
    quantity:
      property: basal_nitrogen
      unit: kg/acre
      value: 5
      basis: N nutrient mass, not fertilizer-product mass; phosphorus explicitly P₂O₅.
  - id: punjab-water
    kind: recommendation
    statement: PAU describes three or four irrigations and one or two hoeings for its regional seed crop.
    applicability:
      conditions: PAU Punjab, India, rabi 2025–26 fenugreek seed-crop guidance; not a universal leaf/microgreen
        layout.
    evidence:
    - source_id: pau-rabi
      relation: supports
      locator: p. 94, final paragraph
    quantity:
      property: seasonal_irrigations
      unit: event/crop
      min: 3
      max: 4
      basis: Regional total, without event volume or growth-stage schedule.
  - id: tamil-water
    kind: recommendation
    statement: TNAU irrigates immediately after sowing, again on day three, then at 7–10 day intervals.
    applicability:
      conditions: TNAU Tamil Nadu fenugreek soil-crop guidance; no container or worldwide calendar inferred.
    evidence:
    - source_id: tnau-fenugreek
      relation: supports
      locator: Irrigation
    quantity:
      property: subsequent_irrigation_interval
      unit: day
      min: 7
      max: 10
      basis: Regional schedule after first and third-day irrigation; no volume specified.
  - id: moisture
    kind: recommendation
    statement: Avoid both water stress and stagnant water; excessive watering favors seedling and root
      problems.
    applicability:
      conditions: Soil-grown fenugreek IPM guidance.
    evidence:
    - source_id: nip-package
      relation: supports
      locator: V. Crop stage-wise IPM — vegetative common practices; root rot/damping-off cultural control
  - id: collapse
    kind: descriptive
    statement: Water-soaked, discolored soft stem bases followed by seedling collapse are signs to investigate
      for damping-off.
    applicability:
      conditions: Fenugreek seedling investigation; symptoms alone do not identify the pathogen.
    evidence:
    - source_id: nip-package
      relation: supports
      locator: IX. Description of diseases — 7. Damping off
  relations:
  - predicate: applies_to
    target: /crops/fenugreek.md
---

# Care for fenugreek and investigate seedling collapse


## Starting point

[Planted fenugreek](plant-fenugreek.md) with its [crop](../crops/fenugreek.md) purpose and regional branch recorded. Determine soil nutrient needs and irrigation capacity before relying on a calendar. The IPM package also directs nutrient use by soil-test recommendation.

## Care decisions

<a id="punjab-feed"></a>
PAU’s sowing-time nutrient recommendation is 5 kg N and 8 kg P₂O₅ per acre.[^pau-rabi]

<a id="punjab-water"></a>
PAU describes three or four irrigations and one or two hoeings for its regional seed crop.[^pau-rabi]

<a id="tamil-water"></a>
TNAU irrigates immediately after sowing, again on day three, then at 7–10 day intervals.[^tnau-fenugreek]

<a id="moisture"></a>
Avoid both water stress and stagnant water; excessive watering favors seedling and root problems.[^nip-package]

<a id="collapse"></a>
Water-soaked, discolored soft stem bases followed by seedling collapse are signs to investigate for damping-off.[^nip-package]

The PAU numbers are nutrient masses, not grams of any arbitrary fertilizer. For small plots, the arithmetic equivalents are approximately 1.24 g N/m² and 1.98 g P₂O₅/m². Select and calculate actual products from their analysis and the local soil recommendation. Do not add TNAU's different fertilizer program on top. A leaf-only route has no complete comparable fertility prescription here.

## Investigation and follow-up

If plants wilt, first distinguish intact upright stems in dry soil from softened bases, collapsed seedlings or saturated patches. This is an editorial diagnostic loop, not laboratory identification. Correct a visibly excessive watering/drainage condition and refer continuing collapse for local diagnosis; inspect remaining seedlings after the change. For missing plants without collapsed tissue, investigate disturbance or feeding rather than labeling it damping-off.

Calendar counts do not establish irrigation volume: observe soil and rainfall, record watering and subsequent response, and obtain a local schedule if the source climate does not fit. Hand-remove emerging weeds or hoe between established rows without damaging crop roots. No old pesticide or microbial-treatment dose has been transferred from the source pages; product, diagnosis and jurisdiction were not established.

Continue to [leaf harvest](harvest-fenugreek-leaves.md) or [seed harvest](harvest-fenugreek-seed.md). Do not treat flowering in a seed plot as the same failure as premature flowering in a leaf plot.


[^pau-rabi]: [Punjab Agricultural University — Package of Practices for Crops of Punjab, Rabi 2025–26, p. 94](https://www.pau.edu/content/ccil/pf/pp_rabi.pdf).
[^tnau-fenugreek]: [TNAU Agritech — Fenugreek production guidance](https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_fenugreek.html).
[^nip-package]: [NIPHM/DPPQ&S — AESA Based IPM Package: Fenugreek; author-uploaded full text under mismatched Horsegram catalog title](https://www.researchgate.net/publication/350342894_AESA_BASED_IPM_PACKAGE_-_Horsegram).
