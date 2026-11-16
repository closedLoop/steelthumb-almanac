---
type: Procedure
title: 'Harvest, Cure, Crack, and Process Bael'
status: draft
sources:
  - id: morton_1987_bael
    title: 'Morton, J. 1987. Bael Fruit (Fruits of Warm Climates, Purdue NewCROP)'
    resource: https://hort.purdue.edu/newcrop/morton/bael_fruit.html
  - id: icraf_bael
    title: 'World Agroforestry (ICRAF). Agroforestree Database: Aegle marmelos'
    resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Aegle_marmelos.PDF
  - id: nparks_bael
    title: 'NParks Singapore Flora & Fauna Web: Aegle marmelos'
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3292
  - id: indhumathi_2023_bael
    title: 'Indhumathi, Prabhu & Arulmozhiyan. 2023. Production Technology and Medicinal Properties of Bael (AgroScience Today 4(6):606-610)'
    resource: https://www.magazines.cornous.com/downloadpdf/165
  - id: singh_2024_bael
    title: 'Singh et al. 2023/2024. Screening of bael varieties against Alternaria leaf spot (Alternaria alternata) and epidemiology (ICAR IJAH PDF)'
    resource: https://epubs.icar.org.in/index.php/IJAH/article/download/180444/66656/534347
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/bael.md
  claims:
    - id: bael-harvest-8day-cure
      kind: recommendation
      statement: 'Pick fresh-market bael fruits individually when the hard shell turns yellowish-green and hold them for about 8 days after harvest until the remaining green tint fades and the stem separates cleanly.'
      quantity:
        property: postharvest_curing_duration
        value: 8
        unit: day
        basis: postharvest stem-separation and color cure before fresh sale or processing
      evidence:
        - source_id: morton_1987_bael
          relation: supports
          locator: 'Harvesting'
    - id: bael-harvest-stem-retention
      kind: recommendation
      statement: 'Clip bael fruits with a short piece of stem attached and lower them carefully rather than shaking or dropping from the canopy, because even small shell fractures lead to rapid fungal rot.'
      evidence:
        - source_id: morton_1987_bael
          relation: supports
          locator: 'Harvesting and Keeping Quality'
        - source_id: indhumathi_2023_bael
          relation: supports
          locator: 'Cultural Practices'
    - id: bael-stage-split-uses
      kind: recommendation
      statement: 'Match harvest stage to culinary preparation: pick fully mature yellowing-shell fruit (10-11 months post-bloom) for strained sherbet drinks and jams, versus unripe or semi-ripe fruit sliced thin, dried, or cooked in sugar syrup for murabba preserves.'
      evidence:
        - source_id: morton_1987_bael
          relation: supports
          locator: 'Season and Food Uses'
        - source_id: singh_2024_bael
          relation: supports
          locator: 'Introduction'
        - source_id: nparks_bael
          relation: supports
          locator: 'Ethnobotanical Uses'
---

Procedure for [Bael](../crops/bael.md) (`Aegle marmelos`): maturity selection by product end-use, impact-free picking, postharvest curing, cracking the woody pericarp, and safe preparation of pulp sherbet and *murabba*.

## Maturity Check by End Use (10–11 Months Post-Bloom)

Bael blooms in April–May and carries fruit on the tree through monsoon and winter for `10 to 11 months` before ripening from March through June of the following year (early cultivars such as `'Thar Divya'` mature slightly earlier, starting around February)[^morton_1987_bael][^indhumathi_2023_bael]:

- <a id="bael-stage-split-uses"></a>**Fresh eating, sherbet drinks, and jam:** Wait until the hard shell turns **yellowish-green** (greenish-grey stage fading toward pale yellow) and the stem separates readily after curing[^morton_1987_bael][^nparks_bael]. Fully tree-ripened pale yellow fruits often drop on their own if left late, risking fatal shell cracks[^morton_1987_bael].
- ***Murabba* preserves and dried medicinal slices:** Harvest **unripe to semi-ripe** full-sized green fruits before pulp softens completely; peel/slice the firm flesh thinly for sun-drying or simmering in sugar syrup into traditional *murabba*[^morton_1987_bael][^singh_2024_bael][^nparks_bael].

## Impact-Free Harvest and Curing

1. **Pick individually with stem attached:** <a id="bael-harvest-stem-retention"></a>Never shake trees or drop bael fruit onto bare ground or baskets; even hairline cracks in the hard pericarp admit opportunistic fruit rot fungi and spoil whole storage lots[^morton_1987_bael][^indhumathi_2023_bael]. Clip fruits cleanly leaving a stub of pedicel intact[^morton_1987_bael].
2. **Watch for thorns while picking:** Wear heavy gloves and eye protection when reaching inside spiny interior branches[^morton_1987_bael][^nparks_bael].
3. **Cure ~8 days off the tree:** <a id="bael-harvest-8day-cure"></a>Hold picked yellowish-green fruits in a dry, shaded, well-ventilated space for roughly `8 days` until all residual green disappears from the shell and the retained stem stub detaches easily, maximizing fragrance and sugar balance[^morton_1987_bael]. Intact, uncracked cured fruits keep for `2 weeks` at ambient tropical temperatures (~`30 C`) and up to `3 months` in cool storage around `9 C`[^morton_1987_bael].

## Opening the Woody Shell and Culinary Processing

1. **Cracking by cultivar rind type:** Wild seedlings and thick-shelled types have a dense woody shell that cannot be cut with a kitchen knife—score with a small saw, cleave gently with a heavy machete, or crack cleanly with a hammer or mallet over a folded cloth so pulp does not scatter[^morton_1987_bael]. Thin-rind improved cultivars (`'Kaghzi'`, `'NB-5'`, `'NB-17'`, `'Pant Shivani'`) crack much more easily with lighter tapping[^morton_1987_bael][^indhumathi_2023_bael].
2. **Pulp extraction for sherbet (*bael panna*) and jam:** Scoop the aromatic pale-orange pulp, fibrous placenta, and gum-filled seed cavities into a bowl, mash with clean water, let soften briefly, and press through a coarse wire or bamboo strainer to discard tough seeds and sticky mucilage[^morton_1987_bael]. Chill and dilute the strained nectar with water, cane/palm sugar, lime, or spices; alternatively cook strained pulp with sugar and acid into jam or fruit leather[^morton_1987_bael].
3. **Safety boundary:** Discard hard astringent wild rinds (`~20%` tannin) and avoid ingesting crude leaf preparations or high-dose medicinal extracts outside food-pulp or preserve forms, given documented furocoumarin (`psoralen`, `marmelosin`), alkaloid (`skimmianine`), and livestock abortifacient/antifertility cautions[^morton_1987_bael][^icraf_bael][^indhumathi_2023_bael].

[^morton_1987_bael]: https://hort.purdue.edu/newcrop/morton/bael_fruit.html
[^icraf_bael]: https://apps.worldagroforestry.org/treedb/AFTPDFS/Aegle_marmelos.PDF
[^nparks_bael]: https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3292
[^indhumathi_2023_bael]: https://www.magazines.cornous.com/downloadpdf/165
[^singh_2024_bael]: https://epubs.icar.org.in/index.php/IJAH/article/download/180444/66656/534347
