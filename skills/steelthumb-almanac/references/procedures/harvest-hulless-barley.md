---
type: Procedure
title: Assess and harvest hulless barley
description: Mechanical harvest considerations with unresolved maturity measurement, hand harvesting and
  postharvest decisions.
status: draft
sources:
- id: vt-hulless2024
  title: Thomason et al., Virginia Cooperative Extension — Growing Hulless Barley in the Mid-Atlantic
    (reviewed June 2024)
  resource: https://www.pubs.ext.vt.edu/424/424-022/424-022.html
- id: mb-barley
  title: Manitoba Agriculture — Barley Production and Management
  resource: https://www.manitoba.ca/agriculture/crops/crop-management/print,barley.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: mature-release
    kind: descriptive
    statement: Hull coverings detach more easily from mature hulless barley grain.
    applicability:
      conditions: Mid-Atlantic hulless barley harvest; qualitative maturity consideration.
    evidence:
    - source_id: vt-hulless2024
      relation: supports
      locator: Harvest Management
  - id: combine
    kind: recommendation
    statement: Adjust combine concave clearance and cylinder speed to reduce kernel cracking and injury
      to the exposed germ.
    applicability:
      conditions: Hulless barley combine operation; exact settings depend on equipment and grain.
    evidence:
    - source_id: vt-hulless2024
      relation: supports
      locator: Harvest Management
  - id: damage
    kind: descriptive
    statement: Higher cylinder speeds can break and damage hulless barley seed.
    applicability:
      conditions: Mid-Atlantic hulless barley; qualitative statement, no figure-derived threshold.
    evidence:
    - source_id: vt-hulless2024
      relation: supports
      locator: Harvest Management
  - id: manitoba-moisture
    kind: descriptive
    statement: Manitoba advises combining hulless barley at no more than 13.5% kernel moisture because
      wetter grain is difficult to free of hulls.
    applicability:
      conditions: Manitoba Agriculture hulless barley combining guidance; publication date unspecified.
    evidence:
    - source_id: mb-barley
      relation: supports
      locator: Harvesting Barley — Combining — Hulless Barley
    quantity:
      property: maximum_combining_moisture
      unit: '%'
      value: 13.5
      basis: Kernel moisture; source does not specify wet/dry basis or measurement method. Not a food-storage
        approval.
  - id: sample-hulls
    kind: recommendation
    statement: Inspect threshed hulless barley for cracked kernels and attached hulls.
    applicability:
      conditions: Manitoba Agriculture hulless barley combining guidance; publication date unspecified.
    evidence:
    - source_id: mb-barley
      relation: supports
      locator: Harvesting Barley — Combining — Hulless Barley
  relations:
  - predicate: applies_to
    target: /crops/barley.md
---

# Assess and harvest hulless barley

## Purpose and prerequisites

Collect mature hulless barley while limiting handling damage. This initial procedure retains Mid-Atlantic extension harvest considerations; using it with the Idaho spring establishment route is a proposed cross-region adaptation, not a tested integrated protocol. Arrange an experienced operator, machine instructions, representative crop samples and a grain-handling plan. Obtain locally supported harvest readiness and measured moisture criteria before operating; the Manitoba branch below supplies a hulless combining ceiling but still lacks a measurement method.

## Harvest considerations

<a id="mature-release"></a>
Hull coverings detach more easily from mature hulless barley grain.[^vt-hulless2024]

<a id="combine"></a>
Adjust combine concave clearance and cylinder speed to reduce kernel cracking and injury to the exposed germ.[^vt-hulless2024]

<a id="damage"></a>
Higher cylinder speeds can break and damage hulless barley seed.[^vt-hulless2024]

Editorial operator check: inspect a small collected sample for attached coverings and broken kernels, discuss concave/speed adjustments with the operator, and compare the next sample. Avoid a numerical setting borrowed from wheat or another machine. Hull release alone is not a storage or food-quality test.

## Manitoba hulless harvest branch

<a id="manitoba-moisture"></a>
Manitoba advises combining hulless barley at no more than 13.5% kernel moisture because wetter grain is difficult to free of hulls.[^mb-barley]

<a id="sample-hulls"></a>
Inspect threshed hulless barley for cracked kernels and attached hulls.[^mb-barley]

Confirm moisture basis, barley calibration and representative sampling with the operator before applying this ceiling. Manitoba gives different advice for hulled grain; its higher-moisture combining branch is not carried into this hulless route. The source also discusses market grading limits, which are not adopted as current food standards here. Persistent attached hulls require a processing assessment, not an automatic conclusion that the crop is unsafe or ready to eat.

## Follow-up and open tasks

Record cultivar, maturity observations, machine settings and visible damage. Keep crop batches identifiable. Use the [barley storage assessment](assess-and-monitor-stored-barley.md) for cleaning, measurement checks and separately scoped storage guidance. Drying equipment settings, dehulling and food-quality acceptance remain unresolved.

The home gardener still needs a supported cutting, threshing and winnowing route. The [bread-wheat harvest](harvest-bread-wheat.md) is a research comparison, not a validated barley substitution. The Manitoba ceiling adds a regional harvest input; it does not validate a complete home-scale spring route.

[Barley crop](../crops/barley.md) · [Establishment](sow-and-maintain-food-barley.md) · [Sources](../sources/barley-research.md).


[^vt-hulless2024]: [Thomason et al., Virginia Cooperative Extension — Growing Hulless Barley in the Mid-Atlantic (reviewed June 2024)](https://www.pubs.ext.vt.edu/424/424-022/424-022.html).

[^mb-barley]: [Manitoba Agriculture — Barley Production and Management](https://www.manitoba.ca/agriculture/crops/crop-management/print,barley.html).
