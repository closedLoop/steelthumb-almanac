---
type: Procedure
title: Prune and Train Hybrid Caneberries
description: 'Biennial cane training and pruning for trailing hybrid caneberries: multi-wire heights, fan or row-floor primocane separation, weave-looping, late-winter cold timing, and post-harvest floricane removal.'
status: draft
sources:
- id: osu_ec1303
  title: 'Oregon State University Extension (EC 1303) — Growing Blackberries in Your Home Garden'
  resource: https://extension.oregonstate.edu/catalog/ec-1303-growing-blackberries-your-home-garden
- id: wsu_ch9
  title: 'Washington State University Extension — The Pacific Northwest Gardener''s Handbook: Chapter 9, Berries and Small Fruits'
  resource: https://extension.wsu.edu/pnw-gardeners-handbook/chapter-9-berries-and-small-fruits/
- id: wsu_skagit
  title: 'WSU Skagit County Extension — Caneberry Management and Spacing Chart (082407)'
  resource: https://s3.wp.wsu.edu/uploads/sites/2073/2014/03/082407.pdf
- id: rhs_hybrid_grow
  title: 'Royal Horticultural Society (RHS) — Blackberries and Hybrid Berries: Grow Your Own'
  resource: https://www.rhs.org.uk/fruit/blackberries-and-hybrid-berries/grow-your-own
- id: rhs_hybrid_prune
  title: 'Royal Horticultural Society (RHS) — Blackberries and Hybrid Berries: Pruning and Training'
  resource: https://www.rhs.org.uk/fruit/blackberries-and-hybrid-berries/pruning-training
- id: ask_ext_trailing
  title: 'eXtension / Ask Extension FAQ (#439387) — Primocane Management on Trailing Loganberry, Marionberry, and Boysenberry'
  resource: https://ask.extension.org/kb/faq.php?id=439387
- id: csu_blackberry
  title: 'Colorado State University Extension (GardenNotes #762) — Growing Blackberries in Colorado Gardens'
  resource: https://extension.colostate.edu/resource/growing-blackberries-in-colorado-gardens/
- id: cornell_swd
  title: 'Cornell Fruit Resources — Pruning Caneberries to Minimize SWD Habitat'
  resource: https://blogs.cornell.edu/swd1/2017/06/27/pruning-caneberries-to-minimize-swd-habitat-within-the-planting/
- id: ucipm_cane_rust
  title: 'UC IPM — Cane and Leaf Rust on Caneberries'
  resource: https://ipm.ucanr.edu/agriculture/caneberries/cane-and-leaf-rust/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/hybrid-caneberries.md
  claims:
  - id: pt-hc-never-summer-tip
    kind: recommendation
    statement: 'Do not summer-tip or pinch actively growing primocanes on trailing hybrid caneberries or Marionberry; summer topping is reserved for erect and semi-erect blackberries.'
    evidence:
    - source_id: ask_ext_trailing
      relation: supports
      locator: 'Explicit warning against summer-pruning primocanes on Marion, Boysen, and Logan'
    - source_id: osu_ec1303
      relation: supports
      locator: 'Trailing primocanes remain un-tipped and bundle along row floor during growth'
  - id: pt-hc-wire-heights
    kind: descriptive
    statement: 'Pacific Northwest two-wire trellises position wires around 3.5 to 4.5 ft and 5 to 6 ft (WSU 42 and 60 in; OSU 4.5 and 6 ft), whereas UK fan walls string 3 to 5 horizontal wires spaced 30 to 45 cm apart starting 45 cm above ground.'
    quantity:
      property: top-trellis-wire-height
      unit: ft
      min: 5
      max: 6
    applicability:
      conditions: 'PNW two-wire trailing blackberry and hybrid berry trellis'
    evidence:
    - source_id: osu_ec1303
      relation: supports
      locator: '4.5 and 6 ft two-wire trailing trellis specification'
    - source_id: wsu_ch9
      relation: supports
      locator: '42 inch and 60 inch wire heights'
    - source_id: wsu_skagit
      relation: supports
      locator: '3.5 and 5 ft two-wire schedule'
    - source_id: rhs_hybrid_prune
      relation: qualifies
      locator: 'Horizontal wires 30 cm apart from 45 cm height for fan training'
    - source_id: rhs_hybrid_grow
      relation: qualifies
      locator: '45 cm tier intervals up to 1.8 m wall/post trellis'
  - id: pt-hc-retain-cane-count
    kind: recommendation
    statement: 'Select and train 8 to 12 sturdy pencil-thick or thicker overwintered canes per healthy mature crown, cutting weak spindly shoots flush to the base to preserve light penetration and dry foliage.'
    quantity:
      property: retained-floricanes-per-crown
      unit: count
      min: 8
      max: 12
    evidence:
    - source_id: osu_ec1303
      relation: supports
      locator: 'Retain 8 to 12 vigorous canes per trailing crown and thin weak growth'
    - source_id: cornell_swd
      relation: supports
      locator: 'Open cane spacing cuts shaded humidity favored by Spotted Wing Drosophila'
  - id: pt-hc-training-timing-split
    kind: recommendation
    statement: 'Separate new primocanes from fruiting floricanes using a central fan bundle or floor-row bundling; lift and weave canes onto wires in August–September in mild maritime zones, or wait until late February in cold zones (<13 F) while keeping canes ground-mulched over winter.'
    evidence:
    - source_id: osu_ec1303
      relation: supports
      locator: 'August-September PNW mild-zone training versus February cold-zone delay'
    - source_id: wsu_ch9
      relation: supports
      locator: 'Row-floor overwintering below ~10-13 F versus late-summer weaving'
    - source_id: rhs_hybrid_prune
      relation: supports
      locator: 'Open-center and alternate-side fan tying to avoid crushing primocanes'
  - id: pt-hc-postharvest-removal
    kind: recommendation
    statement: 'Cut spent floricanes flush to soil level right after harvest to remove cane-rust and mite inoculum unless cold-stressed inland plants require late-season foliage carbohydrate translocation until senescence.'
    evidence:
    - source_id: osu_ec1303
      relation: supports
      locator: 'Immediate post-harvest floricane removal and sanitation'
    - source_id: rhs_hybrid_prune
      relation: supports
      locator: 'Cut fruiting canes down to base immediately after picking finishes'
    - source_id: ucipm_cane_rust
      relation: supports
      locator: 'Prompt floricane removal cuts Kuehneola rust spore carryover'
    - source_id: csu_blackberry
      relation: qualifies
      locator: 'Allow carbohydrate translocation until cane senescence/dormancy in cold inland sites if disease-free'
---

# Prune and Train Hybrid Caneberries

Trailing biennial pruning and wire-training procedures linked to the [hybrid caneberries crop profile](../crops/hybrid-caneberries.md). Compare with [prune and train blackberry](./prune-and-train-blackberry.md) before touching pruners: trailing hybrids follow a completely opposite summer primocane rule from erect and semi-erect cultivars.

## 1. The Rule of No Summer Tipping

<a id="pt-hc-never-summer-tip"></a>**Do NOT summer-tip growing primocanes** on Boysenberry, Loganberry, Tayberry, or Marionberry[^ask_ext_trailing][^osu_ec1303]. Unlike erect blackberries that rely on June soft tipping to form compact self-supporting lateral hedges, trailing canes grow long (`10–20 ft`) unbranched vines best left intact during summer so they weave or fan cleanly across multi-wire supports the next fruiting season[^osu_ec1303][^wsu_ch9][^rhs_hybrid_prune].

## 2. Trellis Wire Geometry

<a id="pt-hc-wire-heights"></a>Install taut `9–12 gauge` galvanized wires before Year-2 spring training, matching the layout to your climate and garden space:

- **Pacific Northwest 2-wire loop trellis (`OSU` / `WSU`):** string a lower wire at **`3.5–4.5 ft`** (`42–54 in`) and an upper wire at **`5–6 ft`** (`60–72 in`) between stout posts spaced `20–25 ft` apart[^osu_ec1303][^wsu_ch9][^wsu_skagit].
- **UK / small-garden 4–5-wire fan wall (`RHS`):** place horizontal wires starting **`45 cm` (`18 in`)** above soil and rising at **`30–45 cm` (`12–18 in`)** intervals up to `1.8–2.1 m` (`6–7 ft`) along fences or freestanding post lines[^rhs_hybrid_prune][^rhs_hybrid_grow].

## 3. Keeping Primocanes & Floricanes Separate

Mixing current-year fruiting floricanes with emerging green primocanes traps shade, multiplies *Botrytis*, rust, and spotted wing drosophila humidity, and invites accidental cutting of next year's crop[^cornell_swd][^ucipm_cane_rust][^rhs_hybrid_prune]. Use one of two clean separation systems:

- **Fan or Alternate-Side Fan (`RHS`, small plots):** tie overwintered fruiting floricanes outward in a flat open fan (`10–15 cm` between canes, tipping stray tips cleanly past the neighbor's center) while tying newly rising green primocanes **upright in a central V-bundle** or sweeping all floricanes to the left wing and all primocanes to the right wing[^rhs_hybrid_prune].
- **Row-Floor Bundling (`OSU`, `WSU`):** leave all newly emerging green primocanes trailing **directly along the weed-free mulch strip under the trellis** (pinned lightly with wire hoops or stakes out of mower/foot aisles), completely below elevated fruiting canes[^osu_ec1303][^wsu_ch9].

## 4. Cane Selection, Tying Timing & Weaving

1. <a id="pt-hc-retain-cane-count"></a>**Select `8–12` strongest canes per mature crown** (`OSU EC 1303`); remove slender `< pencil-thick`, damaged, winter-blackened, or excessively tangled shoots flush to the crown[^osu_ec1303][^cornell_swd].
2. <a id="pt-hc-training-timing-split"></a>**Match tying month to winter cold risk:**
   - **Mild maritime winters (PNW west of Cascades / UK / coastal CA):** untie and remove spent floricanes right after harvest (`August–September`), lift selected healthy primocanes immediately onto wires, and spread/weave so canes dry and harden cleanly before fall rains[^osu_ec1303][^wsu_ch9][^rhs_hybrid_prune].
   - **Cold inland winters (`<10–13 °F` hazard):** keep Year-1 primocanes tucked safely on the row floor beneath clean straw/row cover over winter, and **wait until late February to early March** (just before bud break, after lethal freeze risk recedes) to prune away winter-killed tips and weave live canes onto wires[^osu_ec1303][^wsu_ch9][^csu_blackberry].
3. **Spiral/loop cleanly without kinking:** divide the `8–12` retained canes into right and left groups of `4–6` canes (or `2–3` per bundle), sweep across the lower wire, loop up and around the top wire, and tuck back without tight corkscrew twists that choke sap flow or shade overlapping fruiting laterals[^osu_ec1303][^wsu_ch9]. Trim runaway tips back cleanly to the plant boundary (`~6–10 ft` effective length) during dormant tying[^osu_ec1303][^rhs_hybrid_prune].

## 5. Post-Harvest Floricane Removal & Sanitation

<a id="pt-hc-postharvest-removal"></a>Once July–August harvest concludes, **cut all spent two-year floricanes right at ground level** (`never leave ugly high stubs`), haul prunings off the planting (`burning, landfilling, or deep composting away from canes` where permissible), and untangle ties carefully without snapping next year's supple green canes[^osu_ec1303][^rhs_hybrid_prune][^ucipm_cane_rust]. Removing spent canes promptly sharply lowers overwintering **cane and leaf rust** (*Kuehneola uredinis*) and **redberry mite** bud pressure[^ucipm_cane_rust][^rhs_hybrid_prune]. **Cold-stress qualification:** in marginal cold-winter inland sites *free of cane rust and mites*, Colorado State Extension notes allowing healthy floricane foliage to complete late-summer carbohydrate translocation into roots until natural senescence/dormancy before removal[^csu_blackberry].

[^osu_ec1303]: [Oregon State University Extension (EC 1303) — Growing Blackberries in Your Home Garden](https://extension.oregonstate.edu/catalog/ec-1303-growing-blackberries-your-home-garden).
[^wsu_ch9]: [Washington State University Extension — The Pacific Northwest Gardener's Handbook: Chapter 9, Berries and Small Fruits](https://extension.wsu.edu/pnw-gardeners-handbook/chapter-9-berries-and-small-fruits/).
[^wsu_skagit]: [WSU Skagit County Extension — Caneberry Management and Spacing Chart (082407)](https://s3.wp.wsu.edu/uploads/sites/2073/2014/03/082407.pdf).
[^rhs_hybrid_grow]: [Royal Horticultural Society (RHS) — Blackberries and Hybrid Berries: Grow Your Own](https://www.rhs.org.uk/fruit/blackberries-and-hybrid-berries/grow-your-own).
[^rhs_hybrid_prune]: [Royal Horticultural Society (RHS) — Blackberries and Hybrid Berries: Pruning and Training](https://www.rhs.org.uk/fruit/blackberries-and-hybrid-berries/pruning-training).
[^ask_ext_trailing]: [eXtension / Ask Extension FAQ (#439387) — Primocane Management on Trailing Loganberry, Marionberry, and Boysenberry](https://ask.extension.org/kb/faq.php?id=439387).
[^csu_blackberry]: [Colorado State University Extension (GardenNotes #762) — Growing Blackberries in Colorado Gardens](https://extension.colostate.edu/resource/growing-blackberries-in-colorado-gardens/).
[^cornell_swd]: [Cornell Fruit Resources — Pruning Caneberries to Minimize SWD Habitat](https://blogs.cornell.edu/swd1/2017/06/27/pruning-caneberries-to-minimize-swd-habitat-within-the-planting/).
[^ucipm_cane_rust]: [UC IPM — Cane and Leaf Rust on Caneberries](https://ipm.ucanr.edu/agriculture/caneberries/cane-and-leaf-rust/).
