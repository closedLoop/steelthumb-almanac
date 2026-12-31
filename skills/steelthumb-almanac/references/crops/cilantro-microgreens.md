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
  variety_type: Coriandrum sativum grown for microgreen shoots; record actual seed form and lot
  summary: Culinary Coriandrum sativum shoots, with linked home establishment and harvest tasks. Supplier
    seed-form claims and research pretreatments retain their separate evidence scopes.
  claims:
  - id: cilantro-mg-identity-stage
    kind: descriptive
    statement: This profile covers Coriandrum sativum grown for microgreen shoots; mature leaf harvest
      and ripe coriander spice seed have separate profiles.
    evidence:
    - source_id: johnnys_3446m
      relation: supports
      locator: Product title and Latin Name
  - id: cilantro-mg-schizocarp-monogerm
    kind: descriptive
    statement: Johnny’s reports that its Monogerm 3446M cilantro germinates one day sooner and sheds coats
      more readily than whole-seed varieties; the product page does not provide comparative trial methods.
    evidence:
    - source_id: johnnys_3446m
      relation: supports
      locator: 'Product description: Improved microgreen production over standard cilantro'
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

<a id="cilantro-mg-identity-stage"></a>
This profile covers *Coriandrum sativum* grown for microgreen shoots, including supplier product 3446M.[^johnnys_3446m] For other crop purposes, use [mature cilantro](cilantro.md) or [coriander spice seed](coriander-seed.md). Follow the [home establishment](../procedures/establish-cilantro-microgreens.md) and [harvest](../procedures/harvest-cilantro-microgreens.md) tasks.

## Quick Reference

| Topic | Operational guidance & critical numbers | Where to act |
| :--- | :--- | :--- |
| **Material / Seed form** | Use the [material-selection step](../procedures/establish-cilantro-microgreens.md#est-cilantro-tray-sanitation); record whole/split form without assuming superiority. | [Sources](../sources/cilantro-microgreens-research.md) |
| **Site / Substrate / Environment** | Use the [home mix and care task](../procedures/establish-cilantro-microgreens.md#home-medium-and-care). Inert-system nutrition is separate. | [Sources](../sources/cilantro-microgreens-research.md) |
| **Planting / Cover / Weight** | Follow [soak](../procedures/establish-cilantro-microgreens.md#est-cilantro-seed-prep-decision) and [sowing](../procedures/establish-cilantro-microgreens.md#est-cilantro-sow-cap-weight); no combined weight/cap recipe is established. | [Sources](../sources/cilantro-microgreens-research.md) |
| **Care / Airflow / Sanitation** | Use the [maintained care task](../procedures/establish-cilantro-microgreens.md#home-medium-and-care). | [Sources](../sources/cilantro-microgreens-research.md) |
| **Diagnostics / Symptoms** | Use [failure checks](../guides/microgreen-seedling-failure.md); retained-hull treatment and species-specific diagnosis remain unresolved. | [Sources](../sources/cilantro-microgreens-research.md) |
| **Harvest & Yield** | Use the [leaf-stage cutting task](../procedures/harvest-cilantro-microgreens.md#harv-cilantro-stage-window). Record actual output; a yield forecast remains unresolved. | [Sources](../sources/cilantro-microgreens-research.md) |
| **Postharvest & Culinary Prep** | Use the [home refrigerator method](../procedures/harvest-cilantro-microgreens.md#harv-cilantro-cold-unwashed-storage) and [preparation step](../procedures/harvest-cilantro-microgreens.md#harv-cilantro-consumer-rinse-hygiene). | [Sources](../sources/cilantro-microgreens-research.md) |
| **Safety & Lookalikes** | Obtain identified culinary seed through the [material-selection task](../procedures/establish-cilantro-microgreens.md#est-cilantro-tray-sanitation). This profile is not a wild-seedling identification key. | [Handling](../guides/microgreen-water-and-handling.md) |
| **Sources & Gaps** | Home establishment and harvest now have scoped routes. Supplier and research pretreatment scopes are distinguished; yield observations are scoped separately, while comparative seed-form evidence remains unresolved. A [Cyprus substrate study](../sources/cilantro-microgreens-research.md#cyprus-substrate-method-scope) has scoped methods, with operational gaps. | [Sources](../sources/cilantro-microgreens-research.md) |

## Botanical & Method Specifics

<a id="cilantro-mg-schizocarp-monogerm"></a>
## Supplier material claim

Johnny’s describes its Monogerm 3446M as germinating one day sooner and shedding coats more readily than whole-seed varieties.[^johnnys_3446m] This is a supplier claim; its page does not expose comparator identity, sample size or test conditions. It does not establish the result for every split-seed lot or show that splitting doubles viable plants per unit mass.

The [Fraser methods note](../sources/cilantro-microgreens-research.md#fraser-pretreatment-scope) separates experimental preparation from a tested seed-form comparison. Record the actual purchased material rather than inferring its cultivar or treatment from a generic monogerm label.

<a id="cilantro-mg-seeding-rate-range"></a>
<a id="cilantro-mg-cover-and-weight"></a>
<a id="cilantro-mg-presoak-conflict"></a>
<a id="cilantro-mg-cycle-and-temperature"></a>
<a id="cilantro-mg-fresh-yield"></a>
<a id="cilantro-mg-airflow-damping-off"></a>
## Establishment and unresolved comparisons

Use the [home establishment task](../procedures/establish-cilantro-microgreens.md) for the selected method. Source differences do not establish a seed-form or humidity-dependent recipe. The [original yield observations](../sources/cilantro-microgreens-research.md#psu-cilantro-yield-scope) retain separate trial contexts. Comparative seed-form effects remain unresolved; home harvest/storage has a scoped extension route; see the [source inventory](../sources/cilantro-microgreens-research.md).

<a id="cilantro-mg-harvest-storage-safety"></a>
## Home harvest and storage

Follow the [maintained home harvest task](../procedures/harvest-cilantro-microgreens.md) for leaf-stage cutting, refrigeration and preparation. Its general storage estimate is not a cilantro-specific shelf-life trial. Supplier calendars and commercial package claims require separate review.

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
