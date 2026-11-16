---
type: Procedure
title: 'Harvest and Dry Monk Fruit by DAP for Peak Mogroside V'
description: 'Pollination-date 70-85 DAP harvesting before bitter immature harvest, controlled 70 C hot-air dehydration from ~74.5% down to <=15% storage moisture, and avoiding >90 C scorching.'
status: draft
sources:
  - id: fmr_ma_fang_2024
    title: 'Ma & Fang (2024): Siraitia grosvenorii Agronomy, Climate, and Bioactives (Food Materials Research)'
    resource: 'https://www.maxapress.com/data/article/fmr/preview/pdf/fmr-0024-0019.pdf'
  - id: pmc_shivani_2021
    title: 'Shivani et al. (2021): Phenology, Manual Pollination, Germination, and Mogroside-V Dynamics (PMC7973523)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7973523/'
  - id: pmc_li_2026_drying
    title: 'Li et al. (2026): Controlled Drying Temperature and Enzymatic Boundaries in Monk Fruit (PMC12841080)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12841080/'
  - id: pmc_hong_2022_drying
    title: 'Hong et al. (2022): Effects of Different Drying Methods on Monk Fruit Bioactives (PMC9108421)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9108421/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/monk-fruit.md
  claims:
    - id: harvest-monk-fruit-dap-maturity
      kind: recommendation
      statement: 'Harvest each tagged fruit strictly at 70-85 days after pollination (~80 DAP benchmark) rather than by green shell diameter, because unripe fruits hold bitter mogroside IIE while sweet mogroside V surges steeply only after ~70 DAP.'
      quantity:
        property: peak_mogroside_harvest_dap
        unit: day
        min: 70
        max: 85
        basis: 'Days elapsed from manual pollination tag date to harvest'
      applicability:
        conditions: 'Cooler mountain autumns lean toward 80-85 DAP; verify with test batch flavor or HPLC where critical.'
      evidence:
        - source_id: pmc_shivani_2021
          relation: supports
          locator: '70-80+ DAP sharp rise in mogroside V (0.69% DW at 80 DAP, lit. 0.5-1.4%)'
        - source_id: fmr_ma_fang_2024
          relation: supports
          locator: 'Unripe bitter MIIE conversion to sweet MV during maturation'
    - id: harvest-monk-fruit-controlled-drying
      kind: recommendation
      statement: 'Dry sound fresh gourds (~74.5% initial moisture) promptly down to <=15% safe storage moisture using controlled ~70 C hot-air drying for 96 hours rather than slow 45-70 C x 6-8 day browning kilns or >90 C high-heat scorching, which degrades mogrosides and imparts bitter burnt flavors.'
      quantity:
        property: target_dried_moisture
        unit: percent
        value: 15
        basis: 'Post-drying equilibrium fruit moisture ceiling for stable shelf storage'
      applicability:
        conditions: 'Temperatures above 40-50 C also irreversibly denature biosynthase enzymes (squalene epoxidase, epoxide hydrolase, UGTs) and arrest mold.'
      evidence:
        - source_id: pmc_li_2026_drying
          relation: supports
          locator: '74.5% -> 15% moisture, 70 C x 96 h optimum vs >90 C scorching and 40-50 C enzyme bounds'
        - source_id: pmc_hong_2022_drying
          relation: qualifies
          locator: '45-70 C x 6-8 d traditional browning and mogroside losses compared with low-temp/vacuum drying'
---

# Harvest and Dry Monk Fruit by DAP for Peak Mogroside V

Applies to: [Monk Fruit](../crops/monk-fruit.md).

## Tag-Guided Harvest Timing (70-85 DAP)

1. <a id="harvest-monk-fruit-dap-maturity"></a>**Rely on pollination tags, not fruit size:** Monk fruit expands close to final gourd diameter well before biochemical sweetening occurs; early unripe fruit contains bitter cucurbitane precursors (**mogroside IIE**) instead of mature sweet **mogroside V**[^fmr_ma_fang_2024][^pmc_shivani_2021].
2. **Optimal harvest bracket:** Cut stems cleanly above fruits reaching **70-85 days after pollination (DAP)**—targeting **~80 DAP** where *Scientific Reports* and *Foods* trials document peak **mogroside V** accumulation (~0.69-1.4% dry weight)[^pmc_shivani_2021][^pmc_li_2026_drying].
3. **Sorting & culling:** Keep intact, unsplit, rot-free gourds cleanly separated from damaged cracked shells, and avoid sitting wet piles in humid shade because fresh ~80 DAP gourds hold **~74.5% moisture** and mold rapidly[^pmc_li_2026_drying].

## Controlled Dehydration and Enzymatic Stabilization

1. **Brush & air-surface prep:** Gently wipe surface soil off harvested shells cleanly without bruising rind skin; puncture or prick only if commercial perforated kiln specs require even steam release without bursting.
2. <a id="harvest-monk-fruit-controlled-drying"></a>**Controlled ~70 C dehydration:** Dry gourds down to **<=15% final moisture** using controlled forced-air drying at **~70 C for 96 hours**[^pmc_li_2026_drying]:
   - Passing **40-50 C** cleanly shuts down endogenous metabolic enzymes (*epoxide hydrolase*, *squalene epoxidase*, and UDP-glucosyltransferases) so biochemical profile locks in and surface molds are prevented[^pmc_li_2026_drying].
   - **Avoid >90 C traditional overheating:** Wood-fired/charcoal baking above ~90 C scorches shells, triggers excessive bitter burnt Maillard aromatics, and degrades sweet triterpene glycosides[^pmc_li_2026_drying].
   - **Traditional vs. modern note:** Slow traditional **45-70 C drying over 6-8 days** produces classic dark-brown roasted herbal tea fruits (*luo han guo*) at the cost of darker color and measurable mogroside V/11-oxo-mogroside V reduction relative to vacuum or controlled 70 C hot air[^pmc_hong_2022_drying][^pmc_li_2026_drying].
3. **Hermetic storage:** Cool completely before sealing whole or crushed dried gourds in airtight moisture-barrier containers in dark cool storage.

## References

[^fmr_ma_fang_2024]: [Ma & Fang (2024): Siraitia grosvenorii Bioactive Compounds and Cultivation Review (Food Materials Research)](https://www.maxapress.com/data/article/fmr/preview/pdf/fmr-0024-0019.pdf)
[^pmc_shivani_2021]: [Shivani et al. (2021): Phenology, Pollination Behavior, and Mogroside-V Dynamics of Monk Fruit (PMC7973523)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7973523/)
[^pmc_li_2026_drying]: [Li et al. (2026): Hot-Air Drying Quality and Enzymatic Stability in Siraitia grosvenorii (PMC12841080)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12841080/)
[^pmc_hong_2022_drying]: [Hong et al. (2022): Effects of Different Drying Methods on Monk Fruit Bioactives (PMC9108421)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9108421/)
