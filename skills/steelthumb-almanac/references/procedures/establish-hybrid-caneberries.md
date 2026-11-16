---
type: Procedure
title: Establish Hybrid Caneberries
description: 'Step-by-step establishment for Boysenberry, Loganberry, Tayberry, and trailing Marionberry: site drainage, Verticillium rotation, soil pH adjustment, vigor-matched spacing, and Year-1 ground bundling.'
status: draft
sources:
- id: osu_ec1303
  title: 'Oregon State University Extension (EC 1303) — Growing Blackberries in Your Home Garden'
  resource: https://extension.oregonstate.edu/catalog/ec-1303-growing-blackberries-your-home-garden
- id: osu_em9180
  title: 'Oregon State University Extension (EM 9180) — Growing Berries on the Oregon Coast: Raspberries and Blackberries'
  resource: https://extension.oregonstate.edu/catalog/em-9180-growing-berries-oregon-coast-raspberries-blackberries
- id: wsu_ch9
  title: 'Washington State University Extension — The Pacific Northwest Gardener''s Handbook: Chapter 9, Berries and Small Fruits'
  resource: https://extension.wsu.edu/pnw-gardeners-handbook/chapter-9-berries-and-small-fruits/
- id: wsu_skagit
  title: 'WSU Skagit County Extension — Caneberry Management and Spacing Chart (082407)'
  resource: https://s3.wp.wsu.edu/uploads/sites/2073/2014/03/082407.pdf
- id: rhs_hybrid_grow
  title: 'Royal Horticultural Society (RHS) — Blackberries and Hybrid Berries: Grow Your Own'
  resource: https://www.rhs.org.uk/fruit/blackberries-and-hybrid-berries/grow-your-own
- id: ucipm_verticillium
  title: 'UC IPM — Verticillium Wilt on Caneberries'
  resource: https://ipm.ucanr.edu/agriculture/caneberries/verticillium-wilt/
- id: ucanr_berry_confusing
  title: 'UC ANR Under the Solano Sun — Berry Confusing'
  resource: https://ucanr.edu/blog/under-solano-sun/article/berry-confusing
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/hybrid-caneberries.md
  claims:
  - id: est-hc-ph-drainage
    kind: recommendation
    statement: 'Plant hybrid caneberries in deep, well-drained loam adjusted 6 to 12 months in advance to pH 5.6 to 6.5 (6.0 to 6.5 typical PNW/UK target), forming raised beds 12 to 18 inches high on heavy clay or poorly drained winter ground.'
    quantity:
      property: target-soil-ph
      unit: pH
      min: 5.6
      max: 6.5
    evidence:
    - source_id: osu_ec1303
      relation: supports
      locator: 'Soil pH 5.6-6.5, pre-plant sulfur/lime timing, and raised bed drainage'
    - source_id: osu_em9180
      relation: supports
      locator: 'Coastal Oregon pH 5.5-6.5 and Phytophthora root rot prevention'
    - source_id: rhs_hybrid_grow
      relation: supports
      locator: 'Slightly acidic pH ~6.5 and free drainage requirement'
  - id: est-hc-verticillium-buffer
    kind: recommendation
    statement: 'Avoid planting Verticillium-susceptible trailing caneberries such as Boysenberry on land cropped within the previous 3 to 5 years to tomatoes, potatoes, peppers, eggplant, or strawberries, and eradicate wild Rubus armeniacus thickets nearby.'
    quantity:
      property: verticillium-host-rotation-interval
      unit: yr
      min: 3
      max: 5
    evidence:
    - source_id: ucipm_verticillium
      relation: supports
      locator: 'Boysenberry susceptibility and Solanaceae/strawberry rotation avoidance'
    - source_id: osu_ec1303
      relation: supports
      locator: 'Site rotation and wild blackberry eradication to cut virus/rust pressure'
    - source_id: ucanr_berry_confusing
      relation: supports
      locator: 'Invasive Himalayan blackberry (R. armeniacus) reservoir context'
  - id: est-hc-inrow-spacing
    kind: recommendation
    statement: 'Space trailing hybrid caneberries 4 to 6 ft apart in PNW woven rows (4 ft for Boysenberry, 5 to 6 ft for Marionberry) in rows 8 to 10 ft apart, or 2.4 to 3 m (8 to 10 ft) along single-plane UK garden fans.'
    quantity:
      property: in-row-plant-spacing
      unit: ft
      min: 4
      max: 6
    applicability:
      conditions: 'Pacific Northwest loop-woven two-wire trellises; UK RHS horizontal fan walls use wider 8 to 10 ft (2.4 to 3 m) in-row spacing'
    evidence:
    - source_id: wsu_skagit
      relation: supports
      locator: 'Boysenberry 4 ft and Marionberry 5 to 6 ft in-row chart'
    - source_id: osu_ec1303
      relation: supports
      locator: '4 to 6 ft trailing spacing with 8 to 10 ft between rows'
    - source_id: rhs_hybrid_grow
      relation: qualifies
      locator: '2.4 to 3 m spacing for vigorous Loganberry/Tayberry/Marion fans (1.5 to 1.8 m compact)'
  - id: est-hc-planting-heading
    kind: recommendation
    statement: 'Plant dormant crowns in late winter to early spring with buds positioned ~1 inch beneath settled soil, cut existing cane stubs back to 6 to 12 inches, mulch shallowly without burying emerging buds, and bundle Year-1 trailing primocanes along the row floor.'
    quantity:
      property: planting-cane-stub-length
      unit: in
      min: 6
      max: 12
    evidence:
    - source_id: osu_ec1303
      relation: supports
      locator: 'Crown bud depth, stub heading, bark mulch band, and Year-1 floor care'
    - source_id: wsu_ch9
      relation: supports
      locator: 'Dormant planting depth and trailing primocane floor bundling'
    - source_id: rhs_hybrid_grow
      relation: supports
      locator: 'Avoid heavy mulch directly over emerging crown buds; post-plant cane shortening'
---

# Establish Hybrid Caneberries

Procedure for establishing perennial stands of Boysenberry, Loganberry, Tayberry, and trailing Marionberry linked to the [hybrid caneberries crop profile](../crops/hybrid-caneberries.md).

## 1. Site Selection, Wind Shelter & *Verticillium* Check

1. Choose a site receiving `6–8+ hours` of full sun with good air drainage and shelter from severe summer winds that snap fragile trailing primocanes before lignification[^osu_em9180][^rhs_hybrid_grow]. Where hot dry afternoon sun scorches fruit, `RHS` notes light afternoon shade is tolerated, though yield and sugar decline in dense shade[^rhs_hybrid_grow].
2. <a id="est-hc-verticillium-buffer"></a>Inspect cropping history: avoid ground planted within the last **`3–5 years`** to tomatoes, potatoes, peppers, eggplant, or strawberries because **Boysenberry** and related trailing *Rubus* selections suffer severe **Verticillium wilt** (`Verticillium dahliae`)[^ucipm_verticillium][^osu_ec1303]. Remove invasive wild blackberries (*Rubus armeniacus*) within several hundred feet to eliminate local orange rust, cane rust, virus, and spotted wing drosophila reservoirs[^osu_ec1303][^ucanr_berry_confusing].
3. Test drainage in winter: standing water for even a few days invites **Phytophthora root rot**[^osu_em9180][^osu_ec1303].

## 2. Soil pH Adjustment & Bed Preparation

<a id="est-hc-ph-drainage"></a>Sample soil `6–12 months` before planting and incorporate elemental sulfur or dolomitic/agricultural lime based on test results to target **`pH 5.6–6.5`** (`5.5–6.5` coastal Oregon; `6.0–6.5` Washington and UK baseline)[^osu_ec1303][^osu_em9180][^wsu_ch9][^rhs_hybrid_grow]. On clay or winter-wet sites, shape raised beds `12–18 inches` high and `~3 feet` wide enriched with well-rotted compost before setting trellis posts[^osu_ec1303]. Install durable **trellis end posts and line posts** (`6–7 ft` tall above ground) *prior* to planting so root zones are not disturbed later[^osu_ec1303][^wsu_ch9].

## 3. Cultivar Selection & Spacing

<a id="est-hc-inrow-spacing"></a>Buy **certified virus-indexed nursery stock**—never dig wild suckers or neighbor plants—and match spacing to vigor and training layout:

- **PNW woven two-wire rows (`OSU` / `WSU`):** **`4 ft`** apart for `'Boysenberry'` (`WSU Skagit`) and **`5–6 ft`** apart for vigorous `'Marion'` and `'Loganberry'`, in rows spaced **`8–10 ft`** apart[^wsu_skagit][^osu_ec1303][^wsu_ch9].
- **UK fan-trained walls (`RHS`):** **`2.4–3 m` (`8–10 ft`)** between vigorous Loganberry, Tayberry, or Marionberry plants along fences/wires (`1.5–1.8 m` for compact selections), with `1.8–2 m` (`6 ft`) row aisles[^rhs_hybrid_grow].
- Check cultivar spine status before planting near walkways: standard `'Tayberry'` and `'Marion'` carry heavy sharp prickles, while thornless `'Buckingham Tayberry'` and `'LY 654'` thornless Loganberry handle more safely in small yards[^rhs_hybrid_grow][^wsu_skagit].

## 4. Dormant Planting & Year-1 Care

1. <a id="est-hc-planting-heading"></a>Plant bare-root stock in **late winter to early spring** as soon as soil is workable (`no wet puddling`); dig wide shallow holes, spread roots horizontally, and cover so dormant crown buds sit roughly **`1 inch`** below settled soil grade (`deep burial delays emergence`)[^osu_ec1303][^wsu_ch9].
2. Trim damaged roots and shorten existing cane handles to **`6–12 inches`** above ground to mark row positions and limit first-year bloom stress[^osu_ec1303][^rhs_hybrid_grow].
3. Water deeply to settle soil, apply drip lines (avoiding overhead sprinklers once fruiting begins), and supply **`1–1.5 inches` water weekly** through dry Establishment Year summers[^osu_ec1303][^osu_em9180].
4. Apply a **`2–3 inch`** wood-chip, bark, or compost mulch strip down the row to conserve moisture and suppress weeds, **keeping heavy mulch pulled slightly clear of emerging crown buds** so shoots do not rot or stall[^osu_ec1303][^rhs_hybrid_grow].
5. Side-dress light starter nitrogen only after active shoot growth begins (`OSU EC 1303` warns against burning bare roots at planting)[^osu_ec1303]. **Never tip or mow back emerging Year-1 primocanes:** pin or bundle all trailing canes neatly along the ground directly under the row until fall/late-winter trellis tying[^osu_ec1303][^wsu_ch9].

[^osu_ec1303]: [Oregon State University Extension (EC 1303) — Growing Blackberries in Your Home Garden](https://extension.oregonstate.edu/catalog/ec-1303-growing-blackberries-your-home-garden).
[^osu_em9180]: [Oregon State University Extension (EM 9180) — Growing Berries on the Oregon Coast: Raspberries and Blackberries](https://extension.oregonstate.edu/catalog/em-9180-growing-berries-oregon-coast-raspberries-blackberries).
[^wsu_ch9]: [Washington State University Extension — The Pacific Northwest Gardener's Handbook: Chapter 9, Berries and Small Fruits](https://extension.wsu.edu/pnw-gardeners-handbook/chapter-9-berries-and-small-fruits/).
[^wsu_skagit]: [WSU Skagit County Extension — Caneberry Management and Spacing Chart (082407)](https://s3.wp.wsu.edu/uploads/sites/2073/2014/03/082407.pdf).
[^rhs_hybrid_grow]: [Royal Horticultural Society (RHS) — Blackberries and Hybrid Berries: Grow Your Own](https://www.rhs.org.uk/fruit/blackberries-and-hybrid-berries/grow-your-own).
[^ucipm_verticillium]: [UC IPM — Verticillium Wilt on Caneberries](https://ipm.ucanr.edu/agriculture/caneberries/verticillium-wilt/).
[^ucanr_berry_confusing]: [UC ANR Under the Solano Sun — Berry Confusing](https://ucanr.edu/blog/under-solano-sun/article/berry-confusing).
