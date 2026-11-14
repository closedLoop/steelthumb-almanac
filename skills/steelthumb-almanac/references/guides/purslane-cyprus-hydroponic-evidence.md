---
type: Guide
title: 'Purslane: interpreting the Cyprus NFT experiment'
description: Study context and nutrient-comparison limits before designing a home hydroponic route.
status: draft
sources:
- id: cyprus-purslane
  title: Chrysargyris, Xylia, Zengin and Tzortzakis (2024) — Purslane growth, nutritional and antioxidant
    status under different nitrogen levels in hydroponics
  resource: https://mdpi-res.com/d_attachment/horticulturae/horticulturae-10-01007/article_deploy/horticulturae-10-01007.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: design
    kind: descriptive
    statement: The Cyprus experiment used recirculating NFT with three independent units per nitrogen
      treatment.
    applicability: &id001
      conditions: Chrysargyris et al. 2024 experiment, controlled greenhouse at Cyprus University of Technology,
        Limassol; not a home-system validation.
    evidence:
    - source_id: cyprus-purslane
      relation: supports
      locator: §2.1, PDF page 3
    quantity:
      property: units_per_treatment
      unit: unit
      value: 3
      basis: Hydroponic units, not individual plants counted as independent system replicates.
  - id: duration
    kind: descriptive
    statement: Plants received starter solution for one week, followed by 20 days of nitrogen treatments.
    applicability:
      conditions: Chrysargyris et al. 2024 experiment, controlled greenhouse at Cyprus University of Technology,
        Limassol; not a home-system validation.
    evidence:
    - source_id: cyprus-purslane
      relation: supports
      locator: §§2.1–2.2, PDF pages 3–4
    quantity:
      property: treatment_duration
      unit: day
      value: 20
      basis: After the starter week; not sowing-to-harvest time.
  - id: composition
    kind: descriptive
    statement: Table 1 shows sulfate changing with the nitrogen treatments; the solution comparison was
      not identical in every non-nitrogen component.
    applicability:
      conditions: Chrysargyris et al. 2024 experiment, controlled greenhouse at Cyprus University of Technology,
        Limassol; not a home-system validation.
    evidence:
    - source_id: cyprus-purslane
      relation: supports
      locator: Table 1 continuation and footnote, PDF page 4
  - id: fresh-weight-groups
    kind: descriptive
    statement: Table 2 assigns the same statistical group to leaf fresh weight across treatments, and
      likewise to stem fresh weight.
    applicability: *id001
    evidence:
    - source_id: cyprus-purslane
      relation: supports
      locator: Table 2, PDF page 8; leaf FW and stem FW columns and significance footnote
  - id: sampling-level
    kind: descriptive
    statement: Growth measurements used six plants per treatment drawn from replicate units; the system
      design had three units per treatment.
    applicability: *id001
    quantity:
      property: plants_measured_per_treatment
      unit: plant
      value: 6
      basis: Growth sampling, not six independent hydroponic units.
    evidence:
    - source_id: cyprus-purslane
      relation: supports
      locator: §§2.1–2.2 and 2.7; Table 2 footnote
---

# Purslane: interpreting the Cyprus NFT experiment

<a id="design"></a>
The Cyprus experiment used recirculating NFT with three independent units per nitrogen treatment.[^cyprus-purslane]

<a id="duration"></a>
Plants received starter solution for one week, followed by 20 days of nitrogen treatments.[^cyprus-purslane]

<a id="composition"></a>
Table 1 shows sulfate changing with the nitrogen treatments; the solution comparison was not identical in every non-nitrogen component.[^cyprus-purslane]


## Reading the growth results

<a id="fresh-weight-groups"></a>
Table 2 assigns the same statistical group to leaf fresh weight across treatments, and likewise to stem fresh weight.[^cyprus-purslane]

<a id="sampling-level"></a>
Growth measurements used six plants per treatment drawn from replicate units; the system design had three units per treatment.[^cyprus-purslane]

Editorial interpretation: a shared statistical group means the reported test did not detect a difference; it does not establish equal yields. The sampling description does not explain whether dependence between plants sharing a nutrient unit was included in the analysis. Clarify the experimental-unit analysis before relying on a precise treatment comparison.

A component-versus-total consistency check also remains unresolved. The reported biomass totals are not adopted as harvest yields, and no per-area conversion is supplied. Obtain the underlying measurement definitions and unit-level data or a corrected table before constructing a YieldEstimate from this study.

Editorial interpretation: keep solution composition and system replication attached to any later performance claim. A nitrogen concentration alone is not a complete nutrient recipe. This evidence establishes a research context for the Cyprus queue; it does not close regional or cultural coverage.

No operating setpoint or home nutrient-mixing instruction is adopted here. A usable home NFT route still needs complete source-water analysis, solution preparation, channel/flow and root support, monitoring and replacement rules, failure response and harvest hygiene. Aquaponics and aeroponics require separate evidence. The short experiment does not establish repeat-cut longevity.

Use the [crop hub](../crops/purslane.md) for currently authored soil tasks and the [source review](../sources/purslane-research.md) for inspected passages. Growth-table interpretation is now reviewed above. Food composition, nutrient-use results and supplementary data remain unassessed for reuse.


[^cyprus-purslane]: [Chrysargyris, Xylia, Zengin and Tzortzakis (2024) — Purslane growth, nutritional and antioxidant status under different nitrogen levels in hydroponics](https://mdpi-res.com/d_attachment/horticulturae/horticulturae-10-01007/article_deploy/horticulturae-10-01007.pdf).
