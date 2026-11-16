---
type: Procedure
title: 'Establish African Plum Groves and Vegetable Coppice Beds'
description: 'Clean seed extraction and dormancy breaking, vigorous sapling selection (>=30 mm stem diameter), coppice height selection (20-40 cm vs standard timber/fruit trees), and bee-pollinator integration for Vitex doniana.'
status: draft
sources:
  - id: icraf_vitex
    title: 'ICRAF Agroforestree Database 4.0: Vitex doniana'
    resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Vitex_doniana.PDF
  - id: pfaf_vitex
    title: 'Plants For A Future: Vitex doniana'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Vitex+doniana
  - id: pollination_germ_2016
    title: 'Reproductive traits affect the rescue of valuable and endangered multipurpose tropical trees (Vitex doniana)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC4972488/
  - id: coppicing_2020
    title: 'Initial plant vigor and short rotation coppices improve vegetable production in Vitex doniana Sweet'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7598648/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/african-plum.md
  claims:
    - id: vitex-proc-depulp-dry-seed
      kind: recommendation
      statement: 'Never sow uncleaned fleshy Vitex doniana whole fruits in warm humid nurseries (which fail completely from fungal rot); extract and clean seeds completely, sun-dry briefly (~10 hours) if sowing soon, and abrade or soak stored air-dried stones (12–24 hours after hot-water pouring) when breaking storage dormancy.'
      applicability:
        conditions: 'Nursery seed preparation distinguishing fresh clean seed from dormant stored pyrenes'
      quantity:
        property: sun-drying duration after extracting fresh seed
        unit: h
        value: 10
      evidence:
        - source_id: pollination_germ_2016
          relation: supports
          locator: 'Methods & Abstract (0% fungal loss on intact fresh fruit vs high germ on clean 10 h sun-dried extracted seed)'
        - source_id: icraf_vitex
          relation: qualifies
          locator: 'Germplasm Management p.4 (dormancy considerable in air-dry stored stones; 3-5 C moist storage up to 1 yr)'
        - source_id: pfaf_vitex
          relation: qualifies
          locator: 'Plant Propagation (hot water 12-24 h cool soak + mechanical coat abrasion for dry stones)'
    - id: vitex-proc-vigorous-saplings
      kind: recommendation
      statement: 'Grade nursery saplings by initial basal stem diameter before transplanting: saplings >=30 mm (ISBD3) establish with 100% survival and reach ~122.4 cm at 3 months versus ~78.3 cm for thin saplings (<=25 mm).'
      applicability:
        conditions: 'Field transplanting for rapid orchard or coppice establishment'
      quantity:
        property: minimum vigorous basal stem diameter at field grading (ISBD3)
        unit: mm
        value: 30
      evidence:
        - source_id: coppicing_2020
          relation: supports
          locator: 'Section 2.1 (100% survival across classes; ISBD >=30 mm avg 122.38 cm vs <=25 mm 78.32 cm at 3 mo)'
    - id: vitex-proc-coppice-vs-standard
      kind: recommendation
      statement: 'Separate short-rotation leafy-vegetable beds—coppiced at 20 cm (C20) or 40 cm (C40) above ground with 100% survival—from standard uncut fruiting and timber trees (which reach 110.5 mm diameter in 3 years and 143.3 mm in 5 years), because low coppicing reduces wood stem thickness.'
      applicability:
        conditions: 'Dual-purpose homegarden and agroforestry management'
      quantity:
        property: coppicing cut height for vegetable shoot production
        unit: cm
        min: 20
        max: 40
      evidence:
        - source_id: coppicing_2020
          relation: supports
          locator: 'Sections 2.2, 2.3.1 & 3.4 (C20/C40 100% survival, leaf-vs-wood trade-off against 110.5-143.3 mm C00 controls)'
    - id: vitex-proc-pollinator-alluvial-site
      kind: recommendation
      statement: 'Establish fruiting stands on well-drained alluvial soils with water-table reach (pH 5.5–7.0, 750–2,000 mm rain) and maintain bee forage or hang bark beehives in canopies, because Vitex doniana has 0% spontaneous self-pollination and requires insect pollinators during dry-season flowering (December–April).'
      applicability:
        conditions: 'Permanent fruiting orchard siting and pollination support'
      evidence:
        - source_id: icraf_vitex
          relation: supports
          locator: 'Biophysical Limits & Products p.2-3 (alluvial high watertable soils, 750-2000 mm, favorite hive tree)'
        - source_id: pfaf_vitex
          relation: supports
          locator: 'Cultivation details (pH 5.5-7 preferred, bees attracted to flowers)'
        - source_id: pollination_germ_2016
          relation: supports
          locator: 'Abstract (Dec-Apr flowering, 0% spontaneous selfing, Hymenoptera pollination)'
---

# Establish African Plum Groves and Vegetable Coppice Beds

This procedure applies to [African Plum (*Vitex doniana*)](../crops/african-plum.md) across nursery seed germination, alluvial field establishment, and separate coppice vegetable beds.

## 1. Extract Seeds Cleanly and Manage Storage Dormancy

1. <a id="vitex-proc-depulp-dry-seed"></a>**Depulp fruits completely before sowing**: Never plant intact fleshy whole black fruits in sealed, humid nursery trays—fresh pulp feeds rapid fungal rot (`0% germination` in Benin controlled chambers).[^pollination_germ_2016] Strip and wash away all sweet black flesh so bare seeds are clean, then choose your nursery track:
   - **Fresh extracted seed track**: Sun-dry cleanly extracted seeds for **~10 hours** and sow promptly in aerated, well-drained nursery substrate; cleanly extracted Benin seeds achieved high emergence without acid or chemical scarification.[^pollination_germ_2016]
   - **Stored dry stone track (pyrenes ~1,000/kg)**: Air-dried stored stones develop significant coat dormancy; either keep fresh stones in cool moist storage (`3–5 °C`, viable up to 1 year)[^icraf_vitex] or pour hot water over air-dried stones, soak **12–24 hours**, and gently abrade coats that fail to swell (taking care not to nick embryos).[^pfaf_vitex] *(Open-access gap: direct paired germination trials comparing extracted kernels vs intact pyrenes across storage months remain missing.)*

## 2. Grade Vigorous Saplings and Design Dual-Purpose Zones

1. <a id="vitex-proc-vigorous-saplings"></a>**Select thick basal stems (`>=30 mm`)**: Although all vigor classes achieve **100% transplanting survival** under favorable rainy-season outplanting, grading out vigorous saplings with initial basal stem diameter **>=30 mm (ISBD3)** delivers substantially faster establishment (~**122.4 cm** height at 3 months vs **78.3 cm** for <=25 mm stems).[^coppicing_2020]
2. <a id="vitex-proc-coppice-vs-standard"></a>**Keep leaf coppices separate from fruit/timber trees**: If growing leaves as a perennial vegetable, coppice established saplings cleanly at **20 cm (`C20`) or 40 cm (`C40`)** above ground (100% coppicing survival). Keep dedicated fruiting and timber trees uncut (`C00`, averaging `110.5 mm` trunk basal diameter at 3 years and `143.3 mm` at 5 years), because low coppicing reduces woody trunk growth.[^coppicing_2020] Do not expect abundant natural root suckers for vegetative spread (`0–0.57 suckers/tree` at 3 years).[^coppicing_2020]

## 3. Site on High-Watertable Alluvial Ground With Bee Forage

1. <a id="vitex-proc-pollinator-alluvial-site"></a>**Match watertable and site chemistry**: Plant fruiting trees in full sun on well-drained alluvial soils with deeper moisture reach (0–1,850 m elevation, 750–2,000 mm rainfall, soil pH 5.5–7.0).[^icraf_vitex][^pfaf_vitex] Do not assume root nitrogen fixation supplies companion crops without verified nodulation tests (Lamiaceae family).
2. **Place apiaries or conserve solitary bees**: Because *V. doniana* sets **zero fruit via spontaneous selfing** and depends on insects during dry-season blooms (Dec–Apr), avoid dry-season broad-spectrum sprays and hang traditional bark beehives or retain pollinator habitat in orchards.[^pollination_germ_2016][^icraf_vitex]

[^icraf_vitex]: ICRAF Agroforestree Database 4.0 (*Vitex doniana*): alluvial/watertable limits, `1,000 seeds/kg`, `3–5 °C` moist storage up to 1 yr, bark beehives.
[^pfaf_vitex]: PFAF *Vitex doniana*: pH `5.5–7.0`, `12–24 h` hot-water cool-soak and gentle coat abrasion for dormant dry seed, bee attraction.
[^pollination_germ_2016]: Sinébou et al. (2016, PMC4972488): `0%` intact-fruit mold loss vs clean 10 h sun-dried seed success, `0%` spontaneous selfing, Dec–Apr bee pollination.
[^coppicing_2020]: N'Danikou et al. (2020, PMC7598648): `100%` survival, `>=30 mm` vigor grading (`122.38 cm`), `C20`/`C40` vs uncut wood growth, `0–0.57` root suckers/tree.
