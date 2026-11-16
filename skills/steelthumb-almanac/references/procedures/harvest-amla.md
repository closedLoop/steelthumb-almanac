---
type: Procedure
title: 'Harvest, Store, and Process Amla'
status: draft
sources:
  - id: morton_1987_emblic
    title: 'Morton, J. 1987. Emblic (Fruits of Warm Climates, Purdue NewCROP)'
    resource: https://hort.purdue.edu/newcrop/morton/emblic.html
  - id: tnau_amla
    title: 'TNAU Agritech Portal: Horticulture - Fruits - Amla'
    resource: https://agritech.tnau.ac.in/horticulture/horti_fruits_amla.html
  - id: eagri_lec31
    title: 'eAgri HORT 282 Lecture 31: Aonla (Emblica officinalis)'
    resource: http://eagri.org/eagri50/HORT282/pdf/lec31.pdf
  - id: mahajan_2023_amla
    title: 'Mahajan et al. 2023. Genome of Phyllanthus emblica: the medicinal plant Amla with super antioxidant properties (Frontiers in Plant Science / PMC10505619)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10505619/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/amla.md
  claims:
    - id: amla-harvest-maturity-color
      kind: recommendation
      statement: 'Harvest amla in winter (for example February in India, or winter-early spring in Florida) when the smooth 6-furrowed fruit remains hard and unyielding but light-green skin turns dull greenish-yellow, translucent whitish, or rarely brick-red.'
      evidence:
        - source_id: eagri_lec31
          relation: supports
          locator: 'Harvesting and yield'
        - source_id: morton_1987_emblic
          relation: supports
          locator: 'Description and Season'
    - id: amla-bearing-yield-range
      kind: descriptive
      statement: 'Budded amla trees begin bearing 4 to 5 years after planting, producing 50 to 70 kg per mature 10-year tree (60-70 g average fruit weight) in eAgri estimates and up to 100 kg per tree under intensive TNAU management.'
      quantity:
        property: mature_tree_yield
        min: 50
        max: 100
        unit: kg_per_tree_per_year
        basis: mature irrigated orchard yield range across eAgri and TNAU
      evidence:
        - source_id: eagri_lec31
          relation: supports
          locator: 'Harvesting and yield'
        - source_id: tnau_amla
          relation: supports
          locator: 'Yield'
    - id: amla-sundry-ascorbate-loss
      kind: descriptive
      statement: 'Sun-drying fresh amla destroys roughly 65% of its ascorbic acid (and drying at 100 C destroys 72%), whereas cold storage of fresh juice at 2 C loses only 14% after 45 days and vacuum-drying at 60-80 C retains high concentrated levels.'
      quantity:
        property: sun_drying_ascorbic_acid_loss
        value: 65
        unit: percent
        basis: dehydration method comparison in Morton
      evidence:
        - source_id: morton_1987_emblic
          relation: supports
          locator: 'Food Value - Ascorbic acid stability'
---

Procedure for [Amla](../crops/amla.md) (`Phyllanthus emblica`): identifying harvest maturity, mechanical/hand harvesting without tearing brittle twigs, controlling storage rot, and preserving vitamin C while taming harsh tannins.

## Harvest Maturity Cues and Yield Expectations

- <a id="amla-bearing-yield-range"></a>**First crop & yield:** Trees start bearing `4–5 years` after planting and remain productive up to `70 years` (`50 years` in Morton), yielding `50–70 kg` per 10-year tree at `60–70 g` average fruit weight (`15–20` fruits/kg) in `eAgri` or `~100 kg/tree` in intensive `TNAU` orchards (older `'Banarsi'` / `'Chakaiya'` dryland trees reported lower in Morton at `16–25 kg/tree`)[^eagri_lec31][^tnau_amla][^morton_1987_emblic].
- <a id="amla-harvest-maturity-color"></a>**Do NOT wait for softness:** Amla fruits stay crisp, dense, and unyielding to the touch when fully ripe[^morton_1987_emblic][^eagri_lec31]. Harvest during cool dry winter (`February` in Indian main crop; winter–early spring in Florida) once the skin shifts from bright immature light-green to **dull greenish-yellow, whitish-translucent** (characteristic of `'Banarasi'`), or occasionally brick-red along the six pale longitudinal furrows, often appearing glossy when wiped clean[^eagri_lec31][^morton_1987_emblic].

## Harvesting Technique and Storage Hygiene

1. **Shaking or hooked bamboo poles:** Mature fruits cling tightly and will not drop from gentle tapping; harvest onto clean catch-sheets/tarps by **vigorous branch shaking**, or reach high limbs carefully with **long bamboo poles fitted with hooks** without snapping brittle scaffold wood[^eagri_lec31][^morton_1987_emblic].
2. **Sort damaged fruits & deter *Penicillium islandicum*:** Healthy firm fruits tolerate transport well, but bruised or split lots develop blue mold rot (*Penicillium islandicum*) in market crates[^morton_1987_emblic]. Morton notes traditional market rinsing with very dilute sodium chloride (`NaCl`) or dilute borax washes (food-grade regulatory status varies—use potable cold-water + mild salt wash and dry surface before cool storage)[^morton_1987_emblic].

## Processing, Tannin Reduction, and Vitamin C Preservation

1. <a id="amla-sundry-ascorbate-loss"></a>**Protect vitamin C from sun & high heat:** Amla owes its antioxidant value (`467–1,814 mg/100 g` fresh) to tannins protecting ascorbate, yet **open sun-drying loses `65%`** and **boiling/high-heat oven drying (`100 C`) loses `72%`** of ascorbic acid[^morton_1987_emblic][^mahajan_2023_amla]. If juicing, store expressed juice at `2 C` (`35.6 F`, losing only `14%` in `45` days), or use low-temperature vacuum-drying (`60–80 C`) for potent powder[^morton_1987_emblic].
2. **Remove harsh bitterness/astringency for eating:**
   - **Whole preserves (*murabba*) & candies:** Brine firm fruits, wash, prick skins deeply with non-reactive forks/prickers, blanch gently (traditionally with alum solution in Indian preserves), layer in sugar until syrup draws out moisture, then simmer and pack cleanly[^morton_1987_emblic].
   - **Pickles, chutneys & dried chips:** Soak pitted/sliced flesh briefly in salt brine or pair with tamarind, lime, or unripe mango; shade- or warm-air dry thin pitted wedges into *amla supari* or powder for curries and tart sauces[^morton_1987_emblic].
3. **Avoid stone-crushing & chronic crude extracts:** Discard the central 6-seeded hexagonal woody stone cleanly; do not take concentrated tannin extracts chronically outside ordinary culinary foods due to Morton's antinutrient and chronic high-tannin warnings[^morton_1987_emblic][^mahajan_2023_amla].

[^morton_1987_emblic]: https://hort.purdue.edu/newcrop/morton/emblic.html
[^tnau_amla]: https://agritech.tnau.ac.in/horticulture/horti_fruits_amla.html
[^eagri_lec31]: http://eagri.org/eagri50/HORT282/pdf/lec31.pdf
[^mahajan_2023_amla]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10505619/
