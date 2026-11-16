---
type: Procedure
title: 'Harvest African Plum Fruit and Short-Rotation Leafy Shoots'
description: '60-day leafy coppice harvest timing avoiding dry-season yield collapse, non-bruising ground fruit collection, fermented beverage vs jam processing, and Prunus africana lookalike safety screening for Vitex doniana.'
status: draft
sources:
  - id: icraf_vitex
    title: 'ICRAF Agroforestree Database 4.0: Vitex doniana'
    resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Vitex_doniana.PDF
  - id: pfaf_vitex
    title: 'Plants For A Future: Vitex doniana'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Vitex+doniana
  - id: coppicing_2020
    title: 'Initial plant vigor and short rotation coppices improve vegetable production in Vitex doniana Sweet'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7598648/
  - id: pollination_germ_2016
    title: 'Reproductive traits affect the rescue of valuable and endangered multipurpose tropical trees (Vitex doniana)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC4972488/
  - id: proximate_2023
    title: 'Proximate composition of Vitex doniana and Saba comorensis fruits'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10667314/
  - id: prunus_icraf
    title: 'ICRAF Agroforestree Database 4.0: Prunus africana (Toxic Afromontane Lookalike Reference)'
    resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Prunus_africana.PDF
  - id: prunus_sanbi
    title: 'SANBI PlantZAfrica: Prunus africana (Toxic Lookalike Reference)'
    resource: https://pza.sanbi.org/prunus-africana
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/african-plum.md
  claims:
    - id: vitex-proc-leaf-harvest-cycle
      kind: recommendation
      statement: 'Pluck tender new leafy shoots from C20/C40 coppiced plants on 60-day intervals during humid/wet months (9.06–21.82% edible share of shoots, ~32% leaf dry matter; 2.45–32.45 kg DM/ha/harvest), resting bushes through peak dry season (e.g., January) when third-cut biomass drops steeply.'
      applicability:
        conditions: 'Short-rotation perennial leafy vegetable management'
      quantity:
        property: coppice leaf regrowth harvest interval
        unit: d
        value: 60
      evidence:
        - source_id: coppicing_2020
          relation: supports
          locator: 'Section 2.2 & Figure 6 (60-day harvest intervals, 9.06-21.82% edible biomass, 32% DM, dry-season harvest-3 collapse)'
    - id: vitex-proc-verify-non-prunus
      kind: recommendation
      statement: 'Before wild-foraging black plums or vegetable shoots near mid-to-highland forest margins, confirm opposite palmately 5-foliolate compound leaves with sweet prune-scented 2–3 cm black drupes; reject simple serrated oval leaves on red petioles smelling of bitter almonds with 10 mm purplish-brown fruits (toxic Prunus africana).'
      applicability:
        conditions: 'Wild harvesting between 900–1,850 m where ranges could overlap upland forest margins'
      evidence:
        - source_id: icraf_vitex
          relation: supports
          locator: 'Botanic Description p.1 (opposite 5-leaflet palmate leaf, ~3 cm black sweet drupe)'
        - source_id: prunus_icraf
          relation: supports
          locator: 'Botanic Description & Products p.1, 3 (Prunus africana 900-3400 m, simple serrated leaves, bitter-almond poison)'
        - source_id: prunus_sanbi
          relation: supports
          locator: 'Description & Uses (simple leaves, red petiole, 10 mm purplish-brown fruit, reputed poisonous)'
    - id: vitex-proc-fruit-fall-processing
      kind: recommendation
      statement: 'Gather naturally abscised ripe purplish-black fruits off clean ground (July–September in Benin, ~4 months post-anthesis), as ripe fruits fall without bruising (~65% pulp moisture, prune-like flavor) for fresh snacks, easily spreadable jam, nutritive syrup, roasted-seed coffee substitute, or wine (10.5% alcohol inoculated vs 5% spontaneous).'
      applicability:
        conditions: 'Fruit harvesting and household/smallholder value addition'
      quantity:
        property: alcohol content of inoculated Vitex doniana fruit wine
        unit: '% v/v'
        value: 10.5
      evidence:
        - source_id: pfaf_vitex
          relation: supports
          locator: 'Cultivation & Edible Uses (non-bruising fall, jam, syrup, coffee seed drink, 10.5% controlled vs 5% spontaneous wine)'
        - source_id: pollination_germ_2016
          relation: supports
          locator: 'Results (4-month maturation; July-Sep harvest)'
        - source_id: proximate_2023
          relation: supports
          locator: 'Table 2 (~64.67-65.79% fresh pulp moisture; shade dry + 65 C dehydration for shelf flour)'
---

# Harvest African Plum Fruit and Short-Rotation Leafy Shoots

This procedure applies to [African Plum (*Vitex doniana*)](../crops/african-plum.md) when harvesting tender vegetable greens from coppiced stands and collecting ripe black drupes from standard trees.

## 1. Confirm Botanical Identity Before Wild Foraging

<a id="vitex-proc-verify-non-prunus"></a>Between 900 m and 1,850 m elevation near forest edges, verify species before harvesting leaves or dark berries:
- ***Vitex doniana* (Safe Food):** Opposite **palmately 5-foliolate compound leaves**, no almond odor when crushed, ~2–3 cm sweet prune-like black drupes.[^icraf_vitex]
- ***Prunus africana* (Toxic Lookalike — DO NOT USE FOR FOOD):** **Simple serrated oval-lanceolate leaves** (`5–15 × 2–6 cm`) on pink-red petioles, crushed foliage/bark smells strongly of **bitter almonds**, small **10 mm** purplish-brown bitter fruits; bark, leaves, and fruits are **reputed very poisonous**.[^prunus_icraf][^prunus_sanbi]

## 2. Cut Coppice Vegetable Shoots Every 60 Days During Rainy Months

1. <a id="vitex-proc-leaf-harvest-cycle"></a>**Target tender non-lignified tips**: Harvest tender young leaves and supple shoot tips from `C20` or `C40` coppiced bushes on a **60-day cutting rotation**, stripping tender leaves cleanly from lignified woody stems (edible share averages **9.06–21.82%** of cut biomass at ~**32% leaf dry matter**, yielding 2.45–32.45 kg DM/ha/harvest).[^coppicing_2020]
2. **Rest plants in dry season**: Avoid cutting a third consecutive harvest into deep dry months (e.g., January in Benin), when regrowth plunges steeply and weakens carbohydrate reserves.[^coppicing_2020] Cook tender shoots or steep pounded leaves briefly per culinary tradition.[^pfaf_vitex]

## 3. Collect Non-Bruising Ripe Fruit & Process Preserves

1. <a id="vitex-proc-fruit-fall-processing"></a>**Sweep and gather cleanly after drop**: Ripe purplish-black fruits mature ~4 months after anthesis (falling June–September, peak July–September in Benin). Unlike fragile marula or safou, ripe *V. doniana* fruits **fall cleanly onto the ground without bruising**, making clean tarp/swept-floor gathering practical once debris is raked clear.[^pollination_germ_2016][^pfaf_vitex]
2. **Match moisture and process to intended product**:
   - **Fresh table fruit, jam & syrup**: Fresh edible mesocarp (~**64.7–65.8% moisture**, variable regional protein 7.1–21.7%, carbohydrate 8.7–24.0%) makes soft, highly spreadable prune-sweet jam and nutritive dark sweetener syrup.[^proximate_2023][^pfaf_vitex]
   - **Wine & roasted seed coffee**: Inoculated controlled fermentation produces ~**10.5% alcohol wine** (versus ~**5%** under spontaneous wild fermentation), while dry cleaned seeds can be roasted into a coffee-like beverage.[^pfaf_vitex]
   - **Dried fruit powder**: Shade-dry peeled pulp ~2 weeks followed by gentle drying (e.g., 65 °C overnight oven-finish for laboratory stable powder).[^proximate_2023]

[^icraf_vitex]: ICRAF Agroforestree Database 4.0 (*Vitex doniana*): 5-leaflet palmate leaf ID, 3 cm black sweet drupe.
[^pfaf_vitex]: PFAF *Vitex doniana*: non-bruising ground drop, jam, syrup, roasted seed coffee drink, and `10.5%` vs `5%` wine strength.
[^coppicing_2020]: N'Danikou et al. (2020, PMC7598648): `60-day` shoot harvests (`9.06–21.82%` edible fraction, `32% DM`), `2.45–32.45 kg DM/ha`, dry-season harvest drop.
[^pollination_germ_2016]: Sinébou et al. (2016, PMC4972488): 4-month maturation, June–Sep drop / July–Sep Benin harvest.
[^proximate_2023]: Charles & Mgina (2023, PMC10667314): fresh moisture `64.67–65.79%`, regional protein `7.13%` Pwani vs `21.73%` Tanga, 2-wk shade + `65 °C` drying prep.
[^prunus_icraf]: ICRAF *Prunus africana*: bitter-almond odor and poison warning for Afromontane lookalike.
[^prunus_sanbi]: SANBI *Prunus africana*: simple oval serrated leaves, pink-red petiole, 10 mm purplish-brown fruit, reputed poisonous.
