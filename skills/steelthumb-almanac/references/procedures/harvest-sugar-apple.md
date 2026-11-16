---
type: Procedure
title: 'Harvest, Ripen, and Handle Sugar Apple Safely'
description: Recognizing separating carpel interspaces (creamy-yellow on green, bright pink on purple cultivars), preventing pre-harvest splitting and 4 °C chilling injury, and discarding toxic squamocin-rich Annona squamosa seeds.
status: draft
sources:
  - id: ifas-hs38
    title: 'UF/IFAS Extension EDIS HS38: Sugar Apple Growing in the Florida Home Landscape (2005)'
    resource: https://journals.flvc.org/edis/en/article/download/116065/114248
  - id: morton-sugar
    title: 'Purdue NewCROP: Sugar Apple (Julia F. Morton, 1987)'
    resource: https://hort.purdue.edu/newcrop/morton/sugar_apple.html
  - id: pmc-squamosa-div
    title: 'In-situ Characterization of Wild Annona squamosa L. Genotypes (PMC13247051)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13247051/
  - id: pmc-squamocin
    title: 'Squamocin as the Principal Toxic Constituent of Annona squamosa Seeds (PMC13466299)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13466299/
  - id: pmc-cap-dose
    title: 'Annonaceae Consumption Worsens Disease Severity and Cognitive Deficits in Degenerative Parkinsonism (PMC10092620)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/sugar-apple.md
  claims:
    - id: harvest-sugar-apple-cues
      kind: recommendation
      statement: Clip sugar apple fruit firm once its rounded segments slightly widen and flatten, a white or bluish bloom coats the peel, and interspaces turn yellowish-cream (green types) or bright pink (purple-red types), rather than picking solid-green immature fruit that turns black and hard or leaving ripe fruit to split and fall apart on the tree.
      applicability:
        conditions: Multiple selective picks from mid-summer into autumn or mild midwinter.
      evidence:
        - source_id: ifas-hs38
          relation: supports
          locator: p. 7 harvest maturity signs for green vs purplish-red cultivars and warning against picking immature fruit
        - source_id: morton-sugar
          relation: supports
          locator: Harvesting section explaining creamy-yellow carpel gaps, early blackening/hardening, and tree splitting
    - id: harvest-sugar-apple-chilling
      kind: recommendation
      statement: Ripen mature firm fruit at warm room temperature for a few days until segments yield gently (never chill unripe sugar apples at or below 4 °C, which causes black skin chilling injury and abnormal ripening), and eat or refrigerate softened ripe fruit within 2 to 4 days.
      applicability:
        conditions: Short postharvest softening and cold-storage handling.
      quantity:
        property: ripe-refrigerated-shelf-life
        unit: days
        min: 2
        max: 4
      evidence:
        - source_id: ifas-hs38
          relation: supports
          locator: p. 7 ripen at room temperature before chilling; ripe fruit stores only 2-4 days
        - source_id: morton-sugar
          relation: supports
          locator: Keeping Quality section showing 4 °C blackening/chilling damage and 10 °C short holding
    - id: harvest-sugar-apple-squamocin
      kind: recommendation
      statement: Serve deseeded fresh sweetsop segments cleanly or remove seeds whole by hand before straining smoothies, preventing crushed seed juice from touching eyes and avoiding leaf infusions or seed remedies because Annona squamosa seeds carry nanomolar neurotoxic/teratogenic squamocin (LC50 = 75 nM) plus eye-blinding and neurotoxic Annonaceae compounds.
      applicability:
        conditions: Fresh dessert serving, pureeing, and botanical safety practices.
      evidence:
        - source_id: pmc-squamocin
          relation: supports
          locator: Identifies squamocin in A. squamosa seeds with LC50 75 nM and neurotoxicity at 20-40 nM
        - source_id: morton-sugar
          relation: supports
          locator: Toxicity section noting severe ocular inflammation/blindness from seed sap and insecticidal alkaloids
        - source_id: pmc-cap-dose
          relation: supports
          locator: Documents 75% fruit/juice and 27.2% herbal infusion exposure for A. squamosa within Caribbean degenerative parkinsonism cohort
        - source_id: pmc-squamosa-div
          relation: supports
          locator: Nutritional/phenolic characterization of edible white pulp (12.6-29.4 °Brix, gallic-acid rich) vs discarded seeds
---

# Harvest, Ripen, and Handle Sugar Apple Safely

Return to crop overview: [Sugar Apple crop profile](../crops/sugar-apple.md).

## 1. Carpel-Seam Color Cues & Selective Clipping

<a id="harvest-sugar-apple-cues"></a>
Sugar apple's harvesting window is famously unforgiving in both directions[^ifas-hs38][^morton-sugar]. Pick every 2–3 days during summer–fall (and mild midwinter where leaves stay intact) by clipping cleanly just above the calyx instead of yanking:
1. **Do NOT harvest early green fruit:** Fruit picked before carpel gaps widen will never sweeten—it shrivels, stays chalky-hard, turns dull brown-black, and slowly decays[^ifas-hs38][^morton-sugar].
2. **Watch the seams between knobby tubercles:**
   - **Green cultivars (`'Lessard Thai'`):** Segments subtly flatten and swell slightly apart, a powdery whitish/bluish bloom forms, and the narrow crevices between carpels turn **yellowish-cream**[^ifas-hs38][^morton-sugar].
   - **Purplish-red cultivars (`'Kampong Mauve'`, `'Purple'`):** Skin deepens darker purple while the widening grooves between carpels flush **bright pink**[^ifas-hs38].
3. **Do NOT wait for tree-softening:** Once segments yield softly on the branch, sugar apples crack open into oozing wedges, drawing nitidulid beetles, ants, and birds[^morton-sugar].

## 2. Ambient Ripening & Chilling Sensitivity

<a id="harvest-sugar-apple-chilling"></a>
- **Ripen at room temperature first:** Lay firm mature-picked fruit single-layer at ambient shade (~20–25 °C) for 2–4 days until the whole fruit softens gently to light thumb squeeze, concentrating sweetness (`12.6–29.4 °Brix` across documented germplasm, `34–42 mg` vitamin C per 100 g edible pulp)[^ifas-hs38][^pmc-squamosa-div].
- **Never refrigerate unripe green fruit at 4 °C:** Chilling at `4 °C (39.2 °F)` blackens unripe rind and stalls normal softening; even holding near `10 °C` offers only brief unripe delay[^morton-sugar].
- **Short ripe holding:** Once fully soft and aromatic, sugar apple holds under refrigeration for only **2 to 4 days** before fermenting[^ifas-hs38]. Pull apart cleanly into cream segments for eating fresh, or press/strain deseeded pulp immediately into chilled cream or freezer packs[^ifas-hs38].

## 3. Food-Safety Separation: Squamocin Seeds & Herbal Risks

<a id="harvest-sugar-apple-squamocin"></a>
Because *Annona squamosa* fruit naturally separates into neat snowy pockets wrapped around shiny dark brown-black seeds, table eating makes spitting or picking intact seeds easy—yet kitchen blenders and folk seed/leaf preparations create serious hazards:

1. **Zero seed crushing or blending:** Bioassay-guided isolation (2026) established **squamocin**, an annonaceous acetogenin concentrated in *A. squamosa* seeds, as acutely lethal (`LC₅₀ = 75 nM`) and dose-dependently neurotoxic (`20–40 nM` locomotor/neural impairment)[^pmc-squamocin], alongside cytotoxic aporphine/isoquinoline alkaloids[^morton-sugar]. Never toss seeded fruit segments into a high-speed blender; halve the soft fruit, scrape custard segments cleanly with a spoon or colander, and discard all intact seeds.
2. **Protect eyes completely:** Crushed sweetsop seed oil or sap causes severe corneal pain, inflammation, and risk of blindness if rubbed into the eyes; wash hands and knives thoroughly after seeding[^morton-sugar].
3. **Avoid *Annona* leaf teas & seed remedies, and moderate habitual intake:** In a 2022 Caribbean movement-disorders cohort evaluating *A. muricata*, *A. squamosa* (consumed by 75% as fruit/juice and 27.2% as leaf infusion), and *A. reticulata*, low cumulative Annonaceae intake (`>0.2 fruit-years`, OR 3.76) or any Annonaceae herbal tea use (OR 2.91) worsened motor/cognitive severity in degenerative parkinsonism[^pmc-cap-dose]. Treat strained sweetsop pulp as an occasional seasonal dessert rather than a daily medicinal tea or supplement.

## Footnotes

[^ifas-hs38]: Crane, J. H., Balerdi, C. F., & Maguire, I. (2005), *Sugar Apple Growing in the Florida Home Landscape (HS38)*, UF/IFAS Extension EDIS, [FLVC EDIS PDF](https://journals.flvc.org/edis/en/article/download/116065/114248).
[^morton-sugar]: Morton, J. F. (1987), *Sugar Apple — Fruits of Warm Climates*, Purdue NewCROP, [Purdue NewCROP](https://hort.purdue.edu/newcrop/morton/sugar_apple.html).
[^pmc-squamosa-div]: Rajpoot, S. K., et al. (2026), *In-situ characterization of wild Annona squamosa L. genotypes*, Scientific Reports via PMC, [PMC13247051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13247051/).
[^pmc-squamocin]: Qi, C., et al. (2026), *Squamocin as the Principal Toxic Constituent of Annona squamosa Seeds*, via PMC, [PMC13466299](https://pmc.ncbi.nlm.nih.gov/articles/PMC13466299/).
[^pmc-cap-dose]: Cleret de Langavant, L., et al. (2022), *Annonaceae Consumption Worsens Disease Severity and Cognitive Deficits in Degenerative Parkinsonism*, Movement Disorders via PMC, [PMC10092620](https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/).
