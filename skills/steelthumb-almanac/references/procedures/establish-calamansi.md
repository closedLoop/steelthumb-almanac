---
type: Procedure
title: 'Establish and Care for Calamansi (Citrus × microcarpa)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/calamansi.md
  claims:
    - id: establish-calamansi-propagules
      kind: recommendation
      statement: >-
        Source certified clean plants from accredited nurseries (e.g., USDA-screened indoor
        houses or Philippine BPI-certified budded stock on calamansi seedlings for field groves;
        mist-rooted stem cuttings for rapid 2-year compact pot fruiting) and avoid interstate
        houseplant movement across HLB/ACP quarantine borders.
      evidence:
        - source_id: da_ati_calamansi
          relation: supports
        - source_id: morton_calamondin
          relation: supports
        - source_id: cct_protect
          relation: supports
        - source_id: cdfa_acp
          relation: supports
    - id: establish-calamansi-field-spacing-feeding
      kind: recommendation
      statement: >-
        Plant field calamansi at the onset of the rainy season in drained, non-waterlogged
        40 × 40 cm holes mixed with compost spaced 5 m apart, scaling balanced N-K nutrition from
        50–100 g every 4 months in year 1 up to 2–3 kg three times yearly at years 8–10 (or half
        standard citrus N rate in Georgia margin zones with no N after July).
      quantity:
        property: standard field orchard spacing
        value: 5.0
        unit: m
      evidence:
        - source_id: da_ati_calamansi
          relation: supports
        - source_id: morton_calamondin
          relation: supports
        - source_id: uga_b804
          relation: qualifies
        - source_id: clemson_1364
          relation: qualifies
    - id: establish-calamansi-container-moisture-light
      kind: recommendation
      statement: >-
        Grow container calamansi in coarse pine-bark or 1:1:1 gritty media (2–3 gal up to 15 gal
        every 3–5 yr), keep moisture even without waterlogging to prevent mesophyll collapse, give
        6–12 h bright direct sun or LED light, shelter below -2.2 °C (28 °F), and hold indoor
        greenhouses around >=13 °C (55 °F) or 13–24 °C living rooms.
      quantity:
        property: RHS greenhouse winter minimum temperature
        value: 13
        unit: °C
      evidence:
        - source_id: morton_calamondin
          relation: supports
        - source_id: msstate_container
          relation: supports
        - source_id: umd_citrus
          relation: supports
        - source_id: umn_citrus
          relation: supports
        - source_id: rhs_citrus
          relation: supports
sources:
  - id: da_ati_calamansi
    resource: https://ati2.da.gov.ph/ati-4b/content/sites/default/files/2022-12/calamansi_final.pdf
  - id: morton_calamondin
    resource: https://hort.purdue.edu/newcrop/morton/calamondin.html
  - id: nparks_calamansi
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/3/3351
  - id: uga_b804
    resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
  - id: clemson_1364
    resource: https://hgic.clemson.edu/factsheet/in-ground-citrus-production/
  - id: msstate_container
    resource: https://extension.msstate.edu/publications/growing-citrus-containers-mississippi
  - id: umd_citrus
    resource: https://extension.umd.edu/resource/growing-dwarf-citrus
  - id: umn_citrus
    resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-citrus-indoors
  - id: rhs_citrus
    resource: https://www.rhs.org.uk/fruit/citrus/grow-your-own
  - id: uc_phyt_root
    resource: https://ipm.ucanr.edu/agriculture/citrus/phytophthora-root-rot/
  - id: cct_protect
    resource: https://californiacitrusthreat.org/protect-your-citrus/
  - id: cdfa_acp
    resource: https://www.cdfa.ca.gov/citrus/pests_diseases/acp/regulation.html
---

# Establish and Care for Calamansi (*Citrus × microcarpa*)

This procedure applies to [Calamansi](../crops/calamansi.md) (*Citrus × microcarpa* / calamondin) planted in humid tropical orchards, warm coastal beds, or fruiting containers.

## 1. Quarantine-Safe Propagules & Propagation Strategy

<a id="establish-calamansi-propagules"></a>
1. **Buy screened stock or use the right vegetative method**: Acquire nursery plants only from accredited screened suppliers (such as Philippine Bureau of Plant Industry certified stock or USDA indoor-screened nurseries) and never ship uncertified cuttings or potted plants across ACP/HLB quarantine lines[^da_ati_calamansi][^cct_protect][^cdfa_acp].
   - *Container / ornamental production*: Root semi-hardwood stem cuttings (or even leaf cuttings) under mist; cuttings often bloom while rooting, reach `45–60 cm` (`18–24 in`) within `10.5 months`, and yield abundant self-fertile fruit by `2 years`[^morton_calamondin][^umn_citrus].
   - *Tropical field groves*: Bud onto calamondin seedlings grown from polyembryonic seed (`3–5 embryos` each) rather than planting random seedlings or shallow cutting roots when strong storm taproots are needed[^morton_calamondin][^da_ati_calamansi].

## 2. Field Establishment, Spacing & Progressive Fertility

<a id="establish-calamansi-field-spacing-feeding"></a>
1. **Plant rainy-season holes with zero standing water**: Choose elevated, aerated sandy/loamy sites rather than waterlogged ground susceptible to *Phytophthora* root rot[^da_ati_calamansi][^uc_phyt_root]. Dig holes at least `40 × 40 cm` mixed with compost, set the structural root flare level/slightly high, water daily during initial establishment, mulch with dry leaves, and space orchard trees `5 m` apart (`8–15 ft` or `6–10 ft` compact yard spacings in temperate US zones)[^da_ati_calamansi][^clemson_1364][^uga_b804].
2. **Scale nutrition by tree age and climate**:
   - *Year-round tropical schedules*: DA-ATI guides apply `50–100 g` ammonium sulfate or urea 1 month post-planting and every `4 months`, rising to `200–300 g` per `4 months` in year 2, `500 g` complete fertilizer (ammophos + potash) at bearing year 4, and `2–3 kg` three times yearly by years `8–10` (pre-flower onset, 2 months post-flower, and post-harvest), matching Morton's `1:1 N:K` rainy-season schedule[^da_ati_calamansi][^morton_calamondin].
   - *Frost-marginal belts*: Apply `<=50%` of standard sweet-citrus nitrogen and halt all outdoor N between August 1 and mid-February so dormant wood hardens before frost[^uga_b804][^clemson_1364].

## 3. Container Media, Moisture Balance & Overwintering

<a id="establish-calamansi-container-moisture-light"></a>
1. **Accommodate the deep taproot cleanly**: Step potted calamansi gradually from `2–3 gal` toward `15 gal` or deep wood planters every `3–5 yr` using `4–5 pine bark : 1 sand` or `1:1:1` peat/perlite/potting soil, root-pruning outer circling roots by `2.5–5 cm` at repots[^morton_calamondin][^msstate_container][^umd_citrus][^umn_citrus].
2. **Guard against mesophyll leaf collapse**: Moisture supply governs fruit size and yield; erratic drought plus dry heating winds causes sunken **mesophyll leaf collapse** and leaf/fruit shedding[^morton_calamondin]. Probe `2.5–5 cm` (`1–2 in`) deep before watering, drench thoroughly, drain saucers immediately, and maintain `~50%` RH indoors[^msstate_container][^umd_citrus].
3. **Provide bright light and match winter heat to goals**: While hardened field trees endure `-7.8 to -5.6 °C` (`18–22 °F`), bring containers inside below `-2.2 °C` (`28 °F`) and maintain `>=13 °C` (`55 °F`) in decorative winter greenhouses or `18–24 °C` days / `13–18 °C` nights indoors under `6–12 h` direct sun or LED lights, shading for 2 weeks before returning outside[^msstate_container][^uga_b804][^rhs_citrus][^umd_citrus].

[^da_ati_calamansi]: Philippine DA-ATI Region 4B, *Calamansi* Production and Processing Guide, https://ati2.da.gov.ph/ati-4b/content/sites/default/files/2022-12/calamansi_final.pdf
[^morton_calamondin]: Morton, J.F. (1987), *Calamondin*, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/calamondin.html
[^nparks_calamansi]: NParks Flora & Fauna Web, *Citrus × microcarpa*, https://www.nparks.gov.sg/florafaunaweb/flora/3/3/3351
[^uga_b804]: UGA Extension Bulletin 804, *Citrus Fruit for Southern and Coastal Georgia*, https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
[^clemson_1364]: Clemson HGIC 1364, *In-Ground Citrus Production*, https://hgic.clemson.edu/factsheet/in-ground-citrus-production/
[^msstate_container]: MSU Extension P2542, *Growing Citrus in Containers in Mississippi*, https://extension.msstate.edu/publications/growing-citrus-containers-mississippi
[^umd_citrus]: UMD Extension, *Growing Dwarf Citrus*, https://extension.umd.edu/resource/growing-dwarf-citrus
[^umn_citrus]: UMN Extension, *Growing Citrus Indoors*, https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-citrus-indoors
[^rhs_citrus]: RHS, *Citrus: grow your own*, https://www.rhs.org.uk/fruit/citrus/grow-your-own
[^uc_phyt_root]: UC IPM, *Citrus: Phytophthora Root Rot*, https://ipm.ucanr.edu/agriculture/citrus/phytophthora-root-rot/
[^cct_protect]: California Citrus Threat, *Protect Your Citrus*, https://californiacitrusthreat.org/protect-your-citrus/
[^cdfa_acp]: CDFA, *Asian Citrus Psyllid Regional Quarantine Zones*, https://www.cdfa.ca.gov/citrus/pests_diseases/acp/regulation.html
