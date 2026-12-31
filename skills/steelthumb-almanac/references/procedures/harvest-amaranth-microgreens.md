---
type: Procedure
title: 'Harvest and handle amaranth microgreens: stage selection and fragile-stem care'
status: draft
sources:
- id: psu-food-safety
  title: Ensuring Food Safety in Microgreens Production (Penn State Extension)
  resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
- id: unh-fsma
  title: 'Sprouts or Microgreens: Where Does Your Farm Fall Under FSMA? (UNH Extension)'
  resource: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
- id: fda-produce-safety
  title: FSMA Final Rule on Produce Safety (US FDA)
  resource: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
- id: johnny-prod
  title: 'Micro Greens Production: Growing From Seed (Johnny''s Selected Seeds)'
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
- id: johnny-garnet-2247
  title: 'Amaranth, Garnet Red Organic Microgreen Seed (Johnny''s Selected Seeds 2247MG)'
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/amaranth-garnet-red-organic-microgreen-seed-2247MG.html
- id: bucky-2024
  title: 'Light manipulation as a route to enhancement of antioxidant properties in red amaranth and red lettuce (Bucky et al., 2024)'
  resource: https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2024.1386988/pdf
- id: souza-2025
  title: 'Densidade de semeio de microverdes de Amaranthus cruentus sob diferentes condutividades elétricas das soluções nutritivas (Souza et al., 2025)'
  resource: https://revista.lapprudes.net/RM/en/article/download/1573/1451
- id: digioia-2023
  title: 'Yield performance, mineral profile, and nitrate content in a selection of seventeen microgreen species (Di Gioia et al., 2023)'
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1220691/pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/amaranth-microgreens.md
  claims:
  - id: harvest-amaranth-stage-choice
    kind: recommendation
    statement: Harvest amaranth microgreens at full cotyledon to early first-true-leaf expansion (around 9 to 12 days) in uniform controlled environments, or delay to first-to-second true leaves (roughly 16 to 25 days, averaging 17 days in Garnet Red tray trials) when slower understory stems need extra days to clear cut height.
    applicability:
      conditions: Selecting harvest day based on stand uniformity across vertical farm vs soil tray setups.
    quantity:
      property: tray_harvest_days
      unit: d
      min: 16
      max: 25
    evidence:
    - source_id: bucky-2024
      relation: qualifies
      locator: Red Aztec chamber harvest at 9 DAS
    - source_id: souza-2025
      relation: qualifies
      locator: Asteca foam harvest at 10 DAS
    - source_id: johnny-garnet-2247
      relation: supports
      locator: 16 to 25 day window and 17 d second-true-leaf harvest to capture understory stems
    - source_id: digioia-2023
      relation: supports
      locator: Garnet red harvested at 18 DAS
  - id: harvest-amaranth-cut-height-dry-surface
    kind: recommendation
    statement: Allow surface moisture to dry briefly prior to harvest and shear shoots cleanly at about 5 mm above foam or medium surface with sanitized sharp blades so soil particles, damp-off lesions, and root mats stay excluded from the cut product.
    applicability:
      conditions: Fresh culinary harvest of fragile magenta hypocotyls grown above media.
    quantity:
      property: cut_height_above_medium
      unit: mm
      value: 5
    evidence:
    - source_id: souza-2025
      relation: supports
      locator: Cut cleanly at 5 mm above phenolic foam support
    - source_id: psu-food-safety
      relation: supports
      locator: Sanitized harvest tools and cutting above growing medium to prevent contamination
    - source_id: johnny-prod
      relation: supports
      locator: Pre-harvest dry foliage handling to minimize bruising and rot
  - id: harvest-amaranth-wash-and-fsma
    kind: recommendation
    statement: Handle delicate amaranth shoots gently without heavy agitation—harvesting dry under food-safe clean-bench practices where regulations and buyer specs permit—while recognizing that soil- or media-cut microgreens fall under general Produce Safety Rule standards rather than the sprout subpart when harvested above the substrate.
    applicability:
      conditions: Postharvest handling and US regulatory classification for cut microgreens consumed raw.
    evidence:
    - source_id: psu-food-safety
      relation: supports
      locator: Postharvest sanitation, potable water risks if washed, and cold chain handling
    - source_id: unh-fsma
      relation: supports
      locator: Distinction between covered microgreens harvested above media and Subpart M sprouts
    - source_id: fda-produce-safety
      relation: supports
      locator: FDA Produce Safety Rule baseline for raw covered produce
---
Harvesting [amaranth microgreens](../crops/amaranth-microgreens.md) requires careful canopy timing and minimal mechanical handling because thin crimson stems collapse quickly if bruised, wet-packed, or cut alongside contaminated substrate. Follow clean-cut protocols compatible with the [microgreen water and handling guide](../guides/microgreen-water-and-handling.md).[^psu-food-safety][^johnny-prod]

<a id="harvest-amaranth-stage-choice"></a>
1. **Judge harvest stage by stand uniformity**: Under warm uniform LEDs or foam mats, *A. tricolor* 'Red Aztec' and *A. cruentus* 'Asteca' commonly reach uniform cotyledon to first-true-leaf harvest in 9 to 12 days after sowing.[^bucky-2024][^souza-2025] In denser greenhouse or room-temperature 1020 peat trays of 'Garnet Red', delayed understory seedlings often lag beneath tall dominant stems; waiting until the first-to-second true leaf stage (around 17 days in trials, within a 16 to 25 day commercial span) markedly raises recoverable tray weight without turning woody.[^johnny-garnet-2247][^digioia-2023]

<a id="harvest-amaranth-cut-height-dry-surface"></a>
2. **Taper surface wetness and shear cleanly above the collar**: Hold back misting or bottom irrigation just ahead of harvest so cotyledons are dry to the touch, never slumped or dripping.[^johnny-prod] Using sanitized food-grade scissors or a sharp harvest knife, hold small handfuls lightly and cut roughly 5 mm above the foam or substrate line (and clearly above any discolored damping-off patches—discarding affected pockets rather than trimming through infected collars).[^souza-2025][^psu-food-safety]

<a id="harvest-amaranth-wash-and-fsma"></a>
3. **Pack dry and cold, and match produce-safety rules**: Unlike crunchy brassicas or pea shoots, ultra-tender magenta amaranth leaves bruise, bleed betalains, and waterlog easily during vigorous dunk washing; clean unwashed harvest into dry, food-grade vented clamshells chilled promptly preserves quality better when potable water wash is unnecessary.[^psu-food-safety][^johnny-prod] Note that cutting above substrate puts amaranth microgreens under standard raw produce safety rules (FDA Produce Safety Rule / clean-surface GAPs) rather than sprouted-seed Subpart M rules, though seed hygiene, clean irrigation water, and sanitized blades remain critical because shoots are eaten raw.[^unh-fsma][^fda-produce-safety][^psu-food-safety]

[^psu-food-safety]: Penn State Extension, *Ensuring Food Safety in Microgreens Production*: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
[^unh-fsma]: UNH Extension, *Sprouts or Microgreens: Where Does Your Farm Fall Under FSMA?*: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
[^fda-produce-safety]: US FDA, *FSMA Final Rule on Produce Safety*: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
[^johnny-prod]: Johnny's Selected Seeds, *Micro Greens Production: Growing From Seed* (8079): https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnny-garnet-2247]: Johnny's Selected Seeds, *Amaranth, Garnet Red Organic Microgreen Seed (2247MG)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/amaranth-garnet-red-organic-microgreen-seed-2247MG.html
[^bucky-2024]: Bucky et al. (2024), *Frontiers in Nutrition* 11:1386988: https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2024.1386988/pdf
[^souza-2025]: Souza et al. (2025), *Revista de la Facultad de Agronomia* / Lapprudes Amaranthus cruentus 'Asteca': https://revista.lapprudes.net/RM/en/article/download/1573/1451
[^digioia-2023]: Di Gioia et al. (2023), *Frontiers in Plant Science* 14:1220691: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1220691/pdf
