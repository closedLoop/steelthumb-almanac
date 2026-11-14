---
type: Guide
title: Chaya establishment and harvest evidence
description: Source-specific starting and collection guidance, with incomplete rooting and food-preparation
  decisions.
status: draft
sources:
- id: nparks-chaya2026
  title: NParks — Cnidoscolus aconitifolius subsp. aconitifolius, record updated 14 January 2026
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/4/8/4839
- id: ifas-chaya2003
  title: James M. Stephens — Chaya, HS578; May 1994, reviewed May 2003; archival copy
  resource: https://journals.flvc.org/edis/article/download/139589/144627/279057
- id: kitila-chaya2022
  title: Kitila, Mohammed and Woldetsadik — Chaya rooting media, nodes and nursery methods at Dire Dawa;
    30 December 2022
  resource: https://www.medsciencegroup.us/articles/AAP-7-120.php
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: NParks specifies full sun, moderate water and well-drained soil for chaya.
    applicability:
      conditions: Chaya; NParks Singapore care and separately attributed archived Florida cultivation
        directions. Not a tested combined protocol.
    evidence:
    - source_id: nparks-chaya2026
      relation: supports
      locator: Plant Care and Propagation
  - id: season
    kind: descriptive
    statement: The archived Florida sheet describes cold sensitivity and starting chaya at the beginning
      of the warm season.
    applicability:
      conditions: Chaya; NParks Singapore care and separately attributed archived Florida cultivation
        directions. Not a tested combined protocol.
    evidence:
    - source_id: ifas-chaya2003
      relation: supports
      locator: Page 1 — Culture
  - id: cuttings
    kind: recommendation
    statement: The archived sheet describes thick woody cuttings 6–12 inches long, with slow rooting and
      direct establishment in well-drained final-site soil.
    applicability:
      conditions: Chaya; NParks Singapore care and separately attributed archived Florida cultivation
        directions. Not a tested combined protocol.
    evidence:
    - source_id: ifas-chaya2003
      relation: supports
      locator: Page 1 — Culture
    quantity:
      property: cutting_length
      unit: in
      min: 6
      max: 12
      basis: Historical Florida extension direction, reviewed 2003; not a universal nursery optimum.
  - id: harvest
    kind: recommendation
    statement: The archived sheet starts pruning and leaf harvest after the first year, cutting younger
      leaves with a little stem.
    applicability:
      conditions: Chaya; NParks Singapore care and separately attributed archived Florida cultivation
        directions. Not a tested combined protocol.
    evidence:
    - source_id: ifas-chaya2003
      relation: supports
      locator: Page 1 — Culture; page 2 — Use
    quantity:
      property: first_harvest_age_gate
      unit: year
      value: 1
      basis: Harvest after the first establishment year in archived Florida guidance, not a guarantee
        of readiness.
  - id: nursery
    kind: descriptive
    statement: The Dire Dawa experiment compared two-, three- and four-node cuttings in nursery beds and
      polyethylene bags, across three rooting media.
    applicability:
      conditions: Chaya nursery experiment, Dire Dawa, eastern Ethiopia, February–July 2018.
    evidence:
    - source_id: kitila-chaya2022
      relation: supports
      locator: Materials and methods — experimental materials, treatments and design
  - id: stock-preparation
    kind: descriptive
    statement: Researchers removed leaves from semi-hardwood cuttings and held them under shade for two
      days before planting.
    applicability:
      conditions: Methods reported for the 2018 Dire Dawa experiment; not independently verified best
        practice.
    evidence:
    - source_id: kitila-chaya2022
      relation: supports
      locator: Materials and methods — experimental materials
    quantity:
      property: preplant_shade_period
      unit: day
      value: 2
      basis: Trial preparation method, not a universally required duration.
  - id: nursery-care
    kind: descriptive
    statement: Researchers kept nursery media moist without overwatering, hand-weeded, and reduced nursery-bed
      shade after leaf emergence.
    applicability:
      conditions: Reported Dire Dawa nursery method; no measured irrigation dose or rooting endpoint established
        here.
    evidence:
    - source_id: kitila-chaya2022
      relation: supports
      locator: Materials and methods — Experimental procedures
---

# Chaya establishment and harvest evidence

## Choose the scope

Start with labeled culinary [chaya](../crops/chaya.md). Follow its [glove and sap precautions](../crops/chaya.md#handling) before cutting or collecting. Have clean cutting tools and obtain nursery instructions for the actual stock. This guide preserves historical directions and trial methods; it is not a complete propagation procedure or recipe.

## Site and historical field route

<a id="site"></a>
NParks specifies full sun, moderate water and well-drained soil for chaya.[^nparks-chaya2026]

<a id="season"></a>
The archived Florida sheet describes cold sensitivity and starting chaya at the beginning of the warm season.[^ifas-chaya2003]

<a id="cuttings"></a>
The archived sheet describes thick woody cuttings 6–12 inches long, with slow rooting and direct establishment in well-drained final-site soil.[^ifas-chaya2003]

<a id="harvest"></a>
The archived sheet starts pruning and leaf harvest after the first year, cutting younger leaves with a little stem.[^ifas-chaya2003]

Moderate water is qualitative, not a fixed irrigation interval. The old sheet does not supply insertion depth, rooting-medium specification, spacing or fertilizer inputs. Its age gate is not a universal maturity promise. Before planting, obtain those missing setup details from a regional nursery or extension source. Before collecting repeatedly, obtain a stock-appropriate removal and recovery limit: the archival percentage wording is too ambiguous to adopt as a maximum.

## Nursery research branch

<a id="nursery"></a>
The Dire Dawa experiment compared two-, three- and four-node cuttings in nursery beds and polyethylene bags, across three rooting media.[^kitila-chaya2022]

<a id="stock-preparation"></a>
Researchers removed leaves from semi-hardwood cuttings and held them under shade for two days before planting.[^kitila-chaya2022]

<a id="nursery-care"></a>
Researchers kept nursery media moist without overwatering, hand-weeded, and reduced nursery-bed shade after leaf emergence.[^kitila-chaya2022]

This describes an experiment rather than endorsing a winning treatment. New leaves are not a measured root-readiness threshold. Nursery-to-field transfer readiness, exact buried nodes, media ratio basis and mature container care still need clarification. The study’s plot/sample description also needs reconciliation before calculating treatment outcomes. Do not infer comparative yield, survival or a globally optimal method from its abstract.

## Observe and follow up

Editorial investigation sequence: distinguish no new shoots, wilting shoots and basal softening. Record stock condition, drainage, medium moisture and recent cold exposure. Review the named nursery’s instructions and seek local diagnosis for decay or unexplained decline before making treatment claims. Record rooting evidence, transplant handling and subsequent survival separately from bud break. After harvest, record retained foliage and regrowth; no fixed recovery interval is established.

## Preparation boundary

Harvested material requires the crop’s [cooked-use handoff](../crops/chaya.md#cook). The archival sheet contains both a simmering recipe and a statement about brief boiling removing most acid; neither is treated here as a validated universal endpoint. Obtain current food-preparation guidance with explicit material, process and applicability before meal preparation. No raw tasting, nutrient benefit, medicinal use, safe dose or preservation process is prescribed. [Source inspection and unresolved questions](../sources/chaya-research.md).


[^nparks-chaya2026]: [NParks — Cnidoscolus aconitifolius subsp. aconitifolius, record updated 14 January 2026](https://www.nparks.gov.sg/florafaunaweb/flora/4/8/4839).
[^ifas-chaya2003]: [James M. Stephens — Chaya, HS578; May 1994, reviewed May 2003; archival copy](https://journals.flvc.org/edis/article/download/139589/144627/279057).
[^kitila-chaya2022]: [Kitila, Mohammed and Woldetsadik — Chaya rooting media, nodes and nursery methods at Dire Dawa; 30 December 2022](https://www.medsciencegroup.us/articles/AAP-7-120.php).
