---
type: Crop
title: 'Honeybush (Cyclopia spp.)'
description: 'Cape Floristic Region endemic fynbos legume shrubs (Cyclopia intermedia, C. genistoides, C. subternata) adapted to acidic low-phosphorus sandstone and coastal sands, processed by chopping and high-temperature oxidation for caffeine-free honey-scented herbal tea.'
status: draft
sources:
  - id: grin_cyclopia
    title: 'USDA-ARS GRIN-Global: Cyclopia genistoides (L.) Vent.'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=437556'
  - id: sanbi_genus_cyclopia
    title: 'SANBI PlantZAfrica: Cyclopia Vent. (Genus Profile)'
    resource: 'https://pza.sanbi.org/genus/cyclopia'
  - id: sanbi_genistoides
    title: 'SANBI PlantZAfrica: Cyclopia genistoides'
    resource: 'https://pza.sanbi.org/cyclopia-genistoides'
  - id: redlist_intermedia
    title: 'SANBI Red List of South African Plants: Cyclopia intermedia (Bergtee)'
    resource: 'https://redlist.sanbi.org/species.php?species=439-30'
  - id: redlist_subternata
    title: 'SANBI Red List of South African Plants: Cyclopia subternata (Vleitee)'
    resource: 'https://redlist.sanbi.org/species.php?species=439-64'
  - id: redlist_genistoides
    title: 'SANBI Red List of South African Plants: Cyclopia genistoides'
    resource: 'https://redlist.sanbi.org/species.php?species=439-66'
  - id: fajinmi_2023
    title: 'Propagation of South African Medicinal Plants: A Challenge to Conservation and Commercialization'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10007054/'
  - id: lemaire_2016
    title: 'Biogeographical Patterns of Legume-Nodulating Burkholderia spp.: from African Fynbos to Continental Scales'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4988186/'
  - id: lambers_2006
    title: 'Root Structure and Functioning for Efficient Acquisition of Phosphorus: Matching Morphological and Physiological Traits'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC2806175/'
  - id: lambers_2013
    title: 'Phosphorus nutrition of phosphorus-sensitive Australian native plants: threats to plant communities in a global biodiversity hotspot'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4732436/'
  - id: omoruyi_2023
    title: 'Biocontrol of Fusarium Species Utilizing Indigenous Rooibos and Honeybush Extracts'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10269529/'
  - id: im_2014
    title: 'Inhibitory Effect of Non-Fermented and Fermented Cyclopia intermedia Extracts on Skin Wrinkle Formation'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4232710/'
  - id: vanschoor_2025
    title: 'The Impact of Water Quality on the Volatile Profile, Chemical Composition, and Sensory Attributes of Honeybush (Cyclopia spp.) Infusion'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12663755/'
  - id: mahlare_2023
    title: 'Proteome Analysis of Cyclopia subternata Under Water-Deficit Stress'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10255181/'
  - id: pmc7231271
    title: 'Characterization of the Volatile Profile and Sensory Attributes of Commercial Honeybush Tea Blends'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7231271/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop_group: herb-spice-flower
  relations: []
  claims:
    - id: honeybush-fynbos-species-complex
      kind: descriptive
      statement: 'Honeybush herbal tea is produced primarily from wild-harvested and cultivated South African Cape Floristic Region legumes in the genus Cyclopia (Fabaceae, tribe Podalyrieae), led commercially by C. intermedia (bergtee), C. subternata (vleitee), and C. genistoides (kustee), plus regional C. sessiliflora (Heidelbergtee).'
      evidence:
        - source_id: grin_cyclopia
          relation: supports
          locator: 'Taxon classification (Fabaceae tribe Podalyrieae)'
        - source_id: sanbi_genus_cyclopia
          relation: supports
          locator: 'Genus overview (23 Cape Floristic Region fynbos species)'
        - source_id: sanbi_genistoides
          relation: supports
          locator: 'Uses and common species section'
        - source_id: pmc7231271
          relation: supports
          locator: 'Introduction (commercial blends of C. intermedia, C. subternata, C. genistoides)'
    - id: honeybush-fire-strategy-species-split
      kind: descriptive
      statement: 'Honeybush tea species differ sharply in fire and cutting regeneration: C. intermedia and C. genistoides form subterranean woody lignotubers and resprout after fire or cutting, whereas C. subternata is a single-stemmed obligate reseeder reaching up to 3.2 m that is killed by fire and suffers high mortality under severe harvesting.'
      applicability:
        conditions:
          - 'management and harvest intensity calibrated to species lignotuber presence'
      evidence:
        - source_id: sanbi_genistoides
          relation: supports
          locator: 'Growing Cyclopia genistoides (thick woody rootstock resprouting after fire)'
        - source_id: redlist_intermedia
          relation: supports
          locator: 'Biology and threats (mountain sandstone resprouter, 50-year generation)'
        - source_id: redlist_subternata
          relation: supports
          locator: 'Description and population notes (obligate reseeder, up to 3.2 m tall)'
        - source_id: redlist_genistoides
          relation: supports
          locator: 'Habitat and life history (lowland resprouter, well cultivated)'
    - id: honeybush-acidic-low-p-edaphic-niche
      kind: recommendation
      statement: 'Grow honeybush exclusively on very acidic (pH 3.5-5.0 sowing/rooting range), free-draining, nutrient-poor quartzitic sandstone or sandy fynbos soils in full sun, avoiding lime, severe frost, stagnant drainage, and elevated phosphorus fertilization.'
      quantity:
        property: sowing-medium-ph
        min: 3.5
        max: 5.0
        unit: pH
        basis: 'recommended Cyclopia propagation and coastal sand substrate acidity'
      applicability:
        conditions:
          - 'full sun and frost-free or mild Mediterranean coastal to mountain climates'
          - 'non-calcareous quartzitic sandstone or acid coastal sand'
      evidence:
        - source_id: sanbi_genistoides
          relation: supports
          locator: 'Growing Cyclopia genistoides (pH 3.5-5, full sun, severe frost sensitivity)'
        - source_id: lambers_2006
          relation: qualifies
          locator: 'Fynbos low-P specialization and cluster-root/P-sensitivity ecology'
        - source_id: lambers_2013
          relation: qualifies
          locator: 'Phosphorus toxicity in P-sensitive flora and Phytophthora interactions'
    - id: honeybush-burkholderia-symbiosis
      kind: descriptive
      statement: 'Like other Cape Podalyrieae legumes, Cyclopia species nodulate with acid-tolerant beta-rhizobial Burkholderia symbionts native to fynbos soils and can fail to nodulate in uninoculated non-fynbos soils.'
      applicability:
        conditions:
          - 'plantings established outside native Western/Eastern Cape fynbos soils'
      evidence:
        - source_id: lemaire_2016
          relation: supports
          locator: 'Results and cross-inoculation experiments (Cape fynbos Burkholderia host specificity)'
    - id: honeybush-hard-seed-scarification-and-cuttings
      kind: recommendation
      statement: 'Untreated Cyclopia seed averages at most 15% germination due to hard seed-coat dormancy; sink-test fresh pods, scarify mechanically with sandpaper or acid plus Kirstenbosch smoke extract before acidic sowing with damping-off fungicide, or root semi-hard tip cuttings of resprouting C. genistoides using Seradix No. 2 hormone while noting variable rooting across other Cyclopia species.'
      quantity:
        property: unpretreated-seed-germination
        min: 0
        max: 15
        unit: '%'
        basis: 'reported upper bound without scarification, cold stratification, or smoke treatment'
      evidence:
        - source_id: sanbi_genistoides
          relation: supports
          locator: 'Propagation by seed and tip cuttings (float test, scarification, smoke, Seradix 2)'
        - source_id: fajinmi_2023
          relation: supports
          locator: 'Cyclopia propagation section (<=15% untreated germination, cutting rooting variability)'
    - id: honeybush-wild-harvest-conservation-pressure
      kind: recommendation
      statement: 'Wild populations supply roughly 80-85% of commercial C. intermedia harvest and ~10% via C. subternata, placing all three primary species at Near Threatened conservation status when cut on damaging 1-2 year rotations; prioritize nursery-propagated C. genistoides and regulated sustainable harvest intervals over wild stripping.'
      evidence:
        - source_id: redlist_intermedia
          relation: supports
          locator: 'Threats (Near Threatened; ~85% wild crop; unsustainable 1-2 year cutting intervals)'
        - source_id: redlist_subternata
          relation: supports
          locator: 'Assessment (Near Threatened; ~10% wild crop; mortality from premature cutting/fire)'
        - source_id: redlist_genistoides
          relation: supports
          locator: 'Population and utilization (well cultivated; minimal legal wild harvest)'
        - source_id: fajinmi_2023
          relation: supports
          locator: 'Commercial wild-harvest reliance (~80% overall)'
    - id: honeybush-high-heat-oxidation-vs-green
      kind: descriptive
      statement: 'Traditional dark amber honeybush requires finely chopping, wetting, and oxidizing harvested shoots in turning heaps or heated ovens at 60-70 degC followed by sun-drying, whereas omitting oxidation yields unfermented green honeybush that retains more than double the total extractable polyphenols in C. subternata (9.105 vs 4.333 g/100 g extract).'
      quantity:
        property: fermentation-oven-temperature
        min: 60
        max: 70
        unit: degC
        basis: 'oven oxidation temperature for traditional fermented dark honeybush'
      evidence:
        - source_id: sanbi_genistoides
          relation: supports
          locator: 'History and processing (chopping, wetting, heap or 60-70 C oven fermentation, sun drying)'
        - source_id: omoruyi_2023
          relation: supports
          locator: 'Table 1 HPLC-DAD polyphenols (unfermented 9.105 vs fermented 4.333 g/100 g C. subternata extract)'
        - source_id: im_2014
          relation: supports
          locator: 'Materials and bioassay contrast (fermented vs non-fermented C. intermedia)'
    - id: honeybush-soft-acidic-brewing-water
      kind: recommendation
      statement: 'Brew oxidized honeybush with reverse-osmosis or soft, low-mineral water at pH 5.3-7.8 (conductivity <10 mS/m); alkaline mineralized water (pH 8.3, EC >10 mS/m) darkens the liquor, suppresses mangiferin and iriflophenone glucoside extraction, and degrades honey-floral notes into date-pudding off-aromas.'
      quantity:
        property: brewing-water-ph
        min: 5.3
        max: 7.8
        unit: pH
        basis: 'range preserving floral honey aroma and soluble xanthones/benzophenones vs pH 8.3 hard water'
      evidence:
        - source_id: vanschoor_2025
          relation: supports
          locator: 'Water chemistry, phenolic solubility, and sensory descriptive results'
---

# Honeybush (*Cyclopia* spp.)

<a id="honeybush-fynbos-species-complex"></a>Honeybush is a caffeine-free herbal tea derived from woody shrub legumes in the South African endemic genus *Cyclopia* (*Fabaceae*, tribe Podalyrieae), native exclusively to the Cape Floristic Region's fynbos biome from the Cederberg mountains southward and eastward to Port Elizabeth.[^grin_cyclopia][^sanbi_genus_cyclopia] Out of 23 recognized species, commercial production and trade blends rely primarily on *C. intermedia* (*bergtee* / mountain tea), *C. subternata* (*vleitee* / marsh tea), and *C. genistoides* (*kustee* / coastal tea), with smaller regional use of *C. sessiliflora* (*Heidelbergtee*).[^sanbi_genistoides][^pmc7231271]

<a id="honeybush-fire-strategy-species-split"></a>Species identity dictates both pruning tolerance and fire survival. *Cyclopia intermedia* and *C. genistoides* develop thick subterranean woody rootstocks (**lignotubers**) that resprout vigorously after fire or harvesting, whereas *C. subternata* is a single-stemmed **obligate reseeder** (reaching up to `3.2 m` tall on wet mountain sandstone seeps) that lacks a lignotuber and dies outright if killed back by fire or overly destructive cutting.[^sanbi_genistoides][^redlist_intermedia][^redlist_subternata]

## Quick Reference

| Attribute | Summary |
| --- | --- |
| Material | Shrubby Cape fynbos legumes: *Cyclopia intermedia* (mountain resprouter), *C. genistoides* (coastal resprouter), *C. subternata* (seepage reseeder to `3.2 m`)[^sanbi_genus_cyclopia][^redlist_intermedia][^redlist_subternata] |
| Site, Soil & pH | Deep, free-draining, acidic quartzitic sandstone or coastal sand fynbos, `pH 3.5–5.0` propagation substrate, full sun, frost-sensitive; zero lime or high-P fertilizer[^sanbi_genistoides][^lambers_2006] |
| Propagation & Planting | Float-test seed; sandpaper or sulfuric-acid scarify + smoke extract (`<=15%` untreated germination); fungicide at emergence; *C. genistoides* tip cuttings with `Seradix No. 2`[^sanbi_genistoides][^fajinmi_2023] |
| Care & Fertility | Acid-tolerant Cape *Burkholderia* N2-fixing symbionts needed on non-fynbos soils; low-P nutrition; avoid cutting *C. subternata* into dead old wood[^lemaire_2016][^redlist_subternata] |
| Diagnostics & Investigate | Seedling damping-off in poorly drained media (treat early); check white water-stress shoot dieback (*C. subternata* drought proteome response); inspect root rot if over-irrigated or P-enriched[^sanbi_genistoides][^lambers_2013][^mahlare_2023] |
| Harvest & Curing | Chop leaves + tender shoots, wet, oxidize in heaps or **`60–70 °C`** oven + sun-dry (fermented dark tea); omit heat oxidation for high-polyphenol green (`9.105` vs `4.333 g/100 g`)[^sanbi_genistoides][^omoruyi_2023] |
| Safety & Conservation | All 3 core species Near Threatened from `1–2 yr` wild stripping (~80–85% wild crop in *C. intermedia*); brew fermented cup in soft water (`pH 5.3–7.8`, `EC <10 mS/m`)[^redlist_intermedia][^vanschoor_2025] |
| Sources & Gaps | [Honeybush Sources](../sources/honeybush-research.md); open gaps: verified commercial oven oxidation duration (`h`), planting spacing (`t/ha`), and fungal root-rot keys |

## Botanical Specialization & Nitrogen Symbiosis

<a id="honeybush-acidic-low-p-edaphic-niche"></a>Like co-evolved fynbos shrubs, *Cyclopia* species demand full sun, well-drained coarse quartzitic or sandstone sands at strongly acidic `pH 3.5–5.0` in nursery mixes, and cold-to-mild frost-free winters.[^sanbi_genistoides] On oligotrophic fynbos substrates, phosphorus-excess fertilization disrupts low-P adaptations and elevates susceptibility to *Phytophthora cinnamomi* root disease, while poorly drained pots trigger lethal seedling damping-off.[^lambers_2006][^lambers_2013][^sanbi_genistoides] Across water-deficit periods on *C. subternata*, phenylpropanoid and starch-mobilizing pathways upregulate (`mahlare_2023`), though nursery seedlings and coastal *C. subternata* seepage ecotypes remain intolerant of prolonged drought before establishment.[^mahlare_2023][^redlist_subternata]

<a id="honeybush-burkholderia-symbiosis"></a>Taxonomically in tribe Podalyrieae, *Cyclopia* associates with specialized acid-tolerant **beta-rhizobial *Burkholderia*** soil bacteria rather than standard agricultural *Rhizobium* or *Bradyrhizobium* strains; cross-inoculation studies confirm Cape fynbos legumes fail to nodulate in naive non-fynbos soils lacking compatible symbionts.[^lemaire_2016] See [Establish Honeybush](../procedures/establish-honeybush.md) for nursery pretreatment, inoculation notes, and species-specific field setup.

## Propagation, Conservation & Processing Contrast

<a id="honeybush-hard-seed-scarification-and-cuttings"></a>Natural germination without seed-coat treatment rarely exceeds `15%`, requiring physical/acid scarification and smoke cues immediately prior to acidic sowing.[^fajinmi_2023][^sanbi_genistoides] Vegetative **tip cuttings** succeed best in *C. genistoides* treated with `Seradix No. 2`, whereas adventitious rooting remains erratic or poor in several sibling honeybush species.[^sanbi_genistoides][^fajinmi_2023]

<a id="honeybush-wild-harvest-conservation-pressure"></a>Because *C. intermedia* still derives roughly `85%` of its commercial volume from wild mountain stands (and honeybush overall ~80%), repeated `1–2 year` wild cutting intervals alongside alien *Acacia* and *Pinus* invasion have pushed *C. intermedia*, *C. subternata*, and wild *C. genistoides* onto SANBI's **Near Threatened** Red List—with cultivated plantations of *C. genistoides* now anchoring sustainable supply.[^redlist_intermedia][^redlist_subternata][^redlist_genistoides][^fajinmi_2023]

<a id="honeybush-high-heat-oxidation-vs-green"></a>Unlike rooibos's primarily ambient bruising/sweating piles, traditional honeybush oxidation uses elevated temperatures—either large self-heating heaps or **`60–70 °C` curing ovens**—on finely chopped, wetted leaves and stems before sun-drying, transforming grassy phenolics into sweet, woody, floral-honey notes rich in xanthones (`mangiferin`, `isomangiferin`), benzophenones (`iriflophenone` glucosides), and flavanones (`eriocitrin`, `hesperidin`).[^sanbi_genistoides][^omoruyi_2023][^pmc7231271] Omitting high-heat fermentation preserves higher phenolic titers (`9.105 g/100 g` vs `4.333 g/100 g` extract in *C. subternata*) for green honeybush.[^omoruyi_2023][^im_2014] <a id="honeybush-soft-acidic-brewing-water"></a>At the cup stage, soft low-mineral water (`pH 5.3–7.8`, `EC < 10 mS/m`) preserves floral honey notes and soluble polyphenols, whereas alkaline hard water (`pH 8.3`, `EC > 10 mS/m`) suppresses xanthone extraction and induces undesirable `'date pudding'` off-flavors.[^vanschoor_2025] See [Harvest and Cure Honeybush](../procedures/harvest-honeybush.md) and [Honeybush Sources](../sources/honeybush-research.md) for detailed workflows and source gaps.

[^grin_cyclopia]: USDA-ARS GRIN-Global — *Cyclopia genistoides* taxonomy: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=437556
[^sanbi_genus_cyclopia]: SANBI PlantZAfrica — *Cyclopia* Vent.: https://pza.sanbi.org/genus/cyclopia
[^sanbi_genistoides]: SANBI PlantZAfrica — *Cyclopia genistoides* (Liesl van der Walt): https://pza.sanbi.org/cyclopia-genistoides
[^redlist_intermedia]: SANBI Red List — *Cyclopia intermedia*: https://redlist.sanbi.org/species.php?species=439-30
[^redlist_subternata]: SANBI Red List — *Cyclopia subternata*: https://redlist.sanbi.org/species.php?species=439-64
[^redlist_genistoides]: SANBI Red List — *Cyclopia genistoides*: https://redlist.sanbi.org/species.php?species=439-66
[^fajinmi_2023]: Fajinmi et al. (2023) — *Propagation of South African Medicinal Plants*: https://pmc.ncbi.nlm.nih.gov/articles/PMC10007054/
[^lemaire_2016]: Lemaire et al. (2016) — *Cape Fynbos Legume-Nodulating Burkholderia*: https://pmc.ncbi.nlm.nih.gov/articles/PMC4988186/
[^lambers_2006]: Lambers et al. (2006) — *Phosphorus Acquisition and Root Structure*: https://pmc.ncbi.nlm.nih.gov/articles/PMC2806175/
[^lambers_2013]: Lambers et al. (2013) — *Phosphorus Nutrition & Toxicity in Native Flora*: https://pmc.ncbi.nlm.nih.gov/articles/PMC4732436/
[^omoruyi_2023]: Omoruyi & Volschenk (2023) — *Rooibos and Honeybush Polyphenols & Biocontrol*: https://pmc.ncbi.nlm.nih.gov/articles/PMC10269529/
[^im_2014]: Im et al. (2014) — *Non-Fermented and Fermented Cyclopia intermedia Extracts*: https://pmc.ncbi.nlm.nih.gov/articles/PMC4232710/
[^vanschoor_2025]: van Schoor et al. (2025) — *Water Quality Impact on Honeybush Infusions*: https://pmc.ncbi.nlm.nih.gov/articles/PMC12663755/
[^mahlare_2023]: Mahlare et al. (2023) — *Cyclopia subternata Water-Deficit Proteome*: https://pmc.ncbi.nlm.nih.gov/articles/PMC10255181/
[^pmc7231271]: Commercial Honeybush Volatiles and Sensory Lexicon (2020): https://pmc.ncbi.nlm.nih.gov/articles/PMC7231271/
