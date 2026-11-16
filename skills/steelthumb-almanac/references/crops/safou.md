---
type: Crop
title: 'Safou (Dacryodes edulis)'
description: 'Crop profile for Dacryodes edulis (Burseraceae), a humid West and Central African agroforestry tree prized for its oily dark-violet fruit mesocarp cooked boiled or roasted, separated strictly from Vitex doniana (black plum).'
status: draft
sources:
  - id: grin_safou
    title: 'USDA GRIN Taxonomy: Dacryodes edulis (G. Don) H. J. Lam'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=310587
  - id: icraf_safou
    title: 'ICRAF Agroforestree Database 4.0: Dacryodes edulis'
    resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Dacryodes_edulis.PDF
  - id: pfaf_safou
    title: 'Plants For A Future: Dacryodes edulis'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Dacryodes+edulis
  - id: domestication_2022
    title: 'Domestication syndrome in Dacryodes edulis: comparison of wild and cultivated populations in Cameroon'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9571564/
  - id: softening_flour_2024
    title: 'Influence of postharvest natural softening conditions on nutritional quality and rheology of safou flour'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10827379/
  - id: cameroon_diseases_2026
    title: 'Diagnosis and mapping of African plum (Dacryodes edulis) diseases in Cameroon agro-ecological zones'
    resource: https://reference-global.com/article/10.2478/ats-2026-0007
  - id: seed_networks_2021
    title: 'Trees and their seed networks: social dynamics and genetic diversity of Dacryodes edulis in Yaoundé'
    resource: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0243017
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: safou-taxonomy-varieties
      kind: descriptive
      statement: 'Dacryodes edulis (Burseraceae)—often sold in English as safou, bush pear, butterfruit, or confusingly "African plum"—separates into large-fruited var. edulis (>5 x 2.5 cm fruit, 3.5-9 mm pulp, whorled ascending branchlets) and small-fruited var. parvicarpa (<5 x 2.5 cm, 2-3.5 mm pulp, bifurcate drooping branchlets), and is completely distinct from black plum (Vitex doniana, Lamiaceae) and Afromontane Prunus africana.'
      applicability:
        conditions: 'Varietal selection and vernacular name disambiguation'
      evidence:
        - source_id: grin_safou
          relation: supports
          locator: 'Taxon record 310587 (Dacryodes edulis, Burseraceae; notes regional English vernaculars African-plum/African-pear)'
        - source_id: icraf_safou
          relation: supports
          locator: 'Botanic Description p.1 (var. edulis vs var. parvicarpa fruit/pulp dimensions, 5-8 leaflet pairs, resinous bark)'
    - id: safou-humid-climate-soil
      kind: descriptive
      statement: 'Safou is an evergreen humid-tropical lowland forest species (up to 1,000 m altitude, 1,400–4,000 mm annual rainfall, 23–25 °C MAT; extremes 1,000–5,000 mm) preferring deep ferrallitic or volcanic soils at pH 5.0–6.5, where seedlings thrive in shade before mature canopies tolerate partial shade or full sun.'
      applicability:
        conditions: 'Humid West/Central African lowlands and gallery-forest plantings'
      quantity:
        property: preferred annual rainfall
        unit: mm
        min: 1400
        max: 4000
      evidence:
        - source_id: icraf_safou
          relation: supports
          locator: 'Ecology & Biophysical Limits p.2 (<=1000 m, 1400-4000 mm, 23-25 C, deep ferralitic/volcanic soils)'
        - source_id: pfaf_safou
          relation: supports
          locator: 'Cultivation details (pH 5-6.5 preferred / 4-8 tolerated; shade-loving seedlings; spacing context)'
    - id: safou-sex-morphs-marcotting
      kind: recommendation
      statement: 'Cultivated Cameroon Dacryodes edulis populations show strong selection toward female fruit-bearing function (34.8% female, 21.7% hermaphrodite, 26.1% male-hermaphrodite, 17.4% pure male -> 82.6% fruiting function) compared with wild populations (47.4% pure male); air layering (marcotting) achieves up to 80% clonal rooting within 4–6 months, whereas stem cuttings root poorly.'
      applicability:
        conditions: 'Clonal propagation to fix var. edulis fruit size and avoid non-bearing male seedlings'
      quantity:
        property: air-layering (marcotting) rooting success
        unit: '%'
        value: 80
      evidence:
        - source_id: domestication_2022
          relation: supports
          locator: 'Table 1 & Section 2.1 (cultivated 82.6% female function vs wild 47.4% strictly male)'
        - source_id: pfaf_safou
          relation: supports
          locator: 'Plant Propagation (air layering up to 80% success in 4-6 mo; cuttings difficult)'
    - id: safou-recalcitrant-seed
      kind: recommendation
      statement: 'Dacryodes edulis seeds are recalcitrant with ~42% fresh moisture content and lose viability rapidly—dropping to 25% germination after 14 days open storage at 15 °C and 0% after storage at 25 °C or 5 °C—so seeds must be sown immediately under light shade (within ~7 days).'
      applicability:
        conditions: 'Rootstock raising and urban/smallholder seed distribution networks'
      quantity:
        property: germination after 14 d open storage at 15 °C
        unit: '%'
        value: 25
      evidence:
        - source_id: icraf_safou
          relation: supports
          locator: 'Germplasm Management p.4 (recalcitrant 42% mc; 25% germ at 15 C 14 d; 0% at 25 C or 5 C)'
        - source_id: pfaf_safou
          relation: supports
          locator: 'Plant Propagation (vigor/germination drop sharply unless sown within a week)'
        - source_id: domestication_2022
          relation: qualifies
          locator: 'Section 2.4 (freshly sown seeds reach 80% in 40 d wild and 81% in 46 d cultivated)'
    - id: safou-postharvest-softening-rot
      kind: descriptive
      statement: 'Endogenous cell-wall enzymes soften harvested safou pulp at room temperature within 7–10 days (3 days when bruised or infected), while fungal and bacterial rots—led by Botryodiplodia theobromae and Rhizopus stolonifer (80% of rotted fruit) plus Aspergillus niger and Erwinia—rapidly spoil fresh fruit unless rapidly cooked, cooled, or processed (e.g., 4.75 d softening + 40.55 h drying at 41.83 °C for flour).'
      applicability:
        conditions: 'Postharvest fresh marketing, shelf stabilization, and flour processing'
      quantity:
        property: ambient room-temperature softening window (unbruised fruit)
        unit: d
        min: 7
        max: 10
      evidence:
        - source_id: pfaf_safou
          relation: supports
          locator: 'Edible Uses (7-10 d ambient softening vs 3 d bruised; boiling stops enzyme softening)'
        - source_id: icraf_safou
          relation: supports
          locator: 'Pests & Diseases p.4 (Botryodiplodia theobromae & Rhizopus stolonifer = 80% postharvest fruit rot)'
        - source_id: softening_flour_2024
          relation: supports
          locator: 'Table 5 & Section 3.1.1 (compromised optimum 4.75 d softening, 40.55 h drying at 41.83 C)'
    - id: safou-culinary-oil-mesocarp
      kind: descriptive
      statement: 'Unlike sweet raw dessert plums, safou is eaten as a rich savory cooked butterfruit—boiled briefly in salted water, fried, or roasted over charcoal (where 60–85 °C accelerates softening in minutes while full boiling halts enzymes)—yielding ~5 mm mesocarp with ~48–67% lipid rich in palmitic (36.5–42%), oleic (32.5–33.9%), and linoleic (20.8–24%) acids.'
      applicability:
        conditions: 'Culinary preparation separating safou from sweet fresh fruits'
      quantity:
        property: mesocarp lipid concentration
        unit: '%'
        min: 48
        max: 67.1
      evidence:
        - source_id: icraf_safou
          relation: supports
          locator: 'Products p.3 (~5 mm butyraceous pericarp, 48% pulp oil, boiled in saltwater/fried/roasted)'
        - source_id: domestication_2022
          relation: supports
          locator: 'Table 4 (cultivated pulp oil 67.10%, palmitic 39.62-41.96%, oleic 32.52-32.62%, linoleic 20.76-23.11%)'
        - source_id: pfaf_safou
          relation: supports
          locator: 'Edible Uses (60-85 C enzyme softening vs enzyme-inactivating boiling; mild turpentine aroma)'
---

# Safou (*Dacryodes edulis*)

*Dacryodes edulis* (G. Don) H. J. Lam (Burseraceae)—known as **safou**, **atanga**, **bush pear**, **bush butterfruit**, and ambiguously in Cameroon/Nigeria as **"African plum"**—is an evergreen, resinous agroforestry tree native to humid West and Central Africa from Nigeria to Angola.[^grin_safou][^domestication_2022]

**Strict Taxonomic Disambiguation**: Despite overlapping vernacular usage of "African plum," *Dacryodes edulis* (Burseraceae: alternate imparipinnate leaves with 5–8 leaflet pairs, aromatic whitish bark resin, trimerous yellow-cream flowers, dark-violet ellipsoidal drupes `4–12 × 3–6 cm` eaten **cooked** as a salted savory butter) is unrelated to [African Plum (*Vitex doniana*)](../crops/african-plum.md) (Lamiaceae: opposite 5-foliolate palmate leaves, savanna deciduous habit, small sweet black 2 cm prune-flavored fruits eaten **raw** or in jam) and distinct from Afromontane *Prunus africana* (Rosaceae: simple serrated almond-scented leaves, cyanogenic medicinal bark, small bitter 10 mm fruits).[^icraf_safou][^grin_safou]

For marcotting/orchard spacing (`10×10 m`) and rapid recalcitrant seed sowing, follow [Establishing Safou](../procedures/establish-safou.md); for harvest timing, rapid softening rot control, and salted heat-softening preparation, follow [Harvesting & Cooking Safou](../procedures/harvest-safou.md).

## Quick Reference

| Decision Domain | Operational Summary | Primary Evidence & Gaps |
| --- | --- | --- |
| Material & Taxonomy | <a id="safou-taxonomy-varieties"></a>*Dacryodes edulis* (Burseraceae); **var. *edulis*** (elongated fruit `>5×2.5 cm`, pulp `3.5–9 mm`, whorled ascending shoots) vs **var. *parvicarpa*** (small fruit `<5×2.5 cm`, pulp `2–3.5 mm`, drooping bifurcate shoots). Distinct from *Vitex doniana*. | USDA GRIN & ICRAF varietal key.[^grin_safou][^icraf_safou] |
| Site, Soil & Climate | <a id="safou-humid-climate-soil"></a>Humid lowland rainforest/gallery belt (<=1,000 m, 1,400–4,000 mm rainfall, 23–25 °C MAT; USDA zones 11–12); deep ferrallitic or volcanic soils, preferred pH 5.0–6.5 (tolerates 4–8). Seedlings prefer shade; older trees tolerate partial shade/full sun. | Biophysical & soil envelope in ICRAF & PFAF.[^icraf_safou][^pfaf_safou] |
| Planting, Spacing & Propagules | <a id="safou-sex-morphs-marcotting"></a>Orchard spacing `10 × 10 m`. Plant **air-layered marcotts** (up to 80% take in 4–6 mo when dormant) from heavy-fruiting trees because 47.4% of wild seedlings are pure males vs 82.6% female-functional cultivated stands. <a id="safou-recalcitrant-seed"></a>Seeds are **recalcitrant** (42% mc -> 25% germ after 14 d at 15 °C; 0% at 25 °C or 5 °C); sow fresh within 7 d. | Sex distribution Cameroon (2022)[^domestication_2022]; air layering & recalcitrance in PFAF/ICRAF[^pfaf_safou][^icraf_safou]; urban seed flows in PLOS ONE.[^seed_networks_2021] **Gap:** open-access IBA marcotting concentration & cleft-grafting % trials. |
| Care, Pruning & Orchard Health | Field management is typically minimal ring weeding after planting (trees stay <=12 m in orchards vs 18–40 m in forest); seedlings begin fruiting at 5–6 yr. Bees pollinate May–Oct main-crop / Nov–Mar minor-crop blossoms. | Minimal orchard management, height, & bee pollination in ICRAF[^icraf_safou]; fruiting age in PFAF.[^pfaf_safou] |
| Diagnostics & Investigate | Check for **leaf blotches/defoliation in bimodal zones** -> *Cercospora* leaf spot (64.03% severity); **black/sunken fruit & shoot lesions in wet monomodal coast** -> anthracnose (50.46% severity) + red rust/dieback; **burnt leaf edges** -> *Sylepta baltoata* caterpillar; **mined young shoots dropping early** -> dipteran leaf miner; **seed exit holes causing pulp decay** -> *Carpophilus* beetle larvae. | Zone disease mapping Cameroon (2026)[^cameroon_diseases_2026]; insect guilds in ICRAF.[^icraf_safou] |
| Harvest & Postharvest | <a id="safou-postharvest-softening-rot"></a>Pink fruits turn dark blue-violet at maturity (May–Oct major season). Handle gently: room-temp softening takes 7–10 d (just 3 d if bruised) with *Botryodiplodia theobromae* & *Rhizopus stolonifer* causing 80% of rots; dry flour optimization uses 4.75 d softening + 40.55 h at 41.83 °C. <a id="safou-culinary-oil-mesocarp"></a>Cook salted boiled/roasted/fried (60–85 °C softens pulp in minutes; boiling halts softening enzymes). | Softening & rot pathogens in ICRAF & PFAF[^icraf_safou][^pfaf_safou]; flour optimization (2024)[^softening_flour_2024]; oil FAMEs (2022).[^domestication_2022] |
| Safety & Culinary Handling | Edible oily mesocarp (48–67% lipid; ~7–12% protein; mild turpentine aroma); kernels (~3.3% protein) serve as sheep/goat fodder rather than staple human food. Spoiled *Aspergillus niger* / *Rhizopus* moldy fruit must be discarded rather than eaten raw. | Culinary butter preparation vs livestock kernel fodder & rot organisms in ICRAF & PFAF.[^icraf_safou][^pfaf_safou] |
| Sources & Key Gaps | 7 primary institutional & peer-reviewed sources verified. **Unresolved:** open-access IBA marcotting protocols, field fungicide/IPM thresholds for anthracnose/*Cercospora*, and cold-chain CA storage temperatures. | Detailed in [Safou Research Synthesis](../sources/safou-research.md). |

[^grin_safou]: USDA GRIN Taxonomy (Taxon ID 310587): *Dacryodes edulis* (G. Don) H. J. Lam accepted classification and vernacular disambiguation.
[^icraf_safou]: ICRAF Agroforestree Database 4.0 (*Dacryodes edulis*): `var. edulis` vs `var. parvicarpa`, 10×10 m spacing, recalcitrant 42% mc seed loss, *Botryodiplodia*/*Rhizopus* 80% rot, and *Carpophilus*/*Sylepta* pests.
[^pfaf_safou]: PFAF *Dacryodes edulis*: air layering up to 80% (4–6 mo), pH 5–6.5, <7 d sowing limit, 60–85 °C enzyme softening vs boiling enzyme inactivation.
[^domestication_2022]: Mboujda et al. (2022, PMC9571564): Cameroon wild vs cultivated sex types (82.6% female function cultivated vs 47.4% pure male wild), germination curves (80–81% in 40–46 d), and pulp fatty acid profiles (67.1% cultivated oil).
[^softening_flour_2024]: Mboukap et al. (2024, PMC10827379): safou natural softening losses (3–12 d) and optimized flour drying (4.75 d softening, 40.55 h at 41.83 °C).
[^cameroon_diseases_2026]: *ATS* (2026, doi:10.2478/ats-2026-0007): Cameroon agroecological zone disease severities (*Cercospora* 64.03%, anthracnose 50.46%, dieback, red rust, peri-peduncular fruit rot).
[^seed_networks_2021]: Rimlinger et al. (2021, PLOS ONE 10.1371/journal.pone.0243017): urban-rural Yaoundé seed exchange preserving genetic diversity across short-lived seeds.
