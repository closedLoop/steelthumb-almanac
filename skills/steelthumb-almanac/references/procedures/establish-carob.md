---
type: Procedure
title: "Establish Carob Orchards"
status: draft
sources:
  - id: icraf_carob
    title: "World Agroforestry (Orwa et al. 2009): Ceratonia siliqua Agroforestree Database"
    resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Ceratonia_siliqua.PDF
  - id: pmc_carob_review
    title: "Dahmani et al. 2023 (PMC10537686): Exploring Carob (Ceratonia siliqua L.) Characteristics and Phytochemistry"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10537686/
  - id: pmc_carob_future
    title: "Martins-Loucao et al. 2024 (PMC11085513): Carob - A Mediterranean Resource for the Future"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11085513/
  - id: morton_carob
    title: "Purdue NewCROP (Morton 1987): Carob"
    resource: https://www.hort.purdue.edu/newcrop/morton/carob.html
  - id: rhs_carob
    title: "Royal Horticultural Society: Ceratonia siliqua"
    resource: https://www.rhs.org.uk/plants/3403/ceratonia-siliqua/details
steelthumb:
  ontology_version: '0.2'
  license: MIT
  stage: establishment
  relations:
    - predicate: applies_to
      target: /crops/carob.md
  claims:
    - id: establish-carob-site-drainage
      kind: recommendation
      statement: Select warm, frost-free Mediterranean sites (typically 0 to 500 m elevation, never waterlogged or strongly acidic) with deep, calcareous or sandy-loam drainage for taproot development, avoiding sites below freezing unless frost-sheltered.
      quantity:
        property: typical Mediterranean elevation zone
        min: 0
        max: 500
        unit: m
      evidence:
        - source_id: icraf_carob
          relation: supports
          locator: 0-500 m altitude, frost sensitivity, and well-drained calcareous preference
        - source_id: pmc_carob_review
          relation: supports
          locator: Acid/wet intolerance and 18 m pivoting root depth
        - source_id: rhs_carob
          relation: supports
          locator: Frost-tender H2 classification requiring mild winter protection
    - id: establish-carob-sex-layout
      kind: recommendation
      statement: Plan orchard sex composition explicitly by interspersing both male and hermaphroditic pollinators around and within female cultivar blocks (to overlap female cultivars' 3-to-4-month autumn bloom) or planting proven hermaphroditic clones such as Santa Fe or Clifford, while reserving male trees for pod-free ornamentals.
      evidence:
        - source_id: icraf_carob
          relation: supports
          locator: Dispersed male+hermaphrodite pollinators and male-only ornamental note
        - source_id: morton_carob
          relation: supports
          locator: Female vs hermaphrodite cultivars (Santa Fe, Clifford, Tylliria, Sfax)
        - source_id: pmc_carob_future
          relation: supports
          locator: Empirical orchard male ratios vs eastern Spanish hermaphrodites
    - id: establish-carob-container-transplant
      kind: recommendation
      statement: Plant nursery carob trees from pots with well-developed roots and provide care during
        and after transplanting.
      evidence:
      - source_id: icraf_carob
        relation: supports
        locator: Tree Management, page 5 — first paragraph
      applicability:
        conditions: Orwa et al. 2009 orchard guidance for seedling rootstocks before or after budding;
          local establishment inputs still required.
    - id: establish-carob-fertility-juvenile-care
      kind: recommendation
      statement: Supply early nitrogen, organic matter, and modest establishment irrigation (since carob is non-nitrogen-fixing), guard young trunks and roots against gophers and bark-stripping rats, and expect 6 to 7 years from planting to commercial pod production on grafted trees.
      quantity:
        property: time to commercial production
        min: 6
        max: 7
        unit: years
      evidence:
        - source_id: pmc_carob_future
          relation: supports
          locator: Non-N-fixing nitrogen/organic-matter response, young irrigation, and 6-7 yr bearing
        - source_id: icraf_carob
          relation: supports
          locator: Gopher root protection, rat bark protection, and minimal mature pruning
---

# Establish Carob Orchards

Applies to [Carob](../crops/carob.md).

## Site selection and frost-free soil fit

<a id="establish-carob-site-drainage"></a>Choose sunny, frost-mild slopes or coastal plains (typically 0 to 500 m elevation, Zones 9–11) with open limestone, sandy-loam, or rocky well-drained profiles between pH 6.2 and 8.6 [^icraf_carob] [^pmc_carob_review] [^rhs_carob]. Do not plant carob in winter-wet clay basins or cold frost pockets—unlike deciduous *Diospyros* or *Ziziphus*, evergreen carob foliage and autumn-winter flower/young-pod sets suffer severe injury below freezing [^icraf_carob] [^rhs_carob].

## Pollinator architecture (female vs. hermaphrodite vs. male)

<a id="establish-carob-sex-layout"></a>Check cultivar floral sex on nursery tags before planting because unmanaged seed-grown trees split unpredictably into female, male, and sparse hermaphrodites [^icraf_carob] [^morton_carob] [^pmc_carob_future]:

- **Female cultivar orchards (e.g., `Tylliria`, `Sfax`):** Intersperse both male and hermaphroditic pollinator trees systematically within and around blocks; hermaphrodites overlap better across a female cultivar's 3-to-4-month autumn bloom than short-flowering pure males, and insect vectors (bees, flies, wasps, nocturnal moths) carry pollen between trees [^icraf_carob] [^morton_carob].
- **Hermaphroditic blocks (e.g., `Santa Fe`, `Clifford`):** Bisexual flowers carry functional pistils and five stamens, simplifying pollination in home gardens and small groves [^morton_carob] [^icraf_carob].
- **Ornamental avenue plantings:** Choose strictly male trees if pod litter is unwanted, noting large mature spreading size and assertive deep roots near foundations or pavements [^icraf_carob].

## Container transplanting, spacing, and early care

<a id="establish-carob-container-transplant"></a>
Plant nursery carob trees from pots with well-developed roots and provide care during and after transplanting.[^icraf_carob]

<a id="spacing-source-boundary"></a>
Orwa et al. give 100–175 trees/ha and layouts of 9 × 9 m to 7 × 8 m for poor-soil Mediterranean coastal dryland orchards.[^icraf_carob] These are not exact equivalents: editorial calculation using 10,000/(row spacing × within-row spacing) gives approximately 123 and 179 trees/ha respectively, before paths, headlands and boundary losses. The source does not explain the mismatch. Do not treat a single 7–9 m range as specifying both dimensions of a rectangular grid.

Before laying out a site, obtain a locally suitable row and within-row distance for the cultivar, available soil water, access and pollinizer arrangement; calculate the actual usable-area count separately. The cited figures are historical context, not a resolved layout for every garden. Record both dimensions and excluded access areas. [Inspection note](../sources/carob-research.md#spacing-evidence-correction).

<a id="establish-carob-fertility-juvenile-care"></a>During years 1 to 6, supplement nitrogen and soil organic matter—because *Ceratonia siliqua* lacks rhizobial nitrogen-fixing nodules—and deliver light establishment irrigation without waterlogging the root collar [^pmc_carob_future] [^icraf_carob]. Install tree guards and monitor soil burrowing closely because gophers sever young roots and rats strip bark completely around shoots and limbs [^icraf_carob]. Expect grafted cultivars to enter commercial bearing around years 6 to 7, requiring minimal canopy pruning beyond clearing storm damage and deadwood so >=2-year cauliflorous spurs remain intact [^pmc_carob_future] [^icraf_carob].

[^icraf_carob]: World Agroforestry (Orwa et al. 2009): *Ceratonia siliqua Agroforestree Database* (https://apps.worldagroforestry.org/treedb/AFTPDFS/Ceratonia_siliqua.PDF)
[^pmc_carob_review]: Dahmani et al. 2023 (PMC10537686): *Exploring Carob (Ceratonia siliqua L.): A Comprehensive Assessment...* (https://pmc.ncbi.nlm.nih.gov/articles/PMC10537686/)
[^pmc_carob_future]: Martins-Loucao et al. 2024 (PMC11085513): *Carob: A Mediterranean Resource for the Future* (https://pmc.ncbi.nlm.nih.gov/articles/PMC11085513/)
[^morton_carob]: Purdue NewCROP (Morton 1987): *Carob* (https://www.hort.purdue.edu/newcrop/morton/carob.html)
[^rhs_carob]: Royal Horticultural Society: *Ceratonia siliqua* (https://www.rhs.org.uk/plants/3403/ceratonia-siliqua/details)
