---
type: Procedure
title: Establish elderberry plantings
description: Site elderberries away from Verticillium history on raised clay berms if needed, select compatible paired cultivars, plant dormant or container stock, mulch off the crown, and remove first-year blooms.
status: draft
sources:
- id: rutgers-elderberry
  title: 'Rutgers Cooperative Extension — Elderberry: A Potential Niche Crop for New Jersey Growers (FS1372)'
  resource: https://extension.rutgers.edu/fs1372
- id: mu-elderberry
  title: 'University of Missouri Center for Agroforestry — Growing and Marketing Elderberries in Missouri (AF1016)'
  resource: https://extension.missouri.edu/media/wysiwyg/Extensiondata/Pub/pdf/agguides/agroforestry/af1017.pdf
- id: wvu-elderberry
  title: 'West Virginia University Extension — Elderberry'
  resource: https://extension.wvu.edu/agriculture/horticulture/elderberry
- id: trees-umn-elderberry
  title: 'UMN UFOR Nursery & Lab — Elderberry (Sambucus canadensis)'
  resource: https://trees.umn.edu/elderberry-sambucus-canadensis
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site-berms-verticillium
    kind: recommendation
    statement: 'Choose an elevated, sunny site with good internal drainage, build raised berms on wet heavy clay soils, adjust soil pH and potassium/phosphorus before planting (to 50 lb/ac P and 200 to 300 lb/ac K), and avoid ground previously cropped to strawberries, mint, alfalfa, potatoes, or tomatoes where Verticillium persists.'
    applicability:
      conditions: 'Pre-plant bed preparation in clay-heavy or intensive small-fruit/vegetable soils.'
    evidence:
    - source_id: rutgers-elderberry
      relation: supports
      locator: 'Site Selection and Fertility Management'
    - source_id: mu-elderberry
      relation: supports
      locator: 'Page 2 — Site Selection and Preparation (raised berms)'
    - source_id: wvu-elderberry
      relation: supports
      locator: 'Site Selection and Preparation (berms on clay)'
  - id: cultivar-pairing-and-spacing
    kind: recommendation
    statement: 'Plant at least two cultivars within 60 feet (favoring spring planting in cold Appalachian/continental winters to avoid desiccation on unhardened fall stock); space commercial hedgerows roughly 4 ft (up to 8 to 9 ft for large bushes) apart in-row with 10 to 12 ft aisles (or 1.5x mature plant height) and cut bare-root tops back by one-third to 8-10 inches high.'
    quantity:
      property: between_row_aisle_spacing
      min: 10
      max: 12
      unit: ft
    applicability:
      conditions: 'Bare-root or container stock planted in orchard rows or garden hedges; elderberry suckers rapidly to fill rows within 2 to 3 years.'
    evidence:
    - source_id: mu-elderberry
      relation: supports
      locator: 'Pages 3-4 — Spacing 4 ft x 10-12 ft'
    - source_id: rutgers-elderberry
      relation: supports
      locator: 'Planting Requirements (6-8 in furrow, 8-10 in cutback, 2-12 ft x 10-12 ft)'
    - source_id: wvu-elderberry
      relation: supports
      locator: 'Planting and Spacing (spring preference, soaking, 1/3 cutback, 1.5x height aisles)'
    - source_id: trees-umn-elderberry
      relation: supports
      locator: 'Growth habit and root suckering'
  - id: deflower-mulch-fertility
    kind: recommendation
    statement: 'Mulch rows 3 to 4 inches deep while keeping mulch off the woody crown base to deter voles, drip-irrigate 1 to 2 inches weekly into the shallow 3-to-4-inch root mat, remove all flower heads in the first year, and withhold nitrogen at planting—applying at most 10 lb/ac N 4 to 8 weeks later and 60 to 80 lb/ac N annually in late March or early April from year 3 onward.'
    quantity:
      property: mulch_depth
      min: 3
      max: 4
      unit: in
    applicability:
      conditions: 'Establishment years 1-2 transitioning to bearing maturity at year 3.'
    evidence:
    - source_id: rutgers-elderberry
      relation: supports
      locator: 'Planting, Irrigation, and Fertility Management'
    - source_id: mu-elderberry
      relation: supports
      locator: 'Pages 3-4 — Fertility Management and flower removal'
    - source_id: wvu-elderberry
      relation: supports
      locator: 'Planting and Spacing (year-1 flower removal, mulch, irrigation)'
  relations:
  - predicate: applies_to
    target: /crops/elderberry.md
---

# Establish elderberry plantings

Establish [elderberry](../crops/elderberry.md) blocks on well-drained ground free of *Verticillium* history, matching spring vs. fall planting to winter desiccation risk and building deep shallow-mat root vigor in year one.

## Site prep, clay berms, and Verticillium avoidance

<a id="site-berms-verticillium"></a>
Choose an elevated, sunny site with good internal drainage, build raised berms on wet heavy clay soils, adjust soil pH and potassium/phosphorus before planting (to 50 lb/ac P and 200 to 300 lb/ac K),[^mu-elderberry][^wvu-elderberry] and avoid ground previously cropped to strawberries, mint, alfalfa, potatoes, or tomatoes where *Verticillium* persists.[^rutgers-elderberry]

## Cultivar pairing, bare-root prep, and spacing

<a id="cultivar-pairing-and-spacing"></a>
Plant at least two cultivars within 60 feet (favoring spring planting in cold Appalachian/continental winters to avoid desiccation on unhardened fall stock); rehydrate bare-root plants before planting, cut tops back by one-third (8–10 in high), bury roots >= 2 in deep in a 6–8 in furrow with the lowest branch near the soil line, and space hedgerows roughly 4 ft (or 8–9 ft for spreading shrubs) in-row by 10 to 12 ft aisles (or 1.5x mature plant height).[^rutgers-elderberry][^mu-elderberry][^wvu-elderberry] Elderberry suckers readily to fill rows within two to three years.[^trees-umn-elderberry]

## Mulch, shallow-root moisture, and delayed nitrogen

<a id="deflower-mulch-fertility"></a>
Mulch rows 3 to 4 inches deep while keeping mulch off the woody crown base to deter voles,[^rutgers-elderberry] drip-irrigate 1 to 2 inches weekly into the shallow 3-to-4-inch root mat (avoiding overhead sprinklers), remove all flower heads in the first year, and withhold nitrogen at planting—applying at most 10 lb/ac N 4 to 8 weeks later and 60 to 80 lb/ac N annually in late March or early April from year 3 onward.[^rutgers-elderberry][^mu-elderberry][^wvu-elderberry]

[^rutgers-elderberry]: [Rutgers Cooperative Extension — Elderberry: A Potential Niche Crop for New Jersey Growers (FS1372)](https://extension.rutgers.edu/fs1372).
[^mu-elderberry]: [University of Missouri Center for Agroforestry — Growing and Marketing Elderberries in Missouri (AF1016)](https://extension.missouri.edu/media/wysiwyg/Extensiondata/Pub/pdf/agguides/agroforestry/af1017.pdf).
[^wvu-elderberry]: [West Virginia University Extension — Elderberry](https://extension.wvu.edu/agriculture/horticulture/elderberry).
[^trees-umn-elderberry]: [UMN UFOR Nursery & Lab — Elderberry (Sambucus canadensis)](https://trees.umn.edu/elderberry-sambucus-canadensis).
