---
type: Guide
title: Interpret muntries cutting and seed propagation evidence
description: Separate trial branches, rooting endpoints and seed denominators before
  choosing a nursery protocol.
status: draft
sources:
- id: page-muntries2004
  title: 'Tony Page — Muntries: The domestication and improvement of Kunzea pomifera,
    RIRDC 03/127, January 2004'
  resource: https://researchonline.jcu.edu.au/29025/1/29025_Page_etal_2004.pdf
- id: ngt-muntries2016
  title: Rose Thompson and Yvonne Riley — Second Interim Report on Propagation Trials,
    Nature Glenelg Trust, July 2016
  resource: https://natureglenelg.org.au/wp-content/uploads/2012/02/Second-Interim-Propagation-Report.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: iba-assessment
    kind: descriptive
    statement: The IBA trial assessed cuttings six weeks after insertion.
    applicability:
      conditions: Page 2004, section 2, greenhouse trials of Kunzea pomifera research
        accessions; reported experimental settings/endpoints, not home operating recommendations.
    evidence:
    - source_id: page-muntries2004
      relation: supports
      locator: Printed p. 5, section 2.3 continuation
    quantity:
      property: iba_trial_assessment_time
      unit: week
      value: 6
      basis: From insertion into rooting medium to destructive assessment.
  - id: heat-assessment
    kind: descriptive
    statement: The bottom-heating trial assessed cuttings after ten weeks.
    applicability:
      conditions: Page 2004, section 2, greenhouse trials of Kunzea pomifera research
        accessions; reported experimental settings/endpoints, not home operating recommendations.
    evidence:
    - source_id: page-muntries2004
      relation: supports
      locator: Printed p. 5, section 2.3 continuation
    quantity:
      property: heat_trial_assessment_time
      unit: week
      value: 10
      basis: From insertion into rooting medium; separate experiment.
  - id: root-endpoint
    kind: descriptive
    statement: Recorded primary roots were at least 0.5 mm long.
    applicability:
      conditions: Page 2004, section 2, greenhouse trials of Kunzea pomifera research
        accessions; reported experimental settings/endpoints, not home operating recommendations.
    evidence:
    - source_id: page-muntries2004
      relation: supports
      locator: Printed p. 5, assessment method
    quantity:
      property: minimum_recorded_root_length
      unit: mm
      value: 0.5
      basis: Counting threshold, not transplant-readiness root length.
  - id: solvent-control
    kind: descriptive
    statement: The no-IBA control used 50% ethanol.
    applicability:
      conditions: Page 2004, section 2, greenhouse trials of Kunzea pomifera research
        accessions; reported experimental settings/endpoints, not home operating recommendations.
    evidence:
    - source_id: page-muntries2004
      relation: supports
      locator: Printed p. 5, first experiment
    quantity:
      property: reported_control_ethanol_concentration
      unit: '%'
      value: 50
      basis: Report says 50% EtOH; concentration basis is not further specified.
  - id: seed-denominators
    kind: descriptive
    statement: NGT reported untested seed viability and an unknown seed amount for
      Treatment 2.
    applicability:
      conditions: Eaglehawk Waterhole material, 2015 trials reported by Thompson and
        Riley in 2016; not known-genotype culinary stock.
    evidence:
    - source_id: ngt-muntries2016
      relation: supports
      locator: Printed p. 27, Table 18
---

# Interpret muntries cutting and seed propagation evidence

Choose a supported nursery protocol for [muntries](../crops/muntries.md) before preparing [cuttings](../procedures/prepare-muntries-cuttings.md). The following explains why several apparently helpful figures cannot fill missing steps.

## Keep the cutting trials separate

<a id="iba-assessment"></a><a id="heat-assessment"></a>
Page assessed the IBA experiment at six weeks and the heating experiment at ten.[^page-muntries2004] These are different trials, not the ends of one rooting-time range.

<a id="root-endpoint"></a>
The counting threshold was 0.5 mm for primary roots.[^page-muntries2004] Root initiation therefore does not establish a transplantable root system, successful acclimatization or a fruiting plant.

<a id="solvent-control"></a>
The no-IBA branch still received 50% ethanol.[^page-muntries2004] It is not an untreated-water baseline. Do not substitute a commercial powder or gel for that formulation while describing the attempt as a replication.

The methods do not unambiguously identify every treatment input for the separate heating branch. Obtain clarification before combining its heating result with a selected hormone setting. A conclusion about the studied greenhouse does not establish that heating is unnecessary in a cold home or that a windowsill duplicates its humidity.

## Seed emergence is a separate question

<a id="seed-denominators"></a>
NGT's Table 18 does not supply tested viability or a known seed count for both treatments.[^ngt-muntries2016] Final seedling totals cannot be ranked as germination percentages or proof of superiority per seed. Different collection and sowing dates also remain part of that comparison. The report provides a nursery lead, not a household scat-collection procedure.

## Choose the next step

For rooting failure, record mother-stock identity, material stage, medium, moisture, temperature, treatment formulation and assessment time before changing inputs. Compare like endpoints. Obtain a complete local protocol covering insertion, rooting, hardening and potting-on; then record actual survival separately from first root appearance.

For seedlings, obtain identified seed with provenance and a complete sowing protocol; confirm how emergence and survival are counted. Neither route guarantees a tested fruit phenotype or a compatible donor. [Source notes](../sources/muntries-propagation-research.md) preserve the unresolved methodological details.

[^page-muntries2004]: [Tony Page — Muntries: The domestication and improvement of Kunzea pomifera, RIRDC 03/127, January 2004](https://researchonline.jcu.edu.au/29025/1/29025_Page_etal_2004.pdf).
[^ngt-muntries2016]: [Rose Thompson and Yvonne Riley — Second Interim Report on Propagation Trials, Nature Glenelg Trust, July 2016](https://natureglenelg.org.au/wp-content/uploads/2012/02/Second-Interim-Propagation-Report.pdf).
