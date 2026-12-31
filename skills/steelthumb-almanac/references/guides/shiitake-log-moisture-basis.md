---
type: Guide
title: 'Shiitake log moisture: distinguish the mass bases'
description: Interpret disk moisture, estimated dry mass and baseline weight loss without mixing their
  denominators.
status: draft
sources:
- id: kentucky-for82-2010
  title: Deborah B. Hill — Monitoring Moisture Content of Logs, Kentucky Shiitake Production Workbook
    FOR-82 (revised July 2010)
  resource: https://publications.mgcafe.uky.edu/sites/publications.ca.uky.edu/files/for82.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: wet-basis
    kind: descriptive
    statement: Disk moisture percentage uses wet mass as its denominator.
    applicability:
      conditions: Kentucky FOR-82 disk/log calculation method; calibration interpretation, not a validated
        sampling or irrigation protocol.
    evidence:
    - source_id: kentucky-for82-2010
      relation: supports
      locator: p. 2, Equation 1
  - id: dry-estimate
    kind: descriptive
    statement: The disk moisture fraction estimates the remaining log’s dry mass.
    applicability:
      conditions: Kentucky FOR-82 disk/log calculation method; calibration interpretation, not a validated
        sampling or irrigation protocol.
    evidence:
    - source_id: kentucky-for82-2010
      relation: supports
      locator: p. 3, Equation 2
  - id: dry-endpoint
    kind: descriptive
    statement: The drying endpoint is unchanged mass after repeated drying and weighing.
    applicability:
      conditions: Kentucky FOR-82 disk/log calculation method; calibration interpretation, not a validated
        sampling or irrigation protocol.
    evidence:
    - source_id: kentucky-for82-2010
      relation: supports
      locator: p. 2, steps 9–12
---

# Shiitake log moisture: distinguish the mass bases

Use this guide to interpret measurements for [shiitake](../crops/shiitake.md). The [reference-log weighing task](../procedures/track-shiitake-log-weight.md) measures change relative to an earlier mass. The calculations below answer a different question: how much of the current specimen's mass is water, given a valid dry-mass determination or estimate?

## Wet-basis disk moisture

<a id="wet-basis"></a>
Disk moisture percentage uses wet mass as its denominator.[^kentucky-for82-2010]

Let `W` be the disk's initial wet mass and `D` its final dry mass, in the same units. Then `f = (W − D) / W` is the wet-basis moisture fraction and `100 × f` is its percentage. A dry-basis result would instead divide by `D`; label the basis before comparing any reported values. Neither percentage is relative humidity or the percentage of baseline log mass lost.

<a id="dry-endpoint"></a>
The drying endpoint is unchanged mass after repeated drying and weighing.[^kentucky-for82-2010]

A timed drying period alone does not demonstrate that endpoint. A usable record needs the specimen identity, weighing sequence, equipment resolution and drying conditions. Sampling position, specimen preparation and a suitable drying apparatus require their own applicable method. This page does not authorize transferring historical household-oven directions to any available appliance.

## Estimated dry mass of the retained log

<a id="dry-estimate"></a>
The disk moisture fraction estimates the remaining log’s dry mass.[^kentucky-for82-2010]

For the matching retained log with initial wet mass `L`, estimated dry mass is `E = L × (1 − f)`. This requires the disk fraction to represent that log at that time. It is an estimate, not an oven-dry measurement of the whole log.

Editorial algebra: for a later log mass `M`, `100 × (M − E) / M` estimates current wet-basis moisture **only if the dry-mass estimate is still applicable**. Decay, removed bark, changed specimen boundaries or a nonrepresentative disk undermine that assumption. Re-establish an applicable calibration rather than treating an old estimate as permanent.

## Worked interpretation, not a field report

Synthetic inputs: disk wet mass 100 g, dry mass 60 g, and retained log wet mass 10 kg. The disk fraction is 0.40, so estimated retained-log dry mass is 6 kg. At a later mass of 9 kg, assuming unchanged dry mass, estimated wet-basis moisture is about 33.33%. Relative loss from the 10 kg baseline is 10%. These are different quantities even though both calculations concern the same hypothetical log. This is arithmetic teaching, not a survival threshold or irrigation prescription.

Keep intermediate precision and round only the displayed result. Reject nonpositive masses, dry mass greater than wet mass, mismatched specimen identities or mixed units; investigate the record rather than reporting a negative moisture estimate. For practical management use the [incubation guidance](../procedures/incubate-shiitake-logs.md) and an applicable strain/site plan. Sampling representativeness, recalibration interval, drying equipment and quantitative irrigation remain unresolved. [Source inspection](../sources/shiitake-research.md#kentucky-disk).

[^kentucky-for82-2010]: [Deborah B. Hill — Monitoring Moisture Content of Logs, Kentucky Shiitake Production Workbook FOR-82 (revised July 2010)](https://publications.mgcafe.uky.edu/sites/publications.ca.uky.edu/files/for82.pdf).
