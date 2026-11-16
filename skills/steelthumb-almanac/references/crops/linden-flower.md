---
type: Crop
title: 'Linden Flower (Tilia cordata & Tilia platyphyllos)'
description: 'Evidence-linked horticultural and postharvest profile for Tilia cordata, Tilia platyphyllos, and Tilia × vulgaris flower-plus-bract tisanes, distinguishing lime flower from Citrus lime and enforcing strict street-tree systemic pesticide, traffic-dust, and honeydew safety boundaries.'
status: draft
sources:
  - id: ema_tiliae_overview
    title: 'European Medicines Agency (HMPC) — Tiliae flos (Lime flower) Monograph Summary'
    resource: 'https://www.ema.europa.eu/en/medicines/herbal/tiliae-flos'
  - id: ema_tiliae_report
    title: 'European Medicines Agency — Assessment Report on Tilia cordata, T. platyphyllos, T. × vulgaris flos'
    resource: 'https://www.ema.europa.eu/en/documents/herbal-report/draft-assessment-report-tilia-cordata-miller-tilia-platyphyllos-scop-tilia-x-vulgaris-heyne-or-their-mixtures-flos-first-version_en.pdf'
  - id: ema_tiliae_addendum
    title: 'European Medicines Agency — Addendum to Assessment Report on Tiliae flos'
    resource: 'https://www.ema.europa.eu/en/documents/herbal-report/addendum-assessment-report-tilia-cordata-miller-tilia-platyphyllos-scop-tilia-x-vulgaris-heyne-flos_en.pdf'
  - id: pmc_11747248
    title: 'Yüksel et al. (2025) — Tilia cordata & T. platyphyllos flower-and-bract chemistry & drying (PMC11747248)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11747248/'
  - id: oda_bee_brochure
    title: 'Oregon Department of Agriculture — Protecting Pollinators & Linden (Tilia) Neonicotinoid Advisories'
    resource: 'https://www.oregon.gov/oda/Documents/Publications/PesticidesPARC/BeeBrochure.pdf'
  - id: umass_tilia_aphid
    title: 'UMass Extension — Linden Aphid (Eucallipterus tiliae) and Systemic Arboriculture Pesticides'
    resource: 'https://www.umass.edu/agriculture-food-environment/landscape/publications-resources/insect-mite-guide/eucallipterus-tiliae'
  - id: wsu_linden_aphid
    title: 'WSU Hortsense — Linden (Tilia): Linden Aphid & Honeydew Management'
    resource: 'https://hortsense.cahnrs.wsu.edu/fact-sheet/lindentilia-linden-aphid/'
  - id: portland_tilia
    title: 'City of Portland Urban Forestry — Tilia Trees, Aphids, and Neonicotinoid Pesticide Advisory'
    resource: 'https://www.portland.gov/trees/news/2023/6/28/tilia-trees-portland-aphids-and-pesticide-advisory'
  - id: ncsu_tilia_cordata
    title: 'NC State Extension Gardener Plant Toolbox — Tilia cordata (Littleleaf Linden)'
    resource: 'https://plants.ces.ncsu.edu/plants/tilia-cordata/'
  - id: ncsu_tilia_platyphyllos
    title: 'NC State Extension Gardener Plant Toolbox — Tilia platyphyllos (Large-Leaved Linden)'
    resource: 'https://plants.ces.ncsu.edu/plants/tilia-platyphyllos/'
  - id: rhs_tilia_cordata
    title: 'Royal Horticultural Society — Tilia cordata Plant Details'
    resource: 'https://www.rhs.org.uk/plants/18225/tilia-cordata/details'
  - id: rhs_tilia_platyphyllos
    title: 'Royal Horticultural Society — Tilia platyphyllos Plant Details'
    resource: 'https://www.rhs.org.uk/plants/18239/tilia-platyphyllos/details'
  - id: rhs_edible_flowers
    title: 'Royal Horticultural Society — Edible Flowers (pesticide-free boundary and traffic-dust exclusion)'
    resource: 'https://www.rhs.org.uk/herbs/edible-flowers'
  - id: cornell_tilia
    title: 'Cornell University eCommons — Tilia Species Urban Stress & Street-Tree Factsheet'
    resource: 'https://ecommons.cornell.edu/entities/publication/95396900-d0a0-487f-affd-4919f77d5402'
  - id: uk_trees_arn104
    title: 'UK Forestry Commission (ARN 104) — Epicormic Shoot and Sucker Management on Tilia (Lime Trees)'
    resource: 'https://www.trees.org.uk/Trees.org.uk/files/c4/c439d44f-19ef-4002-9ad3-4ba293650242.pdf'
  - id: grin_cordata
    title: 'USDA GRIN-Global — Tilia cordata Mill. Taxonomy (ID 36675)'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=36675'
  - id: grin_europaea
    title: 'USDA GRIN-Global — Tilia × europaea L. (syn. T. × vulgaris) Taxonomy (ID 36679)'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=36679'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: tilia-not-citrus-lime-identity
      kind: descriptive
      statement: 'Culinary lime flower (Tiliae flos) denotes dried inflorescences plus fused glabrous linguiform bracts from Malvaceae shade trees Tilia cordata, Tilia platyphyllos, or hybrid Tilia × vulgaris (syn. T. × europaea) — unrelated to Citrus lime fruits — while European pharmacopoeial criteria exclude stellate-haired Tilia tomentosa and Tilia americana.'
      evidence:
        - source_id: ema_tiliae_overview
          relation: supports
          locator: 'Botanical scope of Lime flower (Tiliae flos): T. cordata, T. platyphyllos, T. × vulgaris'
        - source_id: ema_tiliae_report
          relation: supports
          locator: 'Macro/microscopic distinction of glabrous officinal bracts vs. stellate-haired adulterants T. tomentosa and T. americana'
        - source_id: grin_cordata
          relation: supports
          locator: 'Accepted Malvaceae taxon Tilia cordata Mill.'
        - source_id: grin_europaea
          relation: supports
          locator: 'Hybrid taxon Tilia × europaea L. (syn. T. × vulgaris)'
    - id: zero-systemic-neonicotinoid-boundary
      kind: recommendation
      statement: 'Enforce a strict zero non-food systemic ornamental pesticide boundary on linden trees harvested for blossom tisanes: systemic neonicotinoids (imidacloprid, dinotefuran, thiamethoxam, clothianidin) and trunk/soil arboriculture chemicals translocate through Tilia vascular sap directly into nectar and blossoms.'
      quantity:
        property: clean_hold_period_minimum
        unit: days
        value: 90
      evidence:
        - source_id: rhs_edible_flowers
          relation: supports
          locator: 'Zero home-garden pesticide edible-flower rule, traffic exclusion, and >=3-month nursery hold'
        - source_id: oda_bee_brochure
          relation: supports
          locator: 'Systemic neonicotinoid translocation into Tilia blossoms/nectar and Oregon statutory ban on 4 active ingredients'
        - source_id: umass_tilia_aphid
          relation: supports
          locator: 'Amenity Tilia soil-drench/trunk-injection insecticides (imidacloprid, dinotefuran, clothianidin, acephate, acetamiprid, abamectin)'
        - source_id: portland_tilia
          relation: supports
          locator: 'Urban Tilia aphid-honeydew treatment and pesticide advisory'
    - id: shade-tree-scale-and-soil
      kind: recommendation
      statement: 'Site linden as a long-lived shade tree (15–30 m tall) needing more than 18 m of horizontal canopy clearance in moist, well-drained neutral-to-alkaline loam rather than a confined herb bed.'
      quantity:
        property: mature_tree_spacing_minimum
        unit: m
        value: 18
      evidence:
        - source_id: ncsu_tilia_platyphyllos
          relation: supports
          locator: 'Mature 60–80 ft height and >60 ft spatial clearance in neutral-to-alkaline loam'
        - source_id: ncsu_tilia_cordata
          relation: supports
          locator: 'Mature 50–70 ft height, USDA Zones 3–7, neutral-to-alkaline tolerance'
        - source_id: ema_tiliae_report
          relation: supports
          locator: 'Tall European forest tree growth habit (~30 m)'
        - source_id: uk_trees_arn104
          relation: supports
          locator: 'Long-term Tilia trunk pruning and basal epicormic sucker control'
    - id: bract-bloom-shade-drying
      kind: recommendation
      statement: 'Pick whole 2–7-flowered cymes together with their attached chartreuse linguiform bract on dry sunny mornings at early full bloom, strictly rejecting roadside dust and aphid-honeydew/sooty-mold branches, and dry immediately in shade under low ambient moisture.'
      quantity:
        property: foreign_matter_maximum
        unit: '%'
        value: 2
      evidence:
        - source_id: ema_tiliae_report
          relation: supports
          locator: 'Whole bract-plus-cyme definition, prompt low-moisture drying for aroma stability, and <= 2% foreign matter limit'
        - source_id: pmc_11747248
          relation: supports
          locator: 'May–June harvest of T. cordata & T. platyphyllos flowers with bracts, room-temperature shaded drying'
        - source_id: cornell_tilia
          relation: qualifies
          locator: 'Urban street tolerance requires explicit food-safety separation from roadside exhaust dust'
        - source_id: wsu_linden_aphid
          relation: supports
          locator: 'Rejection of honeydew-coated and sooty-mold foliage during aphid outbreaks'
  relations: []
---

# Linden Flower (*Tilia cordata* & *Tilia platyphyllos*)

**Linden flower** (pharmacopoeial *Tiliae flos*; also sold in British herbalism as **lime flower** or French *tilleul*) is an aromatic tisane crop harvested from large deciduous shade trees in the Malvaceae: **small-leaved linden** (*Tilia cordata* Mill.), **large-leaved linden** (*Tilia platyphyllos* Scop.), and their natural fertile hybrid **common lime** (*Tilia × vulgaris* Heyne, syn. *Tilia × europaea* L.).[^ema_tiliae_overview][^grin_cordata][^grin_europaea] Crucially, **"lime flower" has no botanical relationship to sour *Citrus* lime fruits** — confusing them risks mistaking ornamental or chemically sprayed *Citrus* crops for herbal tisanes, just as mistaking amenity street lindens for unsprayed orchard trees risks systemic neonicotinoid exposure.[^ema_tiliae_overview][^oda_bee_brochure][^umass_tilia_aphid]

## Quick reference

| Facet | Verified Guidance | Key Sources |
| --- | --- | --- |
| **Material** | True *Tilia cordata*, *T. platyphyllos*, and *T. × vulgaris* (`T. × europaea`): whole cyme (`2–7` occasionally `16` flowers) **plus attached smooth yellowish-green linguiform bract**; reject adulterants *T. tomentosa* & *T. americana* (`5–8`-rayed stellate abaxial bract hairs, petaloid staminodes) | [^ema_tiliae_overview][^ema_tiliae_report][^grin_cordata][^grin_europaea] |
| **Site, soil & pH** | Full sun to light shade; deep moist, well-drained neutral-to-alkaline loam; **long-lived shade tree** (`15–30 m` tall × `9–15 m` spread; USDA Zones `3–7`) requiring `>= 18 m` (`>60 ft`) clearance away from pavement/traffic dust | [^ncsu_tilia_cordata][^ncsu_tilia_platyphyllos][^cornell_tilia][^ema_tiliae_report] |
| **Planting & propagation** | Bare-root/balled field stock planted dormant/spring with root-flare depth checks; grafted/layered cultivars or seed stratification (`T. cordata` / `T. platyphyllos` tolerate calcareous woodland edges) | [^rhs_tilia_cordata][^rhs_tilia_platyphyllos][^ncsu_tilia_platyphyllos] |
| **Care & pruning** | Deep dry-spell drought watering during establishment; clean structural pruning in dormancy; regularly trim vigorous **basal epicormic trunk/root suckers** near ground level without tearing trunk bark | [^uk_trees_arn104][^ncsu_tilia_cordata][^rhs_tilia_cordata] |
| **Diagnostics & investigate** | Check leaf undersides before picking: **linden aphid (*Eucallipterus tiliae*)** causes glossy sticky **honeydew** dripping onto inflorescences followed by black **sooty mold** (`T. platyphyllos` hairier leaves less affected than *T. cordata*); distinguish from vascular *Verticillium* wilt | [^umass_tilia_aphid][^wsu_linden_aphid][^portland_tilia][^ncsu_tilia_cordata] |
| **Harvest & preparation** | Dry-morning harvest at early peak bloom (May–July) cutting entire **flower cyme + linguiform bract** cleanly; reject dusty roadsides, dead bumblebees, and honeydew; immediately **shade-dry under low ambient moisture / room temp**; keep foreign matter `<= 2%`; tisane infusion `1.5–4 g` (`ncsu_tilia_platyphyllos` also notes edible young spring leaves) | [^ema_tiliae_report][^pmc_11747248][^rhs_edible_flowers][^ncsu_tilia_platyphyllos] |
| **Safety & boundaries** | **Zero non-food systemic ornamental pesticide boundary**: NEVER forage municipal/parking/park lindens without documented spray records — arborists apply **imidacloprid, dinotefuran, thiamethoxam, clothianidin, acephate, acetamiprid, abamectin** which translocate into *Tilia* phloem/nectar/blossoms (`>= 90 d` clean hold on young potted nursery trees; note hypersensitive reactivity & trace piperidine alkaloids in `PMC11747248`) | [^oda_bee_brochure][^umass_tilia_aphid][^portland_tilia][^rhs_edible_flowers][^ema_tiliae_addendum][^pmc_11747248] |
| **Sources & gaps** | Strong European pharmacopoeial microscopy, neonicotinoid pollinator forensics, and flavonoid LC-MS data; food-grade systemic pesticide residue half-life curves inside mature *Tilia* blossom tissue remain unquantified | [^ema_tiliae_report][^oda_bee_brochure][^pmc_11747248] |

---

## Identity: *Tilia* blossom-plus-bract vs. *Citrus* lime and adulterants

<a id="tilia-not-citrus-lime-identity"></a>Herbal **lime flower** (*Tiliae flos*) comes strictly from temperate broadleaved **linden** trees (*Tilia* spp.), never tropical evergreen *Citrus* lime trees.[^ema_tiliae_overview] Commercial quality hinges on both **species fidelity** and keeping the **attached pale yellowish-green wing-like (linguiform) bract**, which joins halfway down the flower stem (`2–4 in` long) and stays attached during picking and drying.[^ema_tiliae_report][^oda_bee_brochure] Official EMA pharmacopoeial standards designate *Tilia cordata* Mill., *Tilia platyphyllos* Scop., and their hybrid *Tilia × vulgaris* Heyne (GRIN *T. × europaea* L.), because these bear **glabrous (smooth) or nearly hairless bracts**, lack extra petaloid staminodes, and supply characteristic fragrant volatile oils (`0.02–0.1%`), mucilage (`~3%`), condensed tannins (`>= 2%`), and quercetin/kaempferol glycosides (hyperoside, tiliroside) responsible for smooth golden floral honey-citrus infusions.[^ema_tiliae_report][^pmc_11747248][^grin_cordata][^grin_europaea]

By contrast, European assessment reports expressly flag **silver linden (*Tilia tomentosa*)** and **American basswood (*Tilia americana*)** as unwanted or adulterant substitutes in pharmacopoeial *Tiliae flos*: their flowers hold petaloid staminodes and their bract undersides carry dense `5–8`-rayed stellate trichomes easily seen under hand lens or microscopy.[^ema_tiliae_report]

## Zero non-food systemic pesticide boundary & traffic-dust exclusion

<a id="zero-systemic-neonicotinoid-boundary"></a>Linden carries one of the sharpest **chemical-contamination boundaries** of any edible floral crop because public agencies and commercial landscapers heavily treat ornamental lindens for **aphid honeydew nuisance**.[^umass_tilia_aphid][^portland_tilia] Observe these absolute rules before touching any blossom:

1. **Zero non-food systemic ornamental pesticide boundary (`>= 90-day` nursery hold / absolute urban tree exclusion):** No home synthetic insecticides are cleared for edible blossoms (`rhs_edible_flowers`). Worse, landscape lindens are commonly trunk-injected or soil-drenched with **neonicotinoids (imidacloprid, dinotefuran, thiamethoxam, clothianidin, acetamiprid)** alongside **acephate, abamectin, or emamectin benzoate** to suppress honeydew-dripping aphids (`umass_tilia_aphid`).[^umass_tilia_aphid][^rhs_edible_flowers] Oregon Department of Agriculture forensic investigations proved that systemic neonicotinoids applied to soil or bark **translocate through *Tilia* vascular sap directly into nectar, pollen, and floral tissue**, causing acute bumblebee mass mortalities and prompting Oregon to ban imidacloprid, dinotefuran, thiamethoxam, and clothianidin on *Tilia* regardless of timing or method.[^oda_bee_brochure][^portland_tilia] Therefore, **never harvest public street, median, commercial parking-lot, or apartment-complex lindens unless verified pesticide-free by formal multi-year arborist records** — soil-applied neonicotinoids can persist across multiple seasons, far exceeding a `90-day` container hold on young unsprayed nursery saplings.[^oda_bee_brochure][^rhs_edible_flowers]
2. **Traffic exhaust and heavy-metal particulate exclusion:** Although Cornell notes *Tilia* tolerates gritty urban air (`cornell_tilia`), RHS edible-flower hygiene explicitly excludes blossoms beside busy roads to prevent surface deposition of vehicle brake/exhaust dust.[^cornell_tilia][^rhs_edible_flowers]

## Shade-tree siting, growth & suckering management

<a id="shade-tree-scale-and-soil"></a>Grow *Tilia cordata* (`50–70 ft × 35–50 ft`; USDA Zones `3–7`) or *T. platyphyllos* (`60–80 ft × 30–50 ft`, European height to `~30 m`) as full-scale **canopy orchard or shelterbelt shade trees** sited **`>= 18 m` (`>60 ft`)** clear of structures, utility lines, and high-traffic streets.[^ncsu_tilia_cordata][^ncsu_tilia_platyphyllos][^ema_tiliae_report] Both prefer deep, fertile, moist yet well-drained **neutral-to-alkaline loam**, enduring brief urban dry spells once established while disliking permanently boggy hollows.[^ncsu_tilia_cordata][^ncsu_tilia_platyphyllos][^rhs_tilia_cordata]

Manage structural vigor with light dormant formative pruning and prompt removal of **basal epicormic shoots/suckers** springing from root flares and lower trunks — UK Forestry Commission practice ARN 104 notes repeated clean basal sucker clearing keeps harvestable multi-leader or clear-stem access manageable without tearing bark.[^uk_trees_arn104] Inspect foliage annually for two primary disorders:

- **Linden aphid (*Eucallipterus tiliae*) honeydew & black sooty mold:** Pale winged aphids cluster on leaf undersides during warm summers, raining sticky sugar **honeydew** over flower bracts underneath; airborne black **sooty mold** soon colonizes that sticky glaze (`wsu_linden_aphid`, `umass_tilia_aphid`). Note hairier *T. platyphyllos* leaves often support lower aphid buildup than smooth *T. cordata*, though drought-stressed trees worsen outbreaks; **reject honeydew-sticky or mold-spotted flower clusters outright rather than trying to wash dried tisane blossoms**.[^umass_tilia_aphid][^wsu_linden_aphid][^portland_tilia]
- **Verticillium wilt & nectar-drop confusion:** Sudden sector leaf scorch and vascular wood streaking indicate *Verticillium* wilt (`ncsu_tilia_cordata`), whereas sleepy or dying bumblebees beneath blooming lindens may reflect either natural heavy foraging depletion / disputed sugar-metabolism stress (`oda_bee_brochure`) **or** illicit neonicotinoid contamination — never pick flowers under suspected poisoned trees.[^ncsu_tilia_cordata][^oda_bee_brochure]

## Early-bloom dry-morning harvest, shade drying & tisane safety

<a id="bract-bloom-shade-drying"></a>Harvest *Tilia* inflorescences during the brief May–July window **on a clear, dry morning** once dew has burned off, choosing days when most cream-yellow flowers in the `2–7`-flowered cluster are newly open, still fragrant, and the **glabrous linguiform bract** remains fresh chartreuse-green.[^ema_tiliae_report][^pmc_11747248][^rhs_edible_flowers] Clip clean **whole inflorescences with their attached bract** into airy baskets, shaking out foraging bees gently and inspecting undersides to exclude honeydew stickiness, sooty mold, and brown post-bloom nutlets (keeping foreign matter `<= 2%`).[^ema_tiliae_report][^wsu_linden_aphid]

Spread blossoms **in a thin single layer out of direct sun and heat — in airy shade or cool low-humidity room-temperature racks** (`PMC11747248`): EMA warns that volatile aromatics (`0.02–0.1%`) rapidly degrade if crisp drying is delayed in damp air, while excessive oven heat browns fragile petals and dulls delicate honey fragrance.[^ema_tiliae_report][^pmc_11747248] Seal crisp flower-and-bract clusters in dark glass jars. Traditional EMA oral herbal infusion uses **`1.5–4 g`** steeped dried *Tiliae flos* per cup; observe hypersensitivity contraindications (`ema_tiliae_overview`) and avoid excessive concentrated consumption given recent identification of minor piperidine alkaloids (`tiliine A`, `tiliamine B`, `tilacetine A`) in botanical *T. platyphyllos* / *T. cordata* matrices (`PMC11747248`).[^ema_tiliae_overview][^ema_tiliae_addendum][^pmc_11747248] *(Spring note: NC State records young *T. platyphyllos* leaves as also edible raw in spring salads).*[^ncsu_tilia_platyphyllos]

## Procedures & sources

- Species sourcing, shade-tree clearance, and sucker control: [Site, Establish, and Manage Pesticide-Free Linden Trees](../procedures/establish-linden-flower.md)
- Pesticide/dust/honeydew checks, bract-plus-flower picking, and shade drying: [Harvest, Screen, and Shade-Dry Linden Flowers and Bracts](../procedures/harvest-linden-flower.md)
- Evidence audit, adulterant exclusion, and contamination gaps: [Linden Flower Research](../sources/linden-flower-research.md)

---

## References

[^ema_tiliae_overview]: [European Medicines Agency (HMPC) — Tiliae flos (Lime flower) Monograph Summary](https://www.ema.europa.eu/en/medicines/herbal/tiliae-flos)
[^ema_tiliae_report]: [European Medicines Agency — Assessment Report on Tilia cordata, T. platyphyllos, T. × vulgaris flos](https://www.ema.europa.eu/en/documents/herbal-report/draft-assessment-report-tilia-cordata-miller-tilia-platyphyllos-scop-tilia-x-vulgaris-heyne-or-their-mixtures-flos-first-version_en.pdf)
[^ema_tiliae_addendum]: [European Medicines Agency — Addendum to Assessment Report on Tiliae flos](https://www.ema.europa.eu/en/documents/herbal-report/addendum-assessment-report-tilia-cordata-miller-tilia-platyphyllos-scop-tilia-x-vulgaris-heyne-flos_en.pdf)
[^pmc_11747248]: [Yüksel et al. (2025) — Tilia cordata & T. platyphyllos flower-and-bract chemistry & drying (PMC11747248)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11747248/)
[^oda_bee_brochure]: [Oregon Department of Agriculture — Protecting Pollinators & Linden (Tilia) Neonicotinoid Advisories](https://www.oregon.gov/oda/Documents/Publications/PesticidesPARC/BeeBrochure.pdf)
[^umass_tilia_aphid]: [UMass Extension — Linden Aphid (Eucallipterus tiliae) and Systemic Arboriculture Pesticides](https://www.umass.edu/agriculture-food-environment/landscape/publications-resources/insect-mite-guide/eucallipterus-tiliae)
[^wsu_linden_aphid]: [WSU Hortsense — Linden (Tilia): Linden Aphid & Honeydew Management](https://hortsense.cahnrs.wsu.edu/fact-sheet/lindentilia-linden-aphid/)
[^portland_tilia]: [City of Portland Urban Forestry — Tilia Trees, Aphids, and Neonicotinoid Pesticide Advisory](https://www.portland.gov/trees/news/2023/6/28/tilia-trees-portland-aphids-and-pesticide-advisory)
[^ncsu_tilia_cordata]: [NC State Extension Gardener Plant Toolbox — Tilia cordata (Littleleaf Linden)](https://plants.ces.ncsu.edu/plants/tilia-cordata/)
[^ncsu_tilia_platyphyllos]: [NC State Extension Gardener Plant Toolbox — Tilia platyphyllos (Large-Leaved Linden)](https://plants.ces.ncsu.edu/plants/tilia-platyphyllos/)
[^rhs_tilia_cordata]: [Royal Horticultural Society — Tilia cordata Plant Details](https://www.rhs.org.uk/plants/18225/tilia-cordata/details)
[^rhs_tilia_platyphyllos]: [Royal Horticultural Society — Tilia platyphyllos Plant Details](https://www.rhs.org.uk/plants/18239/tilia-platyphyllos/details)
[^rhs_edible_flowers]: [Royal Horticultural Society — Edible Flowers (pesticide-free boundary and traffic-dust exclusion)](https://www.rhs.org.uk/herbs/edible-flowers)
[^cornell_tilia]: [Cornell University eCommons — Tilia Species Urban Stress & Street-Tree Factsheet](https://ecommons.cornell.edu/entities/publication/95396900-d0a0-487f-affd-4919f77d5402)
[^uk_trees_arn104]: [UK Forestry Commission (ARN 104) — Epicormic Shoot and Sucker Management on Tilia (Lime Trees)](https://www.trees.org.uk/Trees.org.uk/files/c4/c439d44f-19ef-4002-9ad3-4ba293650242.pdf)
[^grin_cordata]: [USDA GRIN-Global — Tilia cordata Mill. Taxonomy (ID 36675)](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=36675)
[^grin_europaea]: [USDA GRIN-Global — Tilia × europaea L. (syn. T. × vulgaris) Taxonomy (ID 36679)](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=36679)
