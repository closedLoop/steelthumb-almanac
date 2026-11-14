---
type: Procedure
title: Harvest tender okra pods
description: Use cultivar and market stage, cut the stalk, and investigate tough pods.
status: draft
sources:
- id: uga-okra
  title: Bob Westerfield — Home Garden Okra, UGA Circular 941 (2022 review)
  resource: https://fieldreport.caes.uga.edu/publications/C941/home-garden-okra/
- id: osu-okra
  title: Brandenberger, Damicone, Shrefler and Rebek — Okra Production, OSU HLA-6025 (2018)
  resource: https://extension.okstate.edu/fact-sheets/okra-production
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: georgia-size
    kind: recommendation
    statement: Georgia home-garden guidance picks tender pods at 2–3 inches; some round-podded types stay
      tender when larger.
    applicability:
      conditions: Georgia home-garden okra; outdoor soil route, cultivar and local warm season must be
        selected.
    evidence:
    - source_id: uga-okra
      relation: supports
      locator: Harvest and Storage
    quantity:
      property: fresh_pod_length
      unit: in
      min: 2
      max: 3
      basis: Home-garden cue, with cultivar exception.
  - id: market-size
    kind: recommendation
    statement: Oklahoma fresh-market guidance generally picks 3–4 inch pods, allowing larger sizes for
      some long-podded types.
    applicability:
      conditions: Oklahoma fresh market; processor specifications are a separate endpoint.
    evidence:
    - source_id: osu-okra
      relation: supports
      locator: Harvest and Handling
    quantity:
      property: fresh_market_pod_length
      unit: in
      min: 3
      max: 4
      basis: Market/cultivar-dependent cue, not pooled with Georgia.
  - id: cut
    kind: recommendation
    statement: Cut the pod stalk with a sharp knife or shears; gloves and long sleeves help avoid irritation
      from plant hairs.
    applicability:
      conditions: Manual okra pod harvesting.
    evidence:
    - source_id: osu-okra
      relation: supports
      locator: Harvest and Handling
  - id: overmature
    kind: recommendation
    statement: Remove overmature pods to maintain production and handle harvested pods gently to limit
      bruising.
    applicability:
      conditions: Repeated fresh-pod harvest.
    evidence:
    - source_id: osu-okra
      relation: supports
      locator: Harvest and Handling
  relations:
  - predicate: applies_to
    target: /crops/okra.md
---

# Harvest tender okra pods

Have scissors/shears or a sharp knife, gloves and a harvest container. Choose fresh tender pods; mature-seed harvest and processing contracts are different tasks.

<a id="georgia-size"></a>
Georgia home-garden guidance picks tender pods at 2–3 inches; some round-podded types stay tender when larger.[^uga-okra]

<a id="market-size"></a>
Oklahoma fresh-market guidance generally picks 3–4 inch pods, allowing larger sizes for some long-podded types.[^osu-okra]

<a id="cut"></a>
Cut the pod stalk with a sharp knife or shears; gloves and long sleeves help avoid irritation from plant hairs.[^osu-okra]

<a id="overmature"></a>
Remove overmature pods to maintain production and handle harvested pods gently to limit bruising.[^osu-okra]

Inspect pods regularly and compare size and tenderness with the actual cultivar guidance. If a batch is fibrous, record its size and picking interval, remove oversized pods and assess younger pods on the next pass. Do not average the regional length ranges into a universal optimum. The physical cutting method from Oklahoma is an explicit adaptation when used with the Georgia or UK route.

Record cultivar, date and immature-pod stage with any measured yield. No yield guarantee, maturity clock or storage-life promise is adopted. Household preservation, regional recipes, food composition and mature-seed processing remain separate research tasks. [Care investigations](care-for-okra.md) · [Crop](../crops/okra.md).


[^uga-okra]: [Bob Westerfield — Home Garden Okra, UGA Circular 941 (2022 review)](https://fieldreport.caes.uga.edu/publications/C941/home-garden-okra/).
[^osu-okra]: [Brandenberger, Damicone, Shrefler and Rebek — Okra Production, OSU HLA-6025 (2018)](https://extension.okstate.edu/fact-sheets/okra-production).
