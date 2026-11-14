---
type: Guide
title: African eggplant establishment evidence
description: Interpret a Tanzanian transplant study without turning experimental inputs into universal
  advice.
status: draft
sources:
- id: xu-african-eggplant2023
  title: Xiangming Xu, Fekadu Fufa Dinssa, Ruth Minja, Violeth Mwaijande, Omary Mbwambo, Zainab Mziray,
    Eleftheria Stavridou and Gerard J. Bishop (2023) — Effects of transplanting and AMF inoculation on
    the fruit yield of African eggplants in Tanzania
  resource: https://www.frontiersin.org/journals/agronomy/articles/10.3389/fagro.2023.1300553/full
- id: lyimo-african-eggplant2010
  title: 'Nora Elisamia Lyimo (2010) — Management practices in African egg plant cultivation: a case study
    of women farmers in Mvomero District, Morogoro Region Tanzania'
  resource: https://edepot.wur.nl/167021
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: design
    kind: descriptive
    statement: The study compared DB3 and Tengeru White (S. aethiopicum Gilo) with an S. anguivi accession,
      using direct sowing or tray transplants, with or without AMF inoculation.
    applicability:
      conditions: Xu et al. 2023 study conducted at Chambezi and WorldVeg-ESA, Tanzania, in 2020; experimental
        context, not a recommended complete garden protocol.
    evidence:
    - source_id: xu-african-eggplant2023
      relation: supports
      locator: 'Materials and methods: Treatment and planting methods'
  - id: layout
    kind: descriptive
    statement: Experimental rows and plants within rows were both spaced 60 cm apart.
    applicability:
      conditions: Xu et al. 2023 study conducted at Chambezi and WorldVeg-ESA, Tanzania, in 2020; experimental
        context, not a recommended complete garden protocol.
    evidence:
    - source_id: xu-african-eggplant2023
      relation: supports
      locator: Treatment and planting methods, plot-layout paragraph
    quantity:
      property: experimental_plant_spacing
      unit: cm
      value: 60
      basis: Trial within-row and inter-row spacing; not proven optimal.
  - id: survival
    kind: descriptive
    statement: The authors attribute the transplant yield advantage mainly to more plants reaching harvest,
      rather than greater production per surviving plant.
    applicability:
      conditions: Xu et al. 2023 study conducted at Chambezi and WorldVeg-ESA, Tanzania, in 2020; experimental
        context, not a recommended complete garden protocol.
    evidence:
    - source_id: xu-african-eggplant2023
      relation: supports
      locator: Discussion, paragraphs 3–4
  - id: limits
    kind: descriptive
    statement: Chambezi survival counts were incomplete, failed direct-sown plots were excluded, and the
      cause of wilting remained unresolved.
    applicability:
      conditions: Xu et al. 2023 study conducted at Chambezi and WorldVeg-ESA, Tanzania, in 2020; experimental
        context, not a recommended complete garden protocol.
    evidence:
    - source_id: xu-african-eggplant2023
      relation: supports
      locator: Discussion, paragraphs 2 and 5; later paragraph beginning Plant wilting
  - id: regional-layout
    kind: descriptive
    statement: Lyimo reports a regional recommendation of 75 cm between rows and 50 cm within rows for
      African eggplant.
    applicability:
      conditions: Lyimo 2010 Mvomero case study; regional guidance and reported practice, not a DB3 density
        trial or measured yield comparison.
    evidence:
    - source_id: lyimo-african-eggplant2010
      relation: supports
      locator: Printed pp. 8–9, section 4.4 Box 1; attributed to Msuya et al. 2004 and Mvomero Agriculture
        Extension Department
    quantity:
      property: reported_row_spacing
      unit: cm
      value: 75
      basis: Between rows; within-row spacing is separately stated as 50 cm.
  - id: reported-layout
    kind: descriptive
    statement: The interviewed women farmers reported using the same 75 cm row spacing and 50 cm plant
      spacing.
    applicability:
      conditions: Lyimo 2010 Mvomero case study; regional guidance and reported practice, not a DB3 density
        trial or measured yield comparison.
    evidence:
    - source_id: lyimo-african-eggplant2010
      relation: supports
      locator: Printed p. 19, section 7.4.2 Sowing and transplanting; section 7.4.1 for planting material
    quantity:
      property: reported_row_spacing
      unit: cm
      value: 75
      basis: Between rows; within-row spacing is separately stated as 50 cm.
---

# African eggplant establishment evidence

<a id="design"></a>
The study compared DB3 and Tengeru White (S. aethiopicum Gilo) with an S. anguivi accession, using direct sowing or tray transplants, with or without AMF inoculation.[^xu-african-eggplant2023]

<a id="layout"></a>
Experimental rows and plants within rows were both spaced 60 cm apart.[^xu-african-eggplant2023]

<a id="survival"></a>
The authors attribute the transplant yield advantage mainly to more plants reaching harvest, rather than greater production per surviving plant.[^xu-african-eggplant2023]

<a id="limits"></a>
Chambezi survival counts were incomplete, failed direct-sown plots were excluded, and the cause of wilting remained unresolved.[^xu-african-eggplant2023]

For the [African eggplant research hub](../crops/african-eggplant.md). AMF denotes arbuscular mycorrhizal fungi. The study used a particular commercial inoculum; it does not justify substituting an arbitrary product or diagnosing wilt from appearance. The full statistical tables and raw data have not been independently audited for this guide; no numerical yield gain is promoted.

## Decisions this informs

Editorial research priority: develop a complete nursery-to-field route for labeled Gilo material and compare it with applicable direct-sowing evidence. Before trialing either locally, obtain sowing depth, nursery substrate and watering, transplant-readiness criteria, acclimation, field nutrition, irrigation, fruit readiness and physical harvest instructions. The experimental spacing is retained for interpretation rather than offered as a complete method.

When observing an attempt, count initial plants, surviving plants and plants harvested separately. Record missing plants, wilt symptoms, harvest weight per plot and the denominator for per-plant values. A larger surviving stand and a larger individual plant answer different questions. Keep unsuccessful establishment in the record rather than silently omit it.

Investigate wilt by recording timing, moisture, root/stem condition and plant identity, then seek local diagnosis. No pesticide, inoculum rescue dose or pathogen identity follows from this paper. Cross-site weather, soil, cultivar and management differences prevent a global performance promise. [Source notes](../sources/african-eggplant-research.md).


[^xu-african-eggplant2023]: [Xiangming Xu, Fekadu Fufa Dinssa, Ruth Minja, Violeth Mwaijande, Omary Mbwambo, Zainab Mziray, Eleftheria Stavridou and Gerard J. Bishop (2023) — Effects of transplanting and AMF inoculation on the fruit yield of African eggplants in Tanzania](https://www.frontiersin.org/journals/agronomy/articles/10.3389/fagro.2023.1300553/full).


## Regional layout evidence and its limits

<a id="regional-layout"></a>
Lyimo reports a regional recommendation of 75 cm between rows and 50 cm within rows for African eggplant.[^lyimo-african-eggplant2010]

<a id="reported-layout"></a>
The interviewed women farmers reported using the same 75 cm row spacing and 50 cm plant spacing.[^lyimo-african-eggplant2010]

The recommendation and survey response are different kinds of evidence. The former is a secondary attribution; the latter records reported practice, not measured superiority. The planting-material section describes saved seed and purchased Yeboyebo, without establishing DB3 identity for the reported layout. Do not promote this spacing to a DB3 optimum or average it with the experimental square layout above. The DB3 route still needs applicable layout selection.

The thesis also describes deeper transplant burial than the nursery-level editorial handling in the current procedure. This unresolved difference needs cultivar- and soil-specific guidance before changing transplant depth; it is not evidence that either method is universally superior. No historical fertilizer or pesticide prescription is adopted.

[^lyimo-african-eggplant2010]: [Nora Elisamia Lyimo (2010) — Management practices in African egg plant cultivation: a case study of women farmers in Mvomero District, Morogoro Region Tanzania](https://edepot.wur.nl/167021).
