---
type: Source
title: 'Pepino Research Notes and Source Registry'
status: draft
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
  claims:
    - id: pepino-source-pepmv-origin
      kind: descriptive
      statement: 'Pepino mosaic virus (PepMV), discovered in Peruvian Solanum muricatum in 1974, spreads explosively by mechanical contact, cuttings, seed coats, bumblebees, and recirculating irrigation across Solanaceae crops.'
      evidence:
        - source_id: hanssen_2010_pepmv
          relation: supports
          locator: 'Introduction & Epidemiology'
        - source_id: cdfa_pepmv
          relation: supports
          locator: 'Introduction & Transmission'
    - id: pepino-source-replacement-conflict
      kind: descriptive
      statement: 'Recommended replacement cycle varies regionally from annual replanting in coastal California gardens (to prevent woody fruit-size decline) to biennial culture in tropical Singapore.'
      evidence:
        - source_id: ucanr_slo_pepino
          relation: supports
          locator: 'Renewal'
        - source_id: nparks_pepino
          relation: supports
          locator: 'Growth Form'
---

Research compilation supporting [Pepino](../crops/pepino.md), [Propagate and Establish Pepino Cuttings](../procedures/establish-pepino.md), [Manage Climate, Blossom Set, Pests, and Viral Hygiene in Pepino](../procedures/care-for-pepino.md), and [Harvest and Prepare Pepino Fruit](../procedures/harvest-pepino.md).

## Source Inventory and Coverage

| Source ID | Type / Institution | Verified Contribution |
| --- | --- | --- |
| `grin_pepino` | USDA ARS GRIN-Global | Accepted binomial *Solanum muricatum* Aiton and Andean origin/diversity across Colombia, Ecuador, and Peru[^grin_pepino] |
| `rhs_pepino` | Royal Horticultural Society (UK) | `0.5–1.0 m` bushy evergreen half-hardy subshrub profile, creamy-yellow purple-striped berry description, and free-draining loam needs[^rhs_pepino] |
| `nparks_pepino` | NParks Singapore Flora & Fauna Web | Montane Andean origin, `Solanum variegatum` synonym, biennial cropping note as fruit quality drops with age, culinary snack profile[^nparks_pepino] |
| `ucanr_slo_pepino` | UC ANR Master Gardeners San Luis Obispo | Coastal California garden sizing (`2–3 x 4 ft`), `4–6 month` maturity, `0.25–1 lb` fruit weight, `3–5 in` tip cutting protocol, `5-10-10` feed, annual renewal[^ucanr_slo_pepino] |
| `pfaf_pepino` | Plants For A Future (UK synthesis) | `>30 C` (`86 F`) blossom drop/pollination failure, `pH > 6.0` requirement to avoid Mn toxicity/Fe deficiency, `-3 C` foliage kill, `35 mg` vitamin C / `100 g`, skin bitterness note[^pfaf_pepino] |
| `ncsu_blossom_drop` | NC State Cooperative Extension | Solanaceae physiological explanation of sticky/non-viable pollen under heat (`>90 F` day / `>75 F` night), chill (`<55 F` night), moisture swings, and excess nitrogen[^ncsu_blossom_drop] |
| `hanssen_2010_pepmv` | *Molecular Plant Pathology* (`PMC6640333`) | `1974` Peruvian pepino discovery of *Pepino mosaic virus* (`PepMV`), narrow Solanaceae host range, mechanical/cutting/bumblebee/water spread, marbled fruit/nettlehead symptoms[^hanssen_2010_pepmv] |
| `cdfa_pepmv` | California Dept. of Food & Agriculture | State `B`-rated quarantine Pest Rating for `PepMV`, mechanical nursery cutting/graft hazard, weed host list (*Solanum nigrum*, *Datura*, *Amaranthus*)[^cdfa_pepmv] |
| `rhs_tomato_viruses` | Royal Horticultural Society (UK) | Practical home/nursery sanitation: prompt rogueing, hot soapy wash + `Virkon S` tool sterilization, vector differentiation (`TSWV` thrips, `CMV` aphids, `ToMV`/`PepMV` contact)[^rhs_tomato_viruses] |
| `ishikawa_2019_pepino` | *Biodiversity Data Journal* (`7:e36453`) | Comprehensive survey documenting `41` arthropod pests on pepino (`34` insects + `4` mites in study), topped by *Thrips tabaci*, *Tetranychus urticae*, and *Bemisia tabaci* (`>50%` sites)[^ishikawa_2019_pepino] |
| `ucipm_nematodes` | UC IPM Ornamental Nurseries | Propagation hygiene against *Meloidogyne* root-knot and *Aphelenchoides* foliar nematodes: pasteurized media, upper-stem tip cuttings, zero tailwater reuse[^ucipm_nematodes] |

## Regional Practice Differences & Disease Evidence

- <a id="pepino-source-pepmv-origin"></a>Although pepino is commonly treated as an easy coastal garden fruit, both UC/CDFA quarantine notices and *Molecular Plant Pathology* identify Peru (`1974`) *S. muricatum* as the type host of `PepMV`—making vegetative cutting exchange between gardeners a high-risk route for introducing damaging viruses into tomatoes and greenhouse Solanaceae[^hanssen_2010_pepmv][^cdfa_pepmv].
- <a id="pepino-source-replacement-conflict"></a>Cropping duration diverges cleanly between annual renewal in seasonal coastal gardens (UC ANR SLO, to stop woody drop-off in fruit size)[^ucanr_slo_pepino] and biennial keeping in frost-free highland/tropical sites (NParks)[^nparks_pepino].
- Note on fertilization/pH: UC ANR specifically suggests a low-nitrogen `5-10-10` blend rather than rich nitrogen, aligning directly with NC State Extension's observation that excess nitrogen plus warm nights sheds Solanaceae blooms[^ucanr_slo_pepino][^ncsu_blossom_drop].

## Known Evidence Gaps

- Quantitative cultivar trials comparing heat-blossom-drop ceilings (`>30 C`) among parthenocarpic vs. seeded selections (`'El Camino'`, `'Miski'`, `'Toma'`, `'Gold Mine'`) under standardized day/night temperature regimes were not found in free institutional extension bulletins.
- Specific postharvest chilling-injury temperature thresholds (`C` and storage days) for ripe pepino could not be directly verified because `postharvest.ucdavis.edu` returned HTTP `403` during source retrieval.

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
