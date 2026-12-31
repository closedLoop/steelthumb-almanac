---
type: Crop
title: Carob
status: draft
sources:
  - id: grin_carob
    title: "USDA-ARS GRIN-Global: Ceratonia siliqua L."
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=9918
  - id: icraf_carob
    title: "World Agroforestry (Orwa et al. 2009): Ceratonia siliqua Agroforestree Database"
    resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Ceratonia_siliqua.PDF
  - id: pmc_carob_review
    title: "Dahmani et al. 2023 (PMC10537686): Exploring Carob (Ceratonia siliqua L.) Characteristics and Phytochemistry"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10537686/
  - id: pmc_carob_future
    title: "Martins-Loucao et al. 2024 (PMC11085513): Carob - A Mediterranean Resource for the Future"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11085513/
  - id: pmc_carob_drying
    title: "Benkovic et al. 2016 (PMC5253987): Assessment of Drying Characteristics and Texture of Carob Pods and Seeds"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5253987/
  - id: fao_carob_gum
    title: "FAO/WHO JECFA 2008: Carob Bean Gum Chemical and Technical Assessment"
    resource: https://www.fao.org/fileadmin/templates/agns/pdf/jecfa/cta/69/Carob_bean_gum.pdf
  - id: morton_carob
    title: "Purdue NewCROP (Morton 1987): Carob"
    resource: https://www.hort.purdue.edu/newcrop/morton/carob.html
  - id: ncsu_carob
    title: "NC State Extension Plant Toolbox: Ceratonia siliqua"
    resource: https://plants.ces.ncsu.edu/plants/ceratonia-siliqua/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  category: fruit-and-nut
  taxon: Ceratonia siliqua
  notes: "Mediterranean evergreen tree legume (subfamily Caesalpinioideae) bearing indehiscent sugar-rich pods used separately for roasted pulp flour (theobromine-free cocoa alternative) and hard-seed endosperm locust bean gum (E410)."
  claims:
    - id: carob-climate-drought-limits
      kind: descriptive
      statement: Carob (Ceratonia siliqua) is a frost-sensitive Mediterranean evergreen tree (USDA Zones 9-11, typically 0 to 500 m elevation) that survives with 250 mm annual rainfall but requires 350 mm for fruit set and 500 to 550 mm (or supplemental irrigation) for commercial yields.
      quantity:
        property: minimum commercial annual precipitation
        min: 500
        max: 550
        unit: mm
      evidence:
        - source_id: grin_carob
          relation: supports
          locator: Accepted taxonomy and Mediterranean origin
        - source_id: icraf_carob
          relation: supports
          locator: Altitude 0-500 m, frost sensitivity, 350 mm set vs 500-550 mm crop
        - source_id: ncsu_carob
          relation: supports
          locator: Hardiness Zones 9-11 and full sun
    - id: carob-soil-ph-non-n-fixing
      kind: descriptive
      statement: Carob grows well on calcareous, rocky, sandy-loam, and saline soils (up to ~2 to 2.32 g/L NaCl) across pH 6.2 to 8.6 using a deep pivoting taproot up to 18 m, fails in acidic or waterlogged ground, and unlike many legumes does not fix atmospheric nitrogen via root nodules.
      quantity:
        property: soil pH range
        min: 6.2
        max: 8.6
        unit: pH
      evidence:
        - source_id: pmc_carob_review
          relation: supports
          locator: Soil pH 6.2-8.6, 18 m taproot, NaCl tolerance, and wet/acid intolerance
        - source_id: pmc_carob_future
          relation: supports
          locator: Non-nitrogen-fixing Caesalpinioideae biology and N/water limits
        - source_id: icraf_carob
          relation: supports
          locator: Waterlogging intolerance and limestone hillside adaptation
    - id: carob-sex-types-autumn-bloom
      kind: descriptive
      statement: Cultivated carob exhibits dioecious female and male trees alongside hermaphroditic trees, blooming uniquely in autumn (September to November) on >=2-year-old wood via insect pollination (bees, flies, wasps, and nocturnal moths attracted by nectar and male/hermaphrodite odor).
      evidence:
        - source_id: icraf_carob
          relation: supports
          locator: Trioecious/dioecious floral types, Sept-Nov bloom, insect vectors
        - source_id: pmc_carob_review
          relation: supports
          locator: Cauliflorous 15-40-flower racemes on >=2-year stems
        - source_id: pmc_carob_future
          relation: supports
          locator: Interspersing males vs hermaphrodite cultivars
    - id: carob-spacing-and-juvenility
      kind: descriptive
      statement: Dryland carob orchards use wide spacing (100 to 175 trees/ha in the cited historical guidance; its layout conversion is inconsistent), grafted cultivars begin commercial bearing 6 to 7 years after planting, and trees need minimal pruning beyond deadwood clearing.
      quantity:
        property: dryland orchard planting density
        min: 100
        max: 175
        unit: trees/ha
        basis: Historical poor-soil Mediterranean coastal dryland guidance; not an exact conversion of the source layout distances.
      evidence:
        - source_id: icraf_carob
          relation: supports
          locator: Tree Management, page 5; density and layout figures are not exact equivalents
        - source_id: pmc_carob_future
          relation: supports
          locator: 6-7 years to commercial bearing on grafted trees
    - id: carob-dry-pod-harvest-moisture
      kind: recommendation
      statement: Harvest year-old leathery brown pods in dry late-summer weather before autumn rains cause
        spoilage, take care not to strip concurrent September-November flowers; a validated home drying/storage
        endpoint remains unresolved.
      evidence:
      - source_id: pmc_carob_future
        relation: supports
        locator: Negative yield and quality effect of autumn rainfall
      - source_id: morton_carob
        relation: supports
        locator: Pre-rain harvest and blossom protection during shaking
    - id: carob-pulp-vs-seed-lbg
      kind: descriptive
      statement: Mature carob pods consist of 80 to 90% sugar-rich pericarp/mesocarp pulp (48 to 56% total sugars, theobromine- and caffeine-free cocoa substitute) and 10 to 20% hard seeds (8 to 12% in grafted pulp cultivars vs. 16 to 20% in wild types) whose separated endosperm yields locust bean gum (LBG, E410 galactomannan, ~20 kg gum per 100 kg seeds).
      evidence:
        - source_id: pmc_carob_drying
          relation: supports
          locator: Pod mass split (80-90% pulp vs 10-20% seeds) and kibbling separation
        - source_id: fao_carob_gum
          relation: supports
          locator: E410 galactomannan from dehusked germ-free seed endosperm
        - source_id: icraf_carob
          relation: supports
          locator: 48-56% sugars and 20 kg pure dry gum per 100 kg seeds
        - source_id: pmc_carob_review
          relation: supports
          locator: 8-12% grafted vs 16-20% wild seed fractions
    - id: carob-diagnostics-pests-rats
      kind: recommendation
      statement: Investigate wilted limbs and damaged pods by distinguishing leopard moth (Zeuzera pyrina) wood boring, debarking by orchard rats (Rattus spp.) and gophers (Pitymys spp.), powdery mildew (Oidium ceratoniae), and pre-harvest carob moth (Myelois ceratoniae) infestations inside ripe pods.
      evidence:
        - source_id: icraf_carob
          relation: supports
          locator: Zeuzera pyrina, Myelois ceratoniae, Asphondylia, Oidium, gophers, and rats
    - id: carob-seed-tannin-safety
      kind: descriptive
      statement: Whole raw pods enclose rock-hard 8-to-10-mm seeds capable of fracturing teeth or posing
        a choking hazard, ripe pulp contains 16 to 20% dry-weight condensed tannins (astringent when immature/damp),
        and rain-soaked pods spoil with mold and fermentation; also verify Ceratonia siliqua separately
        from unrelated Prosopis ("algarrobo") species.
      evidence:
      - source_id: icraf_carob
        relation: supports
        locator: Hard glossy seeds, 16-20% dry-weight condensed tannins
      - source_id: pmc_carob_review
        relation: supports
        locator: Hard seed traits and Prosopis "algarrobo" common-name confusion
---

# Carob

[Cypriot names and landrace evidence](../guides/carob-cyprus-landrace-identity.md) explains why local names, genetic groupings and nursery identity require separate records.

Carob (*Ceratonia siliqua* L.) is an ancient evergreen leguminous tree (family Fabaceae, subfamily Caesalpinioideae) valued for drought resilience and dual-fraction pods used in pulp flour and locust bean gum [^grin_carob] [^icraf_carob] [^pmc_carob_review]. Successful production hinges on sex-type pollination planning, gentle container planting of taproot stock, dry harvest ahead of autumn rains while sparing active flowers, and clean kibbling separation of sweet pulp from hard seed endosperm [^icraf_carob] [^pmc_carob_drying] [^fao_carob_gum].

## Quick reference

| Facet | Summary | Details |
| :--- | :--- | :--- |
| **Material** | Evergreen *C. siliqua* female, hermaphrodite, or male cultivars (`Santa Fe`, `Clifford`, `Sfax`, `Tylliria`) | [Sex types](#carob-sex-types-autumn-bloom), [Establish procedure](../procedures/establish-carob.md) |
| **Site, soil, and pH** | Full sun; pH 6.2-8.6 calcareous/sandy loam; Zones 9-11; 350 mm min set / 500-550 mm commercial rain; **not N-fixing** | [Climate](#carob-climate-drought-limits), [Soil & N biology](#carob-soil-ph-non-n-fixing) |
| **Planting, spacing, and propagules** | Historical 100–175 trees/ha; [layout discrepancy](../procedures/establish-carob.md#spacing-source-boundary); plant gently from containers; intersperse male/hermaphrodites with females; 6-7 yr to commercial yield | [Spacing](#carob-spacing-and-juvenility), [Establish procedure](../procedures/establish-carob.md) |
| **Care, pruning, and training** | Minimal pruning to preserve cauliflorous >=2-yr fruiting spurs; irrigate young stands cleanly without waterlogging | [Spacing & pruning](#carob-spacing-and-juvenility), [Establish procedure](../procedures/establish-carob.md) |
| **Diagnostics & Investigate** | Separate rat limb-bark stripping and leopard moth trunk boring from carob moth larval pod tunneling, midge stunting, or powdery mildew | [Diagnostics](#carob-diagnostics-pests-rats) |
| **Harvest & Postharvest** | Pick/knock dry pods late summer before rain rot (spare Sept-Nov flowers); home drying/storage endpoint unresolved; kibble pulp flour (80-90%) vs. seeds -> LBG (E410) | [Harvest & moisture](#carob-dry-pod-harvest-moisture), [Pulp vs. LBG](#carob-pulp-vs-seed-lbg), [Harvest procedure](../procedures/harvest-carob.md) |
| **Safety & Handling** | Remove rock-hard 8-10 mm seeds before milling/biting pods; discard rain-molded/fermented pods; note 16-20% pulp tannins & separate *Ceratonia* from *Prosopis* (`"algarrobo"`) | [Safety & lookalikes](#carob-seed-tannin-safety) |
| **Sources & Gaps** | 8 source records; drying interpretation corrected, broader citation audit pending; U.S. cultivar chill/heat thresholds and small-scale kibbling sieve tolerances remain open | [Research notes](../sources/carob-research.md) |

## Ecology, sex types, and nitrogen biology

<a id="carob-climate-drought-limits"></a>*Ceratonia siliqua* thrives in warm, frost-free coastal and low-altitude Mediterranean climates (USDA Zones 9–11, mainly 0–500 m), surviving as little as 250 mm of annual rainfall while needing ~350 mm for fruit set and 500 to 550 mm (or supplemental summer watering) for full commercial yields [^icraf_carob] [^ncsu_carob].

<a id="carob-soil-ph-non-n-fixing"></a>Trees grow a deep taproot reaching up to 18 m through rocky limestone and sandy loams from pH 6.2 to 8.6 and tolerate brackish salinity (2–2.32 g/L NaCl), **but fail in acidic or poorly drained soils** [^pmc_carob_review] [^icraf_carob]. Critically for fertility planning, unlike papilionoid legumes, **carob does not fix atmospheric nitrogen via root nodules** and relies on available soil nitrogen and organic matter supported by mycorrhizal fungi [^pmc_carob_future].

<a id="carob-sex-types-autumn-bloom"></a>Carob is functionally dioecious-to-trioecious: individual cultivars bear female, male, or hermaphroditic flowers—uniquely blooming in **autumn (September to November)** on stems 2 years or older—pollinated by bees, flies, wasps, and nocturnal moths attracted to nectar and semen-scented male/hermaphrodite inflorescences [^icraf_carob] [^pmc_carob_review]. Because female bloom spans 3 to 4 months and male trees have shorter flowering windows, female orchards require interspersed male and hermaphroditic pollinators unless self-fertile hermaphrodite clones (`Santa Fe`, `Clifford`) are selected [^icraf_carob] [^morton_carob] [^pmc_carob_future].

<a id="carob-spacing-and-juvenility"></a>Dryland groves typically plant 100 to 175 trees/ha (the source’s layout conversion is inconsistent; see the [spacing boundary](../procedures/establish-carob.md#spacing-source-boundary)), reach commercial fruiting around 6 to 7 years on grafted trees, and require very little structural pruning once scaffolds form [^icraf_carob] [^pmc_carob_future]. See [Establish carob orchards](../procedures/establish-carob.md).

## Pod harvest, pulp-vs-seed separation, diagnostics, and safety

<a id="carob-dry-pod-harvest-moisture"></a>Pods require nearly a full year to ripen into leathery, dark brown fruits (10–30 cm long) [^icraf_carob]. Harvest promptly in dry late summer to early autumn **before autumn rain initiates fungal rot and fermentation**, avoid knocking off concurrent Sept–Nov flower racemes that set next year's crop, and use a separately validated drying/storage method (still unresolved here) [^pmc_carob_future] [^morton_carob] [^pmc_carob_drying].

<a id="carob-pulp-vs-seed-lbg"></a>Do not grind whole pods indiscriminately—kibble dried pods to separate two sharply distinct food fractions [^pmc_carob_drying] [^fao_carob_gum] [^icraf_carob] [^pmc_carob_review]:

- **Pod pulp (pericarp/mesocarp, 80–90% of pod mass):** Contains 48–56% total sugars and dietary fiber with zero caffeine or theobromine; roasted and milled into sweet carob flour/powder (`46%` sugar, `7%` protein) or extracted for syrup (`"dibs"`) [^icraf_carob] [^pmc_carob_drying] [^pmc_carob_future]. Grafted dessert/pulp cultivars have lower seed proportions (8–12%) than wild seedling trees (16–20%) [^pmc_carob_review].
- **Hard seeds (kernels, 10–20% of pod mass):** Too hard for flour milling directly; mechanically dehusked (thermal-mechanical or dilute acid treatment), degermed (removing embryo flour high in `20%` protein and gluten-like `caroubin`), and milled strictly from the **endosperm** to produce **locust bean gum (LBG / E410)** galactomannan hydrocolloid (`~20 kg` dry gum per `100 kg` seeds) [^fao_carob_gum] [^pmc_carob_future] [^icraf_carob]. See [Harvest, dry, and kibble carob](../procedures/harvest-carob.md).

<a id="carob-diagnostics-pests-rats"></a>Diagnose canopy damage by looking first at limbs and pods: rats (*Rattus* spp.) strip bark right around old limbs causing sudden dead branches (`girdling`), gophers (*Pitymys*) chew young roots, leopard moth (*Zeuzera pyrina*) larvae bore trunks/young wood, carob moth (*Myelois ceratoniae*) tunnels ripening pods before harvest, and carob midge (*Asphondylia*) or *Oidium ceratoniae* mildew disfigure pods and shoots [^icraf_carob].

<a id="carob-seed-tannin-safety"></a>Inspect whole pods before chewing: intact 8–10 mm stony seeds fracture teeth easily and present choking hazards, immature or damp pulp carries 16–20% dry-weight astringent condensed tannins, rain-soaked pods can spoil, and regional names such as `"algarrobo"` in Spanish sometimes denote unrelated *Prosopis* mesquites rather than *Ceratonia siliqua* [^icraf_carob] [^pmc_carob_review] [^pmc_carob_drying].

[^grin_carob]: USDA-ARS GRIN-Global taxon detail for *Ceratonia siliqua* L. (https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=9918)
[^icraf_carob]: World Agroforestry (Orwa et al. 2009): *Ceratonia siliqua Agroforestree Database* (https://apps.worldagroforestry.org/treedb/AFTPDFS/Ceratonia_siliqua.PDF)
[^pmc_carob_review]: Dahmani et al. 2023 (PMC10537686): *Exploring Carob (Ceratonia siliqua L.): A Comprehensive Assessment of Its Characteristics, Ethnomedicinal Uses, Phytochemical Aspects, and Pharmacological Activities* (https://pmc.ncbi.nlm.nih.gov/articles/PMC10537686/)
[^pmc_carob_future]: Martins-Loucao et al. 2024 (PMC11085513): *Carob: A Mediterranean Resource for the Future* (https://pmc.ncbi.nlm.nih.gov/articles/PMC11085513/)
[^pmc_carob_drying]: Benkovic et al. 2016 (PMC5253987): *Assessment of Drying Characteristics and Texture in Relation with Micromorphological Traits of Carob (Ceratonia siliqua L.) Pods and Seeds* (https://pmc.ncbi.nlm.nih.gov/articles/PMC5253987/)
[^fao_carob_gum]: FAO/WHO JECFA 2008: *Carob Bean Gum Chemical and Technical Assessment* (https://www.fao.org/fileadmin/templates/agns/pdf/jecfa/cta/69/Carob_bean_gum.pdf)
[^morton_carob]: Purdue NewCROP (Morton 1987): *Carob* (https://www.hort.purdue.edu/newcrop/morton/carob.html)
[^ncsu_carob]: NC State Extension Plant Toolbox: *Ceratonia siliqua* (https://plants.ces.ncsu.edu/plants/ceratonia-siliqua/)
