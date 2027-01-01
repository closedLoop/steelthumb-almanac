---
type: Guide
title: Blackcurrant site selection near white pines
description: Ontario separation advice, cultivar exceptions and resistance limits.
status: draft
sources:
- id: ontario-rust
  title: OMAFRA — Growing Currants and Gooseberries for Home Gardens, 22-033 (November
    2022)
  resource: https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf
- id: munck-rust
  title: Munck et al. — Impact of white pine blister rust on resistant and previously
    immune cultivated Ribes (2018 proceedings, p. 214)
  resource: https://research.fs.usda.gov/download/treesearch/56739.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: distance
    kind: recommendation
    statement: Ontario’s disease section advises against planting currants or gooseberries
      within 300 m of susceptible pines.
    applicability:
      conditions: Ontario home-garden guidance; not a proven zero-risk boundary or
        a legal setback.
    evidence:
    - source_id: ontario-rust
      relation: supports
      locator: p. 6, White Pine Blister Rust
    quantity:
      property: advised_separation
      unit: m
      value: 300
      basis: Ontario advises against planting within this distance of susceptible
        pines; not a measured transmission limit.
  - id: exception
    kind: descriptive
    statement: The same factsheet’s site section excepts Titania and Consort blackcurrants
      from its warning against growing these crops near valuable five-needle pines.
    applicability:
      conditions: Ontario factsheet wording; the disease section does not explicitly
        reconcile this exception with its distance advice.
    evidence:
    - source_id: ontario-rust
      relation: supports
      locator: p. 2, Site
  - id: ratings
    kind: descriptive
    statement: Ontario describes Ben Sarek as moderately resistant, and Consort and
      Titania as resistant, to white-pine blister rust.
    applicability:
      conditions: Attributed November 2022 cultivar descriptions, not universal immunity
        or local disease-status certification.
    evidence:
    - source_id: ontario-rust
      relation: supports
      locator: p. 4, Cultivars — Black Currants
  - id: breakdown
    kind: descriptive
    statement: Munck and colleagues report that New Hampshire inoculum infected previously
      immune Ribes material from the Canadian Clonal Genebank.
    applicability:
      conditions: New Hampshire investigation reported in 2018 proceedings; Canadian
        material origin does not establish field occurrence in Ontario.
    evidence:
    - source_id: munck-rust
      relation: supports
      locator: p. 214, methods and results
---

# Blackcurrant site selection near white pines

Before selecting a [blackcurrant](../crops/blackcurrant.md) bush for an Ontario site, identify nearby pines and retain the exact cultivar label. This guide explains a conflict requiring local plant-health advice; it does not certify a planting location.

<a id="distance"></a>
Ontario’s disease section advises against planting currants or gooseberries within 300 m of susceptible pines.[^ontario-rust]

<a id="exception"></a>
The same factsheet’s site section excepts Titania and Consort blackcurrants from its warning against growing these crops near valuable five-needle pines.[^ontario-rust]

<a id="ratings"></a>
Ontario describes Ben Sarek as moderately resistant, and Consort and Titania as resistant, to white-pine blister rust.[^ontario-rust]

<a id="breakdown"></a>
Munck and colleagues report that New Hampshire inoculum infected previously immune Ribes material from the Canadian Clonal Genebank.[^munck-rust]

## Use the evidence for a site decision

Do not read the cultivar exception as a guarantee that planting beside a valuable pine is harmless, or turn the 300 m advice into a guaranteed disease-free radius. The New Hampshire finding demonstrates a limitation of resistance claims; it does not establish the pathogen race’s distribution in Ontario. The study’s Canadian material was used in inoculation work, not an Ontario field survey.

As an editorial decision workflow, map the proposed bush location and nearby pines, record the cultivar and measured separation, and ask a local extension or plant-health specialist to resolve pine identity, current local resistance advice and the two Ontario passages together. If those inputs remain unresolved, defer that site choice. Retain the specialist’s dated advice and reassess the proposed location before following a [planting branch](../procedures/plant-blackcurrant.md). A UK planting recipe does not resolve this Ontario site question.

For an existing planting, record plant identity, symptom onset and distribution and obtain a plant-health diagnosis before attributing decline to this rust. This guide supplies no diagnostic key, pesticide treatment, tree-removal instruction or current legal permission. Record the diagnosis and subsequent plant condition separately from the initial suspicion. Resolve those missing inputs locally rather than treating a cultivar label as a diagnostic test.

Ground, container and protected installations do not acquire a rust exemption from their system name. Container overwintering, complete Ontario husbandry and global cultivar suitability remain separate research gaps. [Source inspection and limits](../sources/blackcurrant-rust-research.md).

[^ontario-rust]: [OMAFRA — Growing Currants and Gooseberries for Home Gardens, 22-033 (November 2022)](https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf).

[^munck-rust]: [Munck et al. — Impact of white pine blister rust on resistant and previously immune cultivated Ribes (2018 proceedings, p. 214)](https://research.fs.usda.gov/download/treesearch/56739.pdf).

