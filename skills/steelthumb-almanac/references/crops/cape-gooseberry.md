---
type: Crop
title: Cape Gooseberry
status: draft
scientific_name: Physalis peruviana
common_names:
  - Cape gooseberry
  - Goldenberry
  - Golden berry
  - Peruvian groundcherry
  - Poha berry
  - Uchuva
aliases:
  - Physalis peruviana L.
  - Physalis edulis Sims
sources:
  - id: rhs_cape_gooseberry
    title: 'Royal Horticultural Society (RHS): Physalis peruviana'
    resource: https://www.rhs.org.uk/plants/87740/physalis-peruviana-f/details
  - id: rhs_ground_cherry
    title: 'Royal Horticultural Society (RHS): Physalis pubescens var. integrifolia (syn. P. pruinosa)'
    resource: https://www.rhs.org.uk/plants/243619/physalis-pubescens-var-integrifolia-f/details
  - id: nparks_cape_gooseberry
    title: 'NParks Singapore Flora & Fauna Web: Physalis peruviana L.'
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/6/7/6742
  - id: psu_ground_cherries
    title: 'Penn State Extension: Growing Ground Cherries'
    resource: https://extension.psu.edu/growing-ground-cherries
  - id: uaex_cape_gooseberry
    title: 'University of Arkansas Division of Agriculture: Physalis peruviana (Cape Gooseberry / Golden Berry)'
    resource: https://www.uaex.uada.edu/yard-garden/resource-library/plant-week/Physalis-peruviana-Cape-Gooseberry-Golden-Berry-Inca-Berry-01-12-2018.aspx
  - id: morton_1987_cape_gooseberry
    title: 'Morton, J. 1987. Cape Gooseberry (Fruits of Warm Climates, Purdue NewCROP)'
    resource: https://hort.purdue.edu/newcrop/morton/cape_gooseberry.html
  - id: ncsu_physalis_poison
    title: 'NC State Cooperative Extension Plant Toolbox: Physalis (Solanaceae Toxicity)'
    resource: https://plants.ces.ncsu.edu/plants/physalis/
  - id: kasali_2013_physalis
    title: 'Kasali et al. 2013. Toxicological evaluation of Physalis peruviana L. aqueous leaf extract (PMC3793154)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC3793154/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  taxon: Physalis peruviana L. (Solanaceae)
  crops_group: fruit-and-nut
  claims:
    - id: cape-gooseberry-perennial-vs-ground-cherry
      kind: descriptive
      statement: 'Cape gooseberry (Physalis peruviana) is a tall, soft-wooded, velvety Andean herbaceous perennial shrub (0.9 to 1.8 m tall, hardy around USDA Zone 8+ and cropped as a frost-tender annual further north), distinct from low sprawling annual ground cherries (P. pruinosa / P. grisea) and unrelated to woody Ribes gooseberries.'
      quantity:
        property: mature_plant_height
        min: 0.9
        max: 1.8
        unit: m
        basis: sprawling herbaceous bush height (3 to 6 ft / RHS 1-1.5 m)
      evidence:
        - source_id: psu_ground_cherries
          relation: supports
          locator: 'Cape gooseberry vs. ground cherry'
        - source_id: rhs_cape_gooseberry
          relation: supports
          locator: 'Ultimate size'
        - source_id: rhs_ground_cherry
          relation: supports
          locator: 'Taxonomy (P. pruinosa synonym)'
        - source_id: uaex_cape_gooseberry
          relation: supports
          locator: 'Habit and hardiness'
    - id: cape-gooseberry-lean-well-drained-soil
      kind: recommendation
      statement: 'Grow Cape gooseberry in well-drained sandy or gravelly loam of medium-to-poor fertility rather than nitrogen-rich alluvial soils, because excess nitrogen and water stimulate rank foliage while suppressing flowering and fruit color.'
      evidence:
        - source_id: uaex_cape_gooseberry
          relation: supports
          locator: 'Culture and soil fertility'
        - source_id: morton_1987_cape_gooseberry
          relation: supports
          locator: 'Soil'
        - source_id: nparks_cape_gooseberry
          relation: supports
          locator: 'Plant Care'
    - id: cape-gooseberry-papery-tan-husk-maturity
      kind: recommendation
      statement: 'Harvest Cape gooseberry only after the balloon-like calyx turns papery straw-tan and the enclosed 1.5 to 2.5 cm berry turns uniformly shiny golden-orange—never picking green unripe fruit or harvesting rain- or dew-wet husks unless immediately sun-dried.'
      evidence:
        - source_id: morton_1987_cape_gooseberry
          relation: supports
          locator: 'Harvesting / Keeping Quality'
        - source_id: uaex_cape_gooseberry
          relation: supports
          locator: 'Fruit description & harvest'
        - source_id: nparks_cape_gooseberry
          relation: supports
          locator: 'Flowers / Fruit'
    - id: cape-gooseberry-unripe-nightshade-toxicity
      kind: descriptive
      statement: 'Leaves, stems, flowers, papery husks, and unripe green fruits of Physalis peruviana contain toxic solanine and solanidine glycoalkaloids capable of causing severe gastrointestinal and neurological poisoning in humans and livestock mortality; consume only fully golden-ripe de-husked berries.'
      evidence:
        - source_id: ncsu_physalis_poison
          relation: supports
          locator: 'Poison Part / Toxic Principle / Symptoms'
        - source_id: psu_ground_cherries
          relation: supports
          locator: 'Safety warning'
        - source_id: morton_1987_cape_gooseberry
          relation: supports
          locator: 'Toxicity'
        - source_id: kasali_2013_physalis
          relation: supports
          locator: 'Abstract / Acute toxicity'
---

## Overview

Cape gooseberry (*Physalis peruviana* L., syn. *Physalis edulis* Sims, family Solanaceae)—often sold fresh as goldenberry, Inca berry, or *uchuva*—is an Andean subtropical perennial subshrub prized for tart-sweet orange berries enclosed inside a ribbed papery bladder calyx[^rhs_cape_gooseberry][^uaex_cape_gooseberry][^nparks_cape_gooseberry].

<a id="cape-gooseberry-perennial-vs-ground-cherry"></a>Do not confuse Cape gooseberry with two distinct lookalikes in the Almanac:
- **Versus [Ground cherry](../crops/ground-cherry.md) (*Physalis pruinosa* / *P. grisea*, syn. *P. pubescens* var. *integrifolia*):** [Ground cherry](../crops/ground-cherry.md) is a low sprawling annual (exemplified by `'Aunt Molly''s'`) that ripens quickly in `10–11` weeks, sheds husk-wrapped fruit onto the soil, and self-seeds profusely in cool northern gardens[^psu_ground_cherries][^rhs_ground_cherry]. By contrast, *Physalis peruviana* is a **much taller (`0.9–1.8 m` / `3–6 ft`), velvety, soft-wooded herbaceous perennial** hardy to roughly USDA Zone `8+` (`1–1.5 m` wide) with slower-maturing fruit that often needs early starts or warm coastal summers to ripen before fall frost[^psu_ground_cherries][^rhs_cape_gooseberry][^uaex_cape_gooseberry].
- **Versus [Gooseberry](../crops/gooseberry.md) (*Ribes uva-crispa* / *R. hirtellum*):** True gooseberries are hardy temperate prickly woody shrubs in Grossulariaceae, biologically unrelated to nightshade *Physalis* species[^psu_ground_cherries].

## Quick Reference

| Aspect | Summary | Notes |
| --- | --- | --- |
| Material | *Physalis peruviana* L. (Solanaceae); velvety perennial bush (`0.9–1.8 m`); clonal selection `'Golden Berry'` (Long Ashton) & Andean landraces[^rhs_cape_gooseberry][^uaex_cape_gooseberry] | Distinct from short sprawling annual [Ground cherry](../crops/ground-cherry.md) (*P. pruinosa*/*grisea*)[^psu_ground_cherries][^rhs_ground_cherry] |
| Site, Soil & pH | Full sun; frost-tender (killed at `-0.75 C` / `30.5 F` in South African experience; Zone `8+` perennial, north summer annual); **well-drained medium-to-poor sandy/gravelly loam**[^morton_1987_cape_gooseberry][^uaex_cape_gooseberry][^psu_ground_cherries] | Over-rich alluvial soil or excess nitrogen causes leafy rank vines & pale, scanty berries[^morton_1987_cape_gooseberry][^uaex_cape_gooseberry] |
| Planting & Propagules | `5,000–8,000` seeds/oz (`150–300` seeds/berry) or `37.7%`-rooting hormone-treated `1`-yr stem cuttings; **India** `0.45 x 0.9 m` vs **South Africa** `0.6–0.9 m x 1.2–2.4 m`[^morton_1987_cape_gooseberry][^uaex_cape_gooseberry] | Isolate from potatoes/tomatoes and replant every `1–2 yr` as viruses & root rots mount[^morton_1987_cape_gooseberry] |
| Care, Training & Sanitation | Restrain irrigation/nitrogen once established; stake or wire-trellis heavy lax branches in wind; pull Solanaceae weeds; rotate away from potato/tomato/ground cherry[^uaex_cape_gooseberry][^morton_1987_cape_gooseberry] | Pollinated by bees incl. specialist native *Colletes* & *Lasioglossum*[^ncsu_physalis_poison] |
| Diagnostics / Investigate | Lush tall foliage w/ sparse pale fruit -> excess N or heavy damp soil[^morton_1987_cape_gooseberry][^uaex_cape_gooseberry]; curled mottled leaves/stunting -> Solanaceae viruses in 2nd-yr carryovers[^morton_1987_cape_gooseberry]; wilted crowns in flat clay -> wet root rots[^morton_1987_cape_gooseberry][^nparks_cape_gooseberry]; cut stems or tunneled calyx/shoots near potato fields -> cutworms or **potato tuber moth**; leaf stippling/webbing/powdery patches -> red spider mites, flea beetles, whiteflies, or powdery mildew[^morton_1987_cape_gooseberry] | Inspect multi-year perennials carefully and rogue viral stock early |
| Harvest & Postharvest / Prep | Warm-temperate annual crop `~70–80 d` to fruiting onset (longer in cool northern zones); pick **dry** when husk turns papery straw-tan and enclosed `1.5–2.5 cm` berry turns glossy golden-orange; holds **months inside dry intact husks**[^uaex_cape_gooseberry][^morton_1987_cape_gooseberry][^nparks_cape_gooseberry] | Ripe berry skin carries harmless sticky withanolide glycosides—rinse or dehusk just before fresh eating, jam, preserves, or sauces[^uaex_cape_gooseberry] |
| Safety / Toxins / Lookalikes | **HIGH NIGHTSHADE RISK:** Leaves, stems, flowers, bitter husks, and **unripe green fruits** contain **solanine & solanidine glycoalkaloids** (gastrointestinal distress, dilated pupils, cardiorespiratory depression; livestock cattle deaths documented; leaf decoction guinea-pig `LD50 ~ 1,280 mg/kg`)[^ncsu_physalis_poison][^psu_ground_cherries][^morton_1987_cape_gooseberry][^kasali_2013_physalis] | Eat ONLY fully gold/orange ripe berries; discard all green fruit and bitter papery husks[^ncsu_physalis_poison][^morton_1987_cape_gooseberry] |
| Sources & Gaps | `8` verified HTTP-`200` sources (RHS x2, NParks, Penn State, UADA, Purdue Morton, NC State Poison Toolbox, Kasali `PMC3793154`) | Open gaps: standardized `g N-P-K` thresholds separating deficient vs rank-growth soils and field efficacy of mechanical dehusking vs sticky-skin shelf stability |

## Key Management Decisions

- **Keep soil well-drained and intentionally lean:** <a id="cape-gooseberry-lean-well-drained-soil"></a>Contrary to tomatoes or eggplants, *Physalis peruviana* rewards **medium-to-poor, well-drained sandy or gravelly loam**; fertile alluvial soils, heavy manure, and excess water drive tall `1.8 m` rank foliage that fails to set or color berries cleanly[^morton_1987_cape_gooseberry][^uaex_cape_gooseberry].
- **Wait strictly for tan papery husks and golden-orange ripeness:** <a id="cape-gooseberry-papery-tan-husk-maturity"></a>Green lantern husks wrap toxic unripe green fruit. Wait until the five-angled inflated calyx dries to straw-tan paper and the `1.5–2.5 cm` berry inside turns uniform shiny golden-orange[^morton_1987_cape_gooseberry][^uaex_cape_gooseberry][^nparks_cape_gooseberry]. Never harvest covered in rain or morning dew unless spread out to sun-dry immediately, because damp husks mold rapidly in storage, whereas clean dry intact husks keep berries sound for several months[^morton_1987_cape_gooseberry][^uaex_cape_gooseberry].
- **Non-negotiable unripe and foliage toxicity rule:** <a id="cape-gooseberry-unripe-nightshade-toxicity"></a>NC State Extension classifies *Physalis* at **high poison severity** due to **solanine and solanidine alkaloids** concentrated in leaves, stems, flowers, and **unripe green berries**, with Morton reporting human poisoning from unripe berries plus Australian cattle deaths, Penn State warning gardeners away from all green *Physalis* tissues, and Kasali et al. (2013) measuring clinical guinea-pig toxicity above `400 mg/kg` (`LD50 ~ 1,280 mg/kg`) for aqueous leaf extract[^ncsu_physalis_poison][^morton_1987_cape_gooseberry][^psu_ground_cherries][^kasali_2013_physalis]. Strip away the bitter papery husk and eat or preserve ONLY completely ripe golden-orange berries.

## Procedures in This Collection

1. [Establish Cape Gooseberry in Lean Well-Drained Soil](../procedures/establish-cape-gooseberry.md) — Early seed vs `37.7%`-rooting cutting starts, distinguishing Zone `8+` perennial vs northern annual timing, lean sandy-loam site prep, regional Indian (`0.45 x 0.9 m`) vs South African (`0.6–0.9 x 1.2–2.4 m`) spacing, and Solanaceae rotation.
2. [Manage Fertility, Staking, Pests, and Rotation in Cape Gooseberry](../procedures/care-for-cape-gooseberry.md) — Preventing rank excessive greenery, wind trellising, cutworm/spider mite/flea beetle/whitefly/potato-tuber-moth checks, and `1–2` year virus/root-rot renewal.
3. [Harvest, Dry-Husk Store, and Prepare Cape Gooseberry](../procedures/harvest-cape-gooseberry.md) — Strict tan-husk & golden-orange safety screening, dry-weather picking, months-long in-husk storage, washing sticky withanolide berry coats, and jam/sauce uses.

See [Cape Gooseberry Research Notes](../sources/cape-gooseberry-research.md) for source inventories, taxonomy alignment against [Ground cherry](../crops/ground-cherry.md), toxicology limits, and spacing conflicts.

[^rhs_cape_gooseberry]: https://www.rhs.org.uk/plants/87740/physalis-peruviana-f/details
[^rhs_ground_cherry]: https://www.rhs.org.uk/plants/243619/physalis-pubescens-var-integrifolia-f/details
[^nparks_cape_gooseberry]: https://www.nparks.gov.sg/florafaunaweb/flora/6/7/6742
[^psu_ground_cherries]: https://extension.psu.edu/growing-ground-cherries
[^uaex_cape_gooseberry]: https://www.uaex.uada.edu/yard-garden/resource-library/plant-week/Physalis-peruviana-Cape-Gooseberry-Golden-Berry-Inca-Berry-01-12-2018.aspx
[^morton_1987_cape_gooseberry]: https://hort.purdue.edu/newcrop/morton/cape_gooseberry.html
[^ncsu_physalis_poison]: https://plants.ces.ncsu.edu/plants/physalis/
[^kasali_2013_physalis]: https://pmc.ncbi.nlm.nih.gov/articles/PMC3793154/
