---
type: Procedure
title: Harvest and thresh fenugreek seed
description: Collect mature seed using a scoped cut, bundle, dry and thresh method.
status: draft
sources:
- id: pau-rabi
  title: Punjab Agricultural University — Package of Practices for Crops of Punjab, Rabi 2025–26, p. 94
  resource: https://www.pau.edu/content/ccil/pf/pp_rabi.pdf
- id: nip-package
  title: 'NIPHM/DPPQ&S — AESA Based IPM Package: Fenugreek; author-uploaded full text under mismatched
    Horsegram catalog title'
  resource: https://www.researchgate.net/publication/350342894_AESA_BASED_IPM_PACKAGE_-_Horsegram
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: seed-stage
    kind: recommendation
    statement: Harvest the seed crop when pods turn from green to light yellow; delay can cause seed shattering.
    applicability:
      conditions: PAU Punjab, India, rabi 2025–26 fenugreek seed-crop guidance; not a universal leaf/microgreen
        layout.
    evidence:
    - source_id: pau-rabi
      relation: supports
      locator: p. 94, final paragraph
  - id: cut
    kind: recommendation
    statement: The Indian IPM package describes cutting mature plants with a sickle and tying them in
      bundles.
    applicability:
      conditions: Mature fenugreek seed crop; regional guidance adapted to small plots.
    evidence:
    - source_id: nip-package
      relation: supports
      locator: X. Safety measures — A. At the time of harvest
  - id: dry-thresh
    kind: recommendation
    statement: It describes drying bundles for 4–6 days, then beating and winnowing on a clean floor or
      tarpaulin to separate seed.
    applicability:
      conditions: Regional post-harvest method; drying duration is not a measured storage endpoint.
    evidence:
    - source_id: nip-package
      relation: supports
      locator: X. Safety measures — A. At the time of harvest
    quantity:
      property: bundle_drying_duration
      unit: day
      min: 4
      max: 6
      basis: Source example before threshing; depends on drying conditions.
  - id: storage
    kind: recommendation
    statement: Keep cleaned dried seed protected from dampness in an aerated storage area.
    applicability:
      conditions: Fenugreek seed storage orientation; no shelf-life or analytical moisture target supplied.
    evidence:
    - source_id: nip-package
      relation: supports
      locator: X. Safety measures — B. During post-harvest storage
  relations:
  - predicate: applies_to
    target: /crops/fenugreek.md
---

# Harvest and thresh fenugreek seed


## Prerequisites

A [fenugreek](../crops/fenugreek.md) seed crop with yellowing pods, cutting tool, ties, drying space, clean tarpaulin and a clean collecting container. The readiness cue is PAU Punjab guidance; the physical harvest comes from the Indian IPM package. This combination is an editorial route, not a trial of the combined instructions.

## Steps

<a id="seed-stage"></a>
Harvest the seed crop when pods turn from green to light yellow; delay can cause seed shattering.[^pau-rabi]

<a id="cut"></a>
The Indian IPM package describes cutting mature plants with a sickle and tying them in bundles.[^nip-package]

<a id="dry-thresh"></a>
It describes drying bundles for 4–6 days, then beating and winnowing on a clean floor or tarpaulin to separate seed.[^nip-package]

<a id="storage"></a>
Keep cleaned dried seed protected from dampness in an aerated storage area.[^nip-package]

Work over the clean collecting surface to retain shed seeds, separate chaff and inspect the collected crop. The package also describes uprooting/hanging; this route chooses cutting and does not require both operations.

## Follow-up and storage boundary

Record harvest stage, drying conditions and losses. If pods already shed on contact, harvest the remaining ready crop and compare earlier inspection timing next season. If bundles remain damp, the example number of days does not authorize packaging. Obtain a fenugreek-specific drying/storage endpoint and suitable measurement before making a long-term storage claim. Moldy or spoiled seed is not made acceptable by threshing.

This page does not establish a commercial spice grade, pathogen reduction, cooking recipe, seed-certification standard or safe raw-sprouting method. See [regional evidence](../guides/fenugreek-regional-evidence.md) for maturity variation and the [source ledger](../sources/fenugreek-research.md) for the inspected mirror's title mismatch.


[^pau-rabi]: [Punjab Agricultural University — Package of Practices for Crops of Punjab, Rabi 2025–26, p. 94](https://www.pau.edu/content/ccil/pf/pp_rabi.pdf).
[^nip-package]: [NIPHM/DPPQ&S — AESA Based IPM Package: Fenugreek; author-uploaded full text under mismatched Horsegram catalog title](https://www.researchgate.net/publication/350342894_AESA_BASED_IPM_PACKAGE_-_Horsegram).
