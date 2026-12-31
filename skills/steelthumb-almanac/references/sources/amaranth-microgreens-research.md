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
- id: silva-2025
  title: 'Amaranth Microgreen Cultivation: Seeding Density, Substrate Type, Electrical Conductivity, and Application Interval of Nutrient Solutions (Silva et al., 2025)'
  resource: https://www.mdpi.com/2311-7524/11/8/870
- id: senevirathne-2019
  title: 'Germination, harvesting stage, antioxidant activity and consumer acceptance of ten microgreens (Senevirathne et al., 2019)'
  resource: https://storage.googleapis.com/jnl-sljo-j-cjs-files/journals/1/articles/7593/submission/proof/7593-1-26819-1-10-20190311.pdf
- id: pmc-10930722
  title: 'Bioactive properties and phenolic profile of microgreen juices including amaranth (Frontiers / PMC10930722, 2024)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10930722
- id: gudzinskaite-2025
  title: Light Modulation of Photosynthate Accumulation in Microgreens Grown in a Controlled Environment During Storage
  resource: https://www.mdpi.com/2311-7524/11/2/176
- id: arya-2023
  title: Microgreens of tropical edible-seed species, an economical source of phytonutrients- insights into nutrient content, growth environment and shelf life
  resource: https://www.sciencedirect.com/science/article/pii/S2666833523000485?via%3Dihub=
- id: berba-uchanski-2012
  title: Post-harvest Physiology of Microgreens (Berba and Uchanski, 2012)
  resource: https://www.jyi.org/s/JYI-Volume-24-Issue-1-Berba-Kenneth-_Post-harvest-physiology-of-microgreens-2.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: amaranth-microgreens-source-evidence-scope
    kind: descriptive
    statement: The reviewed feeding studies address different questions; fixed nutrition in a light experiment does not establish an EC optimum for other substrates or cultivars.
    applicability:
      conditions: Bucky 2024 Red Aztec light treatments compared with Souza 2025 Asteca foam nutrient treatments; not a universal feeding recommendation.
    evidence:
    - source_id: bucky-2024
      relation: supports
      locator: Section 2.1, fixed nutrition across light treatments
    - source_id: souza-2025
      relation: qualifies
      locator: Methodology pp. 4–6, greenhouse foam treatments
  - id: amaranth-capillary-bench-method
    kind: descriptive
    statement: Silva's Asteca greenhouse experiments used perforated trays on a sloping capillary bench, with 50 L working reservoirs and 15-minute irrigation events every two or four hours during 08:00–18:00, without overnight irrigation.
    applicability:
      conditions: Cruz das Almas, Brazil; coir or phenolic foam; research apparatus, not a validated home-system recipe.
    evidence:
    - source_id: silva-2025
      relation: supports
      locator: Section 2.1, apparatus and irrigation scheduling
  - id: amaranth-storage-visual-result
    kind: descriptive
    statement: Arya et al. report six days of shelf life for amaranth microgreens in PPE zip-lock bags at 4 °C, using visual-quality assessment.
    applicability:
      conditions: Thrissur, India study; amaranth species/cultivar and a numerical rejection cutoff are not specified in the inspected storage methods. Reported quality observation, not a home food-safety limit.
    evidence:
    - source_id: arya-2023
      relation: supports
      locator: Sections 2.1–2.2, 2.6 and 3.4
  - id: amaranth-storage-sugar-endpoint
    kind: descriptive
    statement: Gudžinskaitė et al. measured sugar content during refrigerated storage; the reported analytical endpoint does not establish a microbial or sensory rejection date.
    applicability:
      conditions: Lithuanian greenhouse Amaranthus tricolor from CN Seeds, cultivar unspecified; dry-weight sugar analysis and within-day treatment comparisons.
    evidence:
    - source_id: gudzinskaite-2025
      relation: supports
      locator: Sections 2.1–2.3 and Results, Sugar Accumulation in Microgreens

---
This dossier links evidence for [amaranth microgreens](../crops/amaranth-microgreens.md). Review coverage is passage-specific; listing a source does not verify every claim in the crop collection.

<a id="amaranth-microgreens-source-evidence-scope"></a>
## Reviewed evidence

The [assay review](#assay-scope) distinguishes measured mineral and nitrate values from safety thresholds. The [feeding review](#feeding-scope) separates experimental systems and questions. Identity and seed-lot interpretation are reviewed below; earlier catalog-wide verification language has been withdrawn.

<a id="amaranth-microgreens-source-gaps"></a>
## Unresolved reader decisions

This collection has not established a cultivar-specific refrigerated holding period, cotyledon-stage soluble oxalate assessment, or validated biological damping-off treatment. These are review limitations, not claims that no published evidence exists. Use the maintained [seedling-failure guide](../guides/microgreen-seedling-failure.md) for troubleshooting and [handling guide](../guides/microgreen-water-and-handling.md) for handling guidance.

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
[^souza-2025]: Souza et al. (2025), *Revista Macambira* 9(1), DOI 10.35642/rm.v9i1.1573: https://revista.lapprudes.net/RM/en/article/download/1573/1451
[^senevirathne-2019]: Senevirathne et al. (2019), *Ceylon Journal of Science* (seed dormancy and germination): https://storage.googleapis.com/jnl-sljo-j-cjs-files/journals/1/articles/7593/submission/proof/7593-1-26819-1-10-20190311.pdf
[^pmc-10930722]: *Broccoli, Amaranth, and Red Beet Microgreen Juices* (2024, PMC10930722): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10930722

<a id="assay-scope"></a>
## Mineral and nitrate assay review, 2026-12-31

Opened the original Kyriacou (2019) paper: title, growth-chamber methods, sampling and nitrate discussion; visually inspected Table 1 on PDF page 8. The [crop assay claim](../crops/amaranth-microgreens.md#amaranth-microgreens-minerals-nitrates) preserves the measured plant material, endpoint, fresh/dry-weight bases and uncertainty. These are species means across spectral treatments. This experiment does not test the former assertion that water alone on enriched mix prevents excess nitrate or salt injury.[^kyriacou-2019]

Opened Di Gioia (2023), whose actual title specifies seventeen species. Its nitrate discussion uses a cited accumulation classification with a boundary at 2,500 mg/kg fresh weight. That category is not, by itself, an amaranth regulatory or safe-consumption threshold. No fresh figure value from that paper is adopted here.[^digioia-2023]

Removed the combined 2386–2600 mg/kg range: the former upper endpoint was not supported by its listed evidence and the combination did not represent a measured prediction interval. Removed the compound blue-light/betalain assertion from this mineral claim; lighting responses need separate treatment-specific review. Source titles are corrected throughout this collection. The other growth, fertilizer, yield, identity and seed-lot claims remain outside this audit; a source catalog's earlier verification wording does not establish their fidelity.

The feeding review below supersedes the former combined EC advice. The home route has since been rewritten using scoped extension guidance; see the home-tray review below. No legal compliance determination, nitrate-safe recipe, health benefit or field outcome is supplied.

<a id="feeding-scope"></a>
## Feeding studies: methods inspected 2026-12-31

Bucky et al. §2.1 studied *A. tricolor* ‘Red Aztec’ in a Scottish vertical farm using coir/vermiculite. Nutrition and watering were held constant across light treatments; EC was 1.7–1.8 dS/m. That setting is not a tested nutrient optimum.[^bucky-2024]

Souza et al., Methodology pp. 4–6, studied *A. cruentus* ‘Asteca’ on phenolic foam in a naturally lit greenhouse in Cruz das Almas, Bahia. The design compared supply water at 0.3 dS/m with nutrient solutions at 1.0 and 2.0 dS/m, prepared in deionized water. Treatments began after germination; harvest was ten days after sowing. This is not the same substrate, cultivar, nutrient formulation or question as the Scottish light experiment.[^souza-2025]

The two papers do not validate a continuous 1.0–1.8 dS/m recommendation across media. Removed that merged target and the crop's composite yield range pending result-specific assessment. The [home feeding instruction](../procedures/establish-amaranth-microgreens.md#establish-amaranth-light-and-ec) uses UMD's general short-cycle mix guidance, with no equivalent-yield promise. The home route is scoped in the review below.

For a complete controlled-system route, inspect nutrient formulation, source-water composition, irrigation duration/flow, drainage, solution management and harvest criterion together. The Brazilian capillary-bench study is scoped below; its settings are not adopted as a home recipe. No new result-table values, fertilizer formulation or field outcome is published in this pass.

<a id="amaranth-capillary-bench-method"></a>
## Capillary-bench methods and limits

Silva et al. describe the apparatus and timing in the claim above. Reservoir replenishment in §2.2 measures end-of-experiment water consumption; it does not specify routine top-up or pH/EC adjustment practice. The tested seed densities were 25, 50, 75 and 100 g/m²; the concluding 80 g/m² recommendation is not a directly tested level (§§2.1, 2.3).[^silva-2025]

Both Brazilian reports give the same sowing date and overlapping authors. Their morning irrigation start differs: Silva reports 08:00, Souza 06:00. Dataset independence remains unresolved; do not treat them as independent replication. No yield estimate or fertilizer recipe is adopted here.[^silva-2025][^souza-2025]

A reproducible route still needs explicit solution maintenance, drainage/return behavior and sanitation instructions appropriate to the actual apparatus. Keep the [home-mix feeding route](../procedures/establish-amaranth-microgreens.md#establish-amaranth-light-and-ec) separate. Resolve the schedule discrepancy and the result-precision issue below before adopting a fitted optimum.

[^silva-2025]: Silva et al. (2025), *Horticulturae* 11(8):870, methods §§2.1–2.3: https://www.mdpi.com/2311-7524/11/8/870

<a id="home-tray-review"></a>
## Home route review

The [establishment](../procedures/establish-amaranth-microgreens.md) and [harvest](../procedures/harvest-amaranth-microgreens.md) tasks apply inspected extension guidance to home trays. They separate a general starting density from an amaranth optimum and select an early harvest endpoint. Their source metadata identifies the supporting passages. This editorial route is not an experimental outcome or a commercial-system validation.

Identity and seed-lot interpretation received a separate review below. Hydroponic reproduction, cultivar-specific density trials and refrigerated shelf-life validation require further evidence. Follow the task-specific limits rather than combining settings from the research papers into a new recipe.

<a id="identity-seed-review"></a>
## Identity and seed-test review

Opened GRIN taxon headings/family records and the original Bucky and Silva material descriptions. The [crop identity claim](../crops/amaranth-microgreens.md#amaranth-microgreens-taxonomy-stage) names the tested seed materials without assigning species from color alone.

Read Senevirathne's original PDF methods and visually inspected Table 1, including its treatment and uncertainty footnote. The [seed-test claim](../crops/amaranth-microgreens.md#amaranth-microgreens-seed-germ-variability) now preserves the treated material and separate treatment means. Removed the former range and unsupported dormancy diagnosis. The paper's citation of priming research is not an inspected treatment recommendation here. An untreated, identified seed-lot comparison is needed before extrapolating that result to the home route.

<a id="yield-model-precision"></a>
## Yield-model precision

A visual spot check of Silva Table 2 found agreement between paired observed mass/yield entries, but differently located peaks from the printed fitted equations. Coefficient rounding is a plausible explanation, not a confirmed correction. Obtain full-precision fits or underlying data before adopting an optimum.[^silva-2025]

<a id="storage-evidence"></a>
## Storage endpoints

<a id="amaranth-storage-visual-result"></a>
Arya et al.'s visual-quality study reports **six days at 4 °C in PPE zip-lock bags** for amaranth. The inspected methods leave species/cultivar, rejection cutoff and packaging specifications insufficiently resolved for a reproducible cultivar-specific protocol. Their ambient-temperature descriptions also differ between methods and results. Do not turn this observation into a safety guarantee.[^arya-2023]

<a id="amaranth-storage-sugar-endpoint"></a>
Gudžinskaitė et al.'s refrigerated storage experiment measures dry-weight sugars and compares treatments within sampling days. Its shelf-life discussion does not supply a measured microbial or sensory rejection endpoint.[^gudzinskaite-2025]

Use the [home storage task](../procedures/harvest-amaranth-microgreens.md#home-refrigeration) for current practical guidance. A validated holding period requires identified material, defined packaging/handling, an explicit acceptance criterion and relevant safety evidence. These papers answer different questions and are not combined into a storage-duration range.

[^arya-2023]: Arya, K.S., M. Sangeeta Kutty and T. Pradeepkumar (2023), *Future Foods* 8:100262, DOI 10.1016/j.fufo.2023.100262: https://www.sciencedirect.com/science/article/pii/S2666833523000485?via%3Dihub=
[^gudzinskaite-2025]: Gudžinskaitė, I., K. Laužikė, A. Pukalskas and G. Samuoliene (2025), *Horticulturae* 11(2):176, DOI 10.3390/horticulturae11020176: https://www.mdpi.com/2311-7524/11/2/176

## Origin of the visual-quality scale

Arya cites Berba and Uchanski's visual assessment. The original study set marketability at score 3 on a five-point scale, with lower scores unmarketable; it studied radish, arugula and red cabbage, not amaranth. This clarifies the cited method, not Arya's unreported implementation details or microbial safety.[^berba-uchanski-2012]

[^berba-uchanski-2012]: Berba and Uchanski (2012), *Post-harvest Physiology of Microgreens*, Methods, Visual quality evaluation: https://www.jyi.org/s/JYI-Volume-24-Issue-1-Berba-Kenneth-_Post-harvest-physiology-of-microgreens-2.pdf
