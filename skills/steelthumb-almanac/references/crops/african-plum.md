---
type: Crop
title: 'African Plum (Vitex doniana)'
description: 'Crop profile for Vitex doniana (Lamiaceae), an African savanna and riverine tree grown for sweet prune-like black fruits and tender leafy shoots, strictly disambiguated from Dacryodes edulis and toxic Prunus africana.'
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
  claims:
    - id: vitex-taxonomic-disambiguation
      kind: descriptive
      statement: 'African black plum is Vitex doniana Sweet (Lamiaceae, treated historically under Verbenaceae in ICRAF 2009)—recognizable by opposite palmately 5-foliolate leaves and 2–3 cm sweet black fruits—and must never be confused with humid-forest Dacryodes edulis (Burseraceae safou) or Afromontane Prunus africana (Rosaceae red stinkwood, whose bitter-almond-scented simple leaves, bark, and 10 mm purplish-brown fruits are reputed poisonous).'
      applicability:
        conditions: 'Species verification across African plum trade names and botanical sources'
      evidence:
        - source_id: grin_vitex
          relation: supports
          locator: 'Taxon record 41819 (Vitex doniana Sweet accepted in Lamiaceae)'
        - source_id: icraf_vitex
          relation: supports
          locator: 'Botanic Description p.1 (older Verbenaceae label; 5-leaflet compound leaf, ~3 cm black fruit)'
        - source_id: prunus_icraf
          relation: supports
          locator: 'Botanic Description & Products p.1, 3 (Prunus africana 900-3400 m, bitter-almond poison warning)'
        - source_id: prunus_sanbi
          relation: supports
          locator: 'Description & Uses (Prunus africana simple leaves, 10 mm purplish-brown fruit, poisonous bark/foliage)'
    - id: vitex-savanna-alluvial-envelope
      kind: descriptive
      statement: 'Vitex doniana occupies savanna woodlands, riverine galleries, and coastal forest from 0–1,850 m with 750–2,000 mm preferred annual rainfall (600–2,500 mm extremes), 10–30 °C mean annual temperature, pH 5.5–7.0 (tolerates 5.0–7.5), and typically well-drained alluvial soils with a high watertable.'
      applicability:
        conditions: 'West, East, and Southern African deciduous woodland and agroforestry belts'
      quantity:
        property: preferred annual rainfall
        unit: mm
        min: 750
        max: 2000
      evidence:
        - source_id: icraf_vitex
          relation: supports
          locator: 'Ecology & Biophysical Limits p.2 (0-1850 m, 10-30 C, 750-2000 mm, alluvial soils, high watertable)'
        - source_id: pfaf_vitex
          relation: supports
          locator: 'Cultivation details (pH 5.5-7 preferred / 5-7.5 tolerated, 600-2500 mm range)'
    - id: vitex-unverified-nfixation-caveat
      kind: hypothesis
      statement: 'Older ICRAF and PFAF monographs claim Vitex doniana roots fix atmospheric nitrogen with bacteria, but because Vitex belongs to Lamiaceae rather than nodulating legume or actinorhizal clades, growers must treat symbiotic nitrogen fixation as uncorroborated until field nodulation evidence emerges.'
      applicability:
        conditions: 'Agroforestry nutrient budgeting and companion planning'
      evidence:
        - source_id: icraf_vitex
          relation: supports
          locator: 'Services p.3 (asserts nitrogen-fixing roots without primary nodulation study cited)'
        - source_id: pfaf_vitex
          relation: supports
          locator: 'Cultivation details (echoes soil-bacteria nodulation claim)'
        - source_id: grin_vitex
          relation: qualifies
          locator: 'Taxon record 41819 (places Vitex doniana in Lamiaceae, outside Fabaceae/actinorhizal lineages)'
    - id: vitex-bee-pollination-dependency
      kind: descriptive
      statement: 'Asynchronous dry-season flowers (December–April in Benin; ~79 flowers/cyme; 16,322–52,938 flowers/tree) are self-compatible with no early inbreeding depression but achieve zero spontaneous self-pollination when insects are excluded, making bees and other flying insects indispensable for fruit set.'
      applicability:
        conditions: 'Fruit orchard pollination management and beehive placement'
      quantity:
        property: mean flowers per inflorescence cyme
        unit: count
        value: 79
      evidence:
        - source_id: pollination_germ_2016
          relation: supports
          locator: 'Abstract, Methods & Table 2 (79 +/- 28 flowers/cyme, 16322-52938 flowers/tree, 0 spontaneous selfing, Hymenoptera pollination)'
        - source_id: icraf_vitex
          relation: supports
          locator: 'Products p.3 (favorite tree for hanging bark beehives)'
    - id: vitex-seed-dormancy-divergence
      kind: recommendation
      statement: 'Seed dormancy findings diverge sharply by pericarp state: intact air-dried stones (1,000 seeds/kg) suffer heavy dormancy requiring abrasion or cool-soak and whole fresh fruits fail completely with fungal rot (0%), whereas cleanly extracted, 10-hour sun-dried seeds show high germination without chemical pre-treatment.'
      applicability:
        conditions: 'Nursery seedling production distinguishing depulped clean seed vs intact dry pyrenes or uncleaned fruit'
      quantity:
        property: seed count per kilogram
        unit: seeds/kg
        value: 1000
      evidence:
        - source_id: pollination_germ_2016
          relation: supports
          locator: 'Abstract & Methods (0% fungal failure on whole 2013 fruits; high germ on cleanly extracted 10 h sun-dried seeds without pretreatment)'
        - source_id: icraf_vitex
          relation: contradicts
          locator: 'Germplasm Management p.4 (orthodox; considerable dormancy in air-dry stored stones; 1000 seeds/kg; 3-5 C moist storage 1 yr)'
        - source_id: pfaf_vitex
          relation: contradicts
          locator: 'Plant Propagation (hot water 12-24 h cool soak + mechanical coat abrasion recommended for dry stones)'
    - id: vitex-coppice-leaf-wood-tradeoff
      kind: recommendation
      statement: 'Vitex doniana achieves 100% survival after sapling transplanting and short-rotation coppicing (20 cm or 40 cm stem height), regrowing harvestable shoots at 60-day intervals (edible fraction 9.06–21.82% of biomass, ~32% dry matter; 2.45–32.45 kg DM/ha/harvest) while sacrificing main-stem timber diameter compared with uncut control trees (110.5 mm at 3 yr; 143.3 mm at 5 yr).'
      applicability:
        conditions: 'Dual leaf-vegetable coppice beds versus tall fruit/timber stands'
      quantity:
        property: dry matter fraction of harvested edible leaves
        unit: '%'
        basis: fresh weight
        value: 32
      evidence:
        - source_id: coppicing_2020
          relation: supports
          locator: 'Sections 2.1, 2.2.3 & 2.3.1 (100% survival, 60 d cuts, 32% DM, 2.45-32.45 kg DM/ha/harvest, C00 vs coppice stem diameter trade-off)'
    - id: vitex-fruit-proximate-uses
      kind: descriptive
      statement: 'Ripe black fruits fall naturally without bruising (July–September in Benin) with ~65% moisture and prune-sweet starchy flesh—used raw, as jam/syrup, or fermented into wine (10.5% ethanol inoculated vs 5% spontaneous)—while crude fruit protein varies strongly by region (7.13% Pwani vs 21.73% Tanga, Tanzania).'
      applicability:
        conditions: 'Fresh harvest, jam/wine processing, and regional nutrition evaluation'
      quantity:
        property: fresh pulp moisture content
        unit: g/100 g
        min: 64.67
        max: 65.79
      evidence:
        - source_id: proximate_2023
          relation: supports
          locator: 'Table 2 (moisture 64.67-65.79 g/100 g; protein 7.13 Pwani vs 21.73 Tanga; carb 8.72-23.98)'
        - source_id: pfaf_vitex
          relation: supports
          locator: 'Edible & Cultivation details (natural non-bruising drop; 10.5% controlled vs 5% spontaneous wine)'
        - source_id: pollination_germ_2016
          relation: supports
          locator: 'Results (Jan-May fruit maturation; June-Sep fall; July-Sep Benin harvest)'
---

# African Plum (*Vitex doniana*)

*Vitex doniana* Sweet (family **Lamiaceae**; treated under older Verbenaceae in pre-APG forestry sheets) is a widespread deciduous African savanna and riverine tree prized both for sweet, prune-flavored purplish-black drupes (~2–3 cm) and tender, nutritious leafy vegetable shoots.[^grin_vitex][^icraf_vitex][^coppicing_2020]

## Critical Taxonomic Disambiguation

Do **not** confuse *Vitex doniana* with humid-forest [Safou (*Dacryodes edulis*)](../crops/safou.md) (which is also labeled "African plum" in Cameroon/Nigeria trade) or with the poisonous Afromontane medicinal tree *Prunus africana*:

| Character | African Plum (*Vitex doniana*) | Safou (*Dacryodes edulis*) | Red Stinkwood (*Prunus africana*) — **DO NOT EAT FRUIT/BARK** |
| --- | --- | --- | --- |
| **Botanical Family** | **Lamiaceae** (older lists: Verbenaceae)[^grin_vitex][^icraf_vitex] | **Burseraceae** (see [Safou](../crops/safou.md)) | **Rosaceae**[^prunus_icraf] |
| **Leaf & Bark Key** | Opposite **palmately 5-foliolate** leaves (`14–34 cm`, smooth/fissured pale bark, no almond odor)[^icraf_vitex] | Alternate **imparipinnate** leaves (5–8 leaflet pairs); whitish resinous bark | Simple **serrated oval-lanceolate** glossy leaves (`5–15 × 2–6 cm`), red-pink petioles; **crushed leaves/bark smell strongly of bitter almonds**[^prunus_icraf][^prunus_sanbi] |
| **Ecology & Elevation** | Savanna woodland, riverine alluvial soils, **0–1,850 m**, high watertable[^icraf_vitex] | Humid rainforest/gallery belt, **<=1,000 m**, `1,400–4,000 mm` rain | Humid **Afromontane highland forests (`900–3,400 m`)**, regular rain[^prunus_icraf] |
| **Fruit & Culinary Use** | **~2–3 cm** oblong/black drupe; **sweet raw** prune-like pulp, jam, syrup, wine, + young cooked leaves[^icraf_vitex][^pfaf_vitex] | **4–12 × 3–6 cm** violet ellipsoidal drupe; **savory salted boiled/roasted** oily butter mesocarp | **~10 mm** dull purplish-brown bitter berry; **bark, leaves & fruits reputed very poisonous** (used externally/pharmaceutically for prostate extract, eaten only by birds/monkeys)[^prunus_sanbi][^prunus_icraf] |

For extracted-seed germination versus stone dormancy protocols, coppicing beds (`C20`/`C40`), and pollinator support, follow [Establishing African Plum](../procedures/establish-african-plum.md); for 60-day leafy vegetable harvests, non-bruising fruit collection, and jam/wine/dried-pulp handling, follow [Harvesting African Plum Fruit and Leafy Shoots](../procedures/harvest-african-plum.md).

## Quick Reference

| Decision Domain | Operational Summary | Primary Evidence & Gaps |
| --- | --- | --- |
| Material & Taxonomy | <a id="vitex-taxonomic-disambiguation"></a>*Vitex doniana* Sweet (Lamiaceae); orthodox seeds (~1,000 seeds/kg; cold moist storage `3–5 °C` up to 1 yr). Strictly distinct from *Dacryodes edulis* and poisonous *Prunus africana*. | USDA GRIN, ICRAF *Vitex* & *Prunus*, SANBI *Prunus*.[^grin_vitex][^icraf_vitex][^prunus_icraf][^prunus_sanbi] |
| Site, Soil & Climate | <a id="vitex-savanna-alluvial-envelope"></a>Savanna & riverine woodland (`0–1,850 m`, `750–2,000 mm` rain, `10–30 °C` MAT, pH `5.5–7.0`, alluvial soils with high watertable). <a id="vitex-unverified-nfixation-caveat"></a>Treat older **nitrogen-fixing root** claims as **uncorroborated** in Lamiaceae when budgeting fertility. | Biophysical limits in ICRAF & PFAF[^icraf_vitex][^pfaf_vitex]; Lamiaceae family check in GRIN.[^grin_vitex] |
| Planting, Spacing & Propagules | <a id="vitex-seed-dormancy-divergence"></a>**Seed divergence:** avoid sowing uncleaned whole fruits (`0%` + mold rot); depulp, wash, and 10 h sun-dry clean stones (Sinébou 2016 achieved high germination with no pre-treatment), or cool-soak 12–24 h after hot water + abrade air-dry dormant stones. Root suckers (sparse: `0–0.57/tree`) & cuttings also reported. | Sinébou 2016 germination tests[^pollination_germ_2016]; ICRAF & PFAF stone dormancy[^icraf_vitex][^pfaf_vitex]; suckering counts in Benin 2020.[^coppicing_2020] **Gap:** open-access cutting rooting % & pyrene vs bare-seed comparison. |
| Care, Coppicing & Pollination | <a id="vitex-bee-pollination-dependency"></a>Total dependence on **bees/insect pollinators** (`0%` spontaneous selfing despite hermaphrodite flowers, Dec–Apr flowering); hang bark beehives in orchard blocks. <a id="vitex-coppice-leaf-wood-tradeoff"></a>Short coppicing (`20–40 cm`) survives 100% for leafy shoots but slims stem timber diameter (`110.5–143.3 mm` unpruned controls). | Benin pollination study (2016)[^pollination_germ_2016], coppicing trial (2020)[^coppicing_2020], smallholder adoption (2015).[^benin_cultivation_2015] |
| Diagnostics & Investigate | Check for **unpollinated flower drop** -> dry-season pollinator scarcity (needs wild bees/apiaries; flowers cannot spontaneously self); **stunted 60-day vegetable coppice regrowth (<10 g DM/plant)** -> dry-season water deficit (Jan crash) or planting thin saplings (`IBSD <25 mm`); **0% nursery flat emergence + white mold** -> intact fleshy fruit sown uncleaned without depulping. | Pollination failure vs selfing (2016)[^pollination_germ_2016]; dry-season coppice drop (2020)[^coppicing_2020]; whole-fruit mold failure.[^pollination_germ_2016] |
| Harvest & Postharvest | <a id="vitex-fruit-proximate-uses"></a>Cut tender shoots every 60 d (`32% DM`, `2.45–32.45 kg DM/ha/harvest`); gather fallen ripe black drupes (`Jul–Sep` Benin) off ground—they fall intact without bruising—for fresh eating (`~65%` moisture, regional `7.1–21.7%` protein), jam, syrup, or wine (`10.5%` controlled vs `5%` spontaneous). | Coppicing biomass (2020)[^coppicing_2020]; Tanzania fruit nutrition (2023)[^proximate_2023]; wine/syrup in PFAF & ICRAF.[^pfaf_vitex][^icraf_vitex] |
| Safety & Lookalikes | Pulp and young leaves are traditional edible foods (seeds roasted as coffee substitute). Verify leaves are **5-foliolate compound (palmate)** before picking—**never** confuse with simple-leaved **bitter-almond-scented *Prunus africana***, whose bark, leaves, and small 10 mm purplish-brown fruits are reputed poisonous. | *Prunus africana* poison warnings in ICRAF & SANBI.[^prunus_icraf][^prunus_sanbi] |
| Sources & Key Gaps | 9 primary institutional & peer-reviewed sources verified. **Unresolved:** harmonized extracted-seed vs intact-pyrene scarification % trial, clonal stem/root-cutting rooting %, and orchard spacing/yield kg/tree metrics. | Detailed in [African Plum Research Synthesis](../sources/african-plum-research.md). |

[^grin_vitex]: USDA GRIN Taxonomy (Taxon ID 41819): *Vitex doniana* Sweet placed in Lamiaceae, native & cultivated distribution.
[^icraf_vitex]: ICRAF Agroforestree Database 4.0 (*Vitex doniana*): biophysical limits (`0–1,850 m`, `750–2,000 mm`, alluvial high watertable), 1,000 seeds/kg, `3–5 °C` moist storage, historical Verbenaceae & uncorroborated N-fixation entry.
[^pfaf_vitex]: PFAF *Vitex doniana*: pH `5.5–7.0`, hot-water + abrasion stone treatment, non-bruising ground fruit harvest, `10.5%` vs `5%` wine alcohol, roasted seed drink.
[^pollination_germ_2016]: Sinébou et al. (2016, PMC4972488): `79 ± 28` flowers/cyme, zero spontaneous selfing (total insect dependency), whole-fruit fungal failure (0%), and clean extracted-seed germination without pre-treatment.
[^coppicing_2020]: N'Danikou et al. (2020, PMC7598648): `100%` sapling & coppicing survival (`C20`/`C40`), 60-day leafy vegetable yields (`32% DM`), `0–0.57` suckers/tree, and leaf-vs-wood trade-off.
[^proximate_2023]: Charles & Mgina (2023, PMC10667314): Tanzania *V. doniana* pulp proximate differences (`64.67–65.79%` moisture, `7.13%` Pwani vs `21.73%` Tanga protein).
[^benin_cultivation_2015]: N'Danikou et al. (2015, PMC4422408): socioeconomic drivers of *V. doniana* cultivation and in situ protection across 178 Benin informants.
[^prunus_icraf]: ICRAF Agroforestree Database 4.0 (*Prunus africana*): Rosaceae Afromontane lookalike (`900–3,400 m`, bitter-almond odor, poison warning on bark/leaves/fruits).
[^prunus_sanbi]: SANBI PlantZAfrica (*Prunus africana*): simple oval-lanceolate leaves, red petioles, 10 mm purplish-brown fruits, poison caution.
