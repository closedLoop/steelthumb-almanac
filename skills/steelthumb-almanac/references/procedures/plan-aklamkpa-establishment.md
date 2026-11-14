---
type: Procedure
title: Plan Aklamkpa establishment and ground care
description: Trial layout and species-level care with unresolved seed-placement and local inputs.
status: draft
sources:
- id: benin-egusi-trial
  title: Achigan Dako, Fanou, Kouke, Avohou, Vodouhe and Ahanchede (2006) — Evaluation agronomique de
    trois espèces de Egusi au Bénin
  resource: https://popups.uliege.be/1780-4507/index.php?id=1207
- id: prota-lagenaria
  title: Morimoto and Mvere (2004) — Lagenaria siceraria, PROTA
  resource: https://plantuse.plantnet.org/en/Lagenaria_siceraria_(PROTA)
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: rows
    kind: descriptive
    statement: The Benin trial used rows 2 m apart.
    applicability:
      conditions: Sékou, South Benin, 2003 field trial of six egusi varieties including Aklamkpa; methods,
        not an optimized spacing trial.
    evidence:
    - source_id: benin-egusi-trial
      relation: supports
      locator: Evaluation agronomique paragraph 7
    quantity:
      property: row_spacing
      unit: m
      value: 2
      basis: Reported experimental row spacing.
  - id: stations
    kind: descriptive
    statement: Planting positions within each trial row were 1 m apart.
    applicability:
      conditions: Sékou, South Benin, 2003 field trial of six egusi varieties including Aklamkpa; methods,
        not an optimized spacing trial.
    evidence:
    - source_id: benin-egusi-trial
      relation: supports
      locator: Evaluation agronomique paragraph 7
    quantity:
      property: station_spacing
      unit: m
      value: 1
      basis: Within-row positions; separate from row spacing.
  - id: seed-count
    kind: descriptive
    statement: Researchers sowed two seeds per station and thinned at emergence.
    applicability:
      conditions: Sékou, South Benin, 2003 field trial of six egusi varieties including Aklamkpa; methods,
        not an optimized spacing trial.
    evidence:
    - source_id: benin-egusi-trial
      relation: supports
      locator: Evaluation agronomique paragraph 7
    quantity:
      property: seeds_per_station
      unit: seed
      value: 2
      basis: Initial sowing count; prose does not explicitly give retained count.
  - id: weed-care
    kind: recommendation
    statement: PROTA advises manual weeding around bottle-gourd bases and minimal tillage during fruiting.
    applicability:
      conditions: General Lagenaria guidance; applied to this seed plot as a disclosed species-level extension.
    evidence:
    - source_id: prota-lagenaria
      relation: supports
      locator: Management
  - id: flower-loss
    kind: descriptive
    statement: PROTA associates low temperature and drought with bottle-gourd flower and fruit abortion.
    applicability:
      conditions: General species association, not a diagnosis of an Aklamkpa plant.
    evidence:
    - source_id: prota-lagenaria
      relation: supports
      locator: Ecology
  relations:
  - predicate: applies_to
    target: /crops/seed-bottle-gourd.md
  - predicate: applies_to
    target: /cultivars/aklamkpa.md
---

# Plan Aklamkpa establishment and ground care

Select a known [Aklamkpa](../cultivars/aklamkpa.md) food-seed lot and a locally suitable season. This page supplies an initial ground-plot plan, not a complete sowing protocol: obtain numeric sowing depth, retained plant count, soil preparation and local water/nutrient recommendations before planting. Do not copy the Thai tender-fruit supplier's settings merely because both plants are Lagenaria.

<a id="rows"></a>
The Benin trial used rows 2 m apart.[^benin-egusi-trial]

<a id="stations"></a>
Planting positions within each trial row were 1 m apart.[^benin-egusi-trial]

<a id="seed-count"></a>
Researchers sowed two seeds per station and thinned at emergence.[^benin-egusi-trial]

Editorial layout proposal after missing inputs are resolved: mark trial-sized rows and stations, reserve walking access, sow at the locally supported depth, label the lot/date, and record emergence and the actual thinned stand. The field study treats Lagenaria as trailing; it specifies stakes for Cucumeropsis, not a trellis for Aklamkpa. A trellised Aklamkpa garden needs separate geometry and load evidence.

<a id="care"></a>
## Care and distinguishing observations

<a id="weed-care"></a>
PROTA advises manual weeding around bottle-gourd bases and minimal tillage during fruiting.[^prota-lagenaria]

<a id="flower-loss"></a>
PROTA associates low temperature and drought with bottle-gourd flower and fruit abortion.[^prota-lagenaria]

Editorial check: separate plants that never emerged from established vines losing flowers or fruit. In gaps inspect burial, seed condition and soil moisture. For established vines record open male/female flowers, whether fruit starts enlarging, recent temperatures and moisture, insect visits, and visible injury. Weather associations do not exclude failed pollination or disease; obtain local diagnosis before treatment.

The trial's fertilizer application addressed its site's low fertility and is not copied as a blanket home dose. Adjust actual inputs using local soil and weather guidance, then follow subsequent growth and fruit set. Weed access and a known retained stand support later observation. [Harvest plan](plan-aklamkpa-seed-harvest.md) · [Crop hub](../crops/seed-bottle-gourd.md).


[^benin-egusi-trial]: [Achigan Dako, Fanou, Kouke, Avohou, Vodouhe and Ahanchede (2006) — Evaluation agronomique de trois espèces de Egusi au Bénin](https://popups.uliege.be/1780-4507/index.php?id=1207).
[^prota-lagenaria]: [Morimoto and Mvere (2004) — Lagenaria siceraria, PROTA](https://plantuse.plantnet.org/en/Lagenaria_siceraria_(PROTA)).
