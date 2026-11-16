---
type: Crop
title: Pepino
status: draft
scientific_name: Solanum muricatum
common_names:
  - Pepino dulce
  - Pepino melon
  - Sweet cucumber
  - Melon pear
aliases:
  - Solanum muricatum Aiton
  - Solanum variegatum
  - Tree melon (ambiguous common name)
sources:
  - id: grin_pepino
    title: 'USDA GRIN-Global: Solanum muricatum Aiton'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=101310
  - id: rhs_pepino
    title: 'Royal Horticultural Society (RHS): Solanum muricatum'
    resource: https://www.rhs.org.uk/plants/125512/solanum-muricatum-f/details
  - id: nparks_pepino
    title: 'NParks Singapore Flora & Fauna Web: Solanum muricatum'
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/4/7/4736
  - id: ucanr_slo_pepino
    title: 'UC ANR Master Gardeners San Luis Obispo: Pepino Dulce'
    resource: https://ucanr.edu/blog/uc-master-gardeners-diggin-it-slo/article/pepino-dulce
  - id: pfaf_pepino
    title: 'Plants For A Future (PFAF): Solanum muricatum'
    resource: https://pfaf.org/user/plant.aspx?latinname=Solanum+muricatum
  - id: ncsu_blossom_drop
    title: 'NC State Cooperative Extension: Blossom Drop'
    resource: https://burke.ces.ncsu.edu/blossom-drop/
  - id: hanssen_2010_pepmv
    title: 'Hanssen & Thomma. 2010. Pepino mosaic virus (Molecular Plant Pathology, PMC6640333)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6640333/
  - id: cdfa_pepmv
    title: 'California Department of Food and Agriculture (CDFA): Pepino mosaic virus Pest Rating'
    resource: https://blogs.cdfa.ca.gov/Section3162/?p=732
  - id: rhs_tomato_viruses
    title: 'Royal Horticultural Society (RHS): Tomato Viruses'
    resource: https://www.rhs.org.uk/disease/tomato-viruses
  - id: ishikawa_2019_pepino
    title: 'Ishikawa & Takahata. 2019. Insect and mite pests of pepino (Solanum muricatum Ait.) in Japan (Biodiversity Data Journal 7:e36453)'
    resource: https://bdj.pensoft.net/article/36453/
  - id: ucipm_nematodes
    title: 'UC IPM Floriculture & Ornamental Nurseries: Nematodes'
    resource: https://ipm.ucanr.edu/agriculture/floriculture-and-ornamental-nurseries/nematodes/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  taxon: Solanum muricatum Aiton (Solanaceae)
  crops_group: fruit-and-nut
  claims:
    - id: pepino-andean-habit
      kind: descriptive
      statement: 'Pepino (Solanum muricatum) is a frost-tender, evergreen Andean herbaceous subshrub (0.5 to 1.0 m tall, spreading up to 1.2 m wide) cultivated for creamy-yellow, purple-striped melon-like berries rather than true Cucurbitaceae melons.'
      quantity:
        property: mature_plant_height
        min: 0.5
        max: 1.0
        unit: m
        basis: frost-free shrub canopy height
      evidence:
        - source_id: grin_pepino
          relation: supports
          locator: 'Distribution'
        - source_id: rhs_pepino
          relation: supports
          locator: 'Size / Appearance'
        - source_id: ucanr_slo_pepino
          relation: supports
          locator: 'Growth habit'
    - id: pepino-heat-blossom-drop
      kind: descriptive
      statement: 'Pepino requires a mild frost-free climate and drops blossoms or fails to set fruit when temperatures exceed roughly 30 C (86 F), while mild nights above 18.3 C (65 F) without extreme heat support fruit set.'
      quantity:
        property: heat_blossom_drop_threshold
        value: 30
        unit: C
        basis: ambient threshold where pollination and fruit set fail
      evidence:
        - source_id: pfaf_pepino
          relation: supports
          locator: 'Cultivation details'
        - source_id: ncsu_blossom_drop
          relation: supports
          locator: 'Blossom Drop factors'
        - source_id: ucanr_slo_pepino
          relation: supports
          locator: 'Climate and fruit set'
    - id: pepino-soil-ph-floor
      kind: recommendation
      statement: 'Maintain well-drained soil above pH 6.0 because pepino grown in acidic soils suffers manganese toxicity alongside iron deficiency.'
      quantity:
        property: soil_ph_minimum
        value: 6.0
        unit: pH
        basis: soil pH floor to avoid Mn toxicity
      evidence:
        - source_id: pfaf_pepino
          relation: supports
          locator: 'Cultivation details'
        - source_id: rhs_pepino
          relation: supports
          locator: 'Soil & drainage'
    - id: pepino-clonal-cuttings-replant
      kind: recommendation
      statement: 'Propagate pepino from healthy 8 to 13 cm (3 to 5 in) vegetative stem cuttings rather than variable seed, and renew plantings every 1 to 2 years as older woody bushes lose vigor and fruit size.'
      evidence:
        - source_id: ucanr_slo_pepino
          relation: supports
          locator: 'Propagation and lifespan'
        - source_id: nparks_pepino
          relation: supports
          locator: 'Growth Form'
    - id: pepino-solanaceae-viral-nematode-risk
      kind: descriptive
      statement: 'Pepino is a natural reservoir and highly vulnerable host for Pepino mosaic virus (PepMV) and other Solanaceae viruses, foliar/root-knot nematodes, and polyphagous thrips, mites, and whiteflies.'
      evidence:
        - source_id: hanssen_2010_pepmv
          relation: supports
          locator: 'Host range & transmission'
        - source_id: cdfa_pepmv
          relation: supports
          locator: 'Biology and Pest Rating'
        - source_id: ishikawa_2019_pepino
          relation: supports
          locator: 'Abstract'
        - source_id: ucipm_nematodes
          relation: supports
          locator: 'Sanitation and propagation'
---

## Overview

Pepino (*Solanum muricatum* Aiton, family Solanaceae)—often sold as pepino dulce or sweet cucumber—is an Andean highland domesticate unrelated to true melons or cucumbers (*Cucumis* spp.)[^grin_pepino][^nparks_pepino]. <a id="pepino-andean-habit"></a>Plants form a spineless, bushy evergreen subshrub `0.5–1.0 m` tall and up to `~1.2 m` (`4 ft`) wide that flowers in purple-and-white potato-like clusters and bears aromatic, creamy-yellow berries streaked with purple stripes (`110–450 g` / `0.25–1 lb`)[^rhs_pepino][^ucanr_slo_pepino].

Two ecological constraints govern pepino outside the Andes: **heat blossom drop** and **Solanaceae pathogen overlap**. <a id="pepino-heat-blossom-drop"></a>Cool frost-free coastal or highland summers let plants bear in `4–6 months`[^ucanr_slo_pepino], whereas daytime temperatures above `30 C` (`~86–90 F`) or hot nights sterilize pollen and shed blossoms[^pfaf_pepino][^ncsu_blossom_drop]. Meanwhile, vegetative propagation by cuttings makes pepino a rapid carrier of **tomato viruses** (especially *Pepino mosaic virus*, `PepMV`) and propagation-borne nematodes unless stock plants, tools, and adjacent *Solanum* crops are strictly isolated[^hanssen_2010_pepmv][^cdfa_pepmv][^ucipm_nematodes].

## Quick Reference

| Aspect | Summary | Notes |
| --- | --- | --- |
| Material | *Solanum muricatum* Aiton (Solanaceae); spineless evergreen Andean subshrub (`0.5–1.0 m` tall)[^grin_pepino][^rhs_pepino] | Biologically perennial in frost-free zones; treated as annual or biennial for best fruit quality[^ucanr_slo_pepino][^nparks_pepino] |
| Site, Soil & pH | Mild frost-free sun (`18–29 C`), afternoon shade in hot summers, freezes kill top at `-3 C`; well-drained loamy soil `pH > 6.0`[^pfaf_pepino][^ucanr_slo_pepino] | `pH <= 6.0` triggers manganese toxicity and iron deficiency[^pfaf_pepino] |
| Planting & Propagules | `3–5 in` (`8–13 cm`) softwood tip cuttings w/ `4–5` upper leaves rooted cleanly; space `0.6–0.9 m` apart (spread `~1.2 m`); avoid tomato/potato ground[^ucanr_slo_pepino][^ucipm_nematodes] | Replant annually (UC ANR) or biennially (NParks) as woody crowns decline[^ucanr_slo_pepino][^nparks_pepino] |
| Care, Training & Sanitation | Moderate water without drought swings; balanced/low-N feed (`5-10-10`) to avoid leafy blossom drop; strict tool/hand sanitation between plants[^ucanr_slo_pepino][^ncsu_blossom_drop][^rhs_tomato_viruses] | Disinfect pruning knives/clippers (hot soapy wash + broad-spectrum virucide such as `Virkon S`)[^rhs_tomato_viruses] |
| Diagnostics / Investigate | Flower drop in dry `>30 C` (`>86 F`) heat or high N -> heat/pollen sterility[^pfaf_pepino][^ncsu_blossom_drop]; leaf mosaic, nettlehead bubbling, or marbled fruit -> suspect `PepMV`/tomato virus[^hanssen_2010_pepmv][^rhs_tomato_viruses]; stunted wilted plants + root galls or angular wet leaf lesions -> suspect *Meloidogyne* root-knot or *Aphelenchoides* foliar nematodes[^ucipm_nematodes] | Japan field survey recorded `41` insect/mite pests, led by *Thrips tabaci*, *Tetranychus urticae*, and *Bemisia tabaci* (`>50%` of sites)[^ishikawa_2019_pepino] |
| Harvest & Postharvest / Prep | `4–6 months` from planting: pick creamy-yellow, purple-striped fruit slightly before dead-ripe softness (`~35 mg` vitamin C / `100 g`)[^ucanr_slo_pepino][^pfaf_pepino] | Peel skin before eating raw if cultivar skin tastes bitter or disagreeable[^pfaf_pepino] |
| Safety / Toxins / Lookalikes | Solanaceae member: do not eat green unripe fruit, leaves, or stems; do not plant next to commercial/home greenhouse tomatoes due to mechanical `PepMV` spread[^hanssen_2010_pepmv][^cdfa_pepmv] | Cultivated ripe fruit is mild melon-like snack food[^nparks_pepino][^pfaf_pepino] |
| Sources & Gaps | `11` verified HTTP-`200` sources (USDA GRIN, RHS x2, NParks, UC ANR SLO, UC IPM, NC State, PFAF, CDFA, *Molecular Plant Pathology*, *BDJ*) | Open gaps: cultivar-by-cultivar heat-set ceilings and validated outdoor `PepMV`-free stock indexing protocols for small nurseries |

## Key Management Decisions

- **Soil reaction and fertility restraint:** <a id="pepino-soil-ph-floor"></a>Keep bed or container media above `pH 6.0` because acidic root zones expose pepino to manganese toxicity coupled with iron deficiency[^pfaf_pepino]. Use moderate phosphorus-potassium-biased fertilization (`5-10-10` per UC ANR guidance) rather than excess nitrogen, which pushes soft shoots while suppressing blossom retention[^ucanr_slo_pepino][^ncsu_blossom_drop].
- **Clonal cuttings and annual/biennial renewal:** <a id="pepino-clonal-cuttings-replant"></a>Seed-grown pepinos are slow and unpredictable compared with named clonally propagated selections; root `8–13 cm` (`3–5 in`) stem tip cuttings taken ONLY from vigorous, mosaic-free mother plants[^ucanr_slo_pepino][^ucipm_nematodes]. Regional lifespan guidance differs slightly between annual replacement (recommended by UC ANR San Luis Obispo as woodiness reduces yield)[^ucanr_slo_pepino] and biennial turnover (NParks Singapore)[^nparks_pepino], so plan fresh cutting propagation every `1–2` years rather than trying to keep permanent old bushes.
- **High-alert Solanaceae quarantine (`PepMV`, pests, nematodes):** <a id="pepino-solanaceae-viral-nematode-risk"></a>*Pepino mosaic virus* (`PepMV`), first discovered in Peruvian *S. muricatum* in `1974`, spreads rapidly on hands, knives, clothing, cuttings, bumblebees, and recirculating water, threatening both pepino and neighboring tomatoes, potatoes, and eggplants[^hanssen_2010_pepmv][^cdfa_pepmv]. Survey work in Japan also documented `41` pest arthropods on pepino—dominated by onion thrips (*Thrips tabaci*, a potential tospovirus vector), two-spotted spider mites (*Tetranychus urticae*), and silverleaf/cotton whiteflies (*Bemisia tabaci*), alongside greenhouse whiteflies, aphids (*Myzus persicae*, *Aphis gossypii*), and flea beetles[^ishikawa_2019_pepino][^rhs_tomato_viruses]. Couple whitefly/thrips/aphid screening with pasteurized soilless media, elevated benches, and clean tip cuttings to block root-knot (*Meloidogyne*) and foliar (*Aphelenchoides*) nematodes[^ucipm_nematodes].

## Procedures in This Collection

1. [Propagate and Establish Pepino Cuttings](../procedures/establish-pepino.md) — Clean mother-stock selection, `3–5 in` tip-cutting propagation, `pH > 6.0` well-drained soil prep, spacing, and nematode/viral exclusion at planting.
2. [Manage Climate, Blossom Set, Pests, and Viral Hygiene in Pepino](../procedures/care-for-pepino.md) — Frost protection (`-3 C`), heat-blossom-drop prevention above `30 C` (`86 F`), `PepMV`/aphid/thrips/whitefly vector control, tool disinfection, and annual/biennial renewal.
3. [Harvest and Prepare Pepino Fruit](../procedures/harvest-pepino.md) — Assessing creamy-yellow/purple-stripe ripeness before full softness (`4–6 months`), stem clipping, handling skin flavor differences, and postharvest storage.

See [Pepino Research Notes](../sources/pepino-research.md) for source evaluations, arthropod pest summaries, and cultivar/disease research gaps.

[^grin_pepino]: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=101310
[^rhs_pepino]: https://www.rhs.org.uk/plants/125512/solanum-muricatum-f/details
[^nparks_pepino]: https://www.nparks.gov.sg/florafaunaweb/flora/4/7/4736
[^ucanr_slo_pepino]: https://ucanr.edu/blog/uc-master-gardeners-diggin-it-slo/article/pepino-dulce
[^pfaf_pepino]: https://pfaf.org/user/plant.aspx?latinname=Solanum+muricatum
[^ncsu_blossom_drop]: https://burke.ces.ncsu.edu/blossom-drop/
[^hanssen_2010_pepmv]: https://pmc.ncbi.nlm.nih.gov/articles/PMC6640333/
[^cdfa_pepmv]: https://blogs.cdfa.ca.gov/Section3162/?p=732
[^rhs_tomato_viruses]: https://www.rhs.org.uk/disease/tomato-viruses
[^ishikawa_2019_pepino]: https://bdj.pensoft.net/article/36453/
[^ucipm_nematodes]: https://ipm.ucanr.edu/agriculture/floriculture-and-ornamental-nurseries/nematodes/
