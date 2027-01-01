---
type: Procedure
title: Collect dry-bean tissue for nutrient investigation
description: Separate affected and comparison areas, collect stage-matched leaves
  and companion soil, and submit for contextual interpretation.
status: draft
sources:
- id: ontario-tissue
  title: OMAFRA — Nutrient Testing of Tissue and Soil, Dry Bean Agronomy, 6 January
    2021; site credits Publication 811 (2017)
  resource: https://drybeanagronomy.ca/nutrient-testing-of-tissue-and-soil/
- id: al-canada
  title: A&L Canada Laboratories — Resources, sampling and shipping FAQs; undated,
    accessed 2026-12-31
  resource: https://alcanada.com/resources/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: leaf
    kind: recommendation
    statement: At first flowering, sample the top fully developed leaf, including
      its three leaflets and stem.
    applicability:
      conditions: Ontario dry common-bean nutrient investigation; Ontario crop sampling
        combined editorially with A&L Canada submission instructions. Confirm receiving
        laboratory requirements before collecting.
    evidence:
    - source_id: ontario-tissue
      relation: supports
      locator: Plant Analysis, opening paragraph
  - id: plants
    kind: recommendation
    statement: Sample at least 20 plants across each selected area.
    applicability:
      conditions: Ontario dry common-bean nutrient investigation; Ontario crop sampling
        combined editorially with A&L Canada submission instructions. Confirm receiving
        laboratory requirements before collecting.
    evidence:
    - source_id: ontario-tissue
      relation: supports
      locator: Plant Analysis, sample size paragraph
    quantity:
      property: minimum plants represented per tissue sample
      value: 20
      unit: plants
      basis: distributed within each separately sampled area
  - id: mass
    kind: recommendation
    statement: Provide at least 100 g of fresh tissue per sample.
    applicability:
      conditions: Ontario dry common-bean nutrient investigation; Ontario crop sampling
        combined editorially with A&L Canada submission instructions. Confirm receiving
        laboratory requirements before collecting.
    evidence:
    - source_id: ontario-tissue
      relation: supports
      locator: Plant Analysis, sample size paragraph
    quantity:
      property: minimum fresh sample mass
      value: 100
      unit: g
      basis: fresh plant material for each separate sample, not dried laboratory mass
  - id: paired-soil
    kind: recommendation
    statement: Collect companion soil from the same area at the same time.
    applicability:
      conditions: Ontario dry common-bean nutrient investigation; Ontario crop sampling
        combined editorially with A&L Canada submission instructions. Confirm receiving
        laboratory requirements before collecting.
    evidence:
    - source_id: ontario-tissue
      relation: supports
      locator: Plant Analysis, soil sampling paragraph
  - id: clean
    kind: recommendation
    statement: Keep soil out of tissue samples.
    applicability:
      conditions: Ontario dry common-bean nutrient investigation; Ontario crop sampling
        combined editorially with A&L Canada submission instructions. Confirm receiving
        laboratory requirements before collecting.
    evidence:
    - source_id: ontario-tissue
      relation: supports
      locator: Plant Analysis, contamination warning
  - id: delivery
    kind: recommendation
    statement: Deliver fresh tissue directly to the laboratory.
    applicability:
      conditions: Ontario dry common-bean nutrient investigation; Ontario crop sampling
        combined editorially with A&L Canada submission instructions. Confirm receiving
        laboratory requirements before collecting.
    evidence:
    - source_id: ontario-tissue
      relation: supports
      locator: Plant Analysis, delivery paragraph
  - id: interpret
    kind: descriptive
    statement: Tissue analysis alone usually identifies neither the deficiency’s cause
      nor the corrective fertilizer amount.
    applicability:
      conditions: Ontario dry common-bean nutrient investigation; Ontario crop sampling
        combined editorially with A&L Canada submission instructions. Confirm receiving
        laboratory requirements before collecting.
    evidence:
    - source_id: ontario-tissue
      relation: supports
      locator: Plant Analysis, limitations paragraph
  - id: paper
    kind: recommendation
    statement: A&L Canada specifies paper bags for tissue samples.
    applicability:
      conditions: Ontario dry common-bean nutrient investigation; Ontario crop sampling
        combined editorially with A&L Canada submission instructions. Confirm receiving
        laboratory requirements before collecting.
    evidence:
    - source_id: al-canada
      relation: supports
      locator: How do I send a sample? TISSUE
  - id: freeze
    kind: recommendation
    statement: Do not seal or freeze tissue samples.
    applicability:
      conditions: Ontario dry common-bean nutrient investigation; Ontario crop sampling
        combined editorially with A&L Canada submission instructions. Confirm receiving
        laboratory requirements before collecting.
    evidence:
    - source_id: al-canada
      relation: supports
      locator: Do I need to do anything special to the sample for shipping?
  - id: soil-count
    kind: recommendation
    statement: A&L’s general soil sample uses 10–20 cores or scoops, thoroughly mixed.
    applicability:
      conditions: Ontario dry common-bean nutrient investigation; Ontario crop sampling
        combined editorially with A&L Canada submission instructions. Confirm receiving
        laboratory requirements before collecting.
    evidence:
    - source_id: al-canada
      relation: supports
      locator: How do I take a sample? SOIL
    quantity:
      property: soil subsamples per composite
      min: 10
      max: 20
      unit: cores or scoops
      basis: one separately sampled area; laboratory may require another protocol
  - id: soil-depth
    kind: recommendation
    statement: Its general soil-sampling depth is 0–6 inches.
    applicability:
      conditions: Ontario dry common-bean nutrient investigation; Ontario crop sampling
        combined editorially with A&L Canada submission instructions. Confirm receiving
        laboratory requirements before collecting.
    evidence:
    - source_id: al-canada
      relation: supports
      locator: How do I take a sample? SOIL
    quantity:
      property: soil sample depth interval
      min: 0
      max: 6
      unit: inches
      basis: from soil surface; confirm required test depth with receiving laboratory
  relations:
  - predicate: applies_to
    target: /crops/dry-common-bean.md
---

# Collect dry-bean tissue for nutrient investigation

For [dry common beans](../crops/dry-common-bean.md) with suspected nutrient problems, or planned first-flowering analysis. Before removing leaves, confirm that the receiving lab accepts the crop, sample stage and available amount, and arrange prompt delivery. Obtain its current submission form and soil-sampling requirements. A small garden may not have enough plants for the regional sampling design: ask for an interpretable alternative before collecting, and record the deviation.

Have clean collection equipment, a scale, paper tissue bags, separate soil bags, labels and a marked sketch of the sampled areas. Keep cultivar, growth stage, symptoms, rainfall/watering, soil conditions and amendment history with the submission. This is nutrient analysis, not a disease-identification submission.

## Keep samples representative and separate

Mark the problem patch and an adjacent comparable healthy patch. Treat each as a separate sample area rather than mixing them into a whole-bed average. This comparison workflow follows the regional guidance; the record and labeling layout here are editorial additions. If the problem appears outside first flowering, contact the lab promptly about the actual stage rather than delaying solely to fit the routine sampling window.

<a id="leaf"></a>
At first flowering, sample the top fully developed leaf, including its three leaflets and stem.[^ontario-tissue]

<a id="plants"></a>
Sample at least 20 plants across each selected area.[^ontario-tissue]

<a id="mass"></a>
Provide at least 100 g of fresh tissue per sample.[^ontario-tissue]

Confirm the plant part with the receiving lab; do not substitute roots, only petioles or another leaf age to make up weight. Record any agreed alternative for a small planting. A sample from another stage must be interpreted for that stage.

<a id="clean"></a>
Keep soil out of tissue samples.[^ontario-tissue]

Collect leaves before handling companion soil. If leaves have dust or spray residues, obtain the laboratory's cleaning instructions; do not invent a washing or drying treatment that could change the result.

## Companion soil and submission

<a id="paired-soil"></a>
Collect companion soil from the same area at the same time.[^ontario-tissue]

<a id="soil-count"></a>
A&L’s general soil sample uses 10–20 cores or scoops, thoroughly mixed.[^al-canada]

<a id="soil-depth"></a>
Its general soil-sampling depth is 0–6 inches.[^al-canada]

Use that soil branch only if the receiving lab confirms it for the requested nutrient test; the lab notes that other depths may be needed. Mix within each marked area, never across the problem/comparison boundary, and fill the lab's soil bag to its fill line. Keep soil and tissue in separate labeled packages with matching area IDs. Include the current submission paperwork and the field history.

<a id="paper"></a>
A&L Canada specifies paper bags for tissue samples.[^al-canada]

<a id="freeze"></a>
Do not seal or freeze tissue samples.[^al-canada]

<a id="delivery"></a>
Deliver fresh tissue directly to the laboratory.[^ontario-tissue]

This branch assumes delivery is arranged. If delay occurs, ask the lab for its drying/holding method before dispatch; this procedure supplies no universal storage interval. Confirm that sample IDs and requested tests match the receipt.

## Use results with the field evidence

<a id="interpret"></a>
Tissue analysis alone usually identifies neither the deficiency’s cause nor the corrective fertilizer amount.[^ontario-tissue]

Review results with the laboratory or local adviser alongside soil results, crop stage and management history. If the sample was contaminated, inadequate or stage-mismatched, resolve interpretation or resampling before treating the bed. Record any recommended action separately from the test result, then revisit the marked plants to document new growth and whether symptoms improve. No fertilizer dose or successful treatment outcome is inferred here.

[Research and remaining fertility/irrigation gaps](../sources/dry-bean-nutrient-testing-research.md) · [Emergence/root inspection](check-dry-bean-emergence-ontario.md).

[^ontario-tissue]: [OMAFRA, Nutrient Testing of Tissue and Soil](https://drybeanagronomy.ca/nutrient-testing-of-tissue-and-soil/).
[^al-canada]: [A&L Canada Laboratories, Resources: sampling and shipping FAQs](https://alcanada.com/resources/).
