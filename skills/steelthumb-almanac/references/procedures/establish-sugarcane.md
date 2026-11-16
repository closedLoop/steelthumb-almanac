---
type: Procedure
title: 'Establish Sugarcane from Clean Seedcane and Nodal Setts'
description: 'Bed drainage preparation, hot-water sanitation and clean seedcane selection, soil-specific furrow cover depths, and winter stand protection for sugarcane.'
status: draft
sources:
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
    title: 'LSU AgCenter: Controlling Sugarcane Disease'
    resource: 'https://www.lsuagcenter.com/topics/crops/sugarcane/diseases/controlling-disease'
  - id: tamu_disease
    title: 'Texas A&M Plant Disease Handbook: Sugarcane'
    resource: 'https://plantdiseasehandbook.tamu.edu/food-crops/field-crops/sugarcane/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/sugarcane.md
  claims:
    - id: establish-sugarcane-drainage-floor
      kind: recommendation
      statement: 'Shape raised beds so the planting furrow floor sits 7.5-10 cm (3-4 in) above the water furrow, preventing standing winter water from rotting dormant axillary buds.'
      quantity:
        property: planting_floor_elevation
        unit: cm
        min: 7.5
        max: 10.0
        basis: 'Height above bottom of adjacent drainage water furrow'
      applicability:
        conditions: 'Moderate- to heavy-textured soils and high-rainfall subtropical winters.'
      evidence:
        - source_id: lsu_pub2859
          relation: supports
          locator: 'Row geometry and water-furrow drainage section'
    - id: establish-sugarcane-hwt-and-blades
      kind: recommendation
      statement: 'When vegetatively multiplying local stalks rather than planting certified tissue-culture seedcane, inspect basal nodal cross-sections for orange-red vascular streaks and immerse sound seedcane at 50 C (122 F) for 2 hours while disinfecting cutting blades between plots.'
      quantity:
        property: hot_water_immersion_duration
        unit: h
        value: 2
        basis: 'Circulating 50 C water bath to suppress ratoon stunting disease'
      applicability:
        conditions: 'On-farm seedcane increase where RSD could persist unnoticed; avoid heat-treating leaf-scald-infected stock expecting cure.'
      evidence:
        - source_id: lsu_disease_control
          relation: supports
          locator: '50 C x 2 h heat treatment and tissue-culture foundation program'
        - source_id: tamu_disease
          relation: supports
          locator: 'Basal nodal slicing inspection for RSD'
    - id: establish-sugarcane-cover-depth-by-soil
      kind: recommendation
      statement: 'Cover planted whole-stalk cuttings 10-15 cm (4-6 in) deep in warm sandy gardens, whereas heavier mineral soils require 7.5-10 cm (3-4 in) on standard cane, <=7.5 cm (3 in) on low-vigor cultivars or 51-61 cm (20-24 in) 3-4 bud billets, and 5 cm (2 in) initially plus 5 cm (2 in) pre-freeze on heat-treated seedcane.'
      quantity:
        property: sandy_furrow_cover_depth
        unit: cm
        min: 10.0
        max: 15.0
        basis: 'Loose well-drained sand cover compared with <=7.5-10 cm on finer soils'
      applicability:
        conditions: 'Match soil cover strictly to soil texture and propagule vulnerability to balance desiccation protection against rot.'
      evidence:
        - source_id: uf_gardening_sugarcane
          relation: supports
          locator: 'Sandy Florida 6-in furrow with 4-6 in cover'
        - source_id: lsu_pub2859
          relation: qualifies
          locator: 'Mineral soil cover depths for standard, low-vigor, and HWT seedcane'
        - source_id: lsu_billet_planting
          relation: supports
          locator: 'Shallow <=3 in billet cover and well-drained seedbed'
---

# Establish Sugarcane from Clean Seedcane and Nodal Setts

Applies to: [Sugarcane](../crops/sugarcane.md).

## Site Preparation and Drainage

1. Select a full-sun plot with deep, well-drained soil; test soil and incorporate agricultural lime if pH falls below 5.5, aiming near pH 6.0-6.5 in sandy garden soils[^uf_gardening_sugarcane].
2. <a id="establish-sugarcane-drainage-floor"></a>On level or finer-textured mineral soils, mound raised beds so the opened planting furrow floor remains 7.5-10 cm (3-4 in) above adjacent drainage water furrows so autumn and winter rains never pool around dormant eyes[^lsu_pub2859].
3. Space planting rows 1.2-3.0 m (4-10 ft) apart to allow canopy aeration and stool access[^uf_gardening_sugarcane].

## Seedcane Selection, Inspection, and Sanitation

1. Source certified tissue-culture or disease-indexed seedcane whenever available because systemic bacteria and viruses pass invisibly into daughter stalks[^lsu_disease_control].
2. Strip protective leaves gently without bruising lateral buds, and inspect sample basal stalk ends split lengthwise at a node: discard seed lots showing salmon-pink or orange-red vascular bundle discoloration indicative of ratoon stunting disease (RSD) or sharp foliar white streaks indicative of leaf scald[^tamu_disease][^lsu_disease_control].
3. <a id="establish-sugarcane-hwt-and-blades"></a>Where farm-saved healthy cane requires sanitation against RSD, submerge stalks in a circulating 50 C (122 F) water bath for 2 hours; pair treatment with wiped/sanitized machetes or pruning shears between stools, recognizing that hot-water treatment does not eradicate leaf scald and temporarily weakens emerging buds[^lsu_disease_control].

## Planting Season and Furrow Cover Depth

1. **Seasonal window:** In humid-subtropical southern zones (such as Florida and Louisiana), plant whole stalks or billets during late summer through autumn (so buds root before dormancy) or hold clean seed stalks in frost-free soil banks until late winter/early spring planting (February-March in Florida)[^uf_gardening_sugarcane][^lsu_pub2859].
2. **Cutting preparation:** Cut clean stalks into 5-6 bud garden segments[^uf_gardening_sugarcane] or, where chopping shorter seedpieces, prepare 51-61 cm (20-24 in) billets bearing 3-4 undamaged buds using sharp, sanitized blades to minimize stalk bruising and fungal entry[^lsu_billet_planting].
3. <a id="establish-sugarcane-cover-depth-by-soil"></a>**Texture-calibrated soil cover:** Lay stalks horizontally in the furrow (overlapping ends when stand security is critical) and match soil cover to soil texture and propagule vigor:
   - **Well-drained sand (garden rows):** Place in ~15 cm (6 in) furrows and cover with 10-15 cm (4-6 in) of loose sandy soil[^uf_gardening_sugarcane].
   - **Silt/clay loams (standard whole stalks):** Cover 7.5-10 cm (3-4 in) deep and firm soil lightly to eliminate air pockets[^lsu_pub2859].
   - **Billets or low-vigor cultivars:** Limit soil cover to <=7.5 cm (3 in) on crisp, well-drained beds so shoots emerge quickly before soil pathogens invade cut ends[^lsu_billet_planting][^lsu_pub2859].
   - **Hot-water-treated cane:** Apply an initial 5 cm (2 in) shallow layer to encourage rapid stand establishment, then pull another 5 cm (2 in) of soil over the row before the first winter freeze[^lsu_pub2859].

## First-Season Establishment and Midseason N Cutoff

Maintain even moisture while shoots emerge and tiller, keep beds weed-free before canopy closure, and discontinue nitrogen fertilization by mid-summer (around mid-July in Northern Hemisphere subtropical zones) so stalks cease lush vegetative growth and concentrate sucrose prior to harvest[^uf_gardening_sugarcane].

## References

[^uf_gardening_sugarcane]: [UF/IFAS Gardening Solutions: Sugarcane](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/sugarcane/)
[^lsu_pub2859]: [LSU AgCenter Pub. 2859: Sugarcane Production Handbook](https://www.lsuagcenter.com/~/media/system/9/b/7/f/9b7fa6b6eb4be243e989eec3ff004b8f/pub2859sugarcaneproduction514final.pdf)
[^lsu_billet_planting]: [LSU AgCenter: Considerations for Billet Planting Sugarcane in Louisiana](https://www.lsuagcenter.com/portals/communications/publications/agmag/Archive/2003/Spring/Considerations-For-Billet-Planting-Sugarcane-In-Louisiana)
[^lsu_disease_control]: [LSU AgCenter: Controlling Sugarcane Disease](https://www.lsuagcenter.com/topics/crops/sugarcane/diseases/controlling-disease)
[^tamu_disease]: [Texas A&M AgriLife Extension Plant Disease Handbook: Sugarcane](https://plantdiseasehandbook.tamu.edu/food-crops/field-crops/sugarcane/)
