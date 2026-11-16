---
type: Procedure
title: Propagate and Establish Pepino Cuttings
status: draft
sources:
  - id: ucanr_slo_pepino
    title: 'UC ANR Master Gardeners San Luis Obispo: Pepino Dulce'
    resource: https://ucanr.edu/blog/uc-master-gardeners-diggin-it-slo/article/pepino-dulce
  - id: nparks_pepino
    title: 'NParks Singapore Flora & Fauna Web: Solanum muricatum'
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/4/7/4736
  - id: pfaf_pepino
    title: 'Plants For A Future (PFAF): Solanum muricatum'
    resource: https://pfaf.org/user/plant.aspx?latinname=Solanum+muricatum
  - id: rhs_pepino
    title: 'Royal Horticultural Society (RHS): Solanum muricatum'
    resource: https://www.rhs.org.uk/plants/125512/solanum-muricatum-f/details
  - id: hanssen_2010_pepmv
    title: 'Hanssen & Thomma. 2010. Pepino mosaic virus (Molecular Plant Pathology, PMC6640333)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6640333/
  - id: cdfa_pepmv
    title: 'California Department of Food and Agriculture (CDFA): Pepino mosaic virus Pest Rating'
    resource: https://blogs.cdfa.ca.gov/Section3162/?p=732
  - id: rhs_tomato_viruses
    title: 'Royal Horticultural Society (RHS): Tomato Viruses'
    resource: https://www.rhs.org.uk/disease/tomato-viruses
  - id: ucipm_nematodes
    title: 'UC IPM Floriculture & Ornamental Nurseries: Nematodes'
    resource: https://ipm.ucanr.edu/agriculture/floriculture-and-ornamental-nurseries/nematodes/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/pepino.md
  claims:
    - id: pepino-tip-cutting-length
      kind: recommendation
      statement: 'Take 8 to 13 cm (3 to 5 in) softwood tip cuttings leaving 4 to 5 top leaves, dip in rooting hormone, and root in fast-draining pasteurized potting mix rather than native garden soil.'
      quantity:
        property: cutting_length
        min: 8
        max: 13
        unit: cm
        basis: vegetative tip cutting length
      evidence:
        - source_id: ucanr_slo_pepino
          relation: supports
          locator: 'Propagation'
        - source_id: ucipm_nematodes
          relation: supports
          locator: 'Clean stock and pasteurized media'
    - id: pepino-site-ph-drainage
      kind: recommendation
      statement: 'Site pepino in full sun or light afternoon shade where soils drain freely and maintain pH above 6.0 to prevent manganese toxicity and iron deficiency.'
      quantity:
        property: soil_ph_minimum
        value: 6.0
        unit: pH
        basis: planting bed pH floor
      evidence:
        - source_id: pfaf_pepino
          relation: supports
          locator: 'Cultivation details'
        - source_id: rhs_pepino
          relation: supports
          locator: 'Position & Soil'
    - id: pepino-plant-spacing
      kind: recommendation
      statement: 'Space pepino transplants roughly 0.6 to 0.9 m (2 to 3 ft) apart—up to 1.2 m (4 ft) clearance in wide sprawling forms—away from previous tomato, potato, eggplant, or pepper ground.'
      quantity:
        property: plant_spacing
        min: 0.6
        max: 1.2
        unit: m
        basis: sprawling subshrub canopy clearance
      evidence:
        - source_id: ucanr_slo_pepino
          relation: supports
          locator: 'Growth habit'
        - source_id: cdfa_pepmv
          relation: supports
          locator: 'Solanaceae host hygiene'
        - source_id: ucipm_nematodes
          relation: supports
          locator: 'Crop rotation & clean soil'
    - id: pepino-replant-cycle
      kind: recommendation
      statement: 'Replace pepino blocks from clean tip cuttings every 1 to 2 years because multi-year woody crowns lose fruit size and accumulate viruses.'
      quantity:
        property: renewal_interval
        min: 1
        max: 2
        unit: year
        basis: annual (UC ANR) vs biennial (NParks) replacement cycle
      evidence:
        - source_id: ucanr_slo_pepino
          relation: supports
          locator: 'Renewal'
        - source_id: nparks_pepino
          relation: supports
          locator: 'Growth Form'
        - source_id: hanssen_2010_pepmv
          relation: supports
          locator: 'Perennial carryover & transmission'
---

Procedure for [Pepino](../crops/pepino.md) clonal propagation and bed establishment while excluding propagation-borne *Pepino mosaic virus* (`PepMV`) and root-knot/foliar nematodes.

## Prerequisites and Quarantine Check

- **Clean mother plant inspection:** Inspect donor shoots first; NEVER propagate from stock showing leaf mottling, bubbling, blistering, nettlehead stunting, or fruit marbling (`PepMV` and potyviruses persist systemically in every cutting)[^hanssen_2010_pepmv][^cdfa_pepmv].
- **Tool and hand disinfection:** Wash hands with soap before handling mother stock and disinfect propagation knives/secateurs between clones using hot soapy water followed by a broad-spectrum virucide (`Virkon S`) to prevent mechanical `PepMV` spread[^rhs_tomato_viruses][^cdfa_pepmv].
- **Solanaceae crop isolation:** Select sunny, well-drained ground not recently cropped with tomatoes, potatoes, peppers, or eggplants, and eliminate Solanaceae weeds (*Solanum nigrum*, *Datura*) near beds[^cdfa_pepmv][^ucipm_nematodes].

## Steps

1. **Take and root clean tip cuttings:** <a id="pepino-tip-cutting-length"></a>Cut healthy terminal shoots `8–13 cm` (`3–5 in`) long—taking upper stem tips rather than soil-splashed basal runners—strip lower leaves to leave `4–5` upper leaves, dip bases in rooting hormone, and stick into pasteurized or sterile fast-draining potting mix on raised benches so root-knot (*Meloidogyne*) and foliar (*Aphelenchoides*) nematodes cannot enter from splash water[^ucanr_slo_pepino][^ucipm_nematodes].
2. **Test and prepare planting beds:** <a id="pepino-site-ph-drainage"></a>Choose full coastal sun or morning-sun / afternoon-shade sites in warmer inland pockets, verify well-drained loam above `pH 6.0` (amending overly acid soils below `pH 6.0` with lime to prevent manganese toxicity and iron chlorosis)[^pfaf_pepino][^rhs_pepino].
3. **Transplant and space generously:** <a id="pepino-plant-spacing"></a>Once night frost danger has passed, set rooted plants `0.6–0.9 m` (`2–3 ft`) apart—allowing up to `1.2 m` (`4 ft`) clearance for sprawling clones—and avoid sharing runoff/tailwater between benches or beds[^ucanr_slo_pepino][^ucipm_nematodes].
4. **Apply modest phosphorus-potassium start:** Water evenly while avoiding waterlogging and feed lightly with balanced or `5-10-10` fertilizer rather than heavy nitrogen so plants initiate flowers early instead of rank foliage[^ucanr_slo_pepino][^pfaf_pepino].
5. **Schedule block turnover:** <a id="pepino-replant-cycle"></a>Plan annual replanting after fruit harvest where winter rains/pests degrade woody plants (UC ANR SLO), or at most biennial turnover in mild protected sites (NParks), starting each cycle from clean top cuttings rather than dividing old rootstocks[^ucanr_slo_pepino][^nparks_pepino][^hanssen_2010_pepmv].

## Verification

- Cuttings root without stem rot or root-knot galls on inspection before field planting.
- Bed pH tests `> 6.0` and zero leaf mosaic or distortion appears during the first `4–6` weeks of canopy expansion.

[^ucanr_slo_pepino]: https://ucanr.edu/blog/uc-master-gardeners-diggin-it-slo/article/pepino-dulce
[^nparks_pepino]: https://www.nparks.gov.sg/florafaunaweb/flora/4/7/4736
[^pfaf_pepino]: https://pfaf.org/user/plant.aspx?latinname=Solanum+muricatum
[^rhs_pepino]: https://www.rhs.org.uk/plants/125512/solanum-muricatum-f/details
[^hanssen_2010_pepmv]: https://pmc.ncbi.nlm.nih.gov/articles/PMC6640333/
[^cdfa_pepmv]: https://blogs.cdfa.ca.gov/Section3162/?p=732
[^rhs_tomato_viruses]: https://www.rhs.org.uk/disease/tomato-viruses
[^ucipm_nematodes]: https://ipm.ucanr.edu/agriculture/floriculture-and-ornamental-nurseries/nematodes/
