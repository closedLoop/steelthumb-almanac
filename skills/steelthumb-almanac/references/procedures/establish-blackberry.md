---
type: Procedure
title: 'Establish Blackberry'
description: 'Select well-drained, Verticillium-clean sites (pH 5.6-6.5), isolate from raspberries and wild brambles, space by erect, semi-erect, or trailing habit, and build matching trellis support.'
status: draft
sources:
- id: osu_ec1303
  title: 'Oregon State University Extension (EC 1303) — Growing Blackberries in Your Home Garden'
  resource: https://extension.oregonstate.edu/catalog/ec-1303-growing-blackberries-your-home-garden
- id: uky_ho15
  title: 'University of Kentucky Extension (HO-15) — Growing Blackberries & Raspberries in Kentucky'
  resource: https://publications.mgcafe.uky.edu/files/ho15.pdf
- id: csu_blackberry
  title: 'Colorado State University Extension (GardenNotes #762) — Growing Blackberries in Colorado Gardens'
  resource: https://extension.colostate.edu/resource/growing-blackberries-in-colorado-gardens/
- id: wsu_ch9
  title: 'Washington State University Extension — The Pacific Northwest Gardener''s Handbook: Chapter 9, Berries and Small Fruits'
  resource: https://extension.wsu.edu/pnw-gardeners-handbook/chapter-9-berries-and-small-fruits/
- id: ncsu_pruning
  title: 'NC State Extension (AG-990) — Blackberry Pruning: A Practical Guide'
  resource: https://eit-wagpress-prod.s3.amazonaws.com/media/documents/blackberry-pruning-a-practical-guide.pdf
- id: isu_grow
  title: 'Iowa State University Extension — Growing Blackberries in the Home Garden'
  resource: https://yardandgarden.extension.iastate.edu/how-to/growing-blackberries-home-garden
- id: ucipm_verticillium
  title: 'UC IPM — Verticillium Wilt on Caneberries'
  resource: https://ipm.ucanr.edu/agriculture/caneberries/verticillium-wilt/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/blackberry.md
  claims:
  - id: establish-blackberry-verticillium-rotation
    kind: recommendation
    statement: 'Wait at least 3 to 4 years after growing tomatoes, potatoes, peppers, eggplants, tobacco, strawberries, or other brambles before planting blackberries, and isolate plots from raspberries and wild brambles to reduce Verticillium and viral spread.'
    quantity:
      property: crop_rotation_interval
      min: 3
      max: 4
      unit: yr
      basis: 'Avoidance window after Verticillium-susceptible crops'
    evidence:
    - source_id: uky_ho15
      relation: supports
      locator: 'Site Selection and Preparation'
    - source_id: csu_blackberry
      relation: supports
      locator: 'Planting and Care — separation from raspberries'
    - source_id: ucipm_verticillium
      relation: supports
      locator: 'Cultural control and crop rotation'
  - id: establish-blackberry-trellis-geometry
    kind: recommendation
    statement: 'Match trellis design to growth habit: use a 2-wire vertical trellis (wires around 42-54 in and 60-72 in) for trailing types, a T-trellis for erect hedgerows, and a 2-crossarm Double-T trellis (3-ft lower and 4-ft upper crossarms on 6-ft posts) for semi-erect blackberries.'
    quantity:
      property: trellis_top_wire_height
      min: 5
      max: 6
      unit: ft
      basis: 'Upper wire height for trailing and semi-erect blackberry trellises'
    evidence:
    - source_id: osu_ec1303
      relation: supports
      locator: 'Trellising systems by blackberry type'
    - source_id: csu_blackberry
      relation: supports
      locator: 'Trellising and Pruning — Double T and 2-wire geometry'
    - source_id: wsu_ch9
      relation: supports
      locator: 'Blackberries — Trellising and Training'
  - id: establish-blackberry-first-year-care
    kind: recommendation
    statement: 'Tie first-year tissue-culture or bare-root shoots off the ground to prevent soil or herbicide injury without summer-tipping first-year plants, and cut weak canes under 3 ft back to 3 in during dormancy to promote vigorous second-season growth.'
    evidence:
    - source_id: ncsu_pruning
      relation: supports
      locator: 'Additional Notes — first-year plantings'
    - source_id: osu_ec1303
      relation: supports
      locator: 'Planting, mulching, and container sizing'
---

Applies to [Blackberry](../crops/blackberry.md).

## 1. Site, Soil Prep, and Rotation

- <a id="establish-blackberry-verticillium-rotation"></a>**Pre-plant disease screen**: Test soil 6–12 months ahead and select a sunny site with free winter drainage and `pH 5.6–6.5`.[^osu_ec1303] Do **not** plant where tomatoes, potatoes, peppers, eggplants, tobacco, strawberries, or other brambles grew in the previous **3 to 4 years** because *Verticillium dahliae* persists in soil and kills susceptible canes.[^uky_ho15][^ucipm_verticillium]
- **Drainage and organic matter**: Blackberries tolerate heavier loam/clay soils better than red raspberries, yet winter waterlogging triggers *Phytophthora* root rot — build **9 to 12 in raised beds** or install drainage tile on heavy or slow-draining ground.[^uky_ho15][^osu_ec1303] Incorporate preplant compost or cover crops (OSU recommends targeting high soil organic matter; CSU targets up to 5%) and eradicate rhizomatous perennial weeds first.[^csu_blackberry][^uky_ho15]
- **Isolation**: Keep cultivated blackberries away from wild *Rubus* thickets (source of orange rust and viruses) and avoid planting immediately next to raspberries to curb aphid- and pollen-vectored viruses.[^csu_blackberry][^isu_grow]

## 2. Certified Stock, Spacing, and Container Limits

- **Stock**: Always start with **certified virus-indexed bare-root plants or tissue-culture plugs** rather than sucker divisions dug from old patches.[^uky_ho15][^wsu_ch9] Wait until soil can be worked in early spring (March–April in colder zones; mild maritime zones can plant late winter Jan–March).[^uky_ho15][^wsu_ch9]
- **In-row and row spacing by habit**:
  - **Erect** (floricane- and primocane-fruiting; root-suckering): plant `2 to 3 ft` apart in rows `8 to 12 ft` apart; maintain future root suckers inside a strict **12 in hedgerow width**.[^osu_ec1303][^wsu_ch9][^csu_blackberry]
  - **Trailing** (crown-only, vigorous): plant `3 to 6 ft` apart in rows `8 to 10 ft` apart (OSU: `4–6 ft`; WSU: `3–5 ft`).[^osu_ec1303][^wsu_ch9]
  - **Semi-erect** (crown-only, heavy-yielding): plant `4 to 6 ft` apart in rows `10 to 12 ft` apart.[^osu_ec1303][^wsu_ch9][^csu_blackberry]
- **Containers**: Compact or trailing patio cultivars need at least a **20 to 30 gal (`2 ft` diameter)** container with drainage holes and pine-bark/compost potting mix; restrict mature potted plants to **no more than 4 primocanes**.[^osu_ec1303]

## 3. Trellis Construction Before Second Season

- <a id="establish-blackberry-trellis-geometry"></a>**Erect types**: Though partly self-supporting once summer-tipped, use a single **T-trellis** or 2-to-4-wire support with posts spaced `25 to 30 ft` apart and high-tensile (12-gauge) wires so heavy summer fruit does not lodge into alleys.[^csu_blackberry][^wsu_ch9]
- **Trailing types**: Set heavy braced end posts with **two horizontal wires** — CSU/OSU place upper wire at `5–6 ft` (e.g., `4.5 ft` lower and `6 ft` top wire at OSU, or `42 in` and `60 in` at WSU).[^osu_ec1303][^wsu_ch9][^csu_blackberry]
- **Semi-erect types**: Build a **Double-T trellis** using `6 ft` posts with a `4 ft` upper crossarm at top wire height and a `3 ft` crossarm about `2 ft` below (or two-wire vertical equivalent) to spread dense vigorous laterals.[^csu_blackberry][^osu_ec1303]

## 4. Year-1 Establishment Care and Irrigation

- <a id="establish-blackberry-first-year-care"></a>**Tie up rather than tipping**: During the planting year, loosely tie emerging green shoots off the ground to keep them clean of soil splash and contact-herbicide drift; **summer tipping is unnecessary in Year 1 on tissue-culture plants**.[^ncsu_pruning]
- **Irrigation & Mulch**: Install **drip irrigation** beneath `2–4 in` of coarse bark/wood-chip or straw mulch (avoid wetting foliage/fruit with sprinklers to curb cane blight and *Botrytis*).[^osu_ec1303][^uky_ho15] Maintain regular moisture through flowering, berry swell, and late-summer bud differentiation; OSU recommends `1–2 in/week` depending on summer heat.[^osu_ec1303]
- **First dormant reset**: During the first dormant winter, head back weak shoots shorter than `3 ft` to `3 in` above the crown to force strong Year-2 canes.[^ncsu_pruning]

[^osu_ec1303]: [Oregon State University Extension (EC 1303) — Growing Blackberries in Your Home Garden](https://extension.oregonstate.edu/catalog/ec-1303-growing-blackberries-your-home-garden)
[^uky_ho15]: [University of Kentucky Extension (HO-15) — Growing Blackberries & Raspberries in Kentucky](https://publications.mgcafe.uky.edu/files/ho15.pdf)
[^csu_blackberry]: [Colorado State University Extension (GardenNotes #762) — Growing Blackberries in Colorado Gardens](https://extension.colostate.edu/resource/growing-blackberries-in-colorado-gardens/)
[^wsu_ch9]: [Washington State University Extension — The Pacific Northwest Gardener's Handbook: Chapter 9, Berries and Small Fruits](https://extension.wsu.edu/pnw-gardeners-handbook/chapter-9-berries-and-small-fruits/)
[^ncsu_pruning]: [NC State Extension (AG-990) — Blackberry Pruning: A Practical Guide](https://eit-wagpress-prod.s3.amazonaws.com/media/documents/blackberry-pruning-a-practical-guide.pdf)
[^isu_grow]: [Iowa State University Extension — Growing Blackberries in the Home Garden](https://yardandgarden.extension.iastate.edu/how-to/growing-blackberries-home-garden)
[^ucipm_verticillium]: [UC IPM — Verticillium Wilt on Caneberries](https://ipm.ucanr.edu/agriculture/caneberries/verticillium-wilt/)
