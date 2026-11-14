---
type: Procedure
title: Grow ulluco in a cool maritime bed
description: Conditional field establishment with unresolved local nutrition and harvest timing.
status: draft
sources:
- id: cv-ulluco
  title: Cultivariable — Ulluco (Ullucus tuberosus)
  resource: https://www.cultivariable.com/instructions/andean-roots-tubers/how-to-grow-ulluco/
- id: defra-ulluco
  title: Matthew Everatt, DEFRA — Ulluco biosecurity advice, V2 January 2025
  resource: https://planthealthportal.defra.gov.uk/assets/factsheets/Biosecurity_Advice_Ulluco_2025.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Plant in spring after frost risk has passed.
    applicability:
      conditions: Cultivariable grower guidance for domesticated ulluco in a cool maritime setting; conditional
        on appropriate local stock and plant-health advice.
    evidence:
    - source_id: cv-ulluco
      relation: supports
      locator: Planting
  - id: depth
    kind: recommendation
    statement: The grower specifies planting depth approximately equal to tuber diameter.
    applicability:
      conditions: Cultivariable grower guidance for domesticated ulluco in a cool maritime setting; conditional
        on appropriate local stock and plant-health advice.
    evidence:
    - source_id: cv-ulluco
      relation: supports
      locator: Planting, depth and spacing paragraph
  - id: spacing
    kind: recommendation
    statement: Space plants 38 cm apart within rows.
    applicability:
      conditions: Cultivariable grower guidance for domesticated ulluco in a cool maritime setting; conditional
        on appropriate local stock and plant-health advice.
    evidence:
    - source_id: cv-ulluco
      relation: supports
      locator: Planting, depth and spacing paragraph
    quantity:
      property: in_row_spacing
      unit: cm
      value: 38
      basis: Source rounded metric equivalent of 15 inches.
  - id: rows
    kind: recommendation
    statement: Use 91 cm between rows when a comfortable walkway is wanted.
    applicability:
      conditions: Cultivariable grower guidance for domesticated ulluco in a cool maritime setting; conditional
        on appropriate local stock and plant-health advice.
    evidence:
    - source_id: cv-ulluco
      relation: supports
      locator: Planting, depth and spacing paragraph
    quantity:
      property: row_spacing
      unit: cm
      value: 91
      basis: Source rounded metric equivalent of 36 inches; wider walkway option.
  - id: weed
    kind: recommendation
    statement: Weed regularly until the canopy closes.
    applicability:
      conditions: Cultivariable grower guidance for domesticated ulluco in a cool maritime setting; conditional
        on appropriate local stock and plant-health advice.
    evidence:
    - source_id: cv-ulluco
      relation: supports
      locator: Planting, canopy paragraph
  - id: surface
    kind: recommendation
    statement: Avoid sheet mulch that prevents descending stolons from entering soil.
    applicability:
      conditions: Cultivariable grower guidance for domesticated ulluco in a cool maritime setting; conditional
        on appropriate local stock and plant-health advice.
    evidence:
    - source_id: cv-ulluco
      relation: supports
      locator: Planting, canopy paragraph
  - id: uk-retention
    kind: recommendation
    statement: For existing UK plantings, DEFRA advises removing all tubers, avoiding transfers to other
      sites, and not retaining tubers for next year’s planting.
    applicability:
      conditions: January 2025 UK guidance; consult the complete document and local authority for affected
        crops, waste handling and current directions.
    evidence:
    - source_id: defra-ulluco
      relation: supports
      locator: PDF page 3, first two bullets
  - id: hygiene
    kind: recommendation
    statement: Wash hands before and after crop work, and thoroughly remove soil and plant debris from
      tools that contacted ulluco.
    applicability:
      conditions: DEFRA ulluco plant-health guidance; hygiene is not proof of disease-free stock.
    evidence:
    - source_id: defra-ulluco
      relation: supports
      locator: PDF page 4, hygiene bullets
  relations:
  - predicate: applies_to
    target: /crops/ulluco.md
---

# Grow ulluco in a cool maritime bed

Start with the [crop’s stock and regional eligibility decision](../crops/ulluco.md#uk-advice). UK readers should resolve the advice against new planting with their plant-health authority; this is not a UK establishment recommendation. Elsewhere, obtain labeled stock and local plant-health guidance. Have a prepared bed, water access, labels and a lifting tool; resolve local irrigation and soil nutrition before planting.

<a id="season"></a>
Plant in spring after frost risk has passed.[^cv-ulluco]

<a id="depth"></a>
The grower specifies planting depth approximately equal to tuber diameter.[^cv-ulluco]

<a id="spacing"></a>
Space plants 38 cm apart within rows.[^cv-ulluco]

<a id="rows"></a>
Use 91 cm between rows when a comfortable walkway is wanted.[^cv-ulluco]

<a id="weed"></a>
Weed regularly until the canopy closes.[^cv-ulluco]

<a id="surface"></a>
Avoid sheet mulch that prevents descending stolons from entering soil.[^cv-ulluco]

<a id="uk-retention"></a>
For existing UK plantings, DEFRA advises removing all tubers, avoiding transfers to other sites, and not retaining tubers for next year’s planting.[^defra-ulluco]

<a id="hygiene"></a>
Wash hands before and after crop work, and thoroughly remove soil and plant debris from tools that contacted ulluco.[^defra-ulluco]

The source leaves the planting-depth datum unspecified. Confirm whether the supplier means soil cover or another reference before planting; do not convert tuber diameter into a universal centimetre depth. Record the actual tuber size and cover used.

## Care and distinguishing checks

Editorial monitoring: record root-zone moisture, recent heat/frost and canopy change. Wilting alone does not identify a virus or wilt pathogen. Compare a dry root zone with persistent decline despite adequate moisture; obtain local diagnostic help for unexplained decline before distributing stock. Record the response and subsequent growth rather than declaring a cure. No pesticide or diagnostic assay is specified here.

<a id="harvest-decision"></a>
## Harvest decision and action

The source’s Planting section asserts autumn initiation, but its Photoperiod section describes earlier primary tubers. Its harvest dates are grower-context observations, not a universal maturity test. Resolve the named stock’s local harvest window before planning a yield-dependent crop.

Editorial physical sequence: sample beside a labeled plant, loosen soil carefully with the tool away from visible tubers, lift the root zone, and separate tubers by hand. Record sampling date, foliage condition and tuber size. Follow applicable plant-health advice for retained tubers and residues. A sample is an observation, not evidence that the entire crop has reached optimum yield. Food preparation and storage need their own supported methods before use.

The route remains partial: exact irrigation, nutrition, cultivar-season fit and operational harvest timing need local supplier or regional production evidence. [Source notes](../sources/ulluco-research.md).


[^cv-ulluco]: [Cultivariable — Ulluco (Ullucus tuberosus)](https://www.cultivariable.com/instructions/andean-roots-tubers/how-to-grow-ulluco/).
[^defra-ulluco]: [Matthew Everatt, DEFRA — Ulluco biosecurity advice, V2 January 2025](https://planthealthportal.defra.gov.uk/assets/factsheets/Biosecurity_Advice_Ulluco_2025.pdf).
