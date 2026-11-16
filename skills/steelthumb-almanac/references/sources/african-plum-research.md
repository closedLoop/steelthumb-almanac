---
type: Source
title: 'African Plum Research Synthesis (Vitex doniana)'
description: 'Source synthesis, taxonomic separation from Dacryodes edulis and toxic Prunus africana, germination divergence, coppicing biomass data, and research gaps for Vitex doniana.'
status: draft
sources:
  - id: grin_vitex
    title: 'USDA GRIN Taxonomy: Vitex doniana Sweet'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=41819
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
  - id: proximate_2023
    title: 'Proximate composition of Vitex doniana and Saba comorensis fruits'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10667314/
  - id: benin_cultivation_2015
    title: 'Modelling socioeconomic determinants for cultivation and in-situ conservation of Vitex doniana in Benin'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC4422408/
  - id: prunus_icraf
    title: 'ICRAF Agroforestree Database 4.0: Prunus africana (Toxic Afromontane Lookalike Reference)'
    resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Prunus_africana.PDF
  - id: prunus_sanbi
    title: 'SANBI PlantZAfrica: Prunus africana (Toxic Lookalike Reference)'
    resource: https://pza.sanbi.org/prunus-africana
steelthumb:
  ontology_version: '0.2'
  license: MIT
---

# African Plum Research Synthesis (*Vitex doniana*)

Horticultural, reproductive, coppicing, and disambiguation evidence for [African Plum (*Vitex doniana*)](../crops/african-plum.md) draws on nine verified open-access institutional and peer-reviewed sources, alongside direct morphological safety controls against *Prunus africana* and [Safou (*Dacryodes edulis*)](../crops/safou.md).

## Key Syntheses & Source Disagreements

- **Family classification & nitrogen-fixation flag**: USDA GRIN[^grin_vitex] assigns *Vitex doniana* Sweet to **Lamiaceae** (correcting ICRAF's pre-APG **Verbenaceae** placement).[^icraf_vitex] Notably, both ICRAF and PFAF repeat an unattributed assertion that *V. doniana* has nitrogen-fixing root nodules;[^icraf_vitex][^pfaf_vitex] because Lamiaceae lies completely outside nodulating legume and actinorhizal plant families, this profile marks N-fixation as an uncorroborated hypothesis requiring experimental proof before reducing fertilizer inputs.
- **Lookalike exclusion (*Prunus africana* & *Dacryodes edulis*)**: Direct comparison with ICRAF and SANBI *Prunus africana* monographs prevents deadly botanical confusion: *P. africana* is an Afromontane highland tree (`900–3,400 m`) with simple serrated leaves and red petioles whose crushed leaves, bark, and 10 mm purplish-brown fruits smell of **bitter almonds** and are reputed very poisonous.[^prunus_icraf][^prunus_sanbi] *Vitex doniana*, by contrast, is a savanna/alluvial deciduous tree (`0–1,850 m`) with **palmately 5-foliolate opposite leaves** and sweet `~2–3 cm` prune-like fruits.[^icraf_vitex]
- **Germination divergence across pericarp cleaning**: ICRAF states air-dry stored stones (`1,000 seeds/kg`) have considerable dormancy (better stored moist at `3–5 °C` up to 1 yr), and PFAF recommends hot-water soaking (`12–24 h`) plus mechanical coat abrasion.[^icraf_vitex][^pfaf_vitex] Meanwhile, Sinébou et al. (2016) documented **0% emergence due to fungal rot** when sowing intact fresh whole fruits in humid jars (even after 95% `H2SO4` or scalpel cuts), whereas **cleanly extracted, 10 h sun-dried seeds germinated rapidly without pre-treatment** under Benin conditions.[^pollination_germ_2016] Reconciling these points highlights pulp removal and clean seed extraction as essential hygiene regardless of storage age.
- **Pollination & adoption ecology**: Dry-season asynchronous flowers (`79 ± 28` per cyme; `16,322–52,938` per tree) depend totally on insect pollinators (`0%` spontaneous selfing despite hermaphrodite compatibility), reinforcing apiculture intercropping.[^pollination_germ_2016][^icraf_vitex] Socioeconomic surveys (`178` Benin informants) show tree-tenure security and land holding `>6.5 ha` encourage farmer conservation.[^benin_cultivation_2015]
- **Short-rotation vegetable coppicing & regional fruit variation**: Benin trials proved `100%` coppice survival (`C20` 20 cm, `C40` 40 cm), `60-day` shoot harvests (`32% DM` leaves, `2.45–32.45 kg DM/ha/harvest`), minimal root suckering (`0–0.57/tree`), and narrower main trunks versus uncut controls (`110.5–143.3 mm`), showing leafy-shoot systems should sit apart from timber/fruit blocks.[^coppicing_2020] Tanzanian fruit pulp proximate profiles varied sharply by region (`7.13%` Pwani vs `21.73%` Tanga protein).[^proximate_2023]

## Remaining Knowledge Gaps

- **Pyrene vs bare-seed scarification metrics**: Side-by-side germination percentages comparing cleaned whole pyrenes against extracted seeds across storage ages (fresh vs 6–12 mo dry storage) are missing from accessible OA tables (several germination studies sit behind PoW/subscription walls).
- **Clonal stem/root cutting propagation**: Rooting percentage and auxin responses for semi-hardwood cuttings or induced root suckers (`0–0.57` natural suckers/tree observed in field trials) remain unquantified in open-access horticultural literature.
- **Fruit yield per tree & orchard spacing**: Commercial `m × m` spacing and mature fruit yield (`kg/tree/yr`) benchmarks are undocumented across accessible extension bulletins.

[^grin_vitex]: USDA GRIN Taxonomy (Taxon ID 41819): *Vitex doniana* Sweet in Lamiaceae.
[^icraf_vitex]: ICRAF Agroforestree Database 4.0 (*Vitex doniana*): biophysical limits, 1,000 seeds/kg, `3–5 °C` moist seed storage, uncorroborated N-fixation entry.
[^pfaf_vitex]: PFAF *Vitex doniana*: stone abrasion + `12–24 h` soak, wine fermentation alcohol (`10.5%` vs `5%`), coffee seed substitute.
[^pollination_germ_2016]: Sinébou et al. (2016, PMC4972488): Benin floral traits, insect pollinator dependency, 0% whole-fruit mold failure vs clean extracted-seed germination.
[^coppicing_2020]: N'Danikou et al. (2020, PMC7598648): `100%` coppice survival, `60-day` shoot harvests (`32% DM`), `0–0.57` suckers/tree, leaf-vs-wood trade-off.
[^proximate_2023]: Charles & Mgina (2023, PMC10667314): Tanzanian regional pulp proximate differences (`7.13%` Pwani vs `21.73%` Tanga protein).
[^benin_cultivation_2015]: N'Danikou et al. (2015, PMC4422408): Benin household willingness to cultivate and conserve *V. doniana*.
[^prunus_icraf]: ICRAF *Prunus africana*: Rosaceae highland lookalike bitter-almond poison caution.
[^prunus_sanbi]: SANBI *Prunus africana*: simple oval leaf & 10 mm purplish-brown fruit poison reference.
