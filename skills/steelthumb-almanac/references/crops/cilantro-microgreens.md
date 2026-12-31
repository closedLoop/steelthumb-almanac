---
type: Crop
title: Cilantro Microgreens (Coriandrum sativum)
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop_id: cilantro-microgreens
  stage: microgreen-stage
  taxonomic_name: Coriandrum sativum L.
  common_names:
  - Cilantro microgreens
  - Coriander microgreens
  - Split-seed cilantro shoots
  variety_type: Aromatic Apiaceae culinary microgreen stage (whole schizocarp or split monogerm seed)
  summary: Slow-growing (14-28 day) aromatic culinary shoots of Coriandrum sativum grown in clean shallow
    soilless trays under a thin moisture-retaining media cap and germination weights to strip tough round
    mericarp hulls. Strictly separated in seed sourcing, media sanitation, and pre-harvest handling from
    mature field cilantro and ripe coriander seed cropping.
  claims:
  - id: cilantro-mg-identity-stage
    kind: descriptive
    statement: Cilantro microgreens are young shoots of Coriandrum sativum harvested at expanded cotyledons
      or first incipient true leaves from shallow indoor trays using untreated seed lots tested or dedicated
      for microgreen production, distinct from field-grown mature leaf cilantro and dried coriander seed.
    confidence: high
    evidence:
    - source_id: ars_grin_coriandrum
      relation: supports
      note: Taxonomic authority Coriandrum sativum L. (Apiaceae).
    - source_id: psu_abcs
      relation: supports
      note: Defines microgreens as shoots cut above the growing medium and specifies untreated/dedicated
        seed.
    - source_id: psu_growing_microgreens
      relation: supports
      note: Classifies cilantro microgreens in short-cycle indoor tray production distinct from field
        cropping.
  - id: cilantro-mg-schizocarp-monogerm
    kind: recommendation
    statement: Because dry coriander fruits are globular schizocarps housing two indehiscent mericarps
      inside a hard pericarp, using mechanically split (monogerm) seed accelerates emergence by roughly
      one day and reduces retained seed hulls ("helmet heads") compared with whole spherical fruits.
    confidence: high
    evidence:
    - source_id: pmc9864992_alkhayri
      relation: supports
      note: Describes Coriandrum sativum fruit morphology as a globular dry schizocarp dividing into two
        mericarps.
    - source_id: pmc5736551_fraser
      relation: supports
      note: Demonstrates mechanical splitting of dry schizocarps into single mericarps synchronizes seedling
        emergence.
    - source_id: johnnys_3446m
      relation: supports
      note: Commercial monogerm split seed lot yields roughly 1 day faster emergence and cleaner hull
        shedding.
  - id: cilantro-mg-harvest-storage-safety
    kind: recommendation
    statement: Hold overhead watering for 8-12 hours before cutting shoots ~6 mm (1/4 inch) above the
      medium, store dry and unwashed at 2-5 C (36-41 F) for 5-14 days, and rinse in clean running potable
      water strictly immediately before eating while keeping prep isolated from raw meat.
    confidence: high
    quantity:
      property: cold_storage_days
      min: 5
      max: 14
      unit: days
    evidence:
    - source_id: sproutpeople_cilantro
      relation: supports
      note: Recommends minimizing water during the final 8-12 h before clipping.
    - source_id: psu_growing_microgreens
      relation: supports
      note: Documents unwashed dark cold storage at 41 F extending shelf life to 10-14 days vs 2-4 days
        ambient.
    - source_id: johnnys_8079
      relation: supports
      note: Reports 5-10 day commercial cold shelf life for cut microgreens.
    - source_id: purdue_foodlink
      relation: supports
      note: Advises storing unwashed microgreens cool, rinsing just before consumption, and avoiding raw
        meat cross-contact.
sources:
- id: ars_grin_coriandrum
  title: Coriandrum sativum L. - USDA ARS GRIN-Global Taxonomy
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=11523
- id: usu_microgreens
  title: Grow Your Own Microgreens - Utah State University Extension
  resource: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens
- id: psu_abcs
  title: The ABCs of Microgreens - Penn State Extension
  resource: https://extension.psu.edu/the-abcs-of-microgreens
- id: psu_growing_microgreens
  title: Growing Microgreens - Penn State Extension
  resource: https://extension.psu.edu/growing-microgreens
- id: psu_home_microgreens
  title: A Step-By-Step Guide for Growing Microgreens at Home - Penn State Extension
  resource: https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home
- id: purdue_home
  title: Grow Microgreens at Home - Purdue Extension
  resource: https://extension.purdue.edu/news/county/allen/2022/02/grow-microgreens-at-home.html
- id: purdue_foodlink
  title: Microgreens FoodLink Safety & Handling - Purdue Extension
  resource: https://extension.purdue.edu/foodlink/food.php?food=microgreens
- id: johnnys_8079
  title: Microgreens Production Tech Sheet (8079) - Johnny's Selected Seeds
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
- id: johnnys_chart
  title: Microgreens Comparison Chart - Johnny's Selected Seeds
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw82bb95b4/assets/information/microgreens-comparison-chart-pdf.pdf
- id: johnnys_3446m
  title: Cilantro, Monogerm Microgreen Seed (3446M) - Johnny's Selected Seeds
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/cilantro-monogerm-microgreen-seed-3446M.html
- id: mumms_coriander
  title: Coriander (Cilantro) Sprouting & Microgreen Guide - Mumm's Sprouting Seeds
  resource: https://sprouting.com/products/coriander-cilantro
- id: sproutpeople_cilantro
  title: Cilantro Micro-Greens Grow Guide - Sproutpeople
  resource: https://sproutpeople.org/products/cilantro-micro-greens
- id: pmc9864992_alkhayri
  title: 'Essential Oil from Coriandrum sativum: Phytochemistry and Biological Activity - Al-Khayri et
    al. (2023)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9864992/
- id: pmc5736551_fraser
  title: UV-B antagonises shade avoidance and increases quercetin in coriander - Fraser et al. (2017)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5736551/
---

# Cilantro Microgreens (*Coriandrum sativum*)

> **Scope distinction from mature crops:** This hub documents short-cycle **culinary microgreen shoots** grown in clean indoor trays with untreated, microgreen-labeled seed lots, strictly separated from mature field leaf harvesting ([Cilantro](../crops/cilantro.md)) and ripe spice-seed production ([Coriander Seed](../crops/coriander-seed.md)). Never use fungicide-treated field seed or reused garden soil for indoor microgreen trays.

<a id="cilantro-mg-identity-stage"></a>
Cilantro microgreens are crisp, citrus-herbal seedlings of *Coriandrum sativum* L. (Apiaceae) harvested at full cotyledon expansion to early first lacy true leaf[^ars_grin_coriandrum][^psu_abcs][^psu_growing_microgreens]. Unlike leafy mature harvests cut repeatedly in garden beds, microgreens are grown densely on fresh soilless media in shallow trays and severed just above the substrate surface as a single clean cut[^psu_abcs][^purdue_home].

## Quick Reference

| Topic | Operational guidance & critical numbers | Where to act |
| :--- | :--- | :--- |
| **Material / Seed form** | Use the [material-selection step](../procedures/establish-cilantro-microgreens.md#est-cilantro-tray-sanitation); record whole/split form without assuming superiority. | [Sources](../sources/cilantro-microgreens-research.md) |
| **Site / Substrate / Environment** | Use the [home mix and care task](../procedures/establish-cilantro-microgreens.md#home-medium-and-care). Inert-system nutrition is separate. | [Sources](../sources/cilantro-microgreens-research.md) |
| **Planting / Cover / Weight** | Follow [soak](../procedures/establish-cilantro-microgreens.md#est-cilantro-seed-prep-decision) and [sowing](../procedures/establish-cilantro-microgreens.md#est-cilantro-sow-cap-weight); no combined weight/cap recipe is established. | [Sources](../sources/cilantro-microgreens-research.md) |
| **Care / Airflow / Sanitation** | Use the [maintained care task](../procedures/establish-cilantro-microgreens.md#home-medium-and-care). | [Sources](../sources/cilantro-microgreens-research.md) |
| **Diagnostics / Symptoms** | Use [failure checks](../guides/microgreen-seedling-failure.md); retained-hull treatment and species-specific diagnosis remain unresolved. | [Sources](../sources/cilantro-microgreens-research.md) |
| **Harvest & Yield** | **`14-21 d`** (monogerm/warm) up to **`21-28 d`** (whole/cool); reduce water `8-12 h` ahead; clip `~1/4 in` (`6 mm`) above media at cotyledon to tiny true leaf; low aromatic yield (`~47 g / 12x20"` winter unlit PSU trial)[^johnnys_chart][^usu_microgreens][^psu_growing_microgreens][^sproutpeople_cilantro]. | [Harvest procedure](../procedures/harvest-cilantro-microgreens.md) |
| **Postharvest & Culinary Prep** | Keep shoots dry and **unwashed** in ventilated cold storage at **`36-41 F` (`2-5 C`)** for `5-14 d`; wash in running potable water **just before eating** and isolate from raw meat prep surfaces[^psu_growing_microgreens][^purdue_foodlink][^johnnys_8079]. | [Harvest procedure](../procedures/harvest-cilantro-microgreens.md) |
| **Safety & Lookalikes** | Sow only verified untreated culinary *C. sativum* seed (wild Apiaceae weed lookalikes can carry toxic furocoumarins/alkaloids; trace coumarins also occur natively in Apiaceae leaves); test source water if private well[^psu_abcs][^pmc9864992_alkhayri]. | [Water & handling](../guides/microgreen-water-and-handling.md) |
| **Sources & Gaps** | Home establishment has a scoped route; source identity, yield, harvest/storage and controlled systems remain under review. | [Sources](../sources/cilantro-microgreens-research.md) |

## Botanical & Method Specifics

<a id="cilantro-mg-schizocarp-monogerm"></a>
**Schizocarp anatomy & split (monogerm) advantage:** What growers call a whole "coriander seed" is actually a globular dry **schizocarp** enclosed by a rigid pericarp containing two fused **mericarps** (half-seeds)[^pmc9864992_alkhayri]. In shallow microgreen trays without deep field soil compaction, whole spheres frequently push upward intact, leaving stubborn two-part hulls pinched over cotyledon tips[^pmc5736551_fraser][^johnnys_3446m]. Mechanically cracked **monogerm** half-seeds separate the two embryos prior to packaging, shorten emergence by roughly a day, improve spatial distribution across the media bed, and drop seed coats much more cleanly[^johnnys_3446m][^pmc5736551_fraser].

<a id="cilantro-mg-seeding-rate-range"></a>
<a id="cilantro-mg-cover-and-weight"></a>
<a id="cilantro-mg-presoak-conflict"></a>
<a id="cilantro-mg-cycle-and-temperature"></a>
<a id="cilantro-mg-fresh-yield"></a>
<a id="cilantro-mg-airflow-damping-off"></a>
## Establishment and unresolved comparisons

Use the [home establishment task](../procedures/establish-cilantro-microgreens.md) for the selected method. Source differences do not establish a seed-form or humidity-dependent recipe. Yield, crop identity details and harvest/storage evidence remain under audit; see the [source inventory](../sources/cilantro-microgreens-research.md).

<a id="cilantro-mg-harvest-storage-safety"></a>
**Harvest dry, store unwashed:** Withhold water for the final `8-12 h` so stems cut dry and crisp[^sproutpeople_cilantro], snip **`~1/4 in` (`6 mm`) above the media** with sanitized blades[^purdue_home], chill **unwashed** in covered or perforated containers at **`36-41 F` (`2-5 C`)** (`5-10 d` standard retail, up to `10-14 d` in dark PSU cold trials)[^johnnys_8079][^psu_growing_microgreens], and rinse only under cold running potable water immediately before plating[^purdue_foodlink][^psu_growing_microgreens].

## Related Documents

- [Cilantro (mature leaf herb profile)](../crops/cilantro.md) & [Coriander Seed (mature spice profile)](../crops/coriander-seed.md)
- [Procedure: Establish Cilantro Microgreens](../procedures/establish-cilantro-microgreens.md)
- [Procedure: Harvest & Postharvest Cilantro Microgreens](../procedures/harvest-cilantro-microgreens.md)
- [Indoor Microgreen Trays System](../systems/indoor-microgreen-trays.md)
- [Microgreen Water & Handling Guide](../guides/microgreen-water-and-handling.md)
- [Cilantro Microgreens Research Sources](../sources/cilantro-microgreens-research.md)

## Footnotes

[^ars_grin_coriandrum]: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=11523
[^usu_microgreens]: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens
[^psu_abcs]: https://extension.psu.edu/the-abcs-of-microgreens
[^psu_growing_microgreens]: https://extension.psu.edu/growing-microgreens
[^psu_home_microgreens]: https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home
[^purdue_home]: https://extension.purdue.edu/news/county/allen/2022/02/grow-microgreens-at-home.html
[^purdue_foodlink]: https://extension.purdue.edu/foodlink/food.php?food=microgreens
[^johnnys_8079]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnnys_chart]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw82bb95b4/assets/information/microgreens-comparison-chart-pdf.pdf
[^johnnys_3446m]: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/cilantro-monogerm-microgreen-seed-3446M.html
[^mumms_coriander]: https://sprouting.com/products/coriander-cilantro
[^sproutpeople_cilantro]: https://sproutpeople.org/products/cilantro-micro-greens
[^pmc9864992_alkhayri]: https://pmc.ncbi.nlm.nih.gov/articles/PMC9864992/
[^pmc5736551_fraser]: https://pmc.ncbi.nlm.nih.gov/articles/PMC5736551/
