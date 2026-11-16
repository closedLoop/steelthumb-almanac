---
type: Crop
title: 'Sugarcane'
description: 'Warm-season perennial tropical grass (Saccharum officinarum and interspecific Saccharum hybrids) grown from nodal stalk cuttings for fresh juice, syrup, and jaggery/cane sugar.'
status: draft
sources:
  - id: grin_saccharum
    title: 'USDA-ARS GRIN-Global: Saccharum officinarum L.'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=32617'
  - id: uf_gardening_sugarcane
    title: 'UF/IFAS Gardening Solutions: Sugarcane'
    resource: 'https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/sugarcane/'
  - id: lsu_pub2859
    title: 'LSU AgCenter Pub. 2859: Sugarcane Production Handbook'
    resource: 'https://www.lsuagcenter.com/~/media/system/9/b/7/f/9b7fa6b6eb4be243e989eec3ff004b8f/pub2859sugarcaneproduction514final.pdf'
  - id: lsu_billet_planting
    title: 'LSU AgCenter: Considerations for Billet Planting Sugarcane in Louisiana'
    resource: 'https://www.lsuagcenter.com/portals/communications/publications/agmag/Archive/2003/Spring/Considerations-For-Billet-Planting-Sugarcane-In-Louisiana'
  - id: lsu_disease_control
    title: 'LSU AgCenter: Controlling Sugarcane Disease (RSD, Hot-Water Treatment, Tissue Culture)'
    resource: 'https://www.lsuagcenter.com/topics/crops/sugarcane/diseases/controlling-disease'
  - id: lsu_disease_guide
    title: 'LSU AgCenter: Sugarcane Plant Disease Management Guide'
    resource: 'https://www.lsuagcenter.com/portals/our_offices/research_stations/sugarcane/features/diseases/plant-disease-management-guide/field-crops-sugarcane'
  - id: lsu_brix_gravois
    title: 'LSU AgCenter Pub. 2888: Estimating Brix Values to Improve Sugarcane Quality'
    resource: 'https://www.lsuagcenter.com/articles/connected/estimating-brix-values-to-improve-sugarcane-quality'
  - id: tamu_disease
    title: 'Texas A&M Plant Disease Handbook: Sugarcane'
    resource: 'https://plantdiseasehandbook.tamu.edu/food-crops/field-crops/sugarcane/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  category: aquatic-and-specialty
  taxon: 'Saccharum officinarum L. and interspecific Saccharum hybrids'
  claims:
    - id: sugarcane-taxonomy
      kind: descriptive
      statement: 'Cultivated sugarcane encompasses noble canes (Saccharum officinarum L., Poaceae) and vigorous commercial interspecific Saccharum hybrids propagated vegetatively from nodal stem cuttings.'
      applicability:
        conditions: 'Global tropical and humid-subtropical sucrose and chewing-cane production.'
      evidence:
        - source_id: grin_saccharum
          relation: supports
          locator: 'Taxon record 32617 (Saccharum officinarum L., Poaceae)'
        - source_id: lsu_pub2859
          relation: supports
          locator: 'Botany and cultivar background'
    - id: sugarcane-soil-ph-sun
      kind: recommendation
      statement: 'Grow sugarcane in full sun across sandy to fertile well-drained loamy soils, applying lime when soil pH drops below 5.5 and targeting slightly acidic to near-neutral pH (~6.0-6.5 in sandy garden soils).'
      quantity:
        property: soil_ph
        unit: pH
        min: 6.0
        max: 6.5
        basis: 'UF/IFAS home-garden optimum on sandy Florida soils'
      applicability:
        conditions: 'Warm frost-free growing seasons on raised or well-drained rows where winter standing water is avoided.'
      evidence:
        - source_id: uf_gardening_sugarcane
          relation: supports
          locator: 'Site selection, soil types, and lime threshold below pH 5.5'
        - source_id: lsu_pub2859
          relation: supports
          locator: 'Drainage and raised row bed elevation requirements'
    - id: sugarcane-row-spacing-and-seed-rate
      kind: recommendation
      statement: 'Space rows 1.2-3.0 m (4-10 ft) apart in gardens depending on stool vigor and cultivation access, placing whole-stalk cuttings (5-6 buds in home beds) or 51-61 cm (20-24 in) 3-4 bud billets end-to-end.'
      quantity:
        property: row_spacing
        unit: m
        min: 1.22
        max: 3.05
        basis: 'UF/IFAS home-garden 4-10 ft range; commercial Louisiana rows commonly ~1.8 m (6 ft)'
      applicability:
        conditions: 'Vegetative furrow establishment on well-drained rows.'
      evidence:
        - source_id: uf_gardening_sugarcane
          relation: supports
          locator: 'Planting distance 4 to 10 feet apart and 5-6 bud cane pieces'
        - source_id: lsu_billet_planting
          relation: supports
          locator: '20-24 inch billets bearing 3-4 lateral buds'
    - id: sugarcane-soil-cover-tension
      kind: recommendation
      statement: 'Keep soil cover shallow (<=7.5 cm / 3 in) on finer mineral soils, low-vigor cultivars, or billet seedcane to avoid emergence rot and poor stands, while sandy Florida furrows use 10-15 cm (4-6 in) and Louisiana heat-treated cane uses 5 cm (2 in) initially plus 5 cm (2 in) before freezes.'
      quantity:
        property: planting_depth_mineral_soil
        unit: cm
        min: 5.0
        max: 10.0
        basis: '2-4 in on mineral/heavier soils vs 4-6 in on loose sand'
      applicability:
        conditions: 'Soil texture and seedpiece treatment dictate cover depth; excess wet soil over damaged billets worsens rot.'
      evidence:
        - source_id: uf_gardening_sugarcane
          relation: supports
          locator: '6-inch furrow covered with 4-6 inches of sandy soil'
        - source_id: lsu_pub2859
          relation: qualifies
          locator: '3-4 in standard cover; <=3 in low-vigor; 2 in HWT + 2 in pre-freeze'
        - source_id: lsu_billet_planting
          relation: supports
          locator: '<=3 in cover on billets to limit rot and stand failure'
    - id: sugarcane-hot-water-treatment
      kind: recommendation
      statement: 'Treat healthy seedcane stalks in circulating hot water at 50 C (122 F) for 2 hours against ratoon stunting disease (Leifsonia xyli subsp. xyli), pairing treatment with tissue-culture clean stock and knife sanitation because heat does not reliably cure leaf scald (Xanthomonas albilineans).'
      quantity:
        property: hot_water_treatment_temperature
        unit: C
        value: 50
        basis: '2-hour immersion for ratoon stunting disease suppression'
      applicability:
        conditions: 'Seedcane propagation nurseries and vegetative stock renewal.'
      evidence:
        - source_id: lsu_disease_control
          relation: supports
          locator: '50 C / 122 F 2-hour hot-water protocol and leaf scald caveat'
        - source_id: lsu_disease_guide
          relation: supports
          locator: 'Integrated RSD, mosaic, and leaf scald management'
    - id: sugarcane-rsd-diagnostics
      kind: descriptive
      statement: 'Diagnose suspected ratoon stunting disease by slicing mature lower stalks lengthwise at the basal nodes to inspect for salmon- to orange-red vascular bundle discoloration, distinguishing internal bacterial clogging from viral mosaic mottling, leaf scald white pencil lines, or cold banded chlorosis.'
      applicability:
        conditions: 'Field triage of stunted, poorly ratooning stools.'
      evidence:
        - source_id: tamu_disease
          relation: supports
          locator: 'Internal nodal vascular symptoms and foliar disease differentiation'
        - source_id: lsu_disease_guide
          relation: supports
          locator: 'Diagnostic field symptoms of RSD, leaf scald, and mosaic'
    - id: sugarcane-midseason-nitrogen-cutoff
      kind: recommendation
      statement: 'Cease nitrogen fertilization by mid-summer (around mid-July in humid-subtropical Northern Hemisphere gardens) so stalks halt soft vegetative growth and partition photosynthate into stem sucrose.'
      applicability:
        conditions: 'Warm temperate and subtropical perennial gardens ahead of autumn ripening.'
      evidence:
        - source_id: uf_gardening_sugarcane
          relation: supports
          locator: 'Fertilization timing and mid-July cutoff guidance'
    - id: sugarcane-basal-brix-and-frost-harvest
      kind: recommendation
      statement: 'Track stalk ripening upward from the bottom internodes using leaf senescence and punch-sampled hand-refractometer Brix readings, harvesting mature stalks before severe freezes invert sucrose and degrade juice within 2-4 weeks of 25 F (-4 C) freeze events.'
      quantity:
        property: freeze_inversion_threshold
        unit: F
        value: 25
        basis: '6-10 hours at or below 25 F triggers cultivar-dependent post-freeze souring'
      applicability:
        conditions: 'Autumn ripening in frost-prone subtropical or warm-temperate zones.'
      evidence:
        - source_id: lsu_brix_gravois
          relation: supports
          locator: 'Basal-to-top Brix accumulation and handheld refractometer sampling'
        - source_id: lsu_pub2859
          relation: supports
          locator: 'Post-freeze deterioration timelines after <=25 F for 6-10 hours'
        - source_id: uf_gardening_sugarcane
          relation: supports
          locator: 'Harvesting mature lower stalks before frost and stool protection'
---

# Sugarcane

<a id="sugarcane-taxonomy"></a>Cultivated **sugarcane** centers on noble cane (*Saccharum officinarum* L., family Poaceae) and modern commercial *Saccharum* interspecific hybrids bred for vigorous sucrose accumulation, cold recovery, and disease resistance[^grin_saccharum][^lsu_pub2859]. Because sugarcane is a clonal perennial tall grass that rarely breeds true from seed in cultivation, growers propagate and maintain fields exclusively from axillary buds on mature stalk nodes (*setts* or *billets*)[^uf_gardening_sugarcane][^lsu_billet_planting].

See linked procedures for [Establishing Sugarcane from Nodal Setts and Clean Seedcane](../procedures/establish-sugarcane.md) and [Harvesting, Brix Testing, and Freeze Management of Sugarcane](../procedures/harvest-sugarcane.md), plus the source evaluation in [Sugarcane Research Notes](../sources/sugarcane-research.md).

## Quick Reference

| Topic | Operational Guidance | Key Constraints / Evidence |
| --- | --- | --- |
| **Material** | *Saccharum officinarum* (chewing/heritage noble canes) and interspecific *Saccharum* hybrids[^grin_saccharum][^lsu_pub2859] | Clonal vegetative propagation; source certified tissue-culture or inspected clean seedcane[^lsu_disease_control] |
| **Site / Soil / pH** | Full sun; well-drained sand to fertile loam; lime below pH 5.5, optimum pH 6.0-6.5 in sandy gardens[^uf_gardening_sugarcane] | Avoid standing winter water; keep furrow planting floor 7.5-10 cm (3-4 in) above water furrows[^lsu_pub2859] |
| **Planting / Spacing** | Rows 1.2-3.0 m (4-10 ft); lay 5-6 bud stalk pieces or 51-61 cm (20-24 in) 3-4 bud billets horizontally[^uf_gardening_sugarcane][^lsu_billet_planting] | Sand furrows take 10-15 cm (4-6 in) soil cover; heavier mineral soils/billets take <=7.5 cm (3 in)[^uf_gardening_sugarcane][^lsu_pub2859][^lsu_billet_planting] |
| **Care / Sanitation** | Moderate spring/early-summer moisture and N, stopping N by mid-July; sanitize cutting tools between stools[^uf_gardening_sugarcane][^lsu_disease_control] | 50 C (122 F) x 2 h hot-water treatment suppresses RSD (*Leifsonia xyli* subsp. *xyli*)[^lsu_disease_control] |
| **Diagnostics** | Slice lower stalk nodes lengthwise: orange/salmon vascular pinpoints indicate RSD; compare against foliar white pencil lines (leaf scald) or mottling (mosaic)[^tamu_disease][^lsu_disease_guide] | Cold stress at emergence creates horizontal white bands (banded chlorosis) rather than systemic pathogen streak[^tamu_disease] |
| **Harvest & Storage** | Ripening progresses bottom-up as lower leaves dry; test mid/upper internode Brix via punch + refractometer[^lsu_brix_gravois] | Cut before <=25 F (-4 C) freezes; frozen cane ferments and loses millable sucrose in ~2-4 weeks[^lsu_pub2859][^uf_gardening_sugarcane] |
| **Safety / Lookalikes** | Clean raw cane stalks free of sour fermentation; watch serrated leaf-sheath silica hairs during cutting; never confuse ornamental *Erianthus*/*Miscanthus* with edible cane | Post-freeze or red-rot souring spoils juice flavor and pH rapidly |
| **Sources / Gaps** | Grounded in USDA-ARS GRIN, UF/IFAS, LSU AgCenter Pubs. 2859 & 2888, and TAMU[^grin_saccharum][^uf_gardening_sugarcane][^lsu_pub2859][^lsu_brix_gravois][^tamu_disease] | Limited quantitative data for short-season temperate container/high-tunnel chewing cane |

## Botanical and Agronomic Profile

<a id="sugarcane-soil-ph-sun"></a>Sugarcane thrives in full solar exposure with warm summer temperatures, regular moisture during active stalk elongation, and deep drainage that protects dormant winter buds from anaerobic rot[^uf_gardening_sugarcane][^lsu_pub2859]. In sandy Florida gardens, UF/IFAS recommends liming acidic ground below pH 5.5 and targeting roughly pH 6.0-6.5, whereas heavy Louisiana alluvial soils require raised rows whose planting bed rests 7.5-10 cm (3-4 in) above the water furrow[^uf_gardening_sugarcane][^lsu_pub2859].

<a id="sugarcane-row-spacing-and-seed-rate"></a><a id="sugarcane-soil-cover-tension"></a>Gardeners typically space rows 1.2-3.0 m (4-10 ft) apart for vigorous multi-stalk stools[^uf_gardening_sugarcane]. Where whole stalks with 5-6 intact buds are laid horizontally in loose sandy soil, a 10-15 cm (4-6 in) cover in a 15 cm (6 in) furrow protects seedpieces from drying[^uf_gardening_sugarcane]. By contrast, LSU AgCenter trials show a clear regional tension on heavier silt/clay loams and chopped 51-61 cm (20-24 in) 3-4 bud billets: soil cover must stay shallow (<=7.5 cm / 3 in for billets and low-vigor varieties, or 7.5-10 cm / 3-4 in for standard whole-stalk cane) because cut billet ends admit soilborne rot fungi under cool, wet conditions[^lsu_pub2859][^lsu_billet_planting]. When using hot-water-treated seedcane in Louisiana, apply only 5 cm (2 in) of soil initially to speed stand emergence, then add 5 cm (2 in) of cover before winter freezes[^lsu_pub2859].

<a id="sugarcane-midseason-nitrogen-cutoff"></a>Timing nutrition is essential for sweetener concentration rather than watery biomass. Stopping nitrogen applications by mid-summer (around mid-July in subtropical Northern Hemisphere plantings) encourages stalk maturity and sucrose storage as photoperiod shortens[^uf_gardening_sugarcane].

## Sanitation, Disease Control, and Field Diagnostics

<a id="sugarcane-hot-water-treatment"></a>Because sugarcane passes systemic bacteria and viruses directly through vegetative cuttings, clean propagation stock and tool hygiene govern multi-year ratoon vigor[^lsu_disease_control]. Submerging healthy seedcane stalks in circulating hot water at 50 C (122 F) for 2 hours controls **ratoon stunting disease** (RSD, caused by *Leifsonia xyli* subsp. *xyli*), yet LSU pathologists stress two crucial boundaries: first, heat-treated cane can emerge weakly and suffer cold-wet mortality unless planted cleanly and shallow; second, hot-water treatment does **not** reliably eliminate **leaf scald** (*Xanthomonas albilineans*), so foundation propagation relies on meristem-derived tissue-culture seedcane alongside strict knife sterilization[^lsu_disease_control][^lsu_disease_guide].

<a id="sugarcane-rsd-diagnostics"></a>When stools decline prematurely or produce thin, short internodes across successive ratoons, slice mature basal stalks lengthwise cleanly through the node. Salmon-pink to orange-red vascular bundle dots concentrated inside the nodal plate point strongly to RSD rather than external leaf pathogens[^tamu_disease]. Distinguish systemic internal diseases visually before roguing: leaf scald produces sharp white "pencil-line" stripes paralleling leaf veins often followed by sudden wilt; sugarcane mosaic virus causes irregular yellowish-green mottling in young whorl leaves; and *cold banded chlorosis* causes horizontal white-yellow bands across leaves that emerged through cool air or soil—growing out cleanly in warmer weather without infecting new stalks[^tamu_disease][^lsu_disease_guide].

## Harvest, Brix Ripening, and Frost Boundaries

<a id="sugarcane-basal-brix-and-frost-harvest"></a>Sugarcane ripens physiologically from the base of the stalk upward: lower leaves dry and senesce as lower internodes reach high sucrose concentration while upper internodes continue elongating[^lsu_brix_gravois][^uf_gardening_sugarcane]. Rather than relying purely on calendar date, LSU's Brix estimation protocol uses a field punch and handheld refractometer across middle and upper internodes to gauge how far maturity has climbed up the stalk[^lsu_brix_gravois].

Before frost arrives, cut mature stalks near ground level, leaving crowns clean if winter survival is feasible (covered under mulch or loose soil in marginal freeze zones) or storing uncut seedcane banked under frost-free cover for spring planting[^uf_gardening_sugarcane][^lsu_pub2859]. Exposure to 25 F (-4 C) or colder for 6-10 hours ruptures parenchyma cells and initiates bacterial inversion of sucrose into dextrans and organic acids; depending on cultivar tolerance, juice quality deteriorates beyond usable processing within roughly 2 to 4 weeks after freeze damage[^lsu_pub2859].

## References

[^grin_saccharum]: [USDA-ARS GRIN-Global Taxonomy Detail: Saccharum officinarum L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=32617)
[^uf_gardening_sugarcane]: [UF/IFAS Gardening Solutions: Sugarcane](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/sugarcane/)
[^lsu_pub2859]: [LSU AgCenter Pub. 2859: Sugarcane Production Handbook](https://www.lsuagcenter.com/~/media/system/9/b/7/f/9b7fa6b6eb4be243e989eec3ff004b8f/pub2859sugarcaneproduction514final.pdf)
[^lsu_billet_planting]: [LSU AgCenter: Considerations for Billet Planting Sugarcane in Louisiana](https://www.lsuagcenter.com/portals/communications/publications/agmag/Archive/2003/Spring/Considerations-For-Billet-Planting-Sugarcane-In-Louisiana)
[^lsu_disease_control]: [LSU AgCenter: Controlling Sugarcane Disease](https://www.lsuagcenter.com/topics/crops/sugarcane/diseases/controlling-disease)
[^lsu_disease_guide]: [LSU AgCenter: Sugarcane Plant Disease Management Guide](https://www.lsuagcenter.com/portals/our_offices/research_stations/sugarcane/features/diseases/plant-disease-management-guide/field-crops-sugarcane)
[^lsu_brix_gravois]: [LSU AgCenter Pub. 2888: Estimating Brix Values to Improve Sugarcane Quality](https://www.lsuagcenter.com/articles/connected/estimating-brix-values-to-improve-sugarcane-quality)
[^tamu_disease]: [Texas A&M AgriLife Extension Plant Disease Handbook: Sugarcane](https://plantdiseasehandbook.tamu.edu/food-crops/field-crops/sugarcane/)
