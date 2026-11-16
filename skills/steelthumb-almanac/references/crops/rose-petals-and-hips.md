---
type: Crop
title: Rose Petals and Hips
description: 'Culinary Rosa spp. (petals and rose hips): zero systemic ornamental pesticide boundary, bitter white petal-heel removal, orange-red hip harvest, and mandatory removal of irritating internal hairs and achenes.'
status: draft
sources:
  - id: rhs_edible_flowers
    title: 'Edible Flowers: Growing and Using | RHS Advice'
    resource: https://www.rhs.org.uk/herbs/edible-flowers
  - id: uaf_wild_roses
    title: 'Wild Roses (FNH-00114) | UAF Cooperative Extension Service'
    resource: https://www.uaf.edu/ces/publications/database/food/wild-roses.php
  - id: mofga_rosa_rugosa
    title: 'Rosa rugosa | MOFGA Organic Fact Sheet'
    resource: https://www.mofga.org/resources/flowers/rosa-rugosa/
  - id: ncsu_rosa_rugosa
    title: 'Rosa rugosa | NC State Extension Gardener Plant Toolbox'
    resource: https://plants.ces.ncsu.edu/plants/rosa-rugosa/
  - id: rhs_roses_grow
    title: 'How to grow roses | RHS Growing Guide'
    resource: https://www.rhs.org.uk/plants/roses/growing-guide
  - id: rhs_shrub_prune
    title: 'Pruning shrub roses | RHS Gardening Advice'
    resource: https://www.rhs.org.uk/plants/roses/shrub/pruning-guide
  - id: rhs_rosa_gallica
    title: 'Rosa gallica (G) | French rose | RHS Plant Details'
    resource: https://www.rhs.org.uk/plants/40460/rosa-gallica-g/details
  - id: rhs_rosa_damascena
    title: 'Rosa x damascena (D) | damask rose | RHS Plant Details'
    resource: https://www.rhs.org.uk/plants/33926/rosa-%C3%97-damascena-d/details
  - id: isu_roses_select
    title: 'How to Select and Use Roses in the Garden | Iowa State University Extension'
    resource: https://yardandgarden.extension.iastate.edu/how-to/how-select-and-use-roses-garden
  - id: pmc_rosehip_anatomy
    title: 'Rapid characterization of hypanthium and seed in wild and cultivated rosehip | PMC8074960'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8074960/
  - id: thermofisher_rosehip
    title: 'f330 Rose hip Allergen Encyclopedia | Thermo Fisher Scientific'
    resource: https://www.thermofisher.com/phadia/us/en/resources/allergen-encyclopedia/f330.html
  - id: grin_rosa_canina
    title: 'Rosa canina L. | USDA ARS GRIN-Global Taxonomy'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=5309
  - id: grin_rosa_rugosa
    title: 'Rosa rugosa Thunb. | USDA ARS GRIN-Global Taxonomy'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=32156
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: rose-zero-systemic-pesticide-boundary
      kind: recommendation
      statement: 'Exclude all ornamental roses treated with non-food systemic pesticides or herbicides, because no home-garden pesticides are approved for edible flowers; unlabelled nursery roses require at least 3 months of pesticide-free cultivation before harvesting subsequent flushes.'
      quantity:
        property: pesticide_exclusion_hold
        value: 3
        unit: month
      evidence:
        - source_id: rhs_edible_flowers
          relation: supports
          locator: 'Edible flowers from your garden & Problems'
        - source_id: uaf_wild_roses
          relation: supports
          locator: 'Introductory harvest warning'
        - source_id: mofga_rosa_rugosa
          relation: supports
          locator: 'Organic management & herbicide drift'
    - id: rose-species-and-culinary-fit
      kind: descriptive
      statement: 'Species and old garden shrub roses supply distinct culinary strengths: Rosa rugosa, R. canina, R. acicularis, and R. nutkana produce fleshy hips and single petals, whereas Rosa gallica and Rosa x damascena are prized primarily for aromatic petals.'
      evidence:
        - source_id: grin_rosa_rugosa
          relation: supports
          locator: 'Taxon economic uses and nomenclature'
        - source_id: grin_rosa_canina
          relation: supports
          locator: 'Taxon economic uses: rosehips'
        - source_id: uaf_wild_roses
          relation: supports
          locator: 'About Rose Hips'
        - source_id: rhs_rosa_gallica
          relation: supports
          locator: 'RHS description'
        - source_id: rhs_rosa_damascena
          relation: supports
          locator: 'RHS description'
    - id: rose-site-ph-and-chill
      kind: recommendation
      statement: 'Plant culinary shrub roses in full sun with well-drained soil around pH 5.5 to 7.0; R. rugosa requires winter chill (USDA Zone 3 or colder suitability) and can become aggressively suckering or invasive in coastal temperate sites.'
      quantity:
        property: soil_ph
        min: 5.5
        max: 7.0
        unit: pH
      evidence:
        - source_id: mofga_rosa_rugosa
          relation: supports
          locator: 'Site & Soil Conditions'
        - source_id: ncsu_rosa_rugosa
          relation: supports
          locator: 'Cultural Conditions & Distribution'
        - source_id: rhs_roses_grow
          relation: supports
          locator: 'Where to plant'
    - id: rose-hip-deadheading-tradeoff
      kind: recommendation
      statement: 'Stop deadheading blooms by mid-to-late summer on bushes grown for hips, because removing spent flowers stimulates repeat petal flushes at the expense of autumn hip set.'
      evidence:
        - source_id: rhs_roses_grow
          relation: qualifies
          locator: 'Deadheading'
        - source_id: rhs_shrub_prune
          relation: supports
          locator: 'Shrub rose pruning and hip retention'
    - id: rose-petal-heel-removal
      kind: recommendation
      statement: 'Pick petals on dry mornings at peak fragrance, discard calyces, stamens, and pistils, and pinch or snip off the bitter white base of every petal before rinsing gently and draining.'
      evidence:
        - source_id: uaf_wild_roses
          relation: supports
          locator: 'About Rose Petals & To Clean and Store'
        - source_id: rhs_edible_flowers
          relation: supports
          locator: 'Practical considerations'
    - id: rose-hip-internal-hairs-and-achenes
      kind: recommendation
      statement: 'Before eating, remove the stem, blossom end, hard two-pronged achenes (seeds), and densely packed irritating internal hairs (trichomes) inside the fleshy hypanthium, either by slitting and scraping cleanly or straining cooked pulp through fine mesh or un-squeezed cheesecloth.'
      evidence:
        - source_id: uaf_wild_roses
          relation: supports
          locator: 'About Rose Hips & To Dry / Extract Juice / Prepare Puree'
        - source_id: thermofisher_rosehip
          relation: supports
          locator: 'Other reactions: mechanically irritating hairs and seed toxicity'
        - source_id: pmc_rosehip_anatomy
          relation: supports
          locator: 'Section 3.1 Rosehip botanical description'
    - id: rose-diagnostics-separation
      kind: descriptive
      statement: 'Distinguish circular marginal notches cut by solitary leaf-cutter bees (harmless, no treatment) and herbicide drift strapping from black spot, powdery mildew, and vector-borne rose rosette disease before taking corrective pruning or roguing action.'
      evidence:
        - source_id: mofga_rosa_rugosa
          relation: supports
          locator: 'Pests, Diseases, and Herbicide Damage'
        - source_id: ncsu_rosa_rugosa
          relation: supports
          locator: 'Insects, Diseases, and Other Plant Problems'
        - source_id: isu_roses_select
          relation: supports
          locator: 'Selection and disease management'
  relations: []
---
# Rose Petals and Hips

Culinary roses (*Rosa* spp., family Rosaceae; category `herb-spice-flower`) yield two distinct seasonal harvests from woody perennial shrubs: delicate summer flower **petals** and vitamin-rich autumn-to-winter **rose hips** (swollen floral hypanthia enclosing hairy achenes)[^uaf_wild_roses][^pmc_rosehip_anatomy]. Successful food production depends on selecting hardy, disease-resistant species roses (*Rosa rugosa*, *R. canina*, *R. gallica*, *R. × damascena*), enforcing a **strict zero non-food systemic ornamental pesticide boundary**, halting late-summer deadheading when hips are desired, trimming the bitter white petal bases, and scrupulously removing the irritating internal hairs and seeds before consumption[^rhs_edible_flowers][^uaf_wild_roses][^thermofisher_rosehip].

<a id="rose-zero-systemic-pesticide-boundary"></a>
> [!CAUTION]
> **Zero non-food systemic ornamental pesticide boundary:** Commercial nursery roses, florist blooms, and landscape rose beds are routinely treated with systemic insecticides, fungicides, or combination "rose feed + pesticide" products that move inside plant tissues and cannot be washed off. No home-garden pesticides are specifically approved for edible flowers[^rhs_edible_flowers]. Harvest petals and hips **only** from organically managed or unsprayed plants away from roadsides, exhaust fumes, herbicide drift, and pet fouling[^uaf_wild_roses][^mofga_rosa_rugosa]. If purchasing standard ornamental nursery stock not certified for culinary use, grow it on without pesticides for at least **3 months** and harvest only subsequent new flowerings[^rhs_edible_flowers].

## Quick reference

| Facet | Reference guidance |
| :--- | :--- |
| **Material** | Fragrant species and old shrub roses: *Rosa rugosa* (large ~2.5 cm / 1 in hips, 20–120 achenes/hip, strong winter hardiness), *R. canina* (dog rose hips), *R. gallica*, and *R. × damascena* (intensely fragrant culinary petals); avoid unlabelled systemic-treated ornamentals[^uaf_wild_roses][^ncsu_rosa_rugosa][^rhs_rosa_damascena][^grin_rosa_canina] |
| **Site, soil & pH** | Full sun (`>= 4–6 h/day`), good airflow, rich moist free-draining soil; *R. rugosa* thrives at **pH 5.5–7.0** (tolerates coastal salt spray but spreads aggressively in humid coastal zones); needs winter chill (USDA Zone 3+); avoid frost-free wet sites and rose replant soil[^mofga_rosa_rugosa][^ncsu_rosa_rugosa][^rhs_roses_grow] |
| **Planting & spacing** | Plant dormant bare-root roses autumn–early spring or container-grown plants year-round; allow ~`60 cm` (`2 ft`) clearance around compact borders and `1.5–1.8 m` (`5–6 ft`) for spreading *R. rugosa* shrubs (`1–1.2 m` / `3–4 ft` hedges)[^rhs_roses_grow][^mofga_rosa_rugosa] |
| **Care & pruning** | Direct water strictly at the root zone (avoid overhead leaf wetting) and maintain a `>= 5 cm` (`2 in`) compost/manure mulch leaving a `10 cm` (`4 in`) gap around stem bases[^rhs_roses_grow]; avoid heavy synthetic nitrogen[^mofga_rosa_rugosa]. Stop deadheading mid-to-late summer if autumn hips are wanted[^rhs_shrub_prune] |
| **Diagnostics & investigate** | Check leaf symptoms before intervening: clean semicircular edge notches = harmless leaf-cutter bees (do not spray); dark yellow-haloed spots + drop = black spot (wet foliage); strappy distorted new shoots = glyphosate drift vs. mite-borne witch's-broom red thorns = **rose rosette disease** (rogue whole plant)[^mofga_rosa_rugosa][^ncsu_rosa_rugosa][^isu_roses_select] |
| **Harvest & preparation** | **Petals**: pick dry morning peak blooms, strip stamens/pistils/calyx, pinch off **bitter white petal heels**, rinse gently, drain[^uaf_wild_roses][^rhs_edible_flowers]. **Hips**: pick bright orange-red firm-ripe fruit (late summer–after light frost); destem, trim blossom end, slit and scrape **all seeds (achenes) and irritating internal hairs**, or simmer and pass through fine strainer / un-squeezed jelly bag[^uaf_wild_roses][^thermofisher_rosehip] |
| **Safety & boundaries** | **Zero non-food systemic pesticides**; internal hip trichomes are harsh mechanical irritants (skin/throat itching, rare eye keratitis, tea-dust respiratory irritation) and seeds have sharp two-pronged hulls; *Rosaceae* 13 kDa LTP allergy cross-reactivity; wear thick gloves against prickles[^thermofisher_rosehip][^uaf_wild_roses][^rhs_edible_flowers] |
| **Sources & gaps** | UAF Extension, MOFGA, NC State Extension, Iowa State Extension, RHS Guides, USDA GRIN, PMC8074960, Thermo Fisher Allergen Encyclopedia ([research notes](../sources/rose-petals-and-hips-research.md)). Quantitative cultivar petal/hip yield & hip sugar-to-acid softening kinetics remain open field gaps |

## Botanical choices and regional fit

<a id="rose-species-and-culinary-fit"></a>
All *Rosa* species yield edible petals and hips, but botanical group selection determines harvest efficiency, aroma, and hip pulp ratio[^rhs_edible_flowers][^uaf_wild_roses]:

- **Hip specialists (*Rosa rugosa*, *Rosa canina*, *R. acicularis*, *R. nutkana*):** *Rosa rugosa* bears heavy, `~2.5 cm` (`1 in`), bright orange-red fleshy hips containing 20 to 120 achenes and thick disease-resistant wrinkled foliage[^ncsu_rosa_rugosa][^uaf_wild_roses][^grin_rosa_rugosa]. *Rosa canina* (dog rose) and northern wild roses produce abundant elongated ovoid red hips widely processed into syrups, purees, and teas, though wild stands contain thinner hypanthium flesh relative to internal seeds[^uaf_wild_roses][^grin_rosa_canina][^pmc_rosehip_anatomy].
- **Fragrant petal specialists (*Rosa gallica*, *Rosa × damascena*, old shrub roses):** Summer damask rose (*R. × damascena*) and French/apothecary roses (*R. gallica*) offer rich perfume and dense petal counts tailored to syrups, rosewater, teas, jams, and crystallized petals[^rhs_rosa_gallica][^rhs_rosa_damascena][^uaf_wild_roses]. Darker and strongly scented blooms provide noticeably stronger flavor than unscented modern exhibition hybrids[^rhs_edible_flowers].

<a id="rose-site-ph-and-chill"></a>
Cultivated *Rosa rugosa* performs best in full sun (`>= 4–6 h/day`), well-drained loam at **pH 5.5–7.0** (tolerating acid to neutral soil and coastal road/sea salt spray), and regions supplying reliable winter chill (USDA Zones 3–7; hardy to Zone 2 in shelter)[^mofga_rosa_rugosa][^ncsu_rosa_rugosa]. Warm frost-free tropical or mild low-chill sites fail to satisfy winter dormancy needs and increase foliar pressure[^mofga_rosa_rugosa]. Conversely, *R. rugosa* and *R. canina* sucker or naturalize aggressively along northern coastal dunes and pastures, so site them carefully or select non-invasive clump-forming cultivars where invasive spread is regulated[^ncsu_rosa_rugosa][^mofga_rosa_rugosa][^grin_rosa_canina].

## Cultural trade-off: deadheading vs. hip yield

<a id="rose-hip-deadheading-tradeoff"></a>
Standard ornamental rose guidance recommends regular deadheading to suppress seed set and trigger continuous summer flowering[^rhs_roses_grow]. Because rose hips develop strictly from pollinated ovaries after petals drop, growers targeting autumn hips must **halt deadheading by mid-to-late summer** (or skip deadheading altogether on once-blooming *R. canina* and single shrub roses) so spent blooms remain on the canes to swell and color[^rhs_shrub_prune][^uaf_wild_roses]. Keep pruning light on hip-producing shrub roses (removing dead, crossing, or damaged wood in dormant late winter/early spring) rather than hard-shearing fruiting shoots[^rhs_shrub_prune].

## Diagnostic separation before intervention

<a id="rose-diagnostics-separation"></a>
Because culinary roses cannot be rescued with broad synthetic fungicides or systemic insecticides, accurate early diagnosis prevents unnecessary chemical contamination or needless shrub loss[^rhs_edible_flowers][^mofga_rosa_rugosa]:

- **Black spot & powdery mildew vs. benign leaf-cutter bee notches:** Black spot causes dark circular spots with yellowing halos and early defoliation promoted by overhead leaf wetting; water solely at the root zone and open shrub centers for airflow[^rhs_roses_grow][^ncsu_rosa_rugosa]. Crisp `1 cm` semicircular cutouts along healthy green leaf margins are made by pollinating leaf-cutter bees for nest lining — tolerate them completely without spraying[^mofga_rosa_rugosa].
- **Glyphosate herbicide injury vs. Rose Rosette Disease:** Herbicide drift from adjacent lawn spraying creates narrow, strapped, clustered small pale leaves on new growth that outgrows once drift stops, whereas mite-transmitted **rose rosette disease** triggers uncontrollable red witches'-broom proliferation, thickened succulent stems, hyper-dense soft prickles, and irreversible decline requiring immediate whole-shrub removal and bag disposal[^mofga_rosa_rugosa][^ncsu_rosa_rugosa][^isu_roses_select].

## Petal & hip harvest and irritant-cleaning safety

<a id="rose-petal-heel-removal"></a>
Harvest petals on dry mornings after dew evaporates, selecting unblemished flowers at peak aroma; shake gently or give a brief cool-water/salt-water rinse to dislodge insects, pull petals free of the calyx, stamens, and pistils, and **pinch or trim off the bitter white base ("heel")** of every petal before fresh plating, infusing, crystallizing, or jelly extraction[^rhs_edible_flowers][^uaf_wild_roses].

<a id="rose-hip-internal-hairs-and-achenes"></a>
Botanically, the rose hip is an enlarged fleshy floral cup (**hypanthium**, a pseudo-fruit) enclosing dozens of hard single-seeded dry fruits (**achenes**) embedded in densely packed needle-like **hairs (trichomes)**[^pmc_rosehip_anatomy][^ncsu_rosa_rugosa][^thermofisher_rosehip]. Those internal hairs act as potent **mechanical irritants** (historically harvested for itching powder) that irritate skin, mucous membranes of the mouth/throat, eyes (documented rose-hip keratitis), and airways (reactive airway/tea-worker dust hazard), while unremoved two-pronged seeds can irritate the digestive tract and carry toxicity warnings if eaten whole[^thermofisher_rosehip][^uaf_wild_roses]. Sensitive individuals with *Rosaceae* 13 kDa lipid transfer protein (LTP) food allergies (apple, peach, cherry cross-reactivity) or pollen sensitivity should avoid rose hip products[^thermofisher_rosehip][^rhs_edible_flowers]. Always trim stem and blossom ends, and either:
1. **Dry/solid preparation:** Slit firm, bright orange-red (slightly underripe-to-ripe) hips lengthwise and scrape out **every achene and visible internal hair** with a sharp knife tip before drying at `140 °F` (`60 °C`) or candying[^uaf_wild_roses]; or
2. **Liquid/puree extraction:** Simmer cleaned hips until tender, then pass through a fine sieve/food mill for puree (discarding seeds/skins/hairs) or drip through an **un-squeezed** jelly bag/layered cheesecloth for clear juice/tea so fine trichomes never pass into the culinary liquid[^uaf_wild_roses].

## Procedures & sources

- Establishment and pesticide-free shrub care: [Establish Rose Petals and Hips](../procedures/establish-rose-petals-and-hips.md)
- Dry-morning petal picking, hip cleaning, and drying/straining: [Harvest and Prepare Rose Petals and Hips](../procedures/harvest-rose-petals-and-hips.md)
- Evidence synthesis and remaining research gaps: [Rose Petals and Hips Research](../sources/rose-petals-and-hips-research.md)

[^rhs_edible_flowers]: [Edible Flowers: Growing and Using | RHS Advice](https://www.rhs.org.uk/herbs/edible-flowers)
[^uaf_wild_roses]: [Wild Roses (FNH-00114) | UAF Cooperative Extension Service](https://www.uaf.edu/ces/publications/database/food/wild-roses.php)
[^mofga_rosa_rugosa]: [Rosa rugosa | MOFGA Organic Fact Sheet](https://www.mofga.org/resources/flowers/rosa-rugosa/)
[^ncsu_rosa_rugosa]: [Rosa rugosa | NC State Extension Gardener Plant Toolbox](https://plants.ces.ncsu.edu/plants/rosa-rugosa/)
[^rhs_roses_grow]: [How to grow roses | RHS Growing Guide](https://www.rhs.org.uk/plants/roses/growing-guide)
[^rhs_shrub_prune]: [Pruning shrub roses | RHS Gardening Advice](https://www.rhs.org.uk/plants/roses/shrub/pruning-guide)
[^rhs_rosa_gallica]: [Rosa gallica (G) | French rose | RHS Plant Details](https://www.rhs.org.uk/plants/40460/rosa-gallica-g/details)
[^rhs_rosa_damascena]: [Rosa x damascena (D) | damask rose | RHS Plant Details](https://www.rhs.org.uk/plants/33926/rosa-%C3%97-damascena-d/details)
[^isu_roses_select]: [How to Select and Use Roses in the Garden | Iowa State University Extension](https://yardandgarden.extension.iastate.edu/how-to/how-select-and-use-roses-garden)
[^pmc_rosehip_anatomy]: [Rapid characterization of hypanthium and seed in wild and cultivated rosehip | PMC8074960](https://pmc.ncbi.nlm.nih.gov/articles/PMC8074960/)
[^thermofisher_rosehip]: [f330 Rose hip Allergen Encyclopedia | Thermo Fisher Scientific](https://www.thermofisher.com/phadia/us/en/resources/allergen-encyclopedia/f330.html)
[^grin_rosa_canina]: [Rosa canina L. | USDA ARS GRIN-Global Taxonomy](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=5309)
[^grin_rosa_rugosa]: [Rosa rugosa Thunb. | USDA ARS GRIN-Global Taxonomy](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=32156)
