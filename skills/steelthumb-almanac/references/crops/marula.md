---
type: Crop
title: 'Marula (Sclerocarya birrea)'
description: 'Crop profile for Sclerocarya birrea (Anacardiaceae), a dioecious African savanna fruit and oil-kernel tree propagated by operculum-scarified or hydro-primed seed and clonal vegetative stock.'
status: draft
sources:
  - id: grin_marula
    title: 'USDA GRIN Taxonomy: Sclerocarya birrea subsp. afra'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=406650
  - id: sanbi_marula
    title: 'SANBI PlantZAfrica: Sclerocarya birrea subsp. afra'
    resource: https://pza.sanbi.org/sclerocarya-birrea
  - id: pfaf_marula
    title: 'Plants For A Future: Sclerocarya birrea'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Sclerocarya+birrea
  - id: hydro_priming_2026
    title: 'Improving germination and early seedling growth of marula through hydro-priming'
    resource: https://www.frontiersin.org/journals/food-science-and-technology/articles/10.3389/frfst.2026.1821044/full
  - id: manure_media_2025
    title: 'Cattle manure amended soil influences germination and early seedling development of marula'
    resource: https://www.frontiersin.org/journals/food-science-and-technology/articles/10.3389/frfst.2025.1734009/full
  - id: maturity_2026
    title: 'Maturity-driven shifts in physicochemical, phytochemical and mineral composition of marula fruit'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13642297/
  - id: provenance_2022
    title: 'Nutritional and phytochemical variation of Sclerocarya birrea among nine provenances in Malawi'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9578900/
  - id: juice_processing_2023
    title: 'Physicochemical properties and antioxidant activities of marula fruit steamed and boiled before juice extraction'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10420766/
  - id: ferment_yeast_2023
    title: 'Biodiversity of fermenting yeasts associated with marula fruits (Sclerocarya birrea)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10581541/
  - id: kernel_oil_2024
    title: 'Chemical profile of Sclerocarya birrea subsp. caffra kernel oils: volatile compounds and fatty acids'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11487415/
  - id: marula_fly_2023
    title: 'Larval and adult diet affect phenotypic plasticity in thermal tolerance of Ceratitis cosyra'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10926529/
  - id: food_safety_2025
    title: 'Marula [Sclerocarya birrea (A. Rich.) Hochst.] products as a food and medicine'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11876377/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: marula-climate-envelope
      kind: descriptive
      statement: 'Sclerocarya birrea thrives in hot tropical and subtropical savannas with mean annual temperatures of 19–35 °C, annual rainfall of 200–1600 mm, and a distinct dry season, and is very sensitive to frost.'
      applicability:
        conditions: 'Southern and sub-Saharan savanna woodlands up to roughly 1200 m elevation'
      quantity:
        property: mean annual temperature
        unit: °C
        min: 19
        max: 35
      evidence:
        - source_id: pfaf_marula
          relation: supports
          locator: 'Cultivation details (MAT 19-35 C, rainfall 200-1600 mm)'
        - source_id: sanbi_marula
          relation: supports
          locator: 'Grow section (very sensitive to frost; frost-free warm conditions)'
    - id: marula-soil-ph-envelope
      kind: descriptive
      statement: 'Marula prefers well-drained sandy or sandy-loam soils across acidic to weakly acidic pH (4.5–6.5), tolerates poor and saline soils, and avoids waterlogging.'
      applicability:
        conditions: 'Field establishment outside waterlogged basins'
      quantity:
        property: soil pH
        unit: pH
        min: 4.5
        max: 6.5
      evidence:
        - source_id: pfaf_marula
          relation: supports
          locator: 'Cultivation details (pH 4.5-6.5, saline tolerance, well-drained sand/loam)'
        - source_id: sanbi_marula
          relation: supports
          locator: 'Distribution description (sandy soil or occasionally sandy loam)'
    - id: marula-dioecious-pollination
      kind: recommendation
      statement: 'Sclerocarya birrea is dioecious with insect-pollinated flowers, so fruit orchards require male pollinator trees alongside female fruit-bearing trees (or clonal female propagation grafted onto rootstock/truncheons) because seed-grown progeny yield roughly half unproductive males.'
      applicability:
        conditions: 'Orchard plantings targeting fruit and nut yield rather than shade alone'
      evidence:
        - source_id: sanbi_marula
          relation: supports
          locator: 'Description & Uses (male/female flowers on separate trees; insect pollination; planting male pollinators)'
        - source_id: pfaf_marula
          relation: qualifies
          locator: 'Cultivation details (dioecious, occasional monoecious trees bearing both flower sexes)'
    - id: marula-operculum-dormancy
      kind: recommendation
      statement: 'Untreated marula endocarps germinate slowly over months because stony opercula impede imbibition; mechanical operculum removal lifts germination to 70% in 1 week and 85% in 2 weeks, while 60 h water hydro-priming lifts field germination from 42.5% to 77.5%.'
      applicability:
        conditions: 'Seed propagation comparing intensive manual decapping versus low-labor nursery soaking'
      quantity:
        property: germination rate (hydro-primed 60 h field trial)
        unit: '%'
        value: 77.5
      evidence:
        - source_id: pfaf_marula
          relation: supports
          locator: 'Plant Propagation (opercula removal 70% week 1, 85% week 2 vs up to 9 months untreated)'
        - source_id: hydro_priming_2026
          relation: supports
          locator: 'Table 1 (60 h hydro-priming 77.5% field vs 42.5% control; 48 h pot peak 45.0%)'
    - id: marula-abscission-ripening
      kind: descriptive
      statement: 'Marula fruits abscise from female trees while still green (typically February to June in southern Africa) and ripen on the ground to yellow skin, rising from 5.9 °Brix and pH 3.1 (green) to 16.1 °Brix and pH 4.6 (fully ripe).'
      applicability:
        conditions: 'Fresh pulp processing, vitamin C juice recovery, and kernel drying'
      quantity:
        property: total soluble solids (fully ripe fruit)
        unit: °Brix
        value: 16.1
      evidence:
        - source_id: sanbi_marula
          relation: supports
          locator: 'Description (fruits green on tree, turn yellow after falling Feb-June)'
        - source_id: maturity_2026
          relation: supports
          locator: 'Table 2 (Green 5.9 Brix / pH 3.1 -> Semi-ripe 10.6 Brix / pH 3.6 -> Ripe 16.1 Brix / pH 4.6)'
    - id: marula-spontaneous-fermentation
      kind: descriptive
      statement: 'Abscised ripe marula pulp harbors wild ethanol-producing yeasts—dominated by Pichia kudriavzevii, Pichia manshurica, and Saccharomyces cerevisiae—that drive spontaneous fermentation from roughly 0.9% to 5.5% ethanol v/v without added yeast or sugar.'
      applicability:
        conditions: 'Traditional marula beer brewing and spoilage risk when ripe fruit sits warm (>2 days)'
      quantity:
        property: fermented beer ethanol concentration
        unit: '% v/v'
        min: 0.9
        max: 5.5
      evidence:
        - source_id: ferment_yeast_2023
          relation: supports
          locator: 'Abstract & Table 1 (106 yeast isolates across 24 species; >93% ethanol producers)'
        - source_id: food_safety_2025
          relation: supports
          locator: 'Bioactive compounds section (0.9% initial to 5.5% final v/v marula beer; up to 15% wine)'
    - id: marula-kernel-oleic-oil
      kind: descriptive
      statement: 'Extracted marula seed kernels contain 51.6–57.7% lipid rich in oleic acid (~73% of total fatty acids in subsp. caffra analysis), yielding a high-stability edible culinary oil alongside 4.1–6.9% kernel fiber.'
      applicability:
        conditions: 'Shade-dried stony nuts cracked after pulp extraction'
      quantity:
        property: kernel lipid content
        unit: '%'
        basis: dry matter
        min: 51.6
        max: 57.7
      evidence:
        - source_id: provenance_2022
          relation: supports
          locator: 'Table 2 & Table 4 (kernel fat 51.6-57.7%, highest 57.7% in Missira subsp. birrea)'
        - source_id: kernel_oil_2024
          relation: supports
          locator: 'Results & Discussion (oleic acid ~73% of FAMEs in subsp. caffra kernel oil)'
---

# Marula (*Sclerocarya birrea*)

*Sclerocarya birrea* (A. Rich.) Hochst. is a deciduous, dioecious African savanna tree in the cashew family (Anacardiaceae) valued equally for vitamin-C-rich fermentable fruit pulp and oleic-acid-rich edible seed kernels.[^grin_marula][^food_safety_2025] Growers should separate **subsp. *birrea*** (Sahelian–Sudanian belt), **subsp. *afra*** (syn. orth. var. *caffra*, eastern and southern Africa), and *subsp. multifoliolata* when sourcing provenance material because fruiting season and kernel oil fraction differ across subspecies.[^grin_marula][^provenance_2022]

Because wild marula trees are **dioecious** (separate male pollen trees and female fruiting trees)[^sanbi_marula], seed-grown seedlings waste canopy space on non-bearing males unless culled after flowering or top-worked with scions from high-yielding female selections; commercial plantings therefore balance nursery propagation with truncheons or grafted clonal females plus male pollinators.[^sanbi_marula][^pfaf_marula] For nursery sowing, pre-soaking, and field planting steps, follow [Establishing Marula](../procedures/establish-marula.md); for ground collection after abscission, juice steaming trade-offs, and nut cracking, follow [Harvesting, Fermenting & Extracting Marula](../procedures/harvest-marula.md).

## Quick Reference

| Decision Domain | Operational Summary | Primary Evidence & Gaps |
| --- | --- | --- |
| Material & Taxonomy | *Sclerocarya birrea* (Anacardiaceae); southern/eastern provenance generally *subsp. afra* (often published as *subsp. caffra*), northern savanna *subsp. birrea*; dioecious with rare monoecious individuals. | Verified taxonomic nomenclature in GRIN & SANBI[^grin_marula][^sanbi_marula]; provenance chemistry trial in Malawi.[^provenance_2022] |
| Site, Soil & Climate | <a id="marula-climate-envelope"></a>Hot savanna climate (19–35 °C MAT, 200–1600 mm rainfall with dry season); very frost-sensitive when young; <a id="marula-soil-ph-envelope"></a>well-drained sandy or sandy-loam soils (pH 4.5–6.5), saline-tolerant, fire-sensitive as saplings. | Climate/soil envelope in PFAF & SANBI[^pfaf_marula][^sanbi_marula]; nursery substrate sand/manure data in Frontiers 2025.[^manure_media_2025] |
| Planting, Spacing & Propagules | <a id="marula-dioecious-pollination"></a>Plant clonal females (spring truncheons or grafts) plus dedicated male pollinator trees; <a id="marula-operculum-dormancy"></a>for rootstock/seedling runs, either remove opercula (70–85% in 1–2 wk) or hydro-prime 60 h (77.5% field germination). | **Gap:** open-access orchard spacing (e.g., 10×10 m vs 12×12 m) and verified scion-grafting survival % remain unverified in OA primary trials.[^sanbi_marula][^pfaf_marula][^hydro_priming_2026] |
| Care, Pruning & Protection | Fast early leader growth (up to 1.5 m/yr); protect first 2–3 winters in marginal light-frost zones (e.g., warm north-facing wall in southern hemisphere); exclude grass fires around saplings. | SANBI frost & sapling protection notes[^sanbi_marula]; early growth & fire risk in PFAF.[^pfaf_marula] |
| Diagnostics & Investigate | Check for **unfruited mature canopy (>6–8 yr)** -> verify flower sex (panicles without ovaries = male tree needing female top-work or orchard ratio check); **maggot-infested yellow fruit** -> *Ceratitis cosyra* (marula fruit fly) larvae; **ragged defoliation** -> Saturniid moth larvae (*Argema mimosae*). | *Ceratitis cosyra* fly confirmed on marula hosts[^marula_fly_2023]; foliar herbivory in SANBI.[^sanbi_marula] |
| Harvest & Postharvest | <a id="marula-abscission-ripening"></a>Collect abscised green-yellow fruits Feb–June off clean groundsheets (16.1 °Brix, pH 4.6 when ripe); cold-press for peak Vitamin C (95.11 mg/100 mL) or steam-blanch for ~2× juice yield (3.88%). <a id="marula-spontaneous-fermentation"></a>Wild *Pichia*/*Saccharomyces* yeasts ferment crushed pulp to 0.9–5.5% v/v beer without inoculant. <a id="marula-kernel-oleic-oil"></a>Shade-dry nuts before cracking 51.6–57.7% oil kernels (~73% oleic). | Maturity curve (2026)[^maturity_2026], steaming vs boiling (2023)[^juice_processing_2023], yeast ecology (2023)[^ferment_yeast_2023], kernel FAMEs (2024).[^kernel_oil_2024] |
| Safety & Allergens | Pulp & kernel are staple foods; note spontaneous fermentation quickly generates ethanol (>5% v/v beer, up to 15% wine), and concentrated stem-bark/peel solvent extracts show animal/cell toxicity above 3,000 mg/kg—do not extrapolate medicinal bark extracts to safe food dosage. | Olas 2025 food & safety review.[^food_safety_2025] |
| Sources & Key Gaps | 12 primary OA/institutional sources verified. **Unresolved:** exact orchard male:female ratio & spacing trials, and open-access grafting/truncheon rooting %. | Detailed in [Marula Research Synthesis](../sources/marula-research.md). |

[^grin_marula]: USDA GRIN Taxonomy (Taxon ID 406650): accepted *Sclerocarya birrea* subsp. *afra* nomenclature and *subsp. caffra* synonymy.
[^sanbi_marula]: SANBI PlantZAfrica (*Sclerocarya birrea*): dioecy, insect pollination, Feb–June abscission, spring truncheon/washed-sand germination, frost sensitivity, and *Argema mimosae* feeding.
[^pfaf_marula]: PFAF *Sclerocarya birrea* compilation (ICRAF/Ecocrop/Duke sources): 19–35 °C MAT, 200–1600 mm rain, pH 4.5–6.5, fire sensitivity, operculum removal 70–85% germination, fruit yield ranges.
[^hydro_priming_2026]: Frontiers in Food Science and Technology (2026, doi:10.3389/frfst.2026.1821044): 60 h hydro-priming achieves 77.5% field germination vs 42.5% control.
[^manure_media_2025]: Frontiers in Food Science and Technology (2025, doi:10.3389/frfst.2025.1734009): cattle manure and `4 TS:4 S:2 CM` nursery media effects on germination rate and vigor.
[^maturity_2026]: Sikhavhakhavha et al. (2026, PMC13642297): maturity-stage shift from green unripe (pH 3.1, 5.9 °Brix, TA 35.8 g/L) to fully ripe (pH 4.6, 16.1 °Brix, TA 20.8 g/L) and ~50% spoilage loss risk.
[^provenance_2022]: Kamanula et al. (2022, PMC9578900): nine provenances across Malawi comparing *subsp. caffra* and *subsp. birrea* fruit vitamin C (6–81 mg/100 g DW) and kernel lipid (51.6–57.7%).
[^juice_processing_2023]: PMC10420766 (2023): raw vs boiled vs steamed marula juice yields (1.86% -> 3.88%) and Vitamin C retention (95.11 -> 60.03–75.67 mg/100 mL).
[^ferment_yeast_2023]: Makopa et al. (2023, PMC10581541): wild ethanol-fermenting yeasts (*Pichia kudriavzevii*, *P. manshurica*, *Saccharomyces cerevisiae*, etc.) isolated from Botswana marula fruit.
[^kernel_oil_2024]: Bvenura & Kambizi (2024, PMC11487415): GC-MS characterization of *S. birrea* subsp. *caffra* kernel oil (~73% oleic acid).
[^marula_fly_2023]: PMC10926529 (2023): *Ceratitis cosyra* (marula fruit fly) larval/adult nutritional and thermal ecology.
[^food_safety_2025]: Olas (2025, PMC11876377): comprehensive food, wine/beer fermentation (0.9–5.5% beer, up to 15% wine), and high-dose extract toxicity review.
