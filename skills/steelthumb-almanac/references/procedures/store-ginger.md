---
type: Procedure
title: Cure and store mature ginger
description: Controlled mature-rhizome storage, with unresolved baby-ginger shelf-life.
status: draft
sources:
- id: uf-ginger
  title: Fisher and colleagues — Ginger, Galangal, and Turmeric Production in Florida, ENH1374
  resource: https://ask.ifas.ufl.edu/publication/EP638
- id: ud-ginger
  title: Shem Elias and Gordon Johnson — Growing Baby Ginger, University of Delaware
  resource: https://bpb-us-w2.wpmucdn.com/sites.udel.edu/dist/f/9280/files/2023/01/General_7_S_Elias_handout.pdf
- id: uh-ginger
  title: Robert E. Paull and Ching Cheng Chen — Ginger Postharvest Quality-Maintenance Guidelines, VC-2,
    January 2015
  resource: https://www.ctahr.hawaii.edu/oc/freepubs/pdf/VC-2.pdf
- id: tnau-ginger
  title: 'TNAU — Horticulture: Spice crops: Ginger, May 2014'
  resource: https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_ginger.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cure
    kind: recommendation
    statement: Cure mature ginger for 3–5 days under ambient conditions before storage.
    applicability:
      conditions: Edible ginger, Zingiber officinale; UF/IFAS Florida container guidance, not a universal
        climate recipe.
    evidence:
    - source_id: uf-ginger
      relation: supports
      locator: Harvest and Postharvest Handling
    quantity:
      property: ambient_curing_duration
      unit: day
      min: 3
      max: 5
      basis: Mature rhizomes; ambient temperature/RH not quantified by source.
  - id: store
    kind: recommendation
    statement: UH specifies 12–14°C and 85–90% relative humidity for mature ginger, with an expected 60–90-day
      storage period.
    applicability:
      conditions: Sound mature ginger; controlled storage guidance, not guaranteed household shelf-life.
    evidence:
    - source_id: uh-ginger
      relation: supports
      locator: PDF page 1, Optimum Storage Conditions
    quantity:
      property: storage_temperature
      unit: degC
      min: 12
      max: 14
      basis: RH and duration remain part of the scoped statement.
  - id: chill
    kind: descriptive
    statement: Both young and mature ginger can suffer chilling below 12°C, including skin pitting, color
      loss and internal breakdown.
    applicability:
      conditions: Ginger rhizomes after harvest.
    evidence:
    - source_id: uh-ginger
      relation: supports
      locator: PDF page 2, Chilling Sensitivity
    quantity:
      property: chilling_threshold
      unit: degC
      value: 12
      basis: Injury risk below threshold; source rounds to 54°F.
  - id: condensation
    kind: descriptive
    statement: Condensation can promote surface mold, especially at broken ends.
    applicability:
      conditions: Stored ginger rhizomes.
    evidence:
    - source_id: uh-ginger
      relation: supports
      locator: PDF page 1, Optimum Storage Conditions
  relations:
  - predicate: applies_to
    target: /crops/ginger.md
---

# Cure and store mature ginger

Start with sound mature rhizomes from [harvest](harvest-ginger.md). Have a temperature/RH-monitored storage space; a household refrigerator is not assumed to meet the specified conditions. Record harvest stage, curing dates and storage conditions.

<a id="cure"></a>
Cure mature ginger for 3–5 days under ambient conditions before storage.[^uf-ginger]

<a id="store"></a>
UH specifies 12–14°C and 85–90% relative humidity for mature ginger, with an expected 60–90-day storage period.[^uh-ginger]

<a id="chill"></a>
Both young and mature ginger can suffer chilling below 12°C, including skin pitting, color loss and internal breakdown.[^uh-ginger]

<a id="condensation"></a>
Condensation can promote surface mold, especially at broken ends.[^uh-ginger]

Inspect stored material for shriveling, condensation and decay, recording actual loss and storage duration. This is a quality-maintenance route, not a method for restoring decayed food. Ambient curing is incompletely quantified: a more reproducible curing endpoint needs temperature, humidity and airflow evidence. Packaging and condensation control also need local equipment decisions.

## Baby-storage disagreement

Delaware proposes 50°F airtight storage; that is below the UH chilling threshold.[^ud-ginger][^uh-ginger] This collection withholds the Delaware long-term baby-storage prescription, including vacuum packing. Source scope does not resolve the disagreement. Obtain a stage-specific validated handling method before planning prolonged storage of baby ginger; do not substitute mature storage duration. [Source notes](../sources/ginger-research.md) identify the passages.

[Crop hub](../crops/ginger.md).


[^uf-ginger]: [Fisher and colleagues — Ginger, Galangal, and Turmeric Production in Florida, ENH1374](https://ask.ifas.ufl.edu/publication/EP638).
[^ud-ginger]: [Shem Elias and Gordon Johnson — Growing Baby Ginger, University of Delaware](https://bpb-us-w2.wpmucdn.com/sites.udel.edu/dist/f/9280/files/2023/01/General_7_S_Elias_handout.pdf).
[^uh-ginger]: [Robert E. Paull and Ching Cheng Chen — Ginger Postharvest Quality-Maintenance Guidelines, VC-2, January 2015](https://www.ctahr.hawaii.edu/oc/freepubs/pdf/VC-2.pdf).
[^tnau-ginger]: [TNAU — Horticulture: Spice crops: Ginger, May 2014](https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_ginger.html).
