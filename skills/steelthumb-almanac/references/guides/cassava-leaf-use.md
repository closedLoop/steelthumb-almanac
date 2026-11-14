---
type: Guide
title: 'Cassava leaves: harvest and processing boundaries'
description: Young-leaf purpose, regional use and separate evidence requirements for safe preparation.
status: draft
sources:
- id: ics-cassava-nigeria
  title: ICS-Nigeria / IITA — Growing Cassava in Nigeria, commercial crop production guide; date not printed
    in inspected copy
  resource: https://biblio.iita.org/documents/U03ManIitaGrowingNothomNodev.pdf-8f9fd4aaa5294d9319f26833c5c0a2a4.pdf
- id: fao-cassava2013
  title: 'Howeler, Lutaladio and Thomas — Save and Grow: Cassava, FAO, 2013'
  resource: https://www.fao.org/4/i3278e/i3278e.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: select
    kind: descriptive
    statement: For vegetable use, the Nigerian guide specifies young succulent leaves followed by processing.
    applicability:
      conditions: Human leaf food, distinct from the adjacent animal-silage instructions.
    evidence:
    - source_id: ics-cassava-nigeria
      relation: supports
      locator: PDF page 7 — Harvesting, LEAVES
  - id: processing
    kind: descriptive
    statement: FAO describes removing hard petioles, pounding leaf blades and young petioles, then boiling
      the pulp for about 30–60 minutes to remove cyanogens.
    applicability:
      conditions: FAO 2013 processing overview; not a cultivar- and batch-validated household recipe.
    evidence:
    - source_id: fao-cassava2013
      relation: supports
      locator: Printed page 91 — Food for direct consumption
    quantity:
      property: reported_pulp_boiling_duration
      unit: min
      min: 30
      max: 60
      basis: After petiole removal and pounding in the FAO overview; not a standalone safe endpoint for
        whole leaves.
  - id: tradeoff
    kind: descriptive
    statement: FAO reports that more frequent leaf cutting reduced final root yield in a cited Thai experiment.
    applicability:
      conditions: Qualitative report from the FAO synthesis; underlying experiment and annex data not
        independently audited.
    evidence:
    - source_id: fao-cassava2013
      relation: supports
      locator: Printed page 90 — leaf harvest experiment
---

# Cassava leaves: harvest and processing boundaries

## Choose the purpose

[Known culinary cassava](../crops/cassava.md) may be grown for roots, leaves or both. Establish the intended product before selecting cultivar, density and nutrition. The [Nigerian planting task](../procedures/plant-cassava-stakes-nigeria.md) supplies one establishment branch, not a validated leaf-only system.

<a id="select"></a>
For vegetable use, the Nigerian guide specifies young succulent leaves followed by processing.[^ics-cassava-nigeria]

The source does not establish first-harvest plant readiness, a physical cutting position, removal proportion or recovery interval for human leaf production. Those are required next inputs before publishing a repeat-harvest procedure. Do not substitute its stem-sale pruning or animal-silage method for a vegetable harvest task.

## Food handoff

<a id="processing"></a>
FAO describes removing hard petioles, pounding leaf blades and young petioles, then boiling the pulp for about 30–60 minutes to remove cyanogens.[^fao-cassava2013]

This documents the sequence in a food-production reference. It does not supply batch mass, water ratio, cultivar cyanogen range, measured residual endpoint or adjustments for local boiling conditions. Do not use the time range alone as a recipe, omit pounding, taste raw leaves, or infer safety from tenderness. Obtain a complete current preparation method appropriate to the cultivar and intended dish before consumption. Root flour processing, fermentation and animal-feed ensiling are different operations and are not validated substitutes.

## Root and leaf outcomes

<a id="tradeoff"></a>
FAO reports that more frequent leaf cutting reduced final root yield in a cited Thai experiment.[^fao-cassava2013]

No numerical root penalty or harvest optimum is adopted. Record leaf removal and root results separately; poor roots may have several causes. Reduced growth after picking should prompt a review of removal, moisture, nutrition and plant health before repeating the harvest. This is an editorial investigation sequence, not a diagnosis or tested treatment.

Current cultivar-specific food preparation, leaf harvesting and recovery, local cultural practice and controlled-system production remain open. [Inspected passages and withheld material](../sources/cassava-research.md).


[^ics-cassava-nigeria]: [ICS-Nigeria / IITA — Growing Cassava in Nigeria, commercial crop production guide; date not printed in inspected copy](https://biblio.iita.org/documents/U03ManIitaGrowingNothomNodev.pdf-8f9fd4aaa5294d9319f26833c5c0a2a4.pdf).
[^fao-cassava2013]: [Howeler, Lutaladio and Thomas — Save and Grow: Cassava, FAO, 2013](https://www.fao.org/4/i3278e/i3278e.pdf).


## Processing evidence update

The [Busia study audit](../sources/cassava-research.md#busia-sampling) adds primary methods evidence but does not close the preparation task. Its sampling design, threshold units and process details prevent treating the findings as a universal recipe. Existing food-handoff limits above remain in force; the next step is clarification and applicable preparation evidence, not extrapolating a shorter boil.
