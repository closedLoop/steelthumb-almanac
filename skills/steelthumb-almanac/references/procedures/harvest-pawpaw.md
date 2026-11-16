---
type: Procedure
title: 'Harvest, Store, and Safely Prepare Pawpaw Fruit'
status: draft
sources:
  - id: kysu_organic
    title: 'Kentucky State University Extension: Organic Pawpaw Production'
    resource: https://www.kysu.edu/documents/college-of-agriculture-communities-the-sciences/pawpaw_organicproduction_2019.pdf
  - id: purdue_pawpaw
    title: 'Purdue University Extension HO-220: Growing Pawpaws'
    resource: https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-220-w.html
  - id: cornell_pawpaw
    title: 'Cornell Small Farms / NCAT: Pawpaw - A Tropical Fruit for Temperate Climates'
    resource: https://smallfarms.cornell.edu/2018/01/pawpaw-a-tropical-fruit/
  - id: osu_pawpaw
    title: 'Ohio State University Extension ANR-0187: Pawpaws - An Alternative Fruit Crop for the Midwest'
    resource: https://cfaes.osu.edu/fact-sheet/pawpaws-alternative-fruit-crop-midwest
  - id: ncsu_asimina
    title: 'NC State Extension Gardener Plant Toolbox: Asimina triloba'
    resource: https://plants.ces.ncsu.edu/plants/asimina-triloba/
  - id: ekosfop_acetogenin
    title: 'Nam et al. (2025): Acetogenin content of Asimina triloba extracts (Food Science and Preservation)'
    resource: https://www.ekosfop.or.kr/journal/kjfp/kjfp-32-3/pdf/kjfp-32-3-509.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: harvest-pawpaw-softness-release-cue
      kind: recommendation
      statement: Test fruit daily by gently squeezing for peach-like or avocado-like give alongside easy stem detachment with a gentle tug rather than trusting skin color changes, which are unreliable across cultivars.
      evidence:
        - source_id: cornell_pawpaw
          relation: supports
          locator: Harvest and Postharvest Handling Pomper cues
        - source_id: kysu_organic
          relation: supports
          locator: Harvest ripeness peach softness
        - source_id: purdue_pawpaw
          relation: supports
          locator: Ripeness and Quality
    - id: harvest-pawpaw-cushion-stack-limit
      kind: recommendation
      statement: Pack fragile custard-soft pawpaws into padded shallow totes or boxes stacked at most 2 layers deep, or mulch deep straw/groundcover beneath trees to cushion tree-ripened drops.
      quantity:
        property: maximum fruit layers per harvest box
        unit: layers
        value: 2
      evidence:
        - source_id: cornell_pawpaw
          relation: supports
          locator: Stack <=2 deep & straw/groundcover cushion
    - id: harvest-pawpaw-temp-shelf-life
      kind: recommendation
      statement: "Consume ripe pawpaws quickly or chill promptly at 40 to 45°F (5 to 7°C)—never store below 40°F, which induces undesirable off-flavors; ripe ambient shelf life is short (2 to 4 days per Purdue/Cornell, 3 to 5 days per OSU, up to 5 to 7 days per KSU) versus 1 to 3 weeks under proper refrigeration depending on initial firmness."
      quantity:
        property: safe cold-storage temperature range
        unit: degF
        min: 40
        max: 45
      evidence:
        - source_id: purdue_pawpaw
          relation: supports
          locator: Storage 40-45°F and <40°F chilling defect
        - source_id: cornell_pawpaw
          relation: qualifies
          locator: 2-4 d ambient vs up to 3 wk refrigerated
        - source_id: kysu_organic
          relation: qualifies
          locator: 5-7 d room temp vs up to 3 wk refrigerated
        - source_id: osu_pawpaw
          relation: qualifies
          locator: 3-5 d room temp shelf life
    - id: harvest-pawpaw-gloves-seed-skin-no-heat
      kind: recommendation
      statement: "Wear gloves when harvesting (`Contact Dermatitis: Yes`), scoop out only fresh custard pulp while discarding outer skin and all 6 to 15 seeds cleanly, use raw or frozen rather than cooked recipes (heat destroys volatile aromatics), and avoid chronic excess consumption or twig/leaf extracts because Annonaceae tissues contain neurotoxic acetogenins such as annonacin."
      evidence:
        - source_id: ncsu_asimina
          relation: supports
          locator: Contact Dermatitis Yes and seed/skin GI pain
        - source_id: osu_pawpaw
          relation: supports
          locator: 6-15 seeds and annonacin/acetogenin caution
        - source_id: purdue_pawpaw
          relation: supports
          locator: Heat destroys volatile flavor; cold desserts
        - source_id: ekosfop_acetogenin
          relation: supports
          locator: Root/twig/leaf annonacin Complex I inhibition
  relations:
    - predicate: applies_to
      target: /crops/pawpaw.md
---

# Harvest, Store, and Safely Prepare Pawpaw Fruit

This procedure applies to [Pawpaw](../crops/pawpaw.md). Pawpaws respire intensely, emit ethylene rapidly, bruise under their own weight, and require careful skin-and-seed exclusion during preparation.

## 1. Ripeness testing and bruise-free picking

- <a id="harvest-pawpaw-softness-release-cue"></a>Do not rely on skin yellowing alone—research from Kentucky State University shows skin color is an inconsistent indicator of ripeness, though late-ripe fruits often show yellow-green lightening and banana-like brown freckles[^cornell_pawpaw][^purdue_pawpaw]. Gently cradle each fruit: when flesh yields like a **ripe peach or avocado** and the stem releases effortlessly with a light pull, harvest immediately[^kysu_organic][^cornell_pawpaw][^purdue_pawpaw].
- <a id="harvest-pawpaw-cushion-stack-limit"></a>Place harvested fruit into foam- or cloth-lined shallow crates **no more than 2 layers deep** to avoid crushing soft custard flesh; for unpicked canopy tops, deep clean straw or creeping groundcover beneath trees cushions tree-dropped fruit[^cornell_pawpaw].

## 2. Cooling limits and short storage life

<a id="harvest-pawpaw-temp-shelf-life"></a>Because high respiration generates heat and ethylene rapidly, eat or cool fruit quickly[^purdue_pawpaw]:
- **Ambient shelf life:** Extension sources report **2–4 days** once fully ripe (Purdue/Cornell)[^purdue_pawpaw][^cornell_pawpaw], **3–5 days** (OSU)[^osu_pawpaw], or up to **5–7 days** for firm-ripe fruit (KSU)[^kysu_organic].
- **Refrigerated window (40–45°F):** Hold fruit strictly at **40–45°F**, never below 40°F where chilling injury spoils flavor[^purdue_pawpaw]. Fully ripe fruit lasts roughly 1 week at 40–45°F, while slightly under-ripe fruit that has begun softening can hold up to **2 to 3 weeks** refrigerated and finish softening on the counter[^purdue_pawpaw][^cornell_pawpaw][^kysu_organic].

## 3. Glove PPE, seed/skin removal, and raw preparation

<a id="harvest-pawpaw-gloves-seed-skin-no-heat"></a>
1. **Gloves:** Wear gloves while picking or peeling because *Asimina triloba* can trigger contact dermatitis[^ncsu_asimina].
2. **Discard peel, seeds, and non-fruit parts:** Cut lengthwise, lift out and discard all **6–15 large dark seeds**[^osu_pawpaw], and scoop away only soft inner pulp—do not chew seeds, eat peel, or consume leaves/twigs/herbal extracts, which trigger gastrointestinal pain and carry concentrated neurotoxic **annonaceous acetogenins** (including annonacin and asimicin, mitochondrial Complex I inhibitors)[^ncsu_asimina][^osu_pawpaw][^ekosfop_acetogenin].
3. **Eat fresh or freeze pulp—avoid prolonged heat:** Heat destroys pawpaw's floral tropical esters, so eat fresh, blend into ice cream/sorbet/mousse, or freeze pureed seed-free pulp for off-season cold desserts in moderate dietary amounts[^purdue_pawpaw][^cornell_pawpaw][^osu_pawpaw].

## References

[^kysu_organic]: Kentucky State University Extension: *Organic Pawpaw Production* (2019), https://www.kysu.edu/documents/college-of-agriculture-communities-the-sciences/pawpaw_organicproduction_2019.pdf
[^purdue_pawpaw]: Purdue University Extension HO-220: *Growing Pawpaws*, https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-220-w.html
[^cornell_pawpaw]: Cornell Small Farms / NCAT: *Pawpaw – A "Tropical" Fruit for Temperate Climates*, https://smallfarms.cornell.edu/2018/01/pawpaw-a-tropical-fruit/
[^osu_pawpaw]: Ohio State University Extension ANR-0187 (2025): *Pawpaws: An Alternative Fruit Crop for the Midwest*, https://cfaes.osu.edu/fact-sheet/pawpaws-alternative-fruit-crop-midwest
[^ncsu_asimina]: NC State Extension Gardener Plant Toolbox: *Asimina triloba*, https://plants.ces.ncsu.edu/plants/asimina-triloba/
[^ekosfop_acetogenin]: Nam et al. (2025), *Food Science and Preservation*, 32(3):509–519, https://www.ekosfop.or.kr/journal/kjfp/kjfp-32-3/pdf/kjfp-32-3-509.pdf
