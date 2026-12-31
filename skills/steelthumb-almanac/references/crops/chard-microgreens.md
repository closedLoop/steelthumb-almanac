---
type: Crop
title: Chard Microgreens (Beta vulgaris Cicla / Flavescens Group — Microgreen Stage)
description: Indoor and greenhouse production hub for rainbow, Bright Lights, and ruby Swiss chard microgreens
  grown from multigerm Beta vulgaris seed clusters through first true-leaf harvest.
status: draft
sources:
- id: grin_beta_vulgaris
  title: 'GRIN-Global Taxonomy: Beta vulgaris L. subsp. vulgaris'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7057
- id: johnny_bright_lights
  title: Bright Lights — Swiss Chard Seed (703D) | Johnny's Selected Seeds
  resource: https://www.johnnyseeds.com/vegetables/swiss-chard/bright-lights-swiss-chard-seed-703D.html
- id: johnny_rainbow_sprinkles
  title: Rainbow Sprinkles Mix — Organic Beet & Chard Microgreen Seeds (4106MG)
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-mixes/chard-and-beet-rainbow-sprinkles-mix-organic-microgreen-seed-4106MG.html
- id: johnny_yield_trial
  title: 'Johnny''s Micro Greens Yield Trial: Comparison Chart for 29 Popular Varieties'
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
- id: psu_growing_microgreens
  title: Growing Microgreens — Penn State Extension
  resource: https://extension.psu.edu/growing-microgreens
- id: umd_microgreens
  title: Growing Microgreens and Baby Greens Indoors — University of Maryland Extension
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
- id: ufl_microgreens
  title: Microgreens — UF/IFAS Gardening Solutions
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/
- id: murphy_2006_thesis
  title: 'Greenhouse Production of Microgreens: Growth Media, Fertilization and Seed Treatments (UDel
    MS Thesis)'
  resource: https://udspace.udel.edu/server/api/core/bitstreams/8fd2e21f-6272-4304-81d8-366616ca9f16/content
- id: udel_cercospora
  title: Cercospora Leaf Spot on Beet and Swiss Chard — UDel Weekly Crop Update
  resource: https://sites.udel.edu/weeklycropupdate/?p=14503
- id: psu_food_safety
  title: Ensuring Food Safety in Microgreens Production — Penn State Extension
  resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
- id: pmc9864543_review
  title: Microgreens—A Comprehensive Review of Bioactive Molecules and Health Benefits
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  identity:
    preferred_common_name: Chard Microgreens
    scientific_name: Beta vulgaris L. subsp. vulgaris
    cultivar_group: Leaf Beet / Swiss Chard (Cicla & Flavescens Groups, microgreen stage)
  claims:
  - id: botany-and-stage-separation
    kind: descriptive
    statement: Swiss chard microgreens belong to Beta vulgaris subsp. vulgaris (Leaf Beet / Cicla and
      Swiss Chard / Flavescens cultivar groups in Amaranthaceae) harvested above the media at expanded
      cotyledons through the emerging first true leaf (~12–25 days), strictly separated from root-consumed
      dark-jar sprouts and from mature 55-day bunching Swiss chard crops.
    evidence:
    - source_id: grin_beta_vulgaris
      relation: supports
      locator: Taxon detail uniting Leaf Beet (var. cicla) and Swiss Chard (var. flavescens) under Beta
        vulgaris subsp. vulgaris
    - source_id: johnny_bright_lights
      relation: supports
      locator: Bright Lights 55-day bunching mature crop maturity vs microgreen use
    - source_id: psu_food_safety
      relation: supports
      locator: Food-safety separation between soil/media microgreens and dark sprouts
  - id: multigerm-seed-and-color-stagger
    kind: descriptive
    statement: Swiss chard uses corky multigerm glomerules (typically ~25,700 seeds/lb unrubbed in Rainbow
      Sprinkles mixes up to ~30,400 seeds/lb when decorticated/rubbed as in Bright Lights) with variable
      coat thickness and phenolic inhibitors; multicolor lots naturally show slightly staggered emergence
      and are often held ~12–25 days until bright gold, orange, pink, crimson, and white petiole pigments
      express cleanly.
    quantity:
      property: seed_count_per_pound
      unit: count/lb
      min: 25700
      max: 30400
      basis: unrubbed multicolor mix (25,700/lb) vs decorticated Bright Lights (30,400/lb)
    evidence:
    - source_id: johnny_rainbow_sprinkles
      relation: supports
      locator: 4106MG Rainbow Sprinkles Mix (~25,700 seeds/lb, 16–25 d maturity)
    - source_id: johnny_bright_lights
      relation: supports
      locator: Decorticated (rubbed) Bright Lights seed averaging 30,400 seeds/lb
    - source_id: murphy_2006_thesis
      relation: supports
      locator: Lee et al. (2004) asynchronous emergence in both beet and chard microgreens
  - id: cultivar-trial-yield-contrast
    kind: descriptive
    statement: 'Measured Swiss chard microgreen yields span nearly fourfold with seed rate and light:
      Penn State''s unlit 2-week greenhouse trials averaged 70.6 g (0.16 lb) per 12x20 in flat for Ruby
      Red Chard sown at 10–15 g/tray, whereas Johnny''s 2017 high-density outdoor/tunnel trials averaged
      9.5 oz (~269 g) per 1020 flat for Bright Lights (703DM) sown at 31.5 g/tray and harvested at 16.5
      days.'
    quantity:
      property: fresh_yield_per_1020_tray
      unit: oz/tray
      min: 2.5
      max: 9.5
      basis: PSU unlit Ruby Red (~2.5 oz / 70.6 g at 10–15 g seed) vs Johnny's Bright Lights (9.5 oz at
        31.5 g seed, 16.5 d)
    evidence:
    - source_id: psu_growing_microgreens
      relation: supports
      locator: 'Estimated Yield table: Ruby Red Chard 70.6 g/tray (0.16 lb) at 10–15 g seed over 2 weeks'
    - source_id: johnny_yield_trial
      relation: supports
      locator: Table row 703DM Chard, Bright Lights (31.5 g seed, 9.5 oz yield, 16.5 d avg)
---



Chard microgreens are young shoots of *Beta vulgaris* L. subsp. *vulgaris* (Leaf Beet / Cicla and Swiss Chard / Flavescens selections such as `'Bright Lights'`, `'Ruby Red'`, and multicolor blends like `'Rainbow Sprinkles Mix'`), grown for vibrant yellow, orange, crimson, pink, and white petioles capped by glossy green or bronze leaves. Unlike the multi-harvest 55-day garden vegetable profiled in [Swiss Chard](../crops/swiss-chard.md), microgreen trays finish as a dense single cut within roughly 12–25 days using the bench architecture in [Indoor Microgreen Trays](../systems/indoor-microgreen-trays.md) and food-safety workflow in [Microgreen Water and Handling](../guides/microgreen-water-and-handling.md).

<a id="botany-and-stage-separation"></a>
## Botany and Stage Separation

Within Amaranthaceae, USDA GRIN-Global groups Swiss chard (*var. flavescens*) and leaf beet (*var. cicla*) under the same subspecies as table beet (*Beta vulgaris* subsp. *vulgaris*) [^grin_beta_vulgaris]. Unlike roots-eaten, dark-grown jar sprouts, Swiss chard microgreens require clean substrate and bright light for petiole pigment development and first true leaf expansion; unlike field-grown bunching chard (55+ days, harvested repeatedly by pulling outer stalks), microgreens are harvested once at the soil line [^johnny_bright_lights][^psu_food_safety][^psu_growing_microgreens].

<a id="multigerm-seed-and-color-stagger"></a>
## Seed-Ball Structure & Staggered Color Expression

Swiss chard shares the **corky multigerm seed-ball (glomerule)** fruit structure of beet, typically running `~25,700 seeds/lb` raw in multicolor mixes (`4106MG`) up to `~30,400 seeds/lb` when mechanically **decorticated (rubbed)** as in `'Bright Lights'` (`703D`) [^johnny_rainbow_sprinkles][^johnny_bright_lights]. Two biological consequences shape tray management:
- **Staggered emergence and pigment timing:** Multicolor Swiss chard blends blend distinct yellow, red, pink, and white color lines whose germination speed can stagger slightly; waiting until the `12–25 day` first-true-leaf window (`16.5 d` average in Johnny's `'Bright Lights'` yield trial) allows slow-emerging pastel lines to catch up and express saturated stem color [^johnny_yield_trial][^murphy_2006_thesis].
- **Retained coats:** Use the [covered-sowing task](../procedures/establish-chard-microgreens.md#cover-burial-and-weighted-cap); the cause of retention and any benefit of weight need separate evidence.

<a id="burial-and-weight-hull-shedding"></a>
<a id="cultivar-trial-yield-contrast"></a>
## Quick Reference

| Attribute | Microgreen Guidance |
| :--- | :--- |
| **Material** | [Untreated seed and clean materials](../procedures/establish-chard-microgreens.md#seed-preparation-rubbed-vs-raw). |
| **Site / Substrate / pH** | [Home tray substrate](../procedures/establish-chard-microgreens.md#seeding-rate-low-vs-high-density) and [indoor care](../procedures/establish-chard-microgreens.md#stagger-management-and-bottom-irrigation). |
| **Planting / Spacing / Propagules** | [Selected presoak](../procedures/establish-chard-microgreens.md#presoak-and-vermiculite-conditioning), [starting density](../procedures/establish-chard-microgreens.md#seeding-rate-low-vs-high-density) and [covered sowing](../procedures/establish-chard-microgreens.md#cover-burial-and-weighted-cap). |
| **Care / Sanitation** | Follow the [short-cycle home care task](../procedures/establish-chard-microgreens.md#stagger-management-and-bottom-irrigation); inert substrates and longer cycles need separate nutrient guidance. |
| **Diagnostics / Investigate** | Use [seedling-failure checks](../guides/microgreen-seedling-failure.md) and [suspect-crop response](../guides/microgreen-water-and-handling.md#mold-disposition). Crop-specific diagnostic assertions remain under review. |
| **Harvest & Postharvest / Preparation** | Cut **one-cut** cleanly above media line with sharp sanitized scissors once first true leaves appear (`~12–16 d` fast warm trays up to `16.5–25 d` full multicolor runs; `9.5 oz` trial avg on `'Bright Lights'` at `31.5 g` seed vs `70.6 g` unlit PSU `'Ruby Red'` at `10–15 g` seed) [^johnny_yield_trial][^psu_growing_microgreens]. Pack dry/unwashed commercially and chill dark at `41 °F (5 °C)` for `10–14 d` shelf life; home consumers wash with running potable water immediately prior to eating raw [^psu_growing_microgreens][^umd_microgreens]. |
| **Safety / Nutrition / Lookalikes** | 17-day Swiss chard microgreens provide chlorophylls (`0.771 mg/g`), phenolics (`164 µg/g`), anthocyanins (`11.78 µg/g`), and carotenoids (`PMC9864543` Table 2) [^pmc9864543_review]. Carry the conservative **high-oxalate Amaranthaceae** and **nitrate accumulation** awareness from [Swiss Chard](../crops/swiss-chard.md): medical kidney-stone patients should clarify portion limits while cultivar-level microgreen oxalate datasets remain limited. Do not confuse `'Ruby Red'` chard (broad slightly cupped green/bronze cotyledons on glossy crimson stems) with slender brassica microgreens or beet microgreens lacking distinct petiole color blends. |
| **Sources / Gaps** | Home establishment has a scoped route. Identity, seed-processing effects, yield comparisons, harvest/storage and composition remain under review; see [sources](../sources/chard-microgreens-research.md). |

<a id="cercospora-and-cold-storage"></a>
## Workflow Navigation

- **Establishment & Cultural Protocol:** [Establish Chard Microgreens](../procedures/establish-chard-microgreens.md)
- **Diagnostics, Harvest, Postharvest & Culinary Safety:** [Harvest Chard Microgreens](../procedures/harvest-chard-microgreens.md)
- **Related Bundle Standards:** [Indoor Microgreen Trays](../systems/indoor-microgreen-trays.md), [Microgreen Water and Handling](../guides/microgreen-water-and-handling.md), and mature-stage field reference [Swiss Chard](../crops/swiss-chard.md)

[^grin_beta_vulgaris]: [GRIN-Global: Beta vulgaris L. subsp. vulgaris](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7057)
[^johnny_bright_lights]: [Johnny's Selected Seeds: Bright Lights Swiss Chard Seed (703D)](https://www.johnnyseeds.com/vegetables/swiss-chard/bright-lights-swiss-chard-seed-703D.html)
[^johnny_rainbow_sprinkles]: [Johnny's Selected Seeds: Rainbow Sprinkles Mix Organic Beet & Chard Microgreen Seeds (4106MG)](https://www.johnnyseeds.com/vegetables/microgreens/microgreen-mixes/chard-and-beet-rainbow-sprinkles-mix-organic-microgreen-seed-4106MG.html)
[^johnny_yield_trial]: [Johnny's Selected Seeds: Micro Greens Yield Trial Comparison Chart](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf)
[^psu_growing_microgreens]: [Penn State Extension: Growing Microgreens](https://extension.psu.edu/growing-microgreens)
[^umd_microgreens]: [UMD Extension: Growing Microgreens and Baby Greens Indoors](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors)
[^ufl_microgreens]: [UF/IFAS Gardening Solutions: Microgreens](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/)
[^murphy_2006_thesis]: [Murphy (2006): Greenhouse Production of Microgreens (UDel MS Thesis)](https://udspace.udel.edu/server/api/core/bitstreams/8fd2e21f-6272-4304-81d8-366616ca9f16/content)
[^udel_cercospora]: [UDel/Rutgers Weekly Crop Update: Cercospora Leaf Spot on Beet and Swiss Chard](https://sites.udel.edu/weeklycropupdate/?p=14503)
[^psu_food_safety]: [Penn State Extension: Ensuring Food Safety in Microgreens Production](https://extension.psu.edu/ensuring-food-safety-in-microgreens-production)
[^pmc9864543_review]: [Bhaswant et al. (2023): Microgreens Bioactive Molecules Review (PMC9864543)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/)
