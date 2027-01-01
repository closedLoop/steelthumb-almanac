---
type: Crop
title: Jujube
status: draft
sources:
  - id: grin_jujube
    title: "USDA-ARS GRIN-Global: Ziziphus jujuba Mill."
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=42282
  - id: nmsu_h330
    title: "NMSU Extension Guide H-330: Jujube - Chinese Date in New Mexico"
    resource: https://pubs.nmsu.edu/_h/H330/
  - id: nmsu_h335
    title: "NMSU Extension Guide H-335: Jujube (Ziziphus jujuba) Grafting"
    resource: https://pubs.nmsu.edu/_h/H335/index.html
  - id: nmsu_h337
    title: "NMSU Extension Guide H-337: Jujube Training and Pruning"
    resource: https://pubs.nmsu.edu/_h/H337/index.html
  - id: nmsu_h340
    title: "NMSU Extension Guide H-340: Jujube Cultivars in New Mexico"
    resource: https://pubs.nmsu.edu/_h/H340/index.html
  - id: uf_jujube
    title: "UF/IFAS Gardening Solutions: Jujube"
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/trees-and-shrubs/trees/jujube/
  - id: tamu_jujube
    title: "Texas A&M AgriLife Extension: Jujubes - Easiest Tree Fruit for Home Gardeners"
    resource: https://mytexas.ag.tamu.edu/publications/jujubes-easiest-tree-fruit-for-home-gardeners/
  - id: rhs_jujube
    title: "Royal Horticultural Society: Ziziphus jujuba"
    resource: https://www.rhs.org.uk/plants/110166/ziziphus-jujuba-f/details
steelthumb:
  ontology_version: '0.2'
  license: MIT
  category: fruit-and-nut
  taxon: Ziziphus jujuba
  notes: "Also called Chinese date; late spring leaf-out escapes late frosts, while cultivar choice separates crisp apple-like fresh harvest (creamy to half-red) from concentrated wrinkled dried dates (full red to dry)."
  claims:
    - id: jujube-late-leafing-phenology
      kind: descriptive
      statement: Jujube (Ziziphus jujuba) breaks dormancy late in March to April, blooms over an extended May to July window, and matures fruit the same season from August to October, allowing it to escape most late spring freezes.
      evidence:
        - source_id: grin_jujube
          relation: supports
          locator: Accepted taxonomy and Chinese date synonymy
        - source_id: nmsu_h330
          relation: supports
          locator: Late leaf-out and same-season flowering-to-harvest window
        - source_id: uf_jujube
          relation: supports
          locator: Frost-escape late emergence in warm regions
    - id: jujube-soil-ph-drought
      kind: descriptive
      statement: Established jujube trees tolerate extreme summer heat, drought, and soils across pH 5.0 to 8.5, while achieving best yields and fruit size with roughly 15 to 24 inches of moisture across the growing season.
      quantity:
        property: soil pH
        min: 5.0
        max: 8.5
        unit: pH
      evidence:
        - source_id: nmsu_h330
          relation: supports
          locator: Soil pH 5.0-8.5 tolerance and 15-24 in seasonal water needs
        - source_id: tamu_jujube
          relation: supports
          locator: Heat and drought resilience across diverse Texas soils
    - id: jujube-pollinizer-pairing
      kind: recommendation
      statement: Plant at least two cross-compatible cultivars with insect pollinators because fruit set and size improve with cross-pollination, Zaocuiwang produces no viable pollen in U.S. trials, and cultivars such as Sugar Cane set poorly without a pollinizer.
      evidence:
        - source_id: nmsu_h330
          relation: supports
          locator: Multi-cultivar pairing and Sugar Cane pollination need
        - source_id: nmsu_h340
          relation: supports
          locator: Zaocuiwang pollen sterility note and Sept late pollen vigor
        - source_id: tamu_jujube
          relation: qualifies
          locator: Partial self-fertility versus heavier paired crops
    - id: jujube-four-shoot-pruning
      kind: descriptive
      statement: Jujube grows with four distinct shoot types and responds to pruning via the "one cut stops, two cuts sprout" rule, where heading a primary branch to an indeterminate bud halts extension unless a secondary lateral at that node is also removed cleanly.
      evidence:
        - source_id: nmsu_h337
          relation: supports
          locator: Four shoot types and one-cut-stops vs two-cuts-sprout mechanism
    - id: jujube-sucker-and-thorn-control
      kind: recommendation
      statement: Site spiny cultivars and sour jujube (Ziziphus spinosa) rootstock trees away from paths and mow or hoe emerging root and rootstock suckers promptly before they form dense thorny thickets.
      evidence:
        - source_id: tamu_jujube
          relation: supports
          locator: Spine placement caution and persistent root suckering
        - source_id: nmsu_h335
          relation: supports
          locator: Z. spinosa rootstock preference and post-graft sucker removal
        - source_id: nmsu_h340
          relation: supports
          locator: Spiny growth habit on Sugar Cane and Chico
    - id: jujube-fresh-vs-dried-stages
      kind: descriptive
      statement: Harvest maturity separates fresh crisp eating (green-creamy through half-red mahogany stage depending on cultivar) from dried Chinese red-date production (full-red to wrinkled stage reaching 35-42 degrees Brix in drying lines such as Jinsi and Sihong).
      evidence:
        - source_id: nmsu_h340
          relation: supports
          locator: Cultivar stage flavor and 25-42 Brix fresh vs drying profiles
        - source_id: nmsu_h330
          relation: supports
          locator: Crisp fresh harvest vs tree-dried semiarid vs humid-climate drying
    - id: jujube-diagnostics-cracking-pests
      kind: recommendation
      statement: Diagnose split fruit near maturity as rain-induced cracking common on thin-skinned early cultivars (e.g., Fucuimi), while checking foliage and fruit for Alternaria alternata leaf spot, fruit-boring caterpillars (Carposina niponensis), and witches'-broom phytoplasma symptoms where endemic.
      evidence:
        - source_id: nmsu_h340
          relation: supports
          locator: Fucuimi harvest rain-cracking sensitivity
        - source_id: nmsu_h330
          relation: supports
          locator: Low U.S. pest load vs Alternaria, Carposina, and witches-broom
    - id: jujube-pit-and-spine-safety
      kind: descriptive
      statement: Most fruiting jujube cultivars contain a hard, sharply pointed elongated pit that can fracture teeth or pose a swallowing/choking risk if bitten aggressively, and thorny cultivars/rootstocks require heavy gloves during pruning and harvest.
      evidence:
        - source_id: nmsu_h330
          relation: supports
          locator: Sharp pointed pit handling and spine awareness
        - source_id: nmsu_h340
          relation: qualifies
          locator: Pitless cultivar exception with incomplete kernel
        - source_id: tamu_jujube
          relation: supports
          locator: Thorn injury caution around garden walkways
---

# Jujube

For *Ziziphus spina-christi*, use the separate [Christ-thorn jujube profile](christ-thorn-jujube.md). Its methods are not inherited from this collection.

Jujube (*Ziziphus jujuba* Mill.), also known as Chinese date, is a heat- and drought-resilient deciduous fruit tree domesticated in China from sour jujube (*Ziziphus spinosa*) [^grin_jujube] [^nmsu_h340]. <a id="jujube-late-leafing-phenology"></a>Because trees leaf out late (March to April), bloom over May to July on current-season shoots, and ripen fruit from August to October in one growing season, jujube reliably avoids late spring frost damage that wipes out stone fruits [^nmsu_h330] [^uf_jujube].

## Quick reference

| Facet | Summary | Details |
| :--- | :--- | :--- |
| **Material** | Selected fruiting *Z. jujuba* cultivar (fresh, drying, or multipurpose) on *Z. spinosa* or cultivar rootstock | [Cultivar traits](#jujube-fresh-vs-dried-stages), [Establish procedure](../procedures/establish-jujube.md) |
| **Site, soil, and pH** | Full sun; broad soil pH 5.0-8.5; semiarid to warm-temperate (15-24 in/season moisture ideal) | [Site & pH](#jujube-soil-ph-drought), [RHS climate note](../sources/jujube-research.md) |
| **Planting, spacing, and propagules** | Pair 2+ cross-pollinizing cultivars (`Zaocuiwang` is pollen-sterile); bark/whip graft onto *Z. spinosa* | [Pollination](#jujube-pollinizer-pairing), [Establish procedure](../procedures/establish-jujube.md) |
| **Care, pruning, and training** | Apply `"one cut stops, two cuts sprout"` rule on 4 shoot types; mow/hoe *Z. spinosa* suckers promptly | [Pruning rule](#jujube-four-shoot-pruning), [Sucker control](#jujube-sucker-and-thorn-control) |
| **Diagnostics & Investigate** | Separate rain-cracked thin skin (`Fucuimi`) from *Alternaria* leaf spot, fruit-moth larvae, or phytoplasma witches'-broom | [Diagnostics](#jujube-diagnostics-cracking-pests) |
| **Harvest & Postharvest** | Multiple picks: creamy-to-mahogany crisp (`40 F` storage >=2 wk) vs. full-red/wrinkled sun- or dehydrator-cured red dates | [Harvest stages](#jujube-fresh-vs-dried-stages), [Harvest procedure](../procedures/harvest-jujube.md) |
| **Safety & Handling** | Warn eaters of hard sharp-pointed pit (except incomplete-kernel `Pitless`); wear gloves/eye protection around spiny stems | [Safety](#jujube-pit-and-spine-safety) |
| **Sources & Gaps** | 8 USDA/extension/botanical sources inspected; U.S. orchard spacing matrices and cool-maritime ripening heat sums remain incomplete | [Research notes](../sources/jujube-research.md) |

## Site adaptation, pollination, and architecture

<a id="jujube-soil-ph-drought"></a>Jujube thrives across poor, alkaline, or mildly acidic soils from pH 5.0 to 8.5 and survives severe heat and drought, though delivering roughly 15 to 24 inches of moisture through the growing season maximizes shoot extension and fruit sizing [^nmsu_h330] [^tamu_jujube]. In cool maritime climates, bright south-facing warmth is required to achieve full sugar development [^rhs_jujube].

<a id="jujube-pollinizer-pairing"></a>Although some selections show partial self-fertility, planting two or more compatible cultivars with active insect pollinators substantially increases fruit set and uniformity [^nmsu_h330] [^tamu_jujube]. In U.S. cultivar trials, `Zaocuiwang` lacks pollen completely and `Sugar Cane` relies heavily on cross-pollination, so always include high-pollen companions such as `Sept late` or compatible fresh/drying partners [^nmsu_h340] [^nmsu_h330].

<a id="jujube-four-shoot-pruning"></a>Unlike apple or peach, jujube produces four morphologically distinct shoots (primary extension shoots, secondary branchlets, permanent fruit-bearing mother spurs, and deciduous fruiting branchlets) and obeys the `"one cut stops, two cuts sprout"` bud-release rule: heading a primary branch alone stops further extension, whereas heading plus removing the sub-terminal secondary branchlet forces the primary bud beneath the cut to shoot [^nmsu_h337].

<a id="jujube-sucker-and-thorn-control"></a>Trees grafted onto wild *Ziziphus spinosa* rootstocks—or stressed trees with injured shallow roots—produce aggressive, thorny suckers; keep spiny selections such as `Sugar Cane` and `Chico` off paths and remove suckers cleanly by mowing or hoeing while tender [^tamu_jujube] [^nmsu_h335] [^nmsu_h340]. See [Establish, graft, and prune jujube](../procedures/establish-jujube.md).

## Harvest duality, diagnostics, and safety

<a id="jujube-fresh-vs-dried-stages"></a>Matching cultivar and harvest color to end use is critical [^nmsu_h340] [^nmsu_h330]:

- **Fresh crisp eating:** Pick over multiple staggered passes from the creamy stage into the half-red/mahogany transition (e.g., `Dongzao` tastes sweet and crisp at creamy green-white, whereas `Li` is flavorless and shows skin scratches if picked before the half-red stage) [^nmsu_h340].
- **Dried red dates:** Allow fruit to turn full red and wrinkle slightly—high-sugar drying cultivars (`Jinsi 2`, `Jinsi 3`, `Jinkuiwang`, `Sihong`) reach 34–42° Brix [^nmsu_h340]. Leave pods to cure on the tree in semiarid regions, or harvest at full red in humid summers and dry mechanically to forestall fermentation and mold [^nmsu_h330]. See [Harvest and cure jujube](../procedures/harvest-jujube.md).

<a id="jujube-diagnostics-cracking-pests"></a>Where harvest rains hit thin-skinned early cultivars such as `Fucuimi`, fruit split before sweetness peaks [^nmsu_h340]. While U.S. plantings enjoy low pest pressure, watch for *Alternaria alternata* foliar spotting in wet seasons, imported *Carposina niponensis* fruit boring, and phytoplasma jujube witches'-broom proliferation requiring strict clean-scion quarantine [^nmsu_h330] [^nmsu_h335].

<a id="jujube-pit-and-spine-safety"></a>Most jujube fruits enclose a rock-hard, sharp-pointed woody endocarp pit capable of chipping teeth or causing choking/mucosal trauma if bitten or swallowed whole (`Pitless` / `Wuhexiaozao` forms only an incomplete seed coat), and nodal stipular spines require gloves and eye protection when reaching into the canopy [^nmsu_h330] [^nmsu_h340] [^tamu_jujube].

[^grin_jujube]: USDA-ARS GRIN-Global taxon detail for *Ziziphus jujuba* Mill. (https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=42282)
[^nmsu_h330]: NMSU Extension Guide H-330: *Jujube: Chinese Date in New Mexico* (https://pubs.nmsu.edu/_h/H330/)
[^nmsu_h335]: NMSU Extension Guide H-335: *Jujube (Ziziphus jujuba) Grafting* (https://pubs.nmsu.edu/_h/H335/index.html)
[^nmsu_h337]: NMSU Extension Guide H-337: *Jujube Training and Pruning* (https://pubs.nmsu.edu/_h/H337/index.html)
[^nmsu_h340]: NMSU Extension Guide H-340: *Jujube Cultivars in New Mexico* (https://pubs.nmsu.edu/_h/H340/index.html)
[^uf_jujube]: UF/IFAS Gardening Solutions: *Jujube* (https://gardeningsolutions.ifas.ufl.edu/plants/trees-and-shrubs/trees/jujube/)
[^tamu_jujube]: Texas A&M AgriLife Extension: *Jujubes: Easiest Tree Fruit for Home Gardeners* (https://mytexas.ag.tamu.edu/publications/jujubes-easiest-tree-fruit-for-home-gardeners/)
[^rhs_jujube]: Royal Horticultural Society: *Ziziphus jujuba* (https://www.rhs.org.uk/plants/110166/ziziphus-jujuba-f/details)
