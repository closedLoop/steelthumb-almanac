---
type: Procedure
title: 'Establish Honeybush (Cyclopia spp.)'
description: 'Propagating and establishing Cyclopia species from float-selected scarified and smoked seeds or Seradix-treated tip cuttings in acidic low-phosphorus sandstone or coastal sand substrates.'
status: draft
sources:
  - id: sanbi_genistoides
    title: 'SANBI PlantZAfrica: Cyclopia genistoides'
    resource: 'https://pza.sanbi.org/cyclopia-genistoides'
  - id: fajinmi_2023
    title: 'Propagation of South African Medicinal Plants: A Challenge to Conservation and Commercialization'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10007054/'
  - id: lemaire_2016
    title: 'Biogeographical Patterns of Legume-Nodulating Burkholderia spp.: from African Fynbos to Continental Scales'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4988186/'
  - id: lambers_2006
    title: 'Root Structure and Functioning for Efficient Acquisition of Phosphorus: Matching Morphological and Physiological Traits'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC2806175/'
  - id: redlist_subternata
    title: 'SANBI Red List of South African Plants: Cyclopia subternata (Vleitee)'
    resource: 'https://redlist.sanbi.org/species.php?species=439-64'
  - id: redlist_genistoides
    title: 'SANBI Red List of South African Plants: Cyclopia genistoides'
    resource: 'https://redlist.sanbi.org/species.php?species=439-66'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/honeybush.md
  claims:
    - id: establish-honeybush-seed-float-scarify-smoke
      kind: recommendation
      statement: 'Collect ripening pods before dehiscence, discard hollow seeds that float in water, mechanically scarify sinking seeds with sandpaper (or carefully with sulfuric acid), soak in smoke extract (e.g., Kirstenbosch Instant Smoke Plus), and sow into a very acidic, well-drained sand-bark-peat mix (pH 3.5-5.0) for ~2-week emergence.'
      quantity:
        property: germination-time
        value: 2
        unit: weeks
        basis: 'approximate emergence window after scarification and smoke treatment at pH 3.5-5.0'
      evidence:
        - source_id: sanbi_genistoides
          relation: supports
          locator: 'Propagation instructions (float test, scarification, smoke, pH 3.5-5, 2-week germination)'
        - source_id: fajinmi_2023
          relation: supports
          locator: 'Hard-coat dormancy and smoke-water/scarification requirement (<=15% untreated)'
    - id: establish-honeybush-damping-off-fungicide
      kind: recommendation
      statement: 'Apply preventative damping-off fungicide protection at seedling emergence and enforce coarse drainage in seedling trays, because Cyclopia seedlings succumb rapidly to damping-off in wet or poorly aerated mixes.'
      evidence:
        - source_id: sanbi_genistoides
          relation: supports
          locator: 'Seedling care (fungicide against damping-off in drained acidic mix)'
    - id: establish-honeybush-genistoides-tip-cuttings
      kind: recommendation
      statement: 'For clonal C. genistoides propagation, insert semi-hard tip cuttings dipped in Seradix No. 2 rooting powder into fine milled pine bark and polystyrene rooting trays, while avoiding reliance on cuttings across hard-to-root sibling Cyclopia species.'
      applicability:
        conditions:
          - 'C. genistoides tip-cutting propagation (other Cyclopia species frequently exhibit poor adventitious rooting)'
      evidence:
        - source_id: sanbi_genistoides
          relation: supports
          locator: 'Tip-cutting recipe (Seradix No. 2 in fine bark/polystyrene)'
        - source_id: fajinmi_2023
          relation: qualifies
          locator: 'Adventitious rooting bottleneck across non-genistoides Cyclopia genotypes'
    - id: establish-honeybush-low-p-burkholderia-site
      kind: recommendation
      statement: 'Select coastal sandy flats (C. genistoides) or acidic mountain sandstone/seep sites (C. subternata/C. intermedia) in full sun free of severe frost; withhold lime and soluble phosphate fertilizers and inoculate with native Cape fynbos Burkholderia soil symbionts if planting outside the Western/Eastern Cape.'
      applicability:
        conditions:
          - 'site pH matched to acidic fynbos sands without P enrichment'
      evidence:
        - source_id: sanbi_genistoides
          relation: supports
          locator: 'Site matching by species, full sun, severe frost intolerance'
        - source_id: redlist_subternata
          relation: supports
          locator: 'Mountain sandstone seepage habitat for obligate reseeder C. subternata'
        - source_id: redlist_genistoides
          relation: supports
          locator: 'Commercial lowland cultivation suitability of C. genistoides'
        - source_id: lemaire_2016
          relation: supports
          locator: 'Requirement for native fynbos Burkholderia inoculum in non-fynbos soils'
        - source_id: lambers_2006
          relation: qualifies
          locator: 'Avoidance of high-P fertilization in fynbos low-P natives'
---

# Establish Honeybush (*Cyclopia* spp.)

This establishment procedure applies to [Honeybush](../crops/honeybush.md) and separates coastal sand-adapted resprouters (*C. genistoides*), mountain resprouters (*C. intermedia*), and seepage obligate reseeders (*C. subternata*).

## 1. Site Selection & Species Matching

<a id="establish-honeybush-low-p-burkholderia-site"></a>Select a **frost-free or mild-winter, full-sun** block on deep, coarse, acidic, well-drained sandstone or sandy soil.[^sanbi_genistoides] Match species ecology before ordering nursery stock: *C. genistoides* tolerates commercial sandy coastal flats and is the most widely cultivated species, whereas *C. subternata* originates from moister mountain sandstone seeps (`~3.2 m` obligate reseeder) and *C. intermedia* dominates rocky mountain fynbos.[^sanbi_genistoides][^redlist_subternata][^redlist_genistoides] **Do not lime or pre-fertilize beds with soluble phosphate**; outside native Cape fynbos soils, introduce compatible fynbos soil inoculum carrying acid-tolerant **Burkholderia** symbionts because agricultural *Rhizobium* inoculants fail to nodulate Podalyrieae roots.[^lemaire_2016][^lambers_2006]

## 2. Seed Pretreatment & Nursery Sowing

<a id="establish-honeybush-seed-float-scarify-smoke"></a>Because unpretreated *Cyclopia* seed typically achieves **`<= 15%` germination**, follow PlantZAfrica's four-step pretreatment before sowing:[^fajinmi_2023][^sanbi_genistoides]

1. **Pod harvest & float test:** Pick ripening woody pods prior to explosive dehiscence; submerge cleaned seeds in water and **discard empty/unviable seeds that float**.[^sanbi_genistoides]
2. **Scarify:** Rub sinking seeds lightly between sheets of **sandpaper** (or briefly treat with concentrated sulfuric acid using full PPE and thorough rinsing) to nick the water-impermeable seed coat.[^sanbi_genistoides]
3. **Smoke-water soak:** Imbibe scarified seeds in smoke extract solution (e.g., Kirstenbosch Instant Smoke Plus) to satisfy post-fire chemical germination cues.[^sanbi_genistoides][^fajinmi_2023]
4. **Acidic sowing medium:** Sow into a sterile, freely draining **`pH 3.5–5.0`** mix (equal parts washed river sand, composted milled pine bark, and coarse peat or bark-sand blends); expect germination in roughly **`2 weeks`**.[^sanbi_genistoides]

<a id="establish-honeybush-damping-off-fungicide"></a>At seedling emergence, apply a preventative **damping-off fungicide** and monitor tray aeration closely—excess moisture or poorly drained pots rapidly trigger collar and root rot.[^sanbi_genistoides]

## 3. Vegetative Cuttings (*C. genistoides* vs. Sibling Species)

<a id="establish-honeybush-genistoides-tip-cuttings"></a>Where uniform clonal lines are needed, **semi-hard tip cuttings of *C. genistoides*** treated with **Seradix No. 2** rooting hormone root well in fine milled pine bark and polystyrene propagation media.[^sanbi_genistoides] Treat rooting protocols cautiously for *C. intermedia* and *C. subternata*, as peer-reviewed reviews confirm irregular or poor adventitious rooting across many non-*genistoides* genotypes—leaving smoke-treated, scarified seed as the most dependable baseline outside proven clonal cultivars.[^fajinmi_2023]

## Open Agronomic Gaps

Verified primary figures for field row spacing (`plants/ha`), seedling transplant month across production zones, and quantitative drip-irrigation thresholds remain open for future extension review.

[^sanbi_genistoides]: SANBI PlantZAfrica — *Cyclopia genistoides*: https://pza.sanbi.org/cyclopia-genistoides
[^fajinmi_2023]: Fajinmi et al. (2023) — *Propagation of South African Medicinal Plants*: https://pmc.ncbi.nlm.nih.gov/articles/PMC10007054/
[^lemaire_2016]: Lemaire et al. (2016) — *Cape Fynbos Legume-Nodulating Burkholderia*: https://pmc.ncbi.nlm.nih.gov/articles/PMC4988186/
[^lambers_2006]: Lambers et al. (2006) — *Phosphorus Acquisition and Sensitivity in Native Plants*: https://pmc.ncbi.nlm.nih.gov/articles/PMC2806175/
[^redlist_subternata]: SANBI Red List — *Cyclopia subternata*: https://redlist.sanbi.org/species.php?species=439-64
[^redlist_genistoides]: SANBI Red List — *Cyclopia genistoides*: https://redlist.sanbi.org/species.php?species=439-66
