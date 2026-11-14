---
type: Cultivar
title: E2 lotus
description: A named edible-rhizome lotus selection studied in Alabama, with unresolved harvest timing.
status: draft
sources:
- id: wang2014
  title: Xu Wang — Preliminary Assessment of Lotus Rhizomes (Auburn MS thesis, 2014)
  resource: https://etd.auburn.edu/bitstream/handle/10415/4338/Final%20Xu%20Wang%20Thesis%20dec%2013th%202014.pdf?isAllowed=y&sequence=2
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Wang identifies E2 as a Chinese Nelumbo nucifera cultivar selected for edible rhizomes.
    applicability:
      conditions: Xu Wang’s 2014 thesis describing a 2010 Auburn, Alabama, container experiment; E2 cultivar,
        not every Nelumbo nucifera selection.
    evidence:
    - source_id: wang2014
      relation: supports
      locator: Printed p.30, Plant material and growth conditions
  - id: comparison
    kind: descriptive
    statement: The experiment compared container-grown E2 with Nelumbo lutea at successive harvests.
    applicability:
      conditions: Xu Wang’s 2014 thesis describing a 2010 Auburn, Alabama, container experiment; E2 cultivar,
        not every Nelumbo nucifera selection.
    evidence:
    - source_id: wang2014
      relation: supports
      locator: Printed pp.30–33, Plant material and growth conditions; Chlorophyll content index
  relations:
  - predicate: cultivar_of
    target: /crops/lotus-rhizome.md
---

# E2 lotus

<a id="identity"></a>
Wang identifies E2 as a Chinese Nelumbo nucifera cultivar selected for edible rhizomes.[^wang2014]

<a id="comparison"></a>
The experiment compared container-grown E2 with Nelumbo lutea at successive harvests.[^wang2014]

This profile records the research identity; current availability, provenance of offered stock and formal registration were not checked. Obtain the original stock designation when sourcing plants. Do not substitute another lotus solely because its flowers look similar.

## What this supports

E2 supplies a named research subject for [lotus rhizome production](../crops/lotus-rhizome.md). The [harvest evidence guide](../guides/lotus-rhizome-harvest-evidence.md) explains why the study does not supply a reliable household harvest deadline. Cultivar-specific field yields, flavor/texture targets and cold-climate performance remain unresolved.

The [general pot establishment route](../procedures/establish-lotus-rhizome-pot.md) is from a different source and was not the E2 experiment's protocol. Its use with E2 would be an editorial adaptation; the combination has no recorded outcome here. Obtain full growing and harvest instructions for supplied stock before treating the combination as a complete route.


[^wang2014]: [Xu Wang — Preliminary Assessment of Lotus Rhizomes (Auburn MS thesis, 2014)](https://etd.auburn.edu/bitstream/handle/10415/4338/Final%20Xu%20Wang%20Thesis%20dec%2013th%202014.pdf?isAllowed=y&sequence=2).
