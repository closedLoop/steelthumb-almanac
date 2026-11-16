---
type: Crop
title: 'Rooibos (Aspalathus linearis)'
description: 'South African Cederberg endemic fynbos legume shrub grown on deep, acidic, low-phosphorus sandy soils for fermented red or unfermented green caffeine-free herbal tea.'
status: draft
sources:
  - id: grin_rooibos
    title: 'USDA-ARS GRIN-Global: Aspalathus linearis (Burm. f.) R. Dahlgren'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=310979'
  - id: sanbi_rooibos
    title: 'SANBI PlantZAfrica: Aspalathus linearis'
    resource: 'https://pza.sanbi.org/aspalathus-linearis'
  - id: kraaij_2025
    title: 'Population Ecology and Harvesting of Rooibos (Aspalathus linearis) and Its Ecotypes in the Wild, South Africa'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12325480/'
  - id: beckett_2026
    title: 'Transcriptome Profiling of Leaves and Roots from Rooibos (Aspalathus linearis) Using Oxford Nanopore Sequencing'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13259414/'
  - id: vanheerden_2019
    title: 'Organic and mineral fertilizer field trial on rooibos tea under Northern Cape climatic conditions'
    resource: 'https://scholar.sun.ac.za/handle/10019.1/105771'
  - id: lambers_2006
    title: 'Root Structure and Functioning for Efficient Acquisition of Phosphorus: Matching Morphological and Physiological Traits'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC2806175/'
  - id: lambers_2013
    title: 'Phosphorus nutrition of phosphorus-sensitive Australian native plants: threats to plant communities in a global biodiversity hotspot'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4732436/'
  - id: bahramisharif_2012
    title: 'Pythium species associated with rooibos, and the influence of management practices on disease development'
    resource: 'https://scholar.sun.ac.za/handle/10019.1/20406'
  - id: lemaire_2016
    title: 'Biogeographical Patterns of Legume-Nodulating Burkholderia spp.: from African Fynbos to Continental Scales'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4988186/'
  - id: omoruyi_2023
    title: 'Biocontrol of Fusarium Species Utilizing Indigenous Rooibos and Honeybush Extracts'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10269529/'
  - id: pmc13002457
    title: 'Optimized extraction of polyphenols from rooibos tea (Aspalathus linearis) and their biological activities'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13002457/'
  - id: openuct_muofhe
    title: 'N2 fixation and rhizosphere ecology of Aspalathus linearis subsp. linearis (rooibos tea)'
    resource: 'https://open.uct.ac.za/handle/11427/19646'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop_group: herb-spice-flower
  relations: []
  claims:
    - id: rooibos-cederberg-acidic-sand-adaptation
      kind: descriptive
      statement: 'Aspalathus linearis is an endemic South African fynbos shrub growing up to 2 m tall that is strictly adapted to deep, well-drained, nutrient-poor, strongly acidic sandy soils in winter-rainfall Mediterranean climates with 300-350 mm typical annual rainfall (ranging from under 200 mm to over 500 mm across its wild range).'
      quantity:
        property: typical-annual-rainfall
        min: 300
        max: 350
        unit: mm
        basis: 'primary Cederberg cultivation valleys (wild range extends <200 to >500 mm)'
      applicability:
        conditions:
          - 'winter rainfall distribution with cold wet winters and hot dry summers'
          - 'coarse, well-drained sandstone, quartzite, or shale-derived acidic sand'
      evidence:
        - source_id: sanbi_rooibos
          relation: supports
          locator: 'Description and Distribution description'
        - source_id: kraaij_2025
          relation: qualifies
          locator: 'Section 1 Introduction (rainfall gradient <200 to >500 mm and soil substrates)'
        - source_id: openuct_muofhe
          relation: supports
          locator: 'Repository thesis scope (Cederberg rhizosphere ecology)'
    - id: rooibos-polymorphic-ecotypes
      kind: descriptive
      statement: 'Wild Aspalathus linearis is partitioned into fire-resistant lignotuber resprouter ecotypes (Bush and Prostrate types) and fire-killed obligate reseeders (Erect and Salignus types), whereas commercial plantations rely primarily on a narrow genetic pool selected from wild Red Type reseeders.'
      evidence:
        - source_id: kraaij_2025
          relation: supports
          locator: 'Section 1 Introduction and Figure 1 (four wild ecotypes and fire-survival strategies)'
        - source_id: beckett_2026
          relation: supports
          locator: 'Section 1 Introduction (sprouters vs seeders and commercial Red Type origin)'
        - source_id: grin_rooibos
          relation: supports
          locator: 'Taxon record'
    - id: rooibos-cluster-roots-phosphorus-sensitivity
      kind: recommendation
      statement: 'Do not apply standard phosphorus fertilizers to rooibos seedbeds or vigorous fynbos soils because A. linearis relies on prolific shallow cluster roots in the top 0-30 cm above a >1 m taproot to mine scarce P and is susceptible to phosphate toxicity.'
      applicability:
        conditions:
          - 'native or unamended acidic sandy soils matching fynbos fertility'
          - '1-year-old established plants in Northern Cape drought field trials showed positive yield response only at very low 3.3-10 mg P/kg (peak survival-adjusted yield at 30 N : 10 P : 50 K mg/kg) while 30-60 mg P/kg reduced production'
      evidence:
        - source_id: sanbi_rooibos
          relation: supports
          locator: 'Grow section ("No fertilizing is required and the plants grow quite well in nutrient poor conditions")'
        - source_id: beckett_2026
          relation: supports
          locator: 'Section 1 Introduction (taproot >1 m and cluster roots in 0-30 cm layer)'
        - source_id: lambers_2006
          relation: supports
          locator: 'Abstract and P-acquisition traits (cluster root carboxylate mining in Cape soils)'
        - source_id: lambers_2013
          relation: supports
          locator: 'Abstract and Table 1 (phosphorus toxicity mechanisms in P-impoverished flora)'
        - source_id: vanheerden_2019
          relation: qualifies
          locator: 'English Abstract (P sensitivity in seedlings vs 3.3-10 mg P/kg response and 30-60 mg P/kg negative effect on 1-yr plants)'
    - id: rooibos-burkholderia-rhizobia-specificity
      kind: descriptive
      statement: 'As a Cape fynbos legume (tribe Crotalarieae), A. linearis depends on acid-tolerant beta-rhizobia such as Burkholderia tuberum rather than standard neutral-soil agricultural inoculants to form effective N2-fixing root nodules.'
      evidence:
        - source_id: lemaire_2016
          relation: supports
          locator: 'Abstract and Geographic distribution section (Aspalathus Crotalarieae host association with Burkholderia)'
        - source_id: kraaij_2025
          relation: supports
          locator: 'Section 1 Introduction (post-fire N2 fixation ecology)'
    - id: rooibos-pythium-damping-off-diagnostic
      kind: descriptive
      statement: 'Waterlogged nursery seedbeds predispose rooibos seedlings to 100% damping-off mortality caused primarily by Pythium irregulare (81% of surveyed nursery isolates), P. myriotylum, P. mamillatum, P. pyrilobum, and Phytophthora cinnamomi, whereas oat rotation and suppressive compost lower oomycete pressure.'
      evidence:
        - source_id: bahramisharif_2012
          relation: supports
          locator: 'English Abstract (19-nursery Pythium survey, virulence, compost and oat rotation)'
        - source_id: sanbi_rooibos
          relation: supports
          locator: 'Grow section ("prefer not to be too wet" and geometrid looper pests)'
    - id: rooibos-red-vs-green-aspalathin
      kind: descriptive
      statement: 'Enzymatic oxidation during traditional heaped red rooibos fermentation converts the unique dihydrochalcones aspalathin and nothofagin into flavones (orientin, isoorientin), oxidized flavanones, and brown polymers, cutting extractable total polyphenols sharply compared with unfermented green rooibos.'
      quantity:
        property: aqueous-extract-total-polyphenols-unfermented
        value: 18.883
        unit: g/100 g extract
        basis: 'HPLC-DAD comparison vs 7.731 g/100 g extract in fermented rooibos'
      evidence:
        - source_id: omoruyi_2023
          relation: supports
          locator: 'Results: Quantification of polyphenols using HPLC-DAD (18.883 vs 7.731 g/100 g)'
        - source_id: pmc13002457
          relation: supports
          locator: 'Introduction (caffeine-free, low-tannin status; aspalathin conversion during red cure vs green retention)'
---

# Rooibos (*Aspalathus linearis*)

<a id="rooibos-cederberg-acidic-sand-adaptation"></a>*Aspalathus linearis* (Burm. f.) R. Dahlgren is a South African endemic legume shrub (family Fabaceae, tribe Crotalarieae) native to the Cederberg Mountains and Suid Bokkeveld plateau of the Western and Northern Cape.[^grin_rooibos][^sanbi_rooibos][^beckett_2026] Bushes grow up to `2 m` tall with reddish young shoots, bright yellow spring-to-summer pea flowers, and needle-like leaves `15–60 mm` long and `~1 mm` thick.[^sanbi_rooibos] Thriving in winter-rainfall Mediterranean climates (`300–350 mm` typical annual rainfall in main cultivation valleys; `<200` to `>500 mm` across the wild gradient), rooibos demands deep, coarse, fast-draining acidic sandy soils derived from sandstone, quartzite, or shale and fails in waterlogged or poorly aerated substrates.[^sanbi_rooibos][^kraaij_2025][^openuct_muofhe]

<a id="rooibos-polymorphic-ecotypes"></a>Wild populations separate functionally into fire-adapted lignotuber resprouters (*Bush* and *Prostrate* types, plus regional *Southern/Northern/Grey/Nieuwoudtville* sprouters) and fire-sensitive obligate reseeders (*Erect* and *Salignus* types).[^kraaij_2025][^beckett_2026] Modern commercial fields descend predominantly from a narrow genetic pool selected out of wild *Red Type* obligate reseeders, which produce upright multi-branched crowns suited to annual shearing but lack the multi-decade resprouting persistence of wild lignotuber forms.[^beckett_2026][^kraaij_2025]

<a id="rooibos-cluster-roots-phosphorus-sensitivity"></a>Rooibos exhibits extreme root specialization for oligotrophic sandstone sands: seedlings quickly push a thin taproot past `1 m` depth while forming dense seasonal **cluster roots** (proteoid-like rootlets) in the upper `0–30 cm` horizon.[^beckett_2026][^lambers_2006] These cluster roots release carboxylates and phosphatases to mine tightly bound inorganic phosphorus.[^lambers_2006] Because cluster-root flora from ancient P-impoverished landscapes cannot easily downregulate phosphate uptake, standard phosphate fertilizers risk causing **phosphate toxicity** and seedling death.[^lambers_2013][^vanheerden_2019] Traditional production adds no fertilizer at all.[^sanbi_rooibos] In one drought-year Northern Cape field trial on established 1-year-old shrubs, very low `3.3–10 mg P/kg` (`30 N : 10 P : 50 K mg/kg`) boosted survival-adjusted yield over unfertilized controls, whereas higher `30–60 mg P/kg` depressed production — confirming that even where soil P is deficient for 1-year-old bushes, moderate-to-high phosphate rates remain harmful and seedlings should never receive soluble P fertilizer.[^vanheerden_2019]

<a id="rooibos-burkholderia-rhizobia-specificity"></a><a id="rooibos-pythium-damping-off-diagnostic"></a>Outside native Cape fynbos soils, establishment commonly stumbles on two microbial fronts: missing acid-tolerant fynbos **Burkholderia** rhizobia (*B. tuberum* symbiovars required by tribe Crotalarieae)[^lemaire_2016] and aggressive nursery oomycete damping-off.[^bahramisharif_2012] Surveys of 19 South African rooibos nurseries identified *Pythium irregulare* (`81%` of nursery isolates), *P. myriotylum*, *P. mamillatum*, *P. pyrilobum*, and *Phytophthora cinnamomi* causing up to `100%` seedling damping-off, particularly when seedbeds remain wet; rotating nursery beds with oats (far less susceptible than lupin or rooibos) and amending with mature disease-suppressive compost reduces inoculum pressure.[^bahramisharif_2012][^sanbi_rooibos] Above ground, geometrid caterpillars ("loopers" / *landmeter wurmpies*) are the signature foliage-chewing pest.[^sanbi_rooibos]

<a id="rooibos-red-vs-green-aspalathin"></a>Freshly cut rooibos shoots are naturally **caffeine-free** and low in tannins (`~3.2–4.4%` in dry leaf literature), yielding two chemically distinct teas depending on postharvest cure.[^pmc13002457][^sanbi_rooibos] Traditional **red rooibos** bruises, wets, and sweats fine-cut shoots in aerated heaps so endogenous enzymatic oxidation converts rare C-glucosyl dihydrochalcones (**aspalathin** and **nothofagin**) into flavones (`orientin`, `isoorientin`), oxidized flavanones, and brick-red polymers with sweet, caramel-woody aroma.[^sanbi_rooibos][^omoruyi_2023][^pmc13002457] Skipping the wetting and sweating phase via rapid drying produces **green (unfermented) rooibos**, preserving native dihydrochalcones and substantially higher total soluble polyphenols (`18.883 g/100 g` aqueous extract vs `7.731 g/100 g` in fermented extract by HPLC-DAD).[^omoruyi_2023][^pmc13002457]

## Core Workflows

- [Establish and plant rooibos seedlings from scarified seed](../procedures/establish-rooibos.md)
- [Harvest shoots and cure fermented red vs unfermented green rooibos](../procedures/harvest-rooibos.md)
- [Primary research dossier and source notes](../sources/rooibos-research.md)

## Quick Reference

| Topic | Operational Summary |
| --- | --- |
| **Material** | *Aspalathus linearis* (Cederberg Red Type commercial seeders; wild Bush/Prostrate resprouters and Erect/Salignus reseeders); needle leaves `15–60 mm`, yellow flowers, hard 1–2 seeded pods.[^grin_rooibos][^sanbi_rooibos][^kraaij_2025] |
| **Site, Soil & pH** | Deep, coarse, acidic, nutrient-poor sandstone/quartzite/shale sand; full sun; winter rainfall (`300–350 mm` typical valleys, `<200` to `>500 mm` gradient); zero waterlogging tolerance; requires fynbos *Burkholderia* symbionts (`N2` fixation).[^sanbi_rooibos][^kraaij_2025][^lemaire_2016] |
| **Planting & Spacing** | Scarify hard seeds -> sow in autumn (`Feb–Mar`) seedbeds -> transplant `10–30 cm` seedlings after `4–6 months` (`Jun–Aug`) with `30 cm` root blocks at `8,000–10,000 plants/ha`.[^sanbi_rooibos][^beckett_2026] |
| **Care & Fertility** | Rainfed once established; **no phosphate fertilizer** on seedbeds (avoid >`10 mg P/kg`; `30–60 mg P/kg` depresses yield in 1-yr trials); top/crop bushes at `1 year` to encourage branching; `3–5 year` productive stand life after year-2 first harvest.[^sanbi_rooibos][^vanheerden_2019][^beckett_2026] |
| **Diagnostics / Investigate** | **Nursery collapse:** wet seedbed *Pythium irregulare* / *Phytophthora cinnamomi* damping-off (rotate with oats; check drainage). **Pale stunted growth outside fynbos:** un-nodulated roots (missing *Burkholderia*) or excess P toxicity chlorosis. **Defoliated shoots:** geometrid looper larvae (*landmeter wurmpies*).[^bahramisharif_2012][^lemaire_2016][^sanbi_rooibos][^lambers_2013] |
| **Harvest & Postharvest** | First harvest `Feb–Mar` year 2 (`12–18 mo`), then annually `Dec–Apr` (leave `>=2 cm` above old cuts, `<70%` crown volume). **Red:** fine-cut -> bruise -> wet -> sweat in heaps -> sun-dry. **Green:** rapid-dry unbruised/unheaped (`18.883` vs `7.731 g/100 g` extract polyphenols).[^sanbi_rooibos][^beckett_2026][^kraaij_2025][^omoruyi_2023] |
| **Safety & Use** | Naturally **caffeine-free**, low tannin herbal tisane; no major hepatotoxic alkaloids in aqueous tea (standard infusion e.g. `90 °C, 10 min`), though concentrated pharmacological extracts differ from culinary tea.[^sanbi_rooibos][^pmc13002457] |
| **Sources & Gaps** | Strong primary ecology, P-physiology, nursery *Pythium*, and HPLC phenolic data. Verified open gaps: exact Cederberg soil pH bounds (`~4.5–5.5` cited in secondary literature only), hot-water vs sandpaper vs acid scarification % curves, commercial heap sweating temperature/duration/moisture `<10%` targets, and *Diaporthe* dieback field diagnostics.[^openuct_muofhe][^vanheerden_2019] |

[^grin_rooibos]: USDA-ARS GRIN-Global taxonomy record `id=310979` (*Aspalathus linearis* (Burm. f.) R. Dahlgren).
[^sanbi_rooibos]: SANBI PlantZAfrica profile for *Aspalathus linearis* (Marcini Govender, June 2007).
[^kraaij_2025]: Kraaij & Pretorius (2025), *Ecology and Evolution*, PMC12325480.
[^beckett_2026]: Beckett & Hesse (2026), *Plants*, PMC13259414.
[^vanheerden_2019]: Van Heerden (2019), Stellenbosch University MScAgric thesis (Nieuwoudtville fertilizer trial), SUNScholar `10019.1/105771`.
[^lambers_2006]: Lambers et al. (2006), *Annals of Botany*, PMC2806175.
[^lambers_2013]: Lambers et al. (2013), *American Journal of Botany*, PMC4732436.
[^bahramisharif_2012]: Bahramisharif (2012), Stellenbosch University thesis (*Pythium* nursery damping-off), SUNScholar `10019.1/20406`.
[^lemaire_2016]: Lemaire et al. (2016), *Applied and Environmental Microbiology*, PMC4988186.
[^omoruyi_2023]: Omoruyi & Volschenk (2023), *Applied and Environmental Microbiology*, PMC10269529.
[^pmc13002457]: Rooibos aqueous polyphenol optimization & UHPLC-QTOF-MS profiling study (2026), PMC13002457.
[^openuct_muofhe]: Muofhe (1997), University of Cape Town thesis record on Cederberg N2 fixation and rhizosphere ecology, `11427/19646`.
