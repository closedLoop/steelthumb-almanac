---
type: Source
title: Fruit-tree chilling model research
description: Model labels, daily aggregation and explicit limits on numerical implementation.
status: draft
sources:
- id: ogundeji-2017
  title: Abiodun A. Ogundeji and Henry Jordaan — A simulation study on the effect of climate change on
    crop water use and chill unit accumulation (2017)
  resource: https://scielo.org.za/scielo.php?pid=S0038-23532017000400017&script=sci_arttext
- id: uc-chill
  title: UC Davis Fruit and Nut Research and Information Center — About Chilling Hours, Units, and Portions,
    updated 6 July 2025
  resource: https://fruitsandnuts.ucdavis.edu/about-chilling-hours-units-and-portions
steelthumb:
  ontology_version: '0.2'
  license: MIT
---

# Fruit-tree chilling model research

## Inspected sources, 2026-09-29

Read the original Ogundeji and Jordaan 2017 research article, including model descriptions, methodology, conclusions and bibliography. DOI: 10.17159/sajs.2017/20160119. Adopted only its Infruitec terminology and daily aggregation prose. The authors actually selected the Dynamic Model for their climate simulation; this work is not an original validation of Infruitec or of either cultivar threshold. No tables, equations, maps or projected values were adopted.[^ogundeji-2017]

Read the complete UC Davis explanatory page, updated 6 July 2025. Adopted cultivar dependence and used the page to distinguish model families. The displayed Utah table, linked papers and calculation programs were not validated; no numerical weights or universal season dates were copied.[^uc-chill]

## Outstanding evidence

The article cites Linsley-Noakes, Louw and Allan (1995), Estimating daily positive Utah chill units using maximum and minimum temperatures, Journal of the South African Society for Horticultural Science 5:19–24. That original was not inspected. Its temperature reconstruction, exact daily boundaries and implementation remain research leads, not an executable calculation supplied here.

A contemporary explanatory article can support its stated model description while remaining secondary to the model's original formulation. Search-result summaries from Hortgro were discovery only. The [guide](../guides/interpret-fruit-tree-chilling-models.md) therefore supports comparison decisions without claiming validated software, local climate suitability or worldwide equivalence. Original summaries and links; source rights remain with their owners. No field outcomes or numerical climate assessments were created.


[^ogundeji-2017]: [Abiodun A. Ogundeji and Henry Jordaan — A simulation study on the effect of climate change on crop water use and chill unit accumulation (2017)](https://scielo.org.za/scielo.php?pid=S0038-23532017000400017&script=sci_arttext).
[^uc-chill]: [UC Davis Fruit and Nut Research and Information Center — About Chilling Hours, Units, and Portions, updated 6 July 2025](https://fruitsandnuts.ucdavis.edu/about-chilling-hours-units-and-portions).
