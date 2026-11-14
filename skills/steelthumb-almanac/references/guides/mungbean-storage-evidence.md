---
type: Guide
title: 'Mungbean storage: pests, moisture and evidence limits'
description: Distinguish seed preservation research from a complete household grain-storage method.
status: draft
sources:
- id: aciar-mungbean
  title: Martin, Montgomery, Yous and Rien — Mungbean production guide for Cambodian conditions, ACIAR
    MN214 (2020; released 2021)
  resource: https://www.aciar.gov.au/sites/default/files/2021-03/ART-MN214-2020-WEB.pdf
- id: sultana-mungbean-storage-2021
  title: Sultana, Kunusoth, Amineni, Dahal and Bradford — Desiccant drying prior to hermetic storage,
    Journal of Stored Products Research 94 (2021) 101888; appended affiliation corrigendum 101890
  resource: https://horticulture.ucdavis.edu/sites/g/files/dgvnsk1816/files/extension_material_files/Sultana-Desiccant%20drying%20and%20bruchid%20damage%20in%20mung%20beans-JStoredProdRes-2021.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: field-entry
    kind: descriptive
    statement: Cowpea bruchids can infest mungbean before harvest and enter storage with the grain.
    applicability:
      conditions: Cambodian mungbean storage-pest guidance; Callosobruchus maculatus.
    evidence:
    - source_id: aciar-mungbean
      relation: supports
      locator: p. 61, Cowpea bruchid
  - id: damage
    kind: descriptive
    statement: Bruchid larvae feed inside seed; round exit holes are a visible sign of damage.
    applicability:
      conditions: A scouting clue, not a complete insect identification or proof that unperforated grain
        is uninfested.
    evidence:
    - source_id: aciar-mungbean
      relation: supports
      locator: p. 61, Cowpea bruchid
  - id: experiment
    kind: descriptive
    statement: Sultana and colleagues studied cultivar LGG-460 seed in Hyderabad during 2012–13, comparing
      desiccants and storage containers.
    applicability:
      conditions: Laboratory planting-seed study published 2021; not a food-storage trial.
    evidence:
    - source_id: sultana-mungbean-storage-2021
      relation: supports
      locator: Sections 2.1–2.3
  - id: moisture-basis
    kind: descriptive
    statement: The drying experiment began with seed at 10.0% moisture on a fresh-weight basis, measured
      by an oven method.
    applicability:
      conditions: Initial experimental condition, not a universal storage target or endpoint.
    evidence:
    - source_id: sultana-mungbean-storage-2021
      relation: supports
      locator: Section 2.2
    quantity:
      property: initial_seed_moisture
      unit: percent
      value: 10
      basis: Fresh-weight basis; initial condition in drying experiment.
  - id: quality-endpoints
    kind: descriptive
    statement: The study assessed germination, seedling performance and fungal occurrence during storage.
    applicability:
      conditions: Planting-seed quality endpoints; not certification of food or sprout safety.
    evidence:
    - source_id: sultana-mungbean-storage-2021
      relation: supports
      locator: Section 2.3
---

# Mungbean storage: pests, moisture and evidence limits

Start with the [harvest and cleaning task](../procedures/harvest-mungbean.md), then decide whether the lot is intended for planting or food. Record cultivar, lot, treatment history and intended use. This guide supports that decision and evidence assessment; it is not an executable preservation protocol.

## Inspect the lot and its history

<a id="field-entry"></a>
Cowpea bruchids can infest mungbean before harvest and enter storage with the grain.[^aciar-mungbean]

<a id="damage"></a>
Bruchid larvae feed inside seed; round exit holes are a visible sign of damage.[^aciar-mungbean]

As an editorial inspection workflow, examine a representative sample for attached eggs, holes, insects and visible deterioration; record observations rather than assigning a species from holes alone. Retain suspect lots separately pending local assessment. An apparently clean surface does not answer every storage-quality question.

## What the primary study measures

<a id="experiment"></a>
Sultana and colleagues studied cultivar LGG-460 seed in Hyderabad during 2012–13, comparing desiccants and storage containers.[^sultana-mungbean-storage-2021]

<a id="moisture-basis"></a>
The drying experiment began with seed at 10.0% moisture on a fresh-weight basis, measured by an oven method.[^sultana-mungbean-storage-2021]

<a id="quality-endpoints"></a>
The study assessed germination, seedling performance and fungal occurrence during storage.[^sultana-mungbean-storage-2021]

The study's oven measurement is a laboratory assay, not an instruction to heat a food lot. Its reference to an analytical standard does not supply a complete home measurement procedure here. The paper's appended corrigendum changes an author affiliation; it does not change the adopted methods statements.

No desiccant, oil treatment or fumigant dose is adopted as a household food recommendation. Likewise, the Cambodian manual's hermetic-bag discussion does not establish that any sealed container or wet lot is suitable. Product sealing instructions and moisture conditions need their own evidence.

## What remains before a storage procedure

Obtain an applicable mungbean food-storage protocol specifying cleaning, drying conditions, measurement calibration and basis, packaging, temperature, duration, inspection and rejection criteria. For planting seed, obtain a seed-preservation protocol and a germination test before sowing; food suitability cannot be inferred from that test. Sprouts need separate sanitation and growing evidence.

[Crop hub](../crops/mungbean.md) · [Inspected sources](../sources/mungbean-research.md). No performance effect size or storage lifetime is claimed from this methods review.


[^aciar-mungbean]: [Martin, Montgomery, Yous and Rien — Mungbean production guide for Cambodian conditions, ACIAR MN214 (2020; released 2021)](https://www.aciar.gov.au/sites/default/files/2021-03/ART-MN214-2020-WEB.pdf).
[^sultana-mungbean-storage-2021]: [Sultana, Kunusoth, Amineni, Dahal and Bradford — Desiccant drying prior to hermetic storage, Journal of Stored Products Research 94 (2021) 101888; appended affiliation corrigendum 101890](https://horticulture.ucdavis.edu/sites/g/files/dgvnsk1816/files/extension_material_files/Sultana-Desiccant%20drying%20and%20bruchid%20damage%20in%20mung%20beans-JStoredProdRes-2021.pdf).
