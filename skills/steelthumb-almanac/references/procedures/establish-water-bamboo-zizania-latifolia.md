---
id: /procedures/establish-water-bamboo-zizania-latifolia.md
title: 'Establish Water Bamboo vegetatively while Preserving Ustilago Symbiosis'
type: Procedure
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop_group: aquatic-and-specialty
  relations:
    - predicate: applies_to
      target: /crops/water-bamboo-zizania-latifolia.md
  claims:
    - id: wb-est-quarantine-and-closed-liner
      kind: recommendation
      statement: >-
        Confirm legality before acquiring stock—NEVER import or move live
        Zizania latifolia stems or rhizomes into prohibited US/quarantine
        jurisdictions protecting wild rice (Z. aquatica / Z. palustris)—and
        site permitted plantings exclusively in full-sun, hydrologically
        isolated lined basins or impermeable paddy cells with shallow water
        depth so vigorous 3.5–4 m rhizome mats cannot escape or buoyantly
        uproot into wetlands.
      evidence:
        - source_id: cdfa-zizania-rating
          relation: supports
          note: Cites US import prohibition, 1991 Modesto destruction of smutted plots, and risk to native/cultivated Zizania wild rice.
        - source_id: riparias-zizania
          relation: supports
          note: Documents aggressive 4 m clonal spread in shallow calm water, shade sensitivity, and invasive wetland escape.
        - source_id: iucn-gisd-zizania
          relation: supports
          note: Confirms vegetative escape via dispersed rhizome fragments.
        - source_id: pmc-floating-mat-uprooting
          relation: supports
          note: Demonstrates risk of buoyant mat uprooting in deep standing water.
    - id: wb-est-vegetative-no-heat-no-fungicide
      kind: recommendation
      statement: >-
        Establish culinary water bamboo solely from divided vegetative
        rhizomes and rooted tillers harvested off proven MT-strain mother
        clumps (single-season or double-season selections), rejecting seed-grown
        plants, NEVER subjecting divisions to hot-water thermotherapy or
        systemic fungicides, and maintaining calm water between 21 and 27 °C
        during gall formation so > 30 °C heat stress does not break the
        Ustilago esculenta symbiosis.
      quantity:
        property: optimal_gall_water_temperature
        min: 21
        max: 27
        unit: degC
      evidence:
        - source_id: pmc-mt-vs-t-strains
          relation: supports
          note: Establishes necessity of clonal MT-strain U. esculenta infection for white culm gall formation.
        - source_id: pmc-temp-symbiotic-loss
          relation: supports
          note: Proves > 30 °C heat or < 15 °C cold suppresses endophyte development, converting plants to non-swelling male jiaobai.
        - source_id: pmc-ustilago-genome
          relation: supports
          note: Documents symbiosis loss and spore formation triggered by unfavorable temperatures, drought, high radiation, or unsuitable fungicides.
        - source_id: pmc-jiaobai-cultivars-harvest
          relation: supports
          note: Identifies clonally propagated single-season ('Tangxiajiao') and double-season ('Zhejiao') cultivars.
sources:
  - id: cdfa-zizania-rating
    title: 'California Dept. of Food and Agriculture (CDFA): Zizania latifolia pest rating profile'
    resource: https://blogs.cdfa.ca.gov/Section3162/?tag=zizania-latifolia
  - id: riparias-zizania
    title: 'RIPARIAS Invasive Species Factsheet: Zizania latifolia'
    resource: https://www.riparias.be/964/download
  - id: iucn-gisd-zizania
    title: 'IUCN Global Invasive Species Database: Zizania latifolia'
    resource: https://www.iucngisd.org/gisd/pdf.php?sc=866
  - id: pmc-floating-mat-uprooting
    title: 'PMC (2023): Water depth uprooting and floating-mat formation in Zizania latifolia'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10007199/
  - id: pmc-mt-vs-t-strains
    title: 'Zhang et al. (2017): MT vs T strains of Ustilago esculenta in white vs grey jiaobai'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5719756/
  - id: pmc-temp-symbiotic-loss
    title: 'Wang et al. (2021): Temperature limits (21–27 °C vs > 30 °C) breaking Zizania-Ustilago symbiosis'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8199642/
  - id: pmc-ustilago-genome
    title: 'Ye et al. (2017): Genome and symbiotic domestication of Ustilago esculenta in jiaobai'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5726479/
  - id: pmc-jiaobai-cultivars-harvest
    title: 'Hu et al. (2024): Single vs double-season jiaobai cultivars and ~1 cm harvest index'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10778467/
---

# Establish Water Bamboo Vegetatively while Preserving *Ustilago* Symbiosis

Use this procedure in legally permitted jurisdictions to establish [Water bamboo / jiaobai](../crops/water-bamboo-zizania-latifolia.md) strictly from certified symbiotic vegetative divisions without breaking the *Ustilago esculenta* endophyte or risking wetland escape.

## Prerequisites & Biosecurity Gate

<a id="wb-est-quarantine-and-closed-liner"></a>
Confirm legality before acquiring stock—**NEVER import or move live *Zizania latifolia* stems or rhizomes into prohibited US/quarantine jurisdictions protecting wild rice (*Z. aquatica* / *Z. palustris*)**—and site permitted plantings exclusively in full-sun, hydrologically isolated lined basins or impermeable paddy cells with shallow water depth so vigorous `3.5–4 m` rhizome mats cannot escape or buoyantly uproot into wetlands[^cdfa-zizania-rating][^riparias-zizania][^iucn-gisd-zizania][^pmc-floating-mat-uprooting].

1. **Mother-stool verification**: Select vegetative offsets **only from productive white-*jiaobai* mother stools** harvested cleanly the previous cycle; avoid seeding or mixing stock off flowering non-swollen (`male`) or blackened-spore (`grey`) stools[^pmc-mt-vs-t-strains][^pmc-ustilago-genome].
2. **Closed root containment**: Build concrete, heavy EPDM-lined tanks, or sealed stock troughs away from ditches, streams, and floodwaters; inspect margins seasonally to keep creeping rhizomes inside the wall[^iucn-gisd-zizania][^riparias-zizania].

## Vegetative Propagation & Microclimate Control

<a id="wb-est-vegetative-no-heat-no-fungicide"></a>
Establish culinary water bamboo solely from divided vegetative rhizomes and rooted tillers harvested off proven MT-strain mother clumps (single-season or double-season selections), rejecting seed-grown plants, **NEVER subjecting divisions to hot-water thermotherapy or systemic fungicides**, and maintaining calm water between `21 and 27 °C` during gall formation so `> 30 °C` heat stress does not break the *Ustilago esculenta* symbiosis[^pmc-mt-vs-t-strains][^pmc-temp-symbiotic-loss][^pmc-ustilago-genome][^pmc-jiaobai-cultivars-harvest].

3. **Keep divisions cool, damp, and fungicide-free**: Lift rooted dormant rhizome chunks with 1–3 healthy plump buds, trim ragged roots cleanly, keep damp in cool shade, and transplant promptly into rich flooded loam/silt mud. **Do not** hot-water soak divisions (`> 30 °C` breaks the internal fungus) or apply systemic grass fungicides[^pmc-temp-symbiotic-loss][^pmc-ustilago-genome].
4. **Match cultivar cycle to local climate**:
   - **Single-season lines** (e.g., `'Tangxiajiao'`): Mature primary autumn crop (around October) under moderating cool temperatures[^pmc-jiaobai-cultivars-harvest].
   - **Double-season lines** (e.g., `'Zhejiao 1'`, `'Zhejiao 3'`, `'Zhejiao 7'`, `'Zhejiao 8'`): Produce both an autumn and a following spring flush when mild `21–27 °C` windows align[^pmc-jiaobai-cultivars-harvest][^pmc-temp-symbiotic-loss].
5. **Manage water depth & thermal stability**: Maintain steady shallow inundation rather than drought drawdown or excessive deep flooding (which floats loose root mats up to the surface)[^pmc-floating-mat-uprooting][^pmc-ustilago-genome]. In midsummer heat waves pushing pond water above `30 °C`, refresh shallow pond beds with cool incoming clean water or adjust planting schedules toward cooler shoulder seasons (`21–27 °C`) to protect culm swelling[^pmc-temp-symbiotic-loss].

## Symbiosis Monitoring & Field Culling

- **Eliminate flowering *male jiaobai***: Any clump sending up thin stiff round stalks and feathery wild-rice panicles instead of swollen bases has lost its fungus or arose from seed—cut and pull out completely so sterile/unproductive clones do not crowd productive MT stools[^pmc-ustilago-genome][^pmc-temp-symbiotic-loss].
- **Rogue *grey jiaobai* promptly**: If stress or mixed T-strain infection causes culms with black internal spore pockets, remove that entire clonal daughter unit cleanly intact and destroy off-site without releasing dry spores into wild rice habitat[^pmc-mt-vs-t-strains][^cdfa-zizania-rating].

## Sources

[^cdfa-zizania-rating]: [CDFA Pest Rating Profile: Zizania latifolia](https://blogs.cdfa.ca.gov/Section3162/?tag=zizania-latifolia)
[^riparias-zizania]: [RIPARIAS Invasive Factsheet: Zizania latifolia](https://www.riparias.be/964/download)
[^iucn-gisd-zizania]: [IUCN Global Invasive Species Database: Zizania latifolia](https://www.iucngisd.org/gisd/pdf.php?sc=866)
[^pmc-floating-mat-uprooting]: [PMC10007199: Water depth uprooting & floating mats in Z. latifolia](https://pmc.ncbi.nlm.nih.gov/articles/PMC10007199/)
[^pmc-mt-vs-t-strains]: [Zhang et al. (2017): MT vs T Ustilago esculenta strains](https://pmc.ncbi.nlm.nih.gov/articles/PMC5719756/)
[^pmc-temp-symbiotic-loss]: [Wang et al. (2021): Temperature sensitivity of Zizania-Ustilago symbiosis](https://pmc.ncbi.nlm.nih.gov/articles/PMC8199642/)
[^pmc-ustilago-genome]: [Ye et al. (2017): Ustilago esculenta genome & symbiosis breakdown](https://pmc.ncbi.nlm.nih.gov/articles/PMC5726479/)
[^pmc-jiaobai-cultivars-harvest]: [Hu et al. (2024): Single & double-season jiaobai cultivar physiology](https://pmc.ncbi.nlm.nih.gov/articles/PMC10778467/)
