---
type: Procedure
title: 'Harvest, Cure, and Safely Process True Lemon (Citrus × limon)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/lemon.md
  claims:
    - id: harvest-lemon-maturity-ring
      kind: recommendation
      statement: >-
        Spot-pick commercial lemons dark-green to silver-green once fruit passes 5.4–6.4 cm
        (2 1/8–2 1/2 in) sizing rings and yields at least 25% juice, clipping flush above the
        calyx button with blunt clippers rather than pulling fruit off by hand.
      quantity:
        property: commercial sizing ring diameter
        min: 5.4
        max: 6.4
        unit: cm
      evidence:
        - source_id: morton_lemon
          relation: supports
        - source_id: uf_citrus
          relation: qualifies
    - id: harvest-lemon-oleocellosis-avoidance
      kind: recommendation
      statement: >-
        Never harvest lemons wet with morning dew or rain and handle picked fruit gently in shallow
        containers to prevent oil-gland rupture (oleocellosis) and postharvest green/blue mold entry.
      evidence:
        - source_id: morton_lemon
          relation: supports
    - id: harvest-lemon-curing-storage
      kind: recommendation
      statement: >-
        Cure green-picked lemons for extended storage in dark, high-humidity rooms at 13–14.5 °C
        (56–58 °F) and 85–90% relative humidity (or refrigerate near 10–14 °C), whereas home growers
        may leave ripe yellow fruit on the tree and avoid washing until immediately before eating.
      quantity:
        property: lemon curing temperature
        min: 13.0
        max: 14.5
        unit: °C
      evidence:
        - source_id: morton_lemon
          relation: supports
        - source_id: pmc_lemon_fly
          relation: qualifies
        - source_id: uf_citrus
          relation: supports
    - id: harvest-lemon-handling-canning-safety
      kind: recommendation
      statement: >-
        Wash peel oil and juice off skin before UVA sun exposure to prevent phytophotodermatitis,
        watch for stiff twig spines during harvest, and use commercial bottled lemon juice from
        concentrate (1 Tbsp/pt or 2 Tbsp/qt tomatoes) rather than fresh juice for home canning.
      evidence:
        - source_id: pmc_furo
          relation: supports
        - source_id: pmc_lemon_eo
          relation: supports
        - source_id: morton_lemon
          relation: supports
        - source_id: nchfp_acid
          relation: supports
        - source_id: umn_canning
          relation: supports
sources:
  - id: morton_lemon
    resource: https://hort.purdue.edu/newcrop/morton/lemon.html
  - id: uf_citrus
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/citrus/
  - id: pmc_lemon_fly
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12112354/
  - id: pmc_scab
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8200574/
  - id: clemson_pests
    resource: https://hgic.clemson.edu/factsheet/citrus-insects-related-pests/
  - id: uc_scales
    resource: https://ipm.ucanr.edu/home-and-landscape/scales/
  - id: uc_clm
    resource: https://ipm.ucanr.edu/home-and-landscape/citrus-leafminer/
  - id: pmc_furo
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12503638/
  - id: pmc_lemon_eo
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/
  - id: nchfp_acid
    resource: https://nchfp.uga.edu/how/can/canning-tomatoes/tomato-acidification-directions/
  - id: umn_canning
    resource: https://extension.umn.edu/food/preparing/cooking-at-home/food-preservation/canning/tomatoes
  - id: psu_canning
    resource: https://extension.psu.edu/canning-and-freezing-questions-and-answers
---

# Harvest, Cure, and Safely Process True Lemon (*Citrus × limon*)

This procedure applies to [Lemon](../crops/lemon.md) (*Citrus × limon*) harvest, postharvest curing, pre-harvest pest inspection, and safe food preservation.

## 1. Pre-Harvest Sanitation & Scab/Pest Triage

1. **Inspect fruit surfaces before harvest**: In humid summer climates, raised corky warts on fruit and young leaves signal citrus scab (*Elsinoë fawcettii*, appearing roughly 3 days post-infection on flush and 7 days on wetted fruit)[^pmc_scab][^morton_lemon]. Inside canopies, inspect twigs and undersides for armored or soft scales and control honeydew-tending ants before applying 1% (tender shoots) to 2% (mature foliage) horticultural oil strictly within `7–29 °C` (`45–85 °F`) and off open bloom[^clemson_pests][^uc_scales]. Leave mature citrus leafminer serpentine tunnels unpruned because leaf removal stimulates more vulnerable tender flush[^uc_clm].

## 2. Maturity Judging & Clipping Technique

<a id="harvest-lemon-maturity-ring"></a>
1. **Test juice before picking**: Because everbearing lemons are non-climacteric, sample one fruit before spot-picking a green crop; commercial lemons reach harvest grade at `>=25%` juice (or tree-yellow full flavor for kitchen harvests) and pass through `5.4–6.4 cm` (`2 1/8–2 1/2 in`) sizing rings[^morton_lemon][^uf_citrus].
2. **Clip flush at the button**: Cut stems right above the green calyx button using clean citrus clippers (or carefully grasp and twist-snap home tree-ripe yellow fruit only if the stem separates without tearing the rind button)[^morton_lemon][^uf_citrus]. Leaving a projecting stem stub punctures adjacent fruit in baskets[^morton_lemon].
<a id="harvest-lemon-oleocellosis-avoidance"></a>
3. **Wait for dry peel surfaces**: Do not pick lemons wet with dew, rain, or overhead irrigation; turgid morning fruit suffers **oleocellosis** (sunken brown oil-gland spotting) from minor pressure during harvest[^morton_lemon].

## 3. Green-Lemon Curing vs Home Tree Storage

<a id="harvest-lemon-curing-storage"></a>
1. **Cure green-to-silver harvests for long keeping**: Stack clean, dry green-to-silver lemons in ventilated trays in dark storage held at `13–14.5 °C` (`56–58 °F`) and `85–90%` relative humidity, where peels slowly color yellow, thin down, and keep for 4 months or more; commercial green `'Lisbon'` fruit also stores well at `10–14 °C` or degreens in `5–7 days` at `22 °C`[^morton_lemon][^pmc_lemon_fly].
2. **Hold small home harvests on the tree**: In frost-free weather, mature yellow lemons hold quality longest right on the tree; once picked, store dry without washing until ready to use, because wetting removes protective natural wax and accelerates mold decay[^uf_citrus]. Dispose of dropped cull fruit or quarantined clippings according to local HLB/ACP waste rules rather than transporting leafed fruit across quarantine boundaries.

## 4. Handling Safety & Acidified Canning Rules

<a id="harvest-lemon-handling-canning-safety"></a>
1. **Wash off furocoumarins and guard against spines**: Wear gloves and long sleeves when reaching inside thorny branches (`'Lisbon'`, `'Villafranca'`); wash lemon juice and essential oil off bare hands and forearms immediately with soap and water and stay out of strong UVA sunlight to prevent delayed blistering phytophotodermatitis[^morton_lemon][^pmc_furo][^pmc_lemon_eo].
2. **Never use fresh lemon juice to acidify home-canned tomatoes or curd preserves**: Natural lemon juice varies in citric acid concentration and can carry surface spoilage microbes from the rind; use commercially bottled lemon juice from concentrate at `1 Tbsp per pint` or `2 Tbsp per quart` for safe water-bath canning (`pH <=4.6`), or follow tested bottled-juice formulations such as home-canned lemon curd (`4 months` cool dark shelf life or `1 year` frozen)[^nchfp_acid][^umn_canning][^psu_canning].

[^morton_lemon]: Morton, J.F. (1987), *Lemon* (*Citrus limon*), Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/lemon.html
[^uf_citrus]: UF/IFAS Gardening Solutions, *Citrus*, https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/citrus/
[^pmc_lemon_fly]: Follett et al. (PMC12112354), Green 'Lisbon' lemon degreening, storage, and conditional nonhost testing, https://pmc.ncbi.nlm.nih.gov/articles/PMC12112354/
[^pmc_scab]: Hyun et al. (PMC8200574), *Elsinoë fawcettii* citrus scab symptom progression, https://pmc.ncbi.nlm.nih.gov/articles/PMC8200574/
[^clemson_pests]: Clemson Cooperative Extension HGIC 2221 (May 2025), *Citrus Insects & Related Pests*, https://hgic.clemson.edu/factsheet/citrus-insects-related-pests/
[^uc_scales]: UC IPM Home and Landscape, *Scales*, https://ipm.ucanr.edu/home-and-landscape/scales/
[^uc_clm]: UC IPM Home and Landscape, *Citrus Leafminer*, https://ipm.ucanr.edu/home-and-landscape/citrus-leafminer/
[^pmc_furo]: Phytophotodermatitis from citrus furocoumarins and UVA exposure (PMC12503638), https://pmc.ncbi.nlm.nih.gov/articles/PMC12503638/
[^pmc_lemon_eo]: Nonvolatile furocoumarins and volatile profile of cold-pressed *Citrus limon* essential oil (PMC13376701), https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/
[^nchfp_acid]: National Center for Home Food Preservation (NCHFP), *Tomato Acidification Directions*, https://nchfp.uga.edu/how/can/canning-tomatoes/tomato-acidification-directions/
[^umn_canning]: University of Minnesota Extension, *Canning Tomatoes (Acidification & Bottled Lemon Juice)*, https://extension.umn.edu/food/preparing/cooking-at-home/food-preservation/canning/tomatoes
[^psu_canning]: Penn State Extension, *Canning and Freezing Questions and Answers*, https://extension.psu.edu/canning-and-freezing-questions-and-answers
