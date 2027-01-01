---
type: Guide
title: Interpret Egyptian anise field-irrigation methods
description: Two separately scoped field trials with shared layout and different irrigation runtimes.
status: draft
sources:
- id: badawy-anise2015
  title: Moustafa Y. M. Badawy — Studying the possibility of cultivating Pimpinella anisum L. plant under
    Sinai conditions by using chemical fertilization and mycorrhiza; Egyptian Journal of Desert Research
    65(2), 215–232, 2015
  resource: https://www.researchgate.net/publication/324353426_STUDYING_THE_POSSIBILITY_OF_CULTIVATING_PIMPINELLA_ANISUM_L_PLANT_UNDER_SINAI_CONDITIONS_BY_USING_CHEMICAL_FERTILIZATION_AND_MYCORRHIZA
- id: abdelkhalek-awadalla-anise2023
  title: Sarah N. Abd El-Khalek and Salwa S. S. Awad Alla — Response of Anise Plant to Arginine Under
    Different Saline Irrigation Water Levels; Future J. Hort. 4, 18–35, 2023
  resource: https://www.futurejournals.org/media/exdbus2j/sarah-and-salwa-18-35.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sinai-site
    kind: descriptive
    statement: Badawy studied El-Maghara Research Station, North Sinai, in 2012/2013 and 2013/2014.
    applicability:
      conditions: Badawy’s El-Maghara anise field experiment, 2012/2013 and 2013/2014.
    evidence:
    - source_id: badawy-anise2015
      relation: supports
      locator: pp. 217–218, Plant Material and Procedure
  - id: sinai-seed
    kind: descriptive
    statement: Its seed came from Cairo University’s Faculty of Agriculture experimental farm.
    applicability:
      conditions: Badawy’s El-Maghara anise field experiment, 2012/2013 and 2013/2014.
    evidence:
    - source_id: badawy-anise2015
      relation: supports
      locator: pp. 217–218, Plant Material and Procedure
  - id: bustan-site
    kind: descriptive
    statement: The later experiment used Ali Mubarak Experimental Farm, Bustan, El-Beheira, in 2020/2021
      and 2021/2022.
    applicability:
      conditions: Abd El-Khalek and Awad Alla’s Ali Mubarak Farm anise field experiment, 2020/2021 and
        2021/2022.
    evidence:
    - source_id: abdelkhalek-awadalla-anise2023
      relation: supports
      locator: pp. 19–20, Material and Methods
  - id: bustan-seed
    kind: descriptive
    statement: Its planting fruits came from the Agricultural Research Station in Assiut.
    applicability:
      conditions: Abd El-Khalek and Awad Alla’s Ali Mubarak Farm anise field experiment, 2020/2021 and
        2021/2022.
    evidence:
    - source_id: abdelkhalek-awadalla-anise2023
      relation: supports
      locator: pp. 19–20, Material and Methods
  - id: layout
    kind: descriptive
    statement: Both used 25 cm between hills, 75 cm between rows, and two plants per hill after thinning.
    applicability:
      conditions: Both cited Egyptian field experiments; reported methods, not a home irrigation recommendation
        or a comparison isolating irrigation duration.
    evidence:
    - source_id: badawy-anise2015
      relation: supports
      locator: pp. 217–218, Plant Material and Procedure
    - source_id: abdelkhalek-awadalla-anise2023
      relation: supports
      locator: pp. 19–20, Material and Methods
    quantity:
      property: between_hill_spacing
      value: 25
      unit: cm
      basis: Field hill spacing; row spacing and retained plants remain part of the claim, not a pot layout.
  - id: emitter
    kind: descriptive
    statement: Both reported 4 L/h drip emitters.
    applicability:
      conditions: Both cited Egyptian field experiments; reported methods, not a home irrigation recommendation
        or a comparison isolating irrigation duration.
    evidence:
    - source_id: badawy-anise2015
      relation: supports
      locator: pp. 217–218, Plant Material and Procedure
    - source_id: abdelkhalek-awadalla-anise2023
      relation: supports
      locator: pp. 19–20, Material and Methods
    quantity:
      property: reported_emitter_flow
      value: 4
      unit: L/hour
      basis: Stated emitter rating; number of emitters per plant and measured distribution uniformity
        not established.
  - id: interval
    kind: descriptive
    statement: Both irrigated every three days.
    applicability:
      conditions: Both cited Egyptian field experiments; reported methods, not a home irrigation recommendation
        or a comparison isolating irrigation duration.
    evidence:
    - source_id: badawy-anise2015
      relation: supports
      locator: pp. 217–218, Plant Material and Procedure
    - source_id: abdelkhalek-awadalla-anise2023
      relation: supports
      locator: pp. 19–20, Material and Methods
    quantity:
      property: reported_irrigation_interval
      value: 3
      unit: day
      basis: Experimental schedule; not a soil-moisture trigger or universal interval.
  - id: sinai-runtime
    kind: descriptive
    statement: El-Maghara irrigation ran for two hours.
    applicability:
      conditions: Badawy’s El-Maghara anise field experiment, 2012/2013 and 2013/2014.
    evidence:
    - source_id: badawy-anise2015
      relation: supports
      locator: pp. 217–218, Plant Material and Procedure
    quantity:
      property: reported_irrigation_event_duration
      value: 2
      unit: hour
      basis: Per stated event in this experiment; not litres received by each plant.
  - id: bustan-runtime
    kind: descriptive
    statement: Ali Mubarak Farm irrigation ran for one hour.
    applicability:
      conditions: Abd El-Khalek and Awad Alla’s Ali Mubarak Farm anise field experiment, 2020/2021 and
        2021/2022.
    evidence:
    - source_id: abdelkhalek-awadalla-anise2023
      relation: supports
      locator: pp. 19–20, Material and Methods
    quantity:
      property: reported_irrigation_event_duration
      value: 1
      unit: hour
      basis: Per stated event in this experiment; not an optimized shorter schedule.
---

# Interpret Egyptian anise field-irrigation methods

Use this guide when evaluating regional evidence for [anise](../crops/anise.md). These experiments describe actual field methods, not a complete household growing protocol. Retain the study identity with every value; shared hardware descriptions do not make the environments interchangeable.

## Trial and planting material

<a id="sinai-site"></a>
Badawy studied El-Maghara Research Station, North Sinai, in 2012/2013 and 2013/2014.[^badawy-anise2015]

<a id="sinai-seed"></a>
Its seed came from Cairo University’s Faculty of Agriculture experimental farm.[^badawy-anise2015]

<a id="bustan-site"></a>
The later experiment used Ali Mubarak Experimental Farm, Bustan, El-Beheira, in 2020/2021 and 2021/2022.[^abdelkhalek-awadalla-anise2023]

<a id="bustan-seed"></a>
Its planting fruits came from the Agricultural Research Station in Assiut.[^abdelkhalek-awadalla-anise2023]


The seed-source passages do not name cultivars. Neither institutional origin nor a common species name establishes equivalence to a purchased lot. The source record retains study dates separately from publication dates; no global sowing calendar is inferred.

## Shared layout and delivery descriptions

<a id="layout"></a>
Both used 25 cm between hills, 75 cm between rows, and two plants per hill after thinning.[^badawy-anise2015][^abdelkhalek-awadalla-anise2023]

<a id="emitter"></a>
Both reported 4 L/h drip emitters.[^badawy-anise2015][^abdelkhalek-awadalla-anise2023]

<a id="interval"></a>
Both irrigated every three days.[^badawy-anise2015][^abdelkhalek-awadalla-anise2023]


## Keep event durations separate

<a id="sinai-runtime"></a>
El-Maghara irrigation ran for two hours.[^badawy-anise2015]

<a id="bustan-runtime"></a>
Ali Mubarak Farm irrigation ran for one hour.[^abdelkhalek-awadalla-anise2023]


The treatments differ: the earlier study concerns mycorrhiza and fertilizer, while the later study concerns arginine and saline irrigation. They are not a paired experiment testing irrigation duration. Do not average the runtimes, infer water savings or select one as an optimum from this comparison.

Emitter rating multiplied by runtime is not automatically a measured per-plant dose. Resolve emitter count and placement, operating pressure, actual discharge, soil wetting and drainage, water chemistry, weather and root-zone monitoring before designing a garden system. No hydraulic commissioning or water-quality approval is supplied here. Field drip irrigation is not evidence for a hydroponic, aquaponic or aeroponic recipe.

## Missing task inputs and investigation

Before sowing, obtain the actual seed-lot guidance, depth, thinning stage and matching nutrient plan. The later paper delegates general culture practices to an earlier ministry reference; the earlier paper’s treatment materials likewise cannot be replaced by an arbitrary commercial inoculant. Those dependencies require inspection before adopting the experimental treatments.

For patchy growth, compare actual emitter discharge and wetting with seed placement, emergence and root-zone condition before changing the timer or nutrient dose. This is an editorial investigation sequence, not a diagnosis or a trial-proven remedy. Record any adjustment and subsequent observation separately.

No yield ranking, salinity-tolerance threshold or treatment recommendation is adopted. Physical food harvest, measured drying and storage remain open. The [Upper Austrian planning guide](anise-upper-austria-establishment.md) and [supplier route](../procedures/sow-anise.md) are alternatives, not sources of missing settings to paste into either experiment. [Original-source inspection](../sources/anise-egypt-research.md).

[^badawy-anise2015]: [Moustafa Y. M. Badawy — Studying the possibility of cultivating Pimpinella anisum L. plant under Sinai conditions by using chemical fertilization and mycorrhiza; Egyptian Journal of Desert Research 65(2), 215–232, 2015](https://www.researchgate.net/publication/324353426_STUDYING_THE_POSSIBILITY_OF_CULTIVATING_PIMPINELLA_ANISUM_L_PLANT_UNDER_SINAI_CONDITIONS_BY_USING_CHEMICAL_FERTILIZATION_AND_MYCORRHIZA).
[^abdelkhalek-awadalla-anise2023]: [Sarah N. Abd El-Khalek and Salwa S. S. Awad Alla — Response of Anise Plant to Arginine Under Different Saline Irrigation Water Levels; Future J. Hort. 4, 18–35, 2023](https://www.futurejournals.org/media/exdbus2j/sarah-and-salwa-18-35.pdf).
