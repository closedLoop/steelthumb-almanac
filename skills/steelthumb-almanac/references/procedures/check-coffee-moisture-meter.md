---
type: Procedure
title: Check coffee moisture measurements
description: Sample cooling, repeatability and calibration checks before relying on a moisture reading.
status: draft
sources:
- id: coffee-moisture
  title: Loren D. Gautz, Virginia Easton Smith and H. C. Bittenbender — Measuring Coffee Bean Moisture
    Content, EN-3, March 2008
  resource: https://www.ctahr.hawaii.edu/oc/freepubs/pdf/EN-3.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: limits
    kind: recommendation
    statement: Parchment brittleness, bean color and hardness are only rough indicators of coffee moisture.
    applicability:
      conditions: Coffee parchment or green beans; use the actual meter instructions and material calibration.
    evidence:
    - source_id: coffee-moisture
      relation: supports
      locator: p. 2, Brittleness of parchment; Color; Hardness of bean
  - id: cool
    kind: recommendation
    statement: Cool samples to ambient temperature unless the meter supports high-temperature measurement.
    applicability:
      conditions: Coffee parchment or green beans; use the actual meter instructions and material calibration.
    evidence:
    - source_id: coffee-moisture
      relation: supports
      locator: p. 3, When to measure moisture? — Near the end of drying
  - id: repeat
    kind: recommendation
    statement: Check repeatability by removing and presenting the same sample to the meter several times.
    applicability:
      conditions: Coffee parchment or green beans; use the actual meter instructions and material calibration.
    evidence:
    - source_id: coffee-moisture
      relation: supports
      locator: p. 2, Electronic meters
  - id: calibration
    kind: recommendation
    statement: Correct meter drift against a reference method or a certified meter calibrated to that
      method.
    applicability:
      conditions: Coffee parchment or green beans; use the actual meter instructions and material calibration.
    evidence:
    - source_id: coffee-moisture
      relation: supports
      locator: p. 3, Calibration
  - id: repair
    kind: recommendation
    statement: A non-repeatable meter needs repair; calibration alone cannot remove that variability.
    applicability:
      conditions: Coffee parchment or green beans; use the actual meter instructions and material calibration.
    evidence:
    - source_id: coffee-moisture
      relation: supports
      locator: p. 3, Calibration
  relations:
  - predicate: applies_to
    target: /crops/coffee.md
---

# Check coffee moisture measurements

Prerequisites: a moisture meter documented for the actual material (parchment or hulled green coffee), its operating instructions and calibration status, a traceable sample, and access to a reference service when readings are suspect. This checks measurement reliability; it does not establish a universal storage endpoint or certify a lot for trade.

<a id="limits"></a>
Parchment brittleness, bean color and hardness are only rough indicators of coffee moisture.[^coffee-moisture]

<a id="cool"></a>
Cool samples to ambient temperature unless the meter supports high-temperature measurement.[^coffee-moisture]

<a id="repeat"></a>
Check repeatability by removing and presenting the same sample to the meter several times.[^coffee-moisture]

<a id="calibration"></a>
Correct meter drift against a reference method or a certified meter calibrated to that method.[^coffee-moisture]

<a id="repair"></a>
A non-repeatable meter needs repair; calibration alone cannot remove that variability.[^coffee-moisture]

Editorial sequence:

1. Record the lot, processing stage, sample collection point and time. Confirm the correct material setting, fill method and operating temperature range in the meter instructions.
2. Condition the sample as required, fill consistently and record each repeated reading rather than only the average.
3. Compare the spread with the manufacturer's specification. This source provides no universal acceptable spread; an unexplained spread requires service or a reference comparison before a drying decision.
4. If readings repeat but disagree with a reference measurement, investigate calibration. Repetition alone establishes neither accuracy nor correct sampling of the whole lot.
5. After service or calibration, repeat the same checks and retain both original and follow-up readings.

Do not average away persistent disagreement or use the color of a bean as a substitute reference. The source distinguishes random variability from systematic bias. Representative lot sampling still needs a selected sampling plan; a carefully measured handful does not prove that every part of a drying bed is equally dry.

The source describes an oven loss-of-mass reference method, but a current validated laboratory method and instrument specification should be selected before implementing that analysis. Its historical designation as a standard is not a present conformance claim. [Processing decisions](../guides/coffee-wet-processing-decisions.md) · [Coffee](../crops/coffee.md) · [Source audit](../sources/hawaii-coffee-research.md).


[^coffee-moisture]: [Loren D. Gautz, Virginia Easton Smith and H. C. Bittenbender — Measuring Coffee Bean Moisture Content, EN-3, March 2008](https://www.ctahr.hawaii.edu/oc/freepubs/pdf/EN-3.pdf).
