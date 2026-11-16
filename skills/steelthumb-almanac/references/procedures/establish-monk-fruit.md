---
type: Procedure
title: 'Establish and Hand-Pollinate Monk Fruit Vines'
description: 'Hydroprimed 40 C seed establishment, humid pH ~5.5 acidic bed preparation, trellis support for dioecious climbers, and daily paintbrush hand pollination at full anthesis.'
status: draft
sources:
  - id: fmr_ma_fang_2024
    title: 'Ma & Fang (2024): Siraitia grosvenorii Agronomy, Climate, and Bioactives (Food Materials Research)'
    resource: 'https://www.maxapress.com/data/article/fmr/preview/pdf/fmr-0024-0019.pdf'
  - id: pmc_shivani_2021
    title: 'Shivani et al. (2021): Phenology, Manual Pollination, Germination, and Mogroside-V Dynamics (PMC7973523)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7973523/'
  - id: pmc_ma_2024_greenhouse
    title: 'Ma et al. (2024): Greenhouse Germination, Climate, and Paintbrush Pollination of Monk Fruit (PMC10986896)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10986896/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/monk-fruit.md
  claims:
    - id: establish-monk-fruit-site-climate
      kind: recommendation
      statement: 'Prepare loose, humus-rich well-drained beds between pH 4.0 and 6.5 (target pH ~5.5; avoid <4.0 cadmium-mobilizing acidity) in misty mild subtropical settings (15-30 C, RH >=75%, 6-7 h/day filtered sun) or protected greenhouses held near 18-32 C and ~75% RH.'
      quantity:
        property: relative_humidity_minimum
        unit: percent
        value: 75
        basis: 'Minimum ambient relative humidity for steady mountain and greenhouse vine growth'
      applicability:
        conditions: 'Sturdy trellises or overhead arbors required to carry vigorous 3-5+ m climbing shoots.'
      evidence:
        - source_id: fmr_ma_fang_2024
          relation: supports
          locator: 'Mountain climate specs (15-30 C, >=75% RH, 6-7 h sun, pH 5.5, <4.0 Cd alert)'
        - source_id: pmc_ma_2024_greenhouse
          relation: supports
          locator: 'Greenhouse 18-32 C, ~75% RH, and vertical climbing trellis support'
    - id: establish-monk-fruit-seed-priming
      kind: recommendation
      statement: 'Hydroprime dry seed at 40 C for exactly 24 hours before sowing (achieving ~77.3% germination in 12 days while avoiding 72-hour over-soaking) or extract/sterilize seed coats in 10% bleach for 2 minutes in clean greenhouse nursery trays, rearing multiple plants to ensure both sexes.'
      quantity:
        property: hydropriming_duration
        unit: h
        value: 24
        basis: '40 C water soak duration before nursery sowing'
      applicability:
        conditions: 'Once vines flower, retain sturdy pollen-producing male vines alongside female fruiting vines.'
      evidence:
        - source_id: pmc_shivani_2021
          relation: supports
          locator: '40 C 24 h hydropriming (77.33%) vs 72 h steep drop (49.78%)'
        - source_id: pmc_ma_2024_greenhouse
          relation: supports
          locator: 'Coat removal and 2 min 10% bleach surface decontamination'
    - id: establish-monk-fruit-manual-pollination-and-tag
      kind: recommendation
      statement: 'Inspect vines daily during bloom and hand-transfer pollen from fresh open male blossoms onto every newly opened Stage III female stigma using a fine paintbrush within the ~2-day female receptivity period (morning at flower opening in greenhouse protocols), immediately tying a dated tag onto each pollinated pedicel.'
      quantity:
        property: female_receptivity_window
        unit: h
        value: 48
        basis: 'Two-day female flower window peaking at Stage III full petal opening'
      applicability:
        conditions: 'Unassisted field flowers set 0% fruit because sticky pollen and nectarless female flowers fail to self-pollinate.'
      evidence:
        - source_id: pmc_shivani_2021
          relation: supports
          locator: '0% unassisted set, Stage III receptivity test, and 2-day female blossom lifespan'
        - source_id: pmc_ma_2024_greenhouse
          relation: supports
          locator: 'Morning paintbrush manual pollination at flower opening'
---

# Establish and Hand-Pollinate Monk Fruit Vines

Applies to: [Monk Fruit](../crops/monk-fruit.md).

## Site, Soil Acidity, and Microclimate Control

1. <a id="establish-monk-fruit-site-climate"></a>**Microclimate matching:** Select humid, frost-free hillsides or shaded high-humidity enclosures delivering **15-30 C** mild temperatures (greenhouse **18-32 C**), **>=75% relative humidity**, and **6-7 hours/day** of gentle filtered sun rather than harsh desiccating afternoon heat[^fmr_ma_fang_2024][^pmc_ma_2024_greenhouse].
2. **Loose humus-rich acidic bed:** Amend well-drained loam with composted organic humus so topsoil stays loose and acidic within **pH 4.0-6.5 (target pH ~5.5)**; verify via soil test that pH does not fall **below 4.0**, where acid-mobilized **cadmium** bioaccumulates in roots and fruits[^fmr_ma_fang_2024].
3. Erect sturdy overhead arbors or vertical trellising before planting so climbing 3-5 m annual vines remain well-aerated and flowers stay at eye/reach level for daily hand pollination[^pmc_shivani_2021][^pmc_ma_2024_greenhouse].

## Dormancy Breaking, Sowing, and Sex Ratio Management

1. <a id="establish-monk-fruit-seed-priming"></a>**Seed preparation:** Where clonal female/male tubers are unavailable, break hard-coat dormancy using either:
   - **Hydropriming protocol:** Soak sound seeds in warm **40 C water for 24 hours** (expect ~77% emergence within ~12 days in warm media); do **not** extend soaking to 72 hours, which reduces germination to ~50%[^pmc_shivani_2021].
   - **Greenhouse peel & sanitize protocol:** Peel outer woody seed coats cleanly, soak kernels in **10% household bleach for 2 minutes**, rinse with clean water, and sow immediately in sterile propagation mix[^pmc_ma_2024_greenhouse].
2. **Dioecious sex balance:** Because seed yields mixed male and female individuals, grow a multi-vine stand until flowering distinguishes male axillary racemes from solitary/clustered swollen-ovary female buds, retaining healthy male pollen donor vines interspersed along the trellis[^pmc_shivani_2021].

## Daily Stage III Hand Pollination and Tagging

1. <a id="establish-monk-fruit-manual-pollination-and-tag"></a>**No open-air shortcuts:** Expect **~0% fruit set** if flowers are left unassisted; nectarless female flowers and sticky heavy pollen do not move reliably by wind or ambient generalist insects[^pmc_shivani_2021].
2. **Anthesis & paintbrush technique:** Walk trellises daily as blossoms reach **fully open Stage III** (early in the morning at flower opening under Ma et al.'s greenhouse schedule; regional open-field wet climates warrant local timing observation)[^pmc_ma_2024_greenhouse][^pmc_shivani_2021]. Pluck newly opened male blossoms shedding fresh pollen (or lift sticky pollen grains directly onto a clean fine dry paintbrush) and dab evenly across the tri-lobed stigma of newly opened female flowers before their **~2-day (48 h)** receptive window ends[^pmc_shivani_2021][^pmc_ma_2024_greenhouse].
3. **Date tagging:** Immediately tie a small color-coded or dated weatherproof tag onto every pollinated female flower stem so harvest crew knows exact **days after pollination (DAP)** later in the season[^pmc_shivani_2021].

## References

[^fmr_ma_fang_2024]: [Ma & Fang (2024): Siraitia grosvenorii Bioactive Compounds and Cultivation Review (Food Materials Research)](https://www.maxapress.com/data/article/fmr/preview/pdf/fmr-0024-0019.pdf)
[^pmc_shivani_2021]: [Shivani et al. (2021): Phenology, Pollination Behavior, and Mogroside-V Dynamics of Monk Fruit (PMC7973523)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7973523/)
[^pmc_ma_2024_greenhouse]: [Ma et al. (2024): Cultivation and Greenhouse Manual Pollination of Monk Fruit (PMC10986896)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10986896/)
