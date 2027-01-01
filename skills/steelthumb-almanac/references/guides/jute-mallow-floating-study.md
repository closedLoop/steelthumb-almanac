---
type: Guide
title: Interpret the jute-mallow floating-system study
description: Experimental setup and harvest descriptions, with unresolved commissioning and food-stage
  evidence.
status: draft
sources:
- id: giro-ferrante-jute2016
  title: Andrea Giro and Antonio Ferrante — Yield and quality of Corchorus olitorius baby leaf grown in
    a floating system, 2016, DOI 10.1080/14620316.2016.1200955
  resource: https://www.researchgate.net/publication/305281294_Yield_and_quality_of_Corchorus_olitorius_baby_leaf_grown_in_a_floating_system
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: modules
    kind: descriptive
    statement: The experiment used eight floating hydroponic modules.
    applicability:
      conditions: Giro and Ferrante (2016) floating-system experiment; reported methods and harvest observations
        only, not home-growing settings or food-stage approval.
    evidence:
    - source_id: giro-ferrante-jute2016
      relation: supports
      locator: Materials and methods, Plant material and growing system
    quantity:
      property: experimental_module_count
      value: 8
      unit: module
      basis: Reported study total, not a recommended household replication count.
  - id: perlite
    kind: descriptive
    statement: Seeds were sown directly into perlite-filled trays.
    applicability:
      conditions: Giro and Ferrante (2016) floating-system experiment; reported methods and harvest observations
        only, not home-growing settings or food-stage approval.
    evidence:
    - source_id: giro-ferrante-jute2016
      relation: supports
      locator: Materials and methods, Plant material and growing system
  - id: tanks
    kind: descriptive
    statement: After germination, trays were placed on 12-litre tanks.
    applicability:
      conditions: Giro and Ferrante (2016) floating-system experiment; reported methods and harvest observations
        only, not home-growing settings or food-stage approval.
    evidence:
    - source_id: giro-ferrante-jute2016
      relation: supports
      locator: Materials and methods, Plant material and growing system
    quantity:
      property: reported_tank_size
      value: 12
      unit: L
      basis: Tank size reported in the article; actual liquid fill volume not established.
  - id: treatments
    kind: descriptive
    statement: The study compared its full nutrient solution with a half-concentration treatment.
    applicability:
      conditions: Giro and Ferrante (2016) floating-system experiment; reported methods and harvest observations
        only, not home-growing settings or food-stage approval.
    evidence:
    - source_id: giro-ferrante-jute2016
      relation: supports
      locator: Materials and methods, Plant material and growing system
  - id: height
    kind: descriptive
    statement: Reported harvest plants were 12–15 cm tall.
    applicability:
      conditions: Giro and Ferrante (2016) floating-system experiment; reported methods and harvest observations
        only, not home-growing settings or food-stage approval.
    evidence:
    - source_id: giro-ferrante-jute2016
      relation: supports
      locator: Results, Yield and nitrate content, opening paragraph
    quantity:
      property: observed_harvest_height
      min: 12
      max: 15
      unit: cm
      basis: Study harvest description, not a food-safety threshold or cutting height.
  - id: leaves
    kind: descriptive
    statement: Reported harvest plants had four to five fully expanded leaves.
    applicability:
      conditions: Giro and Ferrante (2016) floating-system experiment; reported methods and harvest observations
        only, not home-growing settings or food-stage approval.
    evidence:
    - source_id: giro-ferrante-jute2016
      relation: supports
      locator: Results, Yield and nitrate content, opening paragraph
    quantity:
      property: observed_harvest_leaf_count
      min: 4
      max: 5
      unit: leaf
      basis: Study harvest description; not proof that this leaf count makes all lots edible.
---

# Interpret the jute-mallow floating-system study

This guide helps evaluate a published hydroponic study of [jute mallow](../crops/jute-mallow.md). It is a research reference, not a construction or grow-to-eat procedure. The author-uploaded article supplies the statements below; its journal identity and DOI are independently recorded in the institutional catalog.

## What was reported

<a id="modules"></a>The experiment used eight floating hydroponic modules.[^giro-ferrante-jute2016]

<a id="perlite"></a>Seeds were sown directly into perlite-filled trays.[^giro-ferrante-jute2016]

<a id="tanks"></a>After germination, trays were placed on 12-litre tanks.[^giro-ferrante-jute2016]

<a id="treatments"></a>The study compared its full nutrient solution with a half-concentration treatment.[^giro-ferrante-jute2016]

“Half” refers to the study’s own formulation, not half of any commercial label dose. An elemental concentration list alone does not specify ingredient salts, stock preparation, source-water correction or a compatible product. Do not calculate a household fertilizer recipe from the treatment names.

<a id="height"></a>Reported harvest plants were 12–15 cm tall.[^giro-ferrante-jute2016]

<a id="leaves"></a>Reported harvest plants had four to five fully expanded leaves.[^giro-ferrante-jute2016]

Height and leaf count describe the experimental sampling stage, not a retained cutting height, universally suitable harvest age or food-safety endpoint. Read the existing [food-stage boundaries](jute-mallow-food-stage-boundaries.md); a paper’s “baby leaf” terminology does not override them. Neither the nearby nutrition discussion nor a nitrate assay establishes the missing stage-specific glycoside evidence.

## Inputs still needed before a growing procedure

| Decision | Missing evidence to obtain |
| --- | --- |
| Starting material | Actual cultivar/accession and lot, dormancy treatment, sowing depth and seed density |
| Nursery | Germination environment, water/feed plan, transfer criterion beyond germination |
| Physical setup | Tray/cell geometry, root contact, actual fill volume, replenishment and sanitation |
| Root environment | Aeration/circulation details and oxygen monitoring; do not assume a noncirculating or aerated system from the word floating |
| Nutrients | Ingredient identities, verified preparation, source water, pH/EC monitoring and correction |
| Growing environment | Operational temperature/light plan and the missing supplementary environment record |
| Food harvest | Assay-supported stage, physical cutting/handling, crop recovery and reset |

A weak stand should first be separated into failed germination, failed root contact or later decline. This is an editorial evidence-collection sequence, not a diagnosis: record the actual geometry, solution, environment and symptoms and obtain crop-specific advice. Do not treat every decline as evidence that more fertilizer is needed.

No nutrient optimum, household yield, raw-leaf authorization, aquaponic compatibility or full greenhouse operating program is established here. The [source inspection](../sources/jute-mallow-floating-research.md) distinguishes the article from the partially accessible thesis and preserves the limits of this review.

[^giro-ferrante-jute2016]: [Andrea Giro and Antonio Ferrante — Yield and quality of Corchorus olitorius baby leaf grown in a floating system, 2016, DOI 10.1080/14620316.2016.1200955](https://www.researchgate.net/publication/305281294_Yield_and_quality_of_Corchorus_olitorius_baby_leaf_grown_in_a_floating_system).

For a distinct Nigerian experimental branch, see [Lokoja drip/NFT methods](jute-mallow-lokoja-hydroponics.md). Its product names and delivery description are not missing inputs that can be inserted into this floating study.
