---
type: Source
title: 'Amaranth microgreens research dossier: taxonomy, damping-off control, yield trials, and quality'
status: draft
sources:
- id: grin-tricolor
  title: 'USDA GRIN-Global Taxonomy: Amaranthus tricolor L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=2807
- id: grin-cruentus
  title: 'USDA GRIN-Global Taxonomy: Amaranthus cruentus L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=70070
- id: umd-microgreens
  title: Growing Microgreens and Baby Greens Indoors (University of Maryland Extension)
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
- id: psu-microgreens
  title: Growing Microgreens (Penn State Extension)
  resource: https://extension.psu.edu/growing-microgreens
- id: psu-damping-off
  title: Damping-Off (Penn State Extension Plant Pathology)
  resource: https://extension.psu.edu/damping-off
- id: psu-food-safety
  title: Ensuring Food Safety in Microgreens Production (Penn State Extension)
  resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
- id: lsu-microgreens
  title: 'Microgreens: Small Plants, Big Flavors (LSU AgCenter)'
  resource: https://www.lsuagcenter.com/articles/page1625257098667
- id: sdsu-microgreens
  title: Growing Microgreens at Home (South Dakota State University Extension)
  resource: https://extension.sdstate.edu/growing-microgreens-home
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
- id: johnny-bicolor-4426
  title: 'Amaranth, Bicolor Microgreen Seed (Johnny''s Selected Seeds 4426M)'
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/amaranth-bicolor-microgreen-seed-4426M.html
- id: digioia-2023
  title: 'Yield performance, mineral profile, and nitrate content in a selection of seventeen microgreen species (Di Gioia et al., 2023)'
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1220691/pdf
- id: kyriacou-2019
  title: 'Genotype-Specific Modulatory Effects of Select Spectral Bandwidths on the Nutritive and Phytochemical Composition of Microgreens (Kyriacou et al., 2019)'
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2019.01501/pdf
- id: bucky-2024
  title: 'Light manipulation as a route to enhancement of antioxidant properties in red amaranth and red lettuce (Bucky et al., 2024)'
  resource: https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2024.1386988/pdf
- id: souza-2025
  title: 'Densidade de semeio de microverdes de Amaranthus cruentus sob diferentes condutividades elétricas das soluções nutritivas (Souza et al., 2025)'
  resource: https://revista.lapprudes.net/RM/en/article/download/1573/1451
- id: senevirathne-2019
  title: 'Seed dormancy and slow emergence in tropical leafy vegetable microgreen lots including Amaranthus (Senevirathne et al., 2019)'
  resource: https://storage.googleapis.com/jnl-sljo-j-cjs-files/journals/1/articles/7593/submission/proof/7593-1-26819-1-10-20190311.pdf
- id: pmc-10930722
  title: 'Bioactive properties and phenolic profile of microgreen juices including amaranth (Frontiers / PMC10930722, 2024)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10930722
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: amaranth-microgreens-source-evidence-scope
    kind: descriptive
    statement: Verified evidence spans USDA GRIN taxonomy for both A. tricolor and A. cruentus, US land-grant extension pathology and food-safety guides, Johnny's Selected Seeds trial records, and five peer-reviewed cultivation or bioactive studies across soil trays, coir-vermiculite, and phenolic foam.
    applicability:
      conditions: Evidence synthesis backing the amaranth-microgreens crop profile and linked procedures.
    evidence:
    - source_id: grin-tricolor
      relation: supports
      locator: Amaranthus tricolor taxonomy
    - source_id: grin-cruentus
      relation: supports
      locator: Amaranthus cruentus taxonomy
    - source_id: psu-damping-off
      relation: supports
      locator: Damping-off pathogen thresholds and warmth/airflow controls
    - source_id: kyriacou-2019
      relation: supports
      locator: Multi-species mineral, yield, nitrate, and sub-root watering study
    - source_id: digioia-2023
      relation: supports
      locator: Ten-species morphometric, nitrate, and mineral comparative trial
    - source_id: bucky-2024
      relation: supports
      locator: Blue LED and EC 1.7 to 1.8 dS/m chamber study in Red Aztec
    - source_id: souza-2025
      relation: supports
      locator: Density and EC optimization in Asteca
  - id: amaranth-microgreens-source-gaps
    kind: descriptive
    statement: Published cold shelf-life storage curves specific to cut red amaranth microgreens, biological damping-off suppression trials in home trays, and direct soluble oxalate measurements at the cotyledon stage remain verified knowledge gaps.
    applicability:
      conditions: Gaps identified across reviewed peer-reviewed and extension corpora.
    evidence:
    - source_id: pmc-10930722
      relation: qualifies
      locator: Examines fresh juice bioactivity rather than post-cut cold storage curves
    - source_id: psu-food-safety
      relation: qualifies
      locator: Covers general microgreen storage hygiene without species-specific amaranth cold curves
---
This source dossier documents primary taxonomic, extension, seed-trial, and peer-reviewed evidence retrieved and verified for [amaranth microgreens](../crops/amaranth-microgreens.md).

<a id="amaranth-microgreens-source-evidence-scope"></a>
## Verified Source Synthesis

- **Botanical taxonomy**: USDA GRIN-Global anchors both leafy ornamental/vegetable *Amaranthus tricolor* L. ('Garnet Red', 'Red Aztec', 'Bicolor')[^grin-tricolor] and grain/vegetable *Amaranthus cruentus* L. (e.g., cv. 'Asteca' evaluated in Brazil's microgreen foam trials)[^grin-cruentus][^souza-2025].
- **Extension pathology, sanitation, and food safety**: Penn State Extension's damping-off pathology note explains why saturated media below 68 °F triggers *Pythium* collapse and sets 70 to 75 °F root-zone warming and air movement as core cultural controls[^psu-damping-off]. LSU AgCenter adds the practical diagnostic separating fuzzy white root hairs from fungal mold and emphasizes lifting covers 1 to 2 days post-emergence plus switching to bottom watering[^lsu-microgreens]. UMD, Penn State, and SDSU supply indoor seed safety (untreated seed only), light-mist surface sowing, and postharvest hygiene, while UNH Extension and US FDA anchor Produce Safety Rule vs. Subpart M sprout boundaries[^umd-microgreens][^psu-microgreens][^sdsu-microgreens][^psu-food-safety][^unh-fsma][^fda-produce-safety].
- **Seed-house trials and horticultural experiments**: Johnny's production guide and Garnet Red (`2247MG`) / Bicolor (`4426M`) records supply real grower metrics (7.5 g/1020 tray, 3.5 d germination, 6.5 oz yield, 17 d understory recovery vs. 16 to 25 d span)[^johnny-prod][^johnny-garnet-2247][^johnny-bicolor-4426]. Di Gioia et al. (2023) and Kyriacou et al. (2019) quantify thousand-seed weights (0.75 to 0.78 g/1,000), yields (0.90 to 1.36 kg/m2), mineral and nitrate measurements (scope corrected below), and sub-root irrigation via wash bottle[^digioia-2023][^kyriacou-2019]. Bucky et al. (2024) and Souza et al. (2025) are distinct experiments, scoped in the feeding review below, while Senevirathne et al. (2019) exposes severe commercial seed-lot dormancy (`G75 > 14 d` despite `>80%` label), and the 2024 juice paper documents 12-day first-true-leaf harvest for microgreen juicing[^bucky-2024][^souza-2025][^senevirathne-2019][^pmc-10930722].

<a id="amaranth-microgreens-source-gaps"></a>
## Open Research Gaps

- **Postharvest cold-chain curve**: Existing studies harvest for immediate analysis or juicing rather than quantifying respiration, condensation bruising, or betalain bleaching over 5 to 12 days of cold clamshell storage.[^pmc-10930722][^psu-food-safety]
- **Cotyledon oxalate partitioning**: Soluble vs. calcium-bound oxalate concentrations are well reported in mature *Amaranthus* foliage, leaving cotyledon-stage microgreen assays comparatively thin across varieties.
- **Biocontrol vs. moisture thresholds**: Quantified incidence curves comparing trichoderma/bacillus drenches against airflow-only cultural *Pythium* control in 1020 amaranth flats remain undocumented in peer-reviewed trials.

[^grin-tricolor]: USDA GRIN-Global Taxonomy, *Amaranthus tricolor* L.: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=2807
[^grin-cruentus]: USDA GRIN-Global Taxonomy, *Amaranthus cruentus* L.: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=70070
[^umd-microgreens]: University of Maryland Extension, *Growing Microgreens and Baby Greens Indoors*: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^psu-microgreens]: Penn State Extension, *Growing Microgreens*: https://extension.psu.edu/growing-microgreens
[^psu-damping-off]: Penn State Extension Plant Pathology, *Damping-Off*: https://extension.psu.edu/damping-off
[^psu-food-safety]: Penn State Extension, *Ensuring Food Safety in Microgreens Production*: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
[^lsu-microgreens]: LSU AgCenter, *Microgreens: Small Plants, Big Flavors*: https://www.lsuagcenter.com/articles/page1625257098667
[^sdsu-microgreens]: South Dakota State University Extension, *Growing Microgreens at Home*: https://extension.sdstate.edu/growing-microgreens-home
[^unh-fsma]: UNH Extension, *Sprouts or Microgreens: Where Does Your Farm Fall Under FSMA?*: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
[^fda-produce-safety]: US FDA, *FSMA Final Rule on Produce Safety*: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
[^johnny-prod]: Johnny's Selected Seeds, *Micro Greens Production: Growing From Seed* (8079): https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnny-garnet-2247]: Johnny's Selected Seeds, *Amaranth, Garnet Red Organic Microgreen Seed (2247MG)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/amaranth-garnet-red-organic-microgreen-seed-2247MG.html
[^johnny-bicolor-4426]: Johnny's Selected Seeds, *Amaranth, Bicolor Microgreen Seed (4426M)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/amaranth-bicolor-microgreen-seed-4426M.html
[^digioia-2023]: Di Gioia et al. (2023), *Frontiers in Plant Science* 14:1220691: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1220691/pdf
[^kyriacou-2019]: Kyriacou et al. (2019), *Frontiers in Plant Science* 10:1501: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2019.01501/pdf
[^bucky-2024]: Bucky et al. (2024), *Frontiers in Nutrition* 11:1386988: https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2024.1386988/pdf
[^souza-2025]: Souza et al. (2025), *Revista de la Facultad de Agronomia* / Lapprudes Amaranthus cruentus 'Asteca': https://revista.lapprudes.net/RM/en/article/download/1573/1451
[^senevirathne-2019]: Senevirathne et al. (2019), *Ceylon Journal of Science* (seed dormancy and germination): https://storage.googleapis.com/jnl-sljo-j-cjs-files/journals/1/articles/7593/submission/proof/7593-1-26819-1-10-20190311.pdf
[^pmc-10930722]: *Broccoli, Amaranth, and Red Beet Microgreen Juices* (2024, PMC10930722): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10930722

<a id="assay-scope"></a>
## Mineral and nitrate assay review, 2026-12-31

Opened the original Kyriacou (2019) paper: title, growth-chamber methods, sampling and nitrate discussion; visually inspected Table 1 on PDF page 8. The [crop assay claim](../crops/amaranth-microgreens.md#amaranth-microgreens-minerals-nitrates) preserves the measured plant material, endpoint, fresh/dry-weight bases and uncertainty. These are species means across spectral treatments. This experiment does not test the former assertion that water alone on enriched mix prevents excess nitrate or salt injury.[^kyriacou-2019]

Opened Di Gioia (2023), whose actual title specifies seventeen species. Its nitrate discussion uses a cited accumulation classification with a boundary at 2,500 mg/kg fresh weight. That category is not, by itself, an amaranth regulatory or safe-consumption threshold. No fresh figure value from that paper is adopted here.[^digioia-2023]

Removed the combined 2386–2600 mg/kg range: the former upper endpoint was not supported by its listed evidence and the combination did not represent a measured prediction interval. Removed the compound blue-light/betalain assertion from this mineral claim; lighting responses need separate treatment-specific review. Source titles are corrected throughout this collection. The other growth, fertilizer, yield, identity and seed-lot claims remain outside this audit; a source catalog's earlier verification wording does not establish their fidelity.

Next: inspect the original substrate/EC trials before revising feeding, and assess the complete home establishment/harvest route. No legal compliance determination, nitrate-safe recipe, health benefit or field outcome is supplied.

<a id="feeding-scope"></a>
## Feeding studies: methods inspected 2026-12-31

Bucky et al. §2.1 studied *A. tricolor* ‘Red Aztec’ in a Scottish vertical farm using coir/vermiculite. Nutrition and watering were held constant across light treatments; EC was 1.7–1.8 dS/m. That setting is not a tested nutrient optimum.[^bucky-2024]

Souza et al., Methodology pp. 4–6, studied *A. cruentus* ‘Asteca’ on phenolic foam in a naturally lit greenhouse in Cruz das Almas, Bahia. The design compared supply water at 0.3 dS/m with nutrient solutions at 1.0 and 2.0 dS/m, prepared in deionized water. Treatments began after germination; harvest was ten days after sowing. This is not the same substrate, cultivar, nutrient formulation or question as the Scottish light experiment.[^souza-2025]

The two papers do not validate a continuous 1.0–1.8 dS/m recommendation across media. Removed that merged target and the crop's composite yield range pending result-specific assessment. The [home feeding instruction](../procedures/establish-amaranth-microgreens.md#establish-amaranth-light-and-ec) uses UMD's general short-cycle mix guidance, with no equivalent-yield promise. Other establishment claims still require review.

For a complete controlled-system route, inspect nutrient formulation, source-water composition, irrigation duration/flow, drainage, solution management and harvest criterion together. The related Brazilian substrate/irrigation paper identified in the contributor backlog is a further research target, not an adopted recipe. No new result-table values, fertilizer formulation or field outcome is published in this pass.
