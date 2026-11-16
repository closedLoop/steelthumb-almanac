---
type: Crop
title: 'Lemon: True Lemon (Citrus × limon)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  botanical: 'Citrus × limon (L.) Osbeck (syn. Citrus limon (L.) Burm. f.), Rutaceae'
  classification: Fruit and nut trees (warm-temperate / subtropical evergreen citrus)
  cultivar_note: >-
    True lemons such as 'Eureka', 'Lisbon', 'Villafranca', 'Bearss', and Italian 'Femminello Ovale'
    are tart culinary lemons distinct from the colder-hardy lemon × sweet-orange hybrid 'Meyer'
    and from vigorous rootstock species 'Rough lemon' (Citrus jambhiri).
  claims:
    - id: lemon-taxonomic-identity
      kind: descriptive
      statement: >-
        True lemon (Citrus × limon) is a thorny, everbearing warm-temperate to subtropical tree
        growing 3–6 m (10–20 ft) tall, distinguished in acidity, aroma, cold sensitivity, and scab
        susceptibility from the lemon × mandarin/sweet-orange hybrid 'Meyer'.
      quantity:
        property: mature tree height
        min: 3.0
        max: 6.0
        unit: m
      evidence:
        - source_id: grin_lemon
          relation: supports
        - source_id: morton_lemon
          relation: supports
        - source_id: uf_meyer
          relation: supports
    - id: lemon-frost-threshold
      kind: descriptive
      statement: >-
        Flowers and young fruits of true lemon are killed around -1.7 °C (29 °F), mature fruits
        suffer freeze injury below -2.2 °C (28 °F), severe defoliation occurs at -5.6 to -4.4 °C
        (22–24 °F), and severe wood damage or tree death occurs near -6.7 °C (20 °F) or in the
        mid-to-high 20s °F depending on winter hardening.
      quantity:
        property: mature fruit freeze damage threshold
        value: -2.2
        unit: °C
      evidence:
        - source_id: morton_lemon
          relation: supports
        - source_id: uga_b804
          relation: supports
        - source_id: clemson_1364
          relation: qualifies
        - source_id: msstate_container
          relation: supports
    - id: lemon-rootstock-bud-union
      kind: recommendation
      statement: >-
        Verify scion-rootstock compatibility when ordering grafted trees because 'Eureka' lemons
        develop a slow bud-union crease and decline on trifoliate citrange ('Troyer' / 'Carrizo')
        rootstocks, whereas 'Lisbon' selections are generally compatible across standard commercial stocks.
      evidence:
        - source_id: morton_lemon
          relation: supports
        - source_id: clemson_1364
          relation: qualifies
    - id: lemon-green-harvest-curing
      kind: recommendation
      statement: >-
        Spot-pick commercial true lemons dark-green to silver-green once juice reaches at least
        25% using sizing rings, clipping flush at the calyx button when fruit is dry, and cure or
        hold at 13–14.5 °C (56–58 °F) and 85–90% relative humidity for multi-month storage.
      quantity:
        property: minimum harvest juice content
        value: 25
        unit: percent
      evidence:
        - source_id: morton_lemon
          relation: supports
        - source_id: pmc_lemon_fly
          relation: supports
        - source_id: uf_citrus
          relation: qualifies
    - id: lemon-hlb-diagnostics
      kind: recommendation
      statement: >-
        Separate asymmetrical blotchy leaf mottling, upright chlorotic shoots, and lopsided green-ended
        fruit of Huanglongbing (HLB) from symmetrical Zn, Fe, or Mg deficiency patterns, and observe
        all Asian citrus psyllid and HLB quarantine boundaries when sourcing or pruning trees.
      evidence:
        - source_id: uf_hlb
          relation: supports
        - source_id: cct_hlb
          relation: supports
        - source_id: cdfa_acp
          relation: supports
    - id: lemon-furocoumarin-safety
      kind: recommendation
      statement: >-
        Wear protective sleeves or wash juice and cold-pressed peel oil promptly from exposed skin
        and avoid UVA sunlight afterward because lemon peel contains furocoumarins capable of
        causing blistering phytophotodermatitis.
      evidence:
        - source_id: pmc_furo
          relation: supports
        - source_id: pmc_lemon_eo
          relation: supports
        - source_id: morton_lemon
          relation: supports
    - id: lemon-canning-acidity-safety
      kind: recommendation
      statement: >-
        Use standardized commercially bottled lemon juice from concentrate rather than fresh
        home-squeezed lemon juice when acidifying tomatoes or salsas for boiling-water canning, because
        fresh fruit pH varies and peels carry surface microbes.
      evidence:
        - source_id: nchfp_acid
          relation: supports
        - source_id: umn_canning
          relation: supports
        - source_id: psu_canning
          relation: supports
sources:
  - id: grin_lemon
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10732
  - id: morton_lemon
    resource: https://hort.purdue.edu/newcrop/morton/lemon.html
  - id: nparks_lemon
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/6/3671
  - id: uga_b804
    resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
  - id: clemson_1364
    resource: https://hgic.clemson.edu/factsheet/in-ground-citrus-production/
  - id: msstate_container
    resource: https://extension.msstate.edu/publications/growing-citrus-containers-mississippi
  - id: umd_citrus
    resource: https://extension.umd.edu/resource/growing-dwarf-citrus
  - id: rhs_citrus
    resource: https://www.rhs.org.uk/fruit/citrus/grow-your-own
  - id: uf_meyer
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/meyer-lemon/
  - id: uf_citrus
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/citrus/
  - id: uf_hlb
    resource: https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
  - id: uc_phyt_root
    resource: https://ipm.ucanr.edu/agriculture/citrus/phytophthora-root-rot/
  - id: pmc_scab
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8200574/
  - id: pmc_lemon_fly
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12112354/
  - id: pmc_furo
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12503638/
  - id: pmc_lemon_eo
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/
  - id: cct_hlb
    resource: https://californiacitrusthreat.org/pest-disease/huanglongbing-quarantine/
  - id: cdfa_acp
    resource: https://www.cdfa.ca.gov/citrus/pests_diseases/acp/regulation.html
  - id: nchfp_acid
    resource: https://nchfp.uga.edu/how/can/canning-tomatoes/tomato-acidification-directions/
  - id: umn_canning
    resource: https://extension.umn.edu/food/preparing/cooking-at-home/food-preservation/canning/tomatoes
  - id: psu_canning
    resource: https://extension.psu.edu/canning-and-freezing-questions-and-answers
---

# Lemon: True Lemon (*Citrus × limon*)

<a id="lemon-taxonomic-identity"></a>
True lemon (*Citrus × limon* (L.) Osbeck) is an everbearing, thorny evergreen small tree reaching 3–6 m (10–20 ft) in height, bearing reddish young flushes, purple-tinged flower buds, and aromatic, tightly clinging yellow fruit 7–12 cm (2.75–4.75 in) long with 8–10 tart segments and an apical nipple[^grin_lemon][^morton_lemon]. In cool coastal Mediterranean-type climates it blooms and sets fruit year-round, whereas dry interior zones produce a concentrated winter–spring crop and humid tropical lowlands induce coarser peels and heavy fungal pressure[^morton_lemon][^nparks_lemon]. True culinary cultivars—such as nearly thornless `'Eureka'`, vigorous thorny `'Lisbon'`, `'Villafranca'`, `'Bearss'`, and Italian `'Femminello Ovale'`—are markedly more acidic, frost-tender, and susceptible to citrus scab (*Elsinoë fawcettii*) than [dwarf Meyer lemon](dwarf-meyer-lemon.md) (*Citrus × meyeri*, a lemon × sweet-orange/mandarin hybrid), and must not be confused with seed-grown `'Rough lemon'` (*Citrus jambhiri*) used primarily as a vigorous rootstock[^morton_lemon][^uf_meyer].

## Quick Reference

| Aspect | Practice / Threshold | Source |
| :--- | :--- | :--- |
| **Material** | *Citrus × limon* true culinary cvs (`'Eureka'`, `'Lisbon'`, `'Villafranca'`, `'Femminello Ovale'`); certified screened budded stock only | [^grin_lemon][^morton_lemon][^uga_b804] |
| **Site / Soil / pH** | Full sun (`>=6–8 h` container direct light; `8–12 h` ideal); sharp drainage (zero standing water); soil pH `5.5–6.5` (extension target `6.0–6.5`) | [^morton_lemon][^clemson_1364][^umd_citrus] |
| **Planting / Spacing / Propagules** | Orchard `7.5 m` (25 ft), home in-ground `2.4–4.5 m` (8–15 ft); graft union well above grade; root flare level/above grade; container repot `3–5 yr` up to `15 gal` | [^morton_lemon][^uga_b804][^clemson_1364][^msstate_container] |
| **Care / Pruning / Overwintering** | Move containers below `-2.2 °C` (`28 °F`); greenhouse winter minimum `>=5 °C` (`42 °F`) vs `13–24 °C` (`55–75 °F`) indoors; withhold in-ground N after July | [^rhs_citrus][^umd_citrus][^msstate_container][^clemson_1364] |
| **Diagnostics / Investigate** | Asymmetrical blotchy leaf mottle + green stylar-end fruit -> HLB test; corky leaf/fruit warts in humid climates -> *Elsinoë fawcettii* scab; trunk ooze/sloughing feeder roots -> *Phytophthora* | [^uf_hlb][^pmc_scab][^uc_phyt_root] |
| **Harvest & Postharvest** | Spot-pick green-to-silver with clippers at `>=25%` juice when dry (`2 1/8–2 1/2 in` rings); cure `13–14.5 °C` (`56–58 °F`), `85–90% RH` or store `10–14 °C`; leave home fruit on tree & wash only before eating | [^morton_lemon][^pmc_lemon_fly][^uf_citrus] |
| **Safety / Toxins / Quarantine** | Peel/juice furocoumarins + UVA -> blistering dermatitis; sharp twig thorns; HLB/ACP quarantine ban on moving uncertified cuttings or leafed fruit; use commercial bottled juice (`>=1 Tbsp/pt`) for water-bath canning | [^pmc_furo][^pmc_lemon_eo][^cct_hlb][^nchfp_acid] |
| **Sources / Gaps** | Well-covered across Morton, US/UK extensions, and PMC; peer-reviewed domestic curing schedules for backyard humidity rooms remain thin (`sources/lemon-research.md`) | — |

<a id="lemon-frost-threshold"></a>
True lemon is among the most cold-sensitive commercial citrus types outside true limes: flowers and tender fruitlets are killed near -1.7 °C (29 °F), mature fruit suffers freeze breakdown below -2.2 °C (28 °F), severe defoliation occurs at -5.6 to -4.4 °C (22–24 °F), and wood injury or death occurs near -6.7 °C (20 °F) or throughout the mid-to-high 20s °F in unhardened Southeast plantings[^morton_lemon][^uga_b804][^msstate_container]. Clear, calm radiation-freeze nights further drop exposed leaf temperatures 1.7–2.2 °C (3–4 °F) below air temperature[^uga_b804]. By contrast, `'Meyer'` hybrid lemons survive down into the low-to-mid 20s °F (~-5.4 °C / 22.3 °F in controlled Clemson assays and ~20 °F in UF notes), though historic -8.6 °C (16.5 °F) outdoor freezes still kill Meyer trees outright[^uf_meyer][^clemson_1364][^uga_b804]. Outside frost-free zones, true lemons succeed reliably only in protected microclimates or mobile containers moved under cover whenever temperatures approach -2.2 °C (28 °F)[^msstate_container][^rhs_citrus].

<a id="lemon-rootstock-bud-union"></a>
Grafted nursery trees are strongly preferred over air-layers or seedlings for longevity, *Phytophthora* root-rot tolerance, and earlier yield (1–3 yr juvenility for lemons vs 5+ yr for seed-grown sweet citrus)[^clemson_1364][^uc_phyt_root]. However, scion-rootstock compatibility matters: `'Eureka'` scions develop a constricting bud-union crease and early decline on trifoliate citrange (`'Troyer'`, `'Carrizo'`) rootstocks, whereas `'Lisbon'` and most Italian cultivars graft cleanly on standard citrange, `'C-35'`, sour orange, or *Poncirus* hybrids[^morton_lemon][^clemson_1364].

## Core Workflows

- **[Establish Lemon](../procedures/establish-lemon.md)** — Covers certified-nursery sourcing within HLB/ACP quarantine zones, soil pH (`5.5–6.5` / `6.0–6.5`), elevated root-flare planting to prevent *Phytophthora*, pine-bark/gritty container mixes, seasonal watering, and greenhouse (`>=5 °C`) vs indoor (`13–24 °C`) overwintering.
- **[Harvest and Handle Lemon](../procedures/harvest-lemon.md)** — Covers spot-picking by size ring (`2 1/8–2 1/2 in`) and `>=25%` juice maturity, preventing dew-wet oleocellosis rind spotting, green-lemon curing (`13–14.5 °C`, `85–90% RH`), tree storage, scab/pest monitoring, and skin/canning safety.

<a id="lemon-green-harvest-curing"></a>
Commercial true lemons do not ripen further on a dry counter after picking (non-climacteric), yet green-to-silver lemons picked at full juice (`>=25%` juice by weight/volume) with clean clippers flush against the button develop smooth yellow peel, thinner rind, and months of storage life when cured slowly in dark humid storage around 13–14.5 °C (56–58 °F) at 85–90% RH[^morton_lemon][^uf_citrus]. Cold storage trials on green `'Lisbon'` lemons also hold fruit well at 10–14 °C, whereas 5–7 days at 22 °C accelerates degreening when earlier yellow color is desired[^pmc_lemon_fly]. In backyard gardens, tree-ripened yellow lemons hold well right on the branch for weeks in mild winter weather and should be left unwashed until use to avoid accelerating decay[^uf_citrus].

<a id="lemon-hlb-diagnostics"></a>
<a id="lemon-furocoumarin-safety"></a>
<a id="lemon-canning-acidity-safety"></a>
## Diagnostics & Safety Boundaries

- **Huanglongbing (HLB / Citrus Greening) & Quarantine**: Look for **asymmetrical blotchy yellow mottling** across the midrib (unlike symmetrical Zn, Fe, or Mg deficiency patterns), lopsided small fruit with bitter juice, aborted seeds, a yellow vascular stain beneath the calyx button, and fruit remaining green at the stylar end[^uf_hlb]. Inside ACP/HLB quarantine areas, do not transport leaves, stems, clippings, uncertified scions, or unwashed stemmed fruit, and purchase only certified greenhouse-grown trees[^cct_hlb][^cdfa_acp][^uga_b804].
- **Humid-Climate Scab (*Elsinoë fawcettii*) vs Oleocellosis**: *E. fawcettii* forms raised, corky, warty pustules within roughly 3 days on young leaves and 7 days on wetted fruits, rendering lemons like `'Bearss'` and `'Eureka'` unsightly in humid summer-rainfall districts without protective copper timing[^morton_lemon][^pmc_scab]. Mechanical bruising of dewy or turgid green fruit ruptures oil glands into sunken brown **oleocellosis** spots—wait until fruit surfaces dry before picking[^morton_lemon].
- **Phytophotodermatitis & Thorns**: Cold-pressed lemon essential oil and peel juice contain bergamottin, 8-geranyloxypsoralen, and related phototoxic furocoumarins[^pmc_lemon_eo]; sunlight (UVA) exposure after harvesting, zesting, or squeezing outdoors can trigger delayed erythema and blistering phytophotodermatitis[^pmc_furo][^morton_lemon]. Prune and pick carefully around stiff axillary twig spines[^morton_lemon].
- **Home-Canning Acidification**: Fresh true lemon juice varies in pH by cultivar and maturity and can introduce surface microbes from the rind; never substitute fresh-squeezed juice for commercially bottled lemon juice from concentrate (which standardizes acidity at pH <=4.6 dosing such as 1 Tbsp/pint or 2 Tbsp/quart tomatoes) in boiling-water-bath canning or shelf-stable acidified preserves[^nchfp_acid][^umn_canning][^psu_canning].

[^grin_lemon]: USDA ARS GRIN-Global Taxonomy, *Citrus × limon* (L.) Osbeck (Taxon 10732), https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10732
[^morton_lemon]: Morton, J.F. (1987), *Lemon* (*Citrus limon*), Fruits of Warm Climates, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/lemon.html
[^nparks_lemon]: Singapore NParks Flora & Fauna Web, *Citrus × limon*, https://www.nparks.gov.sg/florafaunaweb/flora/3/6/3671
[^uga_b804]: University of Georgia Extension Bulletin 804 (rev. Oct 2024), *Citrus Fruit for Southern and Coastal Georgia*, https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
[^clemson_1364]: Clemson Cooperative Extension HGIC 1364 (May 2024), *In-Ground Citrus Production*, https://hgic.clemson.edu/factsheet/in-ground-citrus-production/
[^msstate_container]: Mississippi State University Extension Publication P2542, *Growing Citrus in Containers in Mississippi*, https://extension.msstate.edu/publications/growing-citrus-containers-mississippi
[^umd_citrus]: University of Maryland Extension, *Growing Dwarf Citrus*, https://extension.umd.edu/resource/growing-dwarf-citrus
[^rhs_citrus]: Royal Horticultural Society (RHS), *Citrus: grow your own*, https://www.rhs.org.uk/fruit/citrus/grow-your-own
[^uf_meyer]: UF/IFAS Gardening Solutions, *Meyer Lemon*, https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/meyer-lemon/
[^uf_citrus]: UF/IFAS Gardening Solutions, *Citrus*, https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/citrus/
[^uf_hlb]: UF/IFAS Gardening Solutions, *Citrus Greening FAQs*, https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
[^uc_phyt_root]: UC IPM Agriculture, *Citrus: Phytophthora Root Rot*, https://ipm.ucanr.edu/agriculture/citrus/phytophthora-root-rot/
[^pmc_scab]: Hyun et al. (PMC8200574), *Elsinoë fawcettii* citrus scab symptom progression, https://pmc.ncbi.nlm.nih.gov/articles/PMC8200574/
[^pmc_lemon_fly]: Follett et al. (PMC12112354), Green 'Lisbon' lemon degreening, storage, and conditional nonhost testing, https://pmc.ncbi.nlm.nih.gov/articles/PMC12112354/
[^pmc_furo]: Phytophotodermatitis from citrus furocoumarins and UVA exposure (PMC12503638), https://pmc.ncbi.nlm.nih.gov/articles/PMC12503638/
[^pmc_lemon_eo]: Nonvolatile furocoumarins and volatile profile of cold-pressed *Citrus limon* essential oil (PMC13376701), https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/
[^cct_hlb]: California Citrus Threat, *Huanglongbing Quarantine*, https://californiacitrusthreat.org/pest-disease/huanglongbing-quarantine/
[^cdfa_acp]: California Department of Food and Agriculture (CDFA), *Asian Citrus Psyllid Regional Quarantine Zones*, https://www.cdfa.ca.gov/citrus/pests_diseases/acp/regulation.html
[^nchfp_acid]: National Center for Home Food Preservation (NCHFP), *Tomato Acidification Directions*, https://nchfp.uga.edu/how/can/canning-tomatoes/tomato-acidification-directions/
[^umn_canning]: University of Minnesota Extension, *Canning Tomatoes (Acidification & Bottled Lemon Juice)*, https://extension.umn.edu/food/preparing/cooking-at-home/food-preservation/canning/tomatoes
[^psu_canning]: Penn State Extension, *Canning and Freezing Questions and Answers*, https://extension.psu.edu/canning-and-freezing-questions-and-answers
