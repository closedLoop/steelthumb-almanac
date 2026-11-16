---
type: Crop
title: Tamarind
description: 'Long-lived wind-hardy tropical and warm-subtropical leguminous tree (Tamarindus indica) adapted to dry-season fruiting and neutral-to-sodic soils (pH 6.0-8.5, up to 49% ESP); split into clonally grafted sweet cultivars (''Makham Waan'', ''Manila Sweet'') vs sour selection lines (''PKM 1'', ''Urigam'', ''Pratishthan''), harvested across immature green, half-ripe (''malasebo''), and dry brittle cinnamon-brown rattling pod stages (~245 days from fruit set), with critical canine tartaric acid renal toxicity and Caryedon serratus storage beetle controls.'
status: draft
sources:
- id: grin-tamarind
  title: 'USDA ARS GRIN-Global: Tamarindus indica L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=36219
- id: fairchild-tamarind
  title: 'Tamarind (Tamarindus indica): Sweet and Sour Cultivars (Fairchild Tropical Botanic Garden)'
  resource: https://fairchildgarden.org/visit/tamarind/
- id: uf-tamarind
  title: 'Tamarind: Landscape Culture and Salt Sensitivity Notes (UF/IFAS Gardening Solutions)'
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/tamarind/
- id: uf-assessment-tamarind
  title: 'Tamarindus indica Assessment Status (UF/IFAS Assessment of Non-Native Plants)'
  resource: https://assessment.ifas.ufl.edu/assessments/tamarindus-indica/
- id: purdue-tamarind
  title: 'Famine Foods: Tamarindus indica L. (Purdue University Horticulture)'
  resource: https://www.purdue.edu/hla/sites/famine-foods/famine_food/tamarindus-indica/
- id: nbpgr-tamarind-2002
  title: 'Tamarind (Tamarindus indica): Germplasm, Pod Morphotypes, and Cultivars (Pareek & Awasthi, ICAR-NBPGR, 2002)'
  resource: https://ispgr.nbpgr.ernet.in/Archive/639217252659139507.pdf
- id: pmc-singh-2025
  title: 'Field Evaluation of 30 Tamarind Genotypes on Semi-Arid and Sodic Soils (Singh et al., PMC11951835, 2025)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11951835/
- id: scielo-gomes-scarification
  title: 'Seed Coat Dormancy Breaking and Organic Nursery Substrates in Tamarindus indica (Gomes et al., Pesqui. Agropecu. Trop., SciELO)'
  resource: https://www.scielo.br/j/pat/a/djR7QVZHGyk9S6qLpdXBkNR/?lang=en
- id: growables-tamarind
  title: 'Tamarind Horticultural Compendium (Growables Synthesis Citing Morton, PROSEA, ICRAF & UF)'
  resource: https://www.growables.org/information/TropicalFruit/Tamarind.htm
- id: fao-agris-bruchid
  title: 'Management of Tamarind Bruchid, Caryedon serratus, with Seed Protectants (Patta et al., FAO AGRIS, 2020)'
  resource: https://agris.fao.org/search/en/providers/122648/records/64747360a4e07c0bc4c02483
- id: pmc-bruchid-border
  title: 'Pathway Interception of Plant Pests Including Tamarindus indica Fruit Infestations (Pace et al., PMC9323091, 2022)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9323091/
- id: aspcapro-tartaric
  title: 'Toxic Component in Grapes, Raisins, Cream of Tartar, and Tamarinds Identified as Tartaric Acid (ASPCApro)'
  resource: https://www.aspcapro.org/resource/toxic-component-grapes-and-raisins-identified
- id: merckvet-tamarind
  title: 'Grape, Raisin, and Tamarind (Vitis spp, Tamarindus spp) Toxicosis in Dogs (Merck Veterinary Manual)'
  resource: https://www.merckvetmanual.com/toxicology/food-hazards/grape-raisin-and-tamarind-vitis-spp-tamarindus-spp-toxicosis-in-dogs
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: tamarind-climate-salt-conflict
    kind: descriptive
    statement: 'Deep-rooted Tamarindus indica is drought- and storm-wind-hardy across dry-season tropics and tolerates semi-arid neutral-to-alkaline and sodic soils (pH 6.0-8.5, up to 49% exchangeable sodium percentage in Singh et al. 2025 at 10 x 10 m spacing); however, extension guidance splits on coastal salinity—Florida UF/IFAS characterizes tamarind as "not very salt-tolerant" in coastal rootzones, whereas pan-tropical grower syntheses describe moderate tolerance to maritime aerosol winds once established on well-drained upland sites.'
    applicability:
      conditions: 'Semi-arid interiors, hurricane-prone yards, and coastal transition plantings'
    quantity:
      property: documented soil pH adaptability including semi-arid sodic sites
      min: 6.0
      max: 8.5
      unit: pH
      basis: 'Singh et al. (2025) field evaluation tolerances up to 49% ESP vs waterlogged intolerance'
    evidence:
    - source_id: grin-tamarind
      relation: supports
      locator: 'Accepted taxon Tamarindus indica L. (Fabaceae)'
    - source_id: pmc-singh-2025
      relation: supports
      locator: '10 x 10 m orchard spacing, pH 6.0-8.5, and tolerance up to 49% ESP sodic soils'
    - source_id: uf-tamarind
      relation: qualifies
      locator: 'Wind and drought resilience coupled with UF/IFAS caution that trees are not very salt-tolerant'
    - source_id: growables-tamarind
      relation: qualifies
      locator: 'Wind-resilient timber and divergent coastal spray vs soil-salinity performance reports; understory shade/litter suppression'
    - source_id: uf-assessment-tamarind
      relation: supports
      locator: 'UF/IFAS dry-season establishment assessment'
  - id: tamarind-sweet-sour-clonal
    kind: recommendation
    statement: 'Propagate desirable cultivars clonally via grafting or air-layering onto scarified nursery rootstocks (such as mechanical sandpaper scarification + 24-hour soak or Trichoderma seed soak in 3:2 soil:manure media) because heterozygous seedlings segregate wildly in sugar-acid ratio and fruit form—separating sweet cultivars (''Makham Waan'', ''Manila Sweet'') from tart Indian sour selections (''PKM 1'', ''Urigam'', ''Pratishthan'', ''No. 263'', ''Thar Rashmi'', ''Goma Prateek'') and West vs East Indian pod morphotypes.'
    applicability:
      conditions: 'Nursery propagation, rootstock dormancy breaking, and orchard cultivar selection'
    evidence:
    - source_id: nbpgr-tamarind-2002
      relation: supports
      locator: 'Sweet (Makham Waan, Manilla Sweet) vs sour Indian cultivars, East vs West Indian pods, clonal grafting need'
    - source_id: fairchild-tamarind
      relation: supports
      locator: 'Sweet vs tart cultivar tasting distinctions and South Florida clonal trees'
    - source_id: pmc-singh-2025
      relation: supports
      locator: 'Thar Rashmi, Goma Prateek, and Pratishthan selection trials'
    - source_id: scielo-gomes-scarification
      relation: supports
      locator: 'Hard testa physical dormancy broken by sandpaper scarification + 24 h soak or Trichoderma; 3:2 soil:manure substrate'
  - id: tamarind-pod-harvest-stages
    kind: descriptive
    statement: 'Harvest Tamarindus indica pods according to culinary chemistry across three distinct stages: immature green pods (crisp tart souring spice), half-ripe pods (''malasebo'' sweet-tart fresh balance), and full dry mature pods (~245 days from fruit set) when outer pods turn brittle cinnamon-brown and shrink slightly so seeds/pulp rattle inside a dry snapping shell—followed by bruchid (Caryedon serratus) inspection during pod curing and storage.'
    applicability:
      conditions: 'Dry-season harvesting, culinary sorting, and ambient pod storage'
    quantity:
      property: fruit-set-to-mature dry cinnamon-brown pod development period
      value: 245
      unit: days
      basis: 'Growables / tropical horticulture maturity benchmark for fully ripe rattling pods'
    evidence:
    - source_id: growables-tamarind
      relation: supports
      locator: 'Green sour, half-ripe malasebo, and ~245-day brittle cinnamon-brown rattling pod maturity cue'
    - source_id: purdue-tamarind
      relation: supports
      locator: 'Sour-to-sweet acid pulp maturation and storage food uses'
    - source_id: nbpgr-tamarind-2002
      relation: supports
      locator: 'Table 1 tartaric acid vs reducing sugars differentiating sour and sweet types'
    - source_id: fao-agris-bruchid
      relation: supports
      locator: 'Caryedon serratus tamarind bruchid storage infestation management'
    - source_id: pmc-bruchid-border
      relation: supports
      locator: 'Quarantine insect interception risk in untreated stored Tamarindus indica pods'
  - id: tamarind-dog-tartaric-toxicity
    kind: recommendation
    statement: 'Exclude companion dogs rigorously from fallen tamarind pods, backyard harvest heaps, and tamarind paste: ASPCA Animal Poison Control and Merck Veterinary Manual confirm tamarind pulp carries high tartaric acid concentrations that dogs excrete poorly via kidneys, causing vomiting/diarrhea within 6-12 hours and life-threatening acute kidney injury (proximal tubular necrosis / oliguric-anuric renal failure) within 24-72 hours.'
    applicability:
      conditions: 'Home compounds, mixed farms, and kitchens with dogs where tamarind trees drop pods'
    quantity:
      property: onset window of severe canine acute kidney injury after toxic tamarind ingestion
      min: 24
      max: 72
      unit: hours
      basis: 'Merck Veterinary Manual progression to oliguric/anuric renal failure following 6-12 h GI onset'
    evidence:
    - source_id: aspcapro-tartaric
      relation: supports
      locator: 'Wegenast et al. discovery identifying high tartaric acid in tamarind causing canine AKI'
    - source_id: merckvet-tamarind
      relation: supports
      locator: '6-12 h GI onset, 24-72 h oliguric/anuric renal failure, GI decontamination, >=48 h IV fluid diuresis'
---

Tamarind (*Tamarindus indica* L.) is an ancient Afro-Asian tropical legume (Fabaceae) grown globally for sweet-and-tart tartaric-acid fruit pulp, tough storm-resistant hardwood shade, and reliable cropping through pronounced dry seasons[^grin-tamarind][^nbpgr-tamarind-2002][^uf-tamarind].

## Dry-Season Climate, Wind Hardiness, and Salinity Caveat

<a id="tamarind-climate-salt-conflict"></a>
Deep taproots and flexible branches make *T. indica* one of the most **drought-hardy and hurricane-wind-resistant** subtropical/tropical fruit trees once established[^uf-tamarind][^uf-assessment-tamarind][^growables-tamarind]. Field trials evaluating 30 Indian genotypes at **10 × 10 m** spaced groves documented vigorous growth across **pH 6.0–8.5**, tolerating semi-arid calcareous and **sodic soils up to 49% exchangeable sodium percentage (ESP)** when fed near ~50 kg FYM + `1.25:0.75:1.25 kg NPK/tree`[^pmc-singh-2025]. Keep in mind two site caveats:
- **Coastal salinity contradiction**: Pan-tropical nursery syntheses sometimes describe tamarind tolerating light seaside salt breeze, **whereas UF/IFAS Extension explicitly advises that tamarind is "not very salt-tolerant"** in coastal soil zones—avoid saline water tables and irrigate coastal sands with fresh water[^uf-tamarind][^growables-tamarind].
- **Understory suppression**: Dense year-round shade and fallen tannin/acid leaf litter beneath mature canopies often suppress grass and shallow companion herbs underneath[^growables-tamarind].

## Sweet vs. Sour Cultivars & Dormant Seed Scarification

<a id="tamarind-sweet-sour-clonal"></a>
Growing tamarind from open-pollinated seed produces erratic sour seedlings because *T. indica* is highly heterozygous[^nbpgr-tamarind-2002]. Commercial and serious homestead orchards must establish **grafted or air-layered clones** verified to type[^nbpgr-tamarind-2002][^fairchild-tamarind]:
- **Sweet cultivars** (high sugar-to-tartaric-acid ratio eaten directly raw out of the pod): `'Makham Waan'` (Thai sweet forms) and `'Manila Sweet'` / `'Manilla Sweet'`[^nbpgr-tamarind-2002][^fairchild-tamarind].
- **Sour culinary cultivars** (higher pulp recovery and sharp acidity for sauces/pastes): Indian `'PKM 1'`, `'Urigam'`, `'Pratishthan'`, `'No. 263'`, `'Yogeshwari'`, `'Thar Rashmi'`, and `'Goma Prateek'` across shorter 1–4 seeded West Indian and longer 6–12 seeded East Indian pod morphotypes[^nbpgr-tamarind-2002][^pmc-singh-2025].
To grow uniform **rootstocks** rapidly from hard, water-impermeable tamarind seeds, Gomes et al. found **mechanical sandpaper scarification + 24-hour water soak** (or **24-hour *Trichoderma harzianum* / *T. longibrachiatum* soak** without nicking the embryo) in a **3:2 soil + cattle or goat manure** mix outperformed high-salinity commercial substrates (`1.41 dS/m` EC)[^scielo-gomes-scarification].

## Three Culinary Pod Stages & Bruchid Pest Control

<a id="tamarind-pod-harvest-stages"></a>
Select harvest timing strictly by target dish and processing shelf life[^growables-tamarind][^purdue-tamarind]:
- **Immature green pods**: Harvested plump and fibrous before pulp browns for fresh sour chutneys, curries, and pickling[^growables-tamarind][^purdue-tamarind].
- **Half-ripe (`'malasebo'`) stage**: Sub-acid green-brown flesh prized in snack confections where moderate tartness remains[^growables-tamarind].
- **Fully ripe dry cinnamon-brown pods (~245 days after fruit set)**: Wait until moisture recedes in dry weather, husks turn dry and matte cinnamon-brown, pods snap crisply when pinched, and pulp pulls slightly away from the brittle shell to **rattle softly when shaken**[^growables-tamarind]. Check dried pods immediately for **tamarind bruchid (*Caryedon serratus*)** emergence holes and quarantine hitchhikers before ambient bulk storage[^fao-agris-bruchid][^pmc-bruchid-border].

## Companion Dog Caution: Tartaric Acid Renal Toxicity

<a id="tamarind-dog-tartaric-toxicity"></a>
Landmark ASPCA Animal Poison Control and veterinary research (Wegenast et al. 2022) proved **tamarinds—like *Vitis* grapes, raisins, and cream of tartar—contain exceptionally high concentrations of tartaric acid**[^aspcapro-tartaric][^merckvet-tamarind]. Because dogs lack sufficient renal organic acid transporters, ingested tamarind pods or sweet/sour paste trigger proximal renal tubular necrosis: dogs commonly vomit or develop diarrhea within **6–12 hours** and progress to fatal oliguric or anuric acute kidney injury within **24–72 hours**[^merckvet-tamarind]. Pick up dropped pods in dog yards daily and seek immediate veterinary GI decontamination and `>=48-hour` IV fluid diuresis after any suspected canine ingestion[^merckvet-tamarind].

## Quick Reference

| Aspect | Specification / Key Action |
| --- | --- |
| Material | Clonally propagated **sweet** (`'Makham Waan'`, `'Manila Sweet'`) vs **sour** (`'PKM 1'`, `'Urigam'`, `'Pratishthan'`, `'No. 263'`, `'Thar Rashmi'`, `'Goma Prateek'`) *Tamarindus indica*; avoid unselected seedling trees for fruit quality. |
| Site / Soil / pH | Sunny tropical/warm-subtropical climates with distinct **dry season** for bloom & ripening; deep well-drained soils (`pH 6.0–8.5`, tolerates **up to 49% ESP sodic soils**); note **UF/IFAS salt-intolerance caveat** in salty coastal rootzones. |
| Planting / Spacing | Commercial **10 × 10 m** (or spacious home setback away from tender garden beds suppressed by dense shade/litter). Break rootstock seed dormancy via **sandpaper scarification + 24 h soak** or *Trichoderma* soak in **3:2 soil:manure**. |
| Care / Fertilizing | Mature orchard feeding ~**50 kg FYM + 1.25:0.75:1.25 kg NPK/tree** (Singh et al. 2025); minimal structural pruning once upright storm-hardy scaffolds form. |
| Diagnostics / Investigate | **Erratic small sour pods on 10+ yr tree** = grown from unverified heterozygous seed rather than clone; **stunted nursery seedlings in potted commercial mix** = high substrate EC (`1.41 dS/m`) or embryo cut damage vs 3:2 manure mix; **round exit holes / webbed dust in stored brown pods** = tamarind bruchid (*Caryedon serratus*). |
| Harvest & Storage | Harvest **green pods** for crisp sour cooking, **half-ripe `'malasebo'`** for balanced snacks, or **brittle cinnamon-brown rattling pods (~245 days from fruit set)** for dried paste/long ambient keeping after culling bruchid-infested pods. |
| CRITICAL SAFETY / Toxins | **TOXIC TO DOGS (Tartaric Acid Nephrotoxin)**: Exclude companion dogs from fallen pods, harvest tarps, and tamarind paste—causes vomiting (`6–12 h`) and severe **acute kidney injury / anuric failure (`24–72 h`)** (treat as grape-poisoning emergency!). |
| Sources / Gaps | Grounded in GRIN, Fairchild, UF/IFAS, Purdue, ICAR-NBPGR 2002, Singh et al. 2025, Gomes et al. SciELO, FAO AGRIS, `PMC9323091`, ASPCApro, and Merck Veterinary Manual; detailed orchard softwood-graft timing calendars and cold-chill `0–3 °C` juvenile dieback curves remain light. See [Tamarind Research Sources](../sources/tamarind-research.md). |

## Procedures

- [Establishing Tamarind Orchards: Seed Scarification, Clonal Cultivars, and Sodic/Salt Siting](../procedures/establish-tamarind.md)
- [Three-Stage Tamarind Pod Harvesting, Bruchid Storage Control, and Canine Tartaric Acid Safety](../procedures/harvest-tamarind.md)

[^grin-tamarind]: [USDA ARS GRIN-Global: Tamarindus indica L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=36219)
[^fairchild-tamarind]: [Tamarind (Tamarindus indica): Sweet and Sour Cultivars (Fairchild Tropical Botanic Garden)](https://fairchildgarden.org/visit/tamarind/)
[^uf-tamarind]: [Tamarind: Landscape Culture and Salt Sensitivity Notes (UF/IFAS Gardening Solutions)](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/tamarind/)
[^uf-assessment-tamarind]: [Tamarindus indica Assessment Status (UF/IFAS Assessment of Non-Native Plants)](https://assessment.ifas.ufl.edu/assessments/tamarindus-indica/)
[^purdue-tamarind]: [Famine Foods: Tamarindus indica L. (Purdue University Horticulture)](https://www.purdue.edu/hla/sites/famine-foods/famine_food/tamarindus-indica/)
[^nbpgr-tamarind-2002]: [Tamarind (Tamarindus indica): Germplasm, Pod Morphotypes, and Cultivars (Pareek & Awasthi, ICAR-NBPGR, 2002)](https://ispgr.nbpgr.ernet.in/Archive/639217252659139507.pdf)
[^pmc-singh-2025]: [Field Evaluation of 30 Tamarind Genotypes on Semi-Arid and Sodic Soils (Singh et al., PMC11951835, 2025)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11951835/)
[^scielo-gomes-scarification]: [Seed Coat Dormancy Breaking and Organic Nursery Substrates in Tamarindus indica (Gomes et al., Pesqui. Agropecu. Trop., SciELO)](https://www.scielo.br/j/pat/a/djR7QVZHGyk9S6qLpdXBkNR/?lang=en)
[^growables-tamarind]: [Tamarind Horticultural Compendium (Growables Synthesis Citing Morton, PROSEA, ICRAF & UF)](https://www.growables.org/information/TropicalFruit/Tamarind.htm)
[^fao-agris-bruchid]: [Management of Tamarind Bruchid, Caryedon serratus, with Seed Protectants (Patta et al., FAO AGRIS, 2020)](https://agris.fao.org/search/en/providers/122648/records/64747360a4e07c0bc4c02483)
[^pmc-bruchid-border]: [Pathway Interception of Plant Pests Including Tamarindus indica Fruit Infestations (Pace et al., PMC9323091, 2022)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9323091/)
[^aspcapro-tartaric]: [Toxic Component in Grapes, Raisins, Cream of Tartar, and Tamarinds Identified as Tartaric Acid (ASPCApro)](https://www.aspcapro.org/resource/toxic-component-grapes-and-raisins-identified)
[^merckvet-tamarind]: [Grape, Raisin, and Tamarind (Vitis spp, Tamarindus spp) Toxicosis in Dogs (Merck Veterinary Manual)](https://www.merckvetmanual.com/toxicology/food-hazards/grape-raisin-and-tamarind-vitis-spp-tamarindus-spp-toxicosis-in-dogs)
