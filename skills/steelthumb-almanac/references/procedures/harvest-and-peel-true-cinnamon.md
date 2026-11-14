---
type: Procedure
title: Harvest and peel true-cinnamon stems
description: Readiness-based stem cutting and inner-bark collection.
status: draft
sources:
- id: sl-harvest
  title: Sri Lanka Department of Cinnamon Development — Post Harvest Technology
  resource: https://cinnamon.gov.lk/about-cinnamon/post-harvest-technology/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: readiness
    kind: recommendation
    statement: Select stems with brown outer bark; peeling is easier after new leaves turn green.
    applicability:
      conditions: Sri Lankan stem and leaf-development cues.
    evidence:
    - source_id: sl-harvest
      relation: supports
      locator: Harvesting, first two paragraphs
  - id: cut
    kind: recommendation
    statement: Cut selected stems cleanly 1½–2 inches above ground at a 45-degree angle toward the bush.
    applicability:
      conditions: Managed cinnamon bush; preserve the stool for regrowth.
    evidence:
    - source_id: sl-harvest
      relation: supports
      locator: How to Harvest
    quantity:
      property: stem_cut_height
      unit: in
      min: 1.5
      max: 2
      basis: Above ground; selected regional cut angle is 45 degrees.
  - id: scrape
    kind: recommendation
    statement: Scrape off the brown outer bark while keeping cut stems off the ground.
    applicability:
      conditions: Clean handling before peeling.
    evidence:
    - source_id: sl-harvest
      relation: supports
      locator: Knotting and Scraping
  - id: peel
    kind: recommendation
    statement: Rub scraped stems with a brass rod, then lift the loosened bark with a peeling knife.
    applicability:
      conditions: Physical peeling; commercial quill grading is a separate task.
    evidence:
    - source_id: sl-harvest
      relation: supports
      locator: How to peel cinnamon bark
  relations:
  - predicate: applies_to
    target: /crops/cinnamon.md
---

# Harvest and peel true-cinnamon stems

Use an identified established bark-production bush, clean sharp cutting and peeling tools, a brass rubbing rod, and a clean raised working surface. Arrange a processing destination before cutting. Skilled peeling practice is needed; this is not a prescription to strip the main trunk of an unidentified ornamental tree.

<a id="readiness"></a>
Select stems with brown outer bark; peeling is easier after new leaves turn green.[^sl-harvest]

<a id="cut"></a>
Cut selected stems cleanly 1½–2 inches above ground at a 45-degree angle toward the bush.[^sl-harvest]

<a id="scrape"></a>
Scrape off the brown outer bark while keeping cut stems off the ground.[^sl-harvest]

<a id="peel"></a>
Rub scraped stems with a brass rod, then lift the loosened bark with a peeling knife.[^sl-harvest]

Editorial sequence: inspect stem and leaf stage, select the harvestable stems and make controlled cuts without injuring the remaining stool. Remove side branches, leaves and immature tips; bring the selected sections to the clean work surface. Scrape, rub and lift the bark in manageable sheaths or strips, keeping collected material free from soil. Record stem condition, ease of peeling and harvested mass. Stop and investigate unexplained lesions or persistently rough bark using the [care procedure](establish-true-cinnamon.md#rough-bark).

Observe the stool's subsequent shoots separately from the harvest record. The time to first harvest differs between the Sri Lankan and Indian guidance and is not used here as a universal maturity guarantee.

This task ends at clean peeled bark. Commercial quill formation, controlled drying, representative moisture measurement, grading, packaging and storage require further instructions before a finished-spice outcome can be claimed. The source's drying summary is not a verified household shelf-life recipe. [Crop](../crops/cinnamon.md) · [Sources](../sources/cinnamon-research.md).


[^sl-harvest]: [Sri Lanka Department of Cinnamon Development — Post Harvest Technology](https://cinnamon.gov.lk/about-cinnamon/post-harvest-technology/).
