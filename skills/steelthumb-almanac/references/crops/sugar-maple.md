---
type: Crop
title: 'Sugar Maple'
description: 'Deciduous North American hardwood (Acer saccharum) managed in healthy maple stands for freeze-thaw spring xylem sap boiled in lead-free equipment to 66-67% sucrose syrup.'
status: draft
sources:
  - id: grin_acersaccharum
    title: 'USDA-ARS GRIN-Global: Acer saccharum Marshall'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=409105'
  - id: umaine_7036
    title: 'UMaine Extension Bulletin #7036: How to Tap Maple Trees (2024)'
    resource: 'https://extension.umaine.edu/publications/wp-content/uploads/sites/52/2024/10/7036-How-to-Tap-Maple-Trees_2024_web.pdf'
  - id: umaine_7038
    title: 'UMaine Extension Bulletin #7038: Maple Syrup Quality Control Manual (OSU Mirror)'
    resource: 'https://holmes.osu.edu/sites/holmes/files/imce/Program_Pages/Maple/OMD2020Handouts/Maple%20Syrup%20Quality%20Control%20Manual%20ME.pdf'
  - id: umaine_7040
    title: 'UMaine Extension Bulletin #7040: Getting Geared Up for 50 to 500 Taps (2024)'
    resource: 'https://extension.umaine.edu/publications/wp-content/uploads/sites/52/2024/10/7040-Getting-geard-up-50-to-500-taps_2024_WEB.pdf'
  - id: osu_tapping_basics
    title: 'Ohio State University Extension: Maple Tapping Basics (L. Ober / UVM Proctor Study)'
    resource: 'https://u.osu.edu/ohiomaple/2013/01/23/tapping-basics/'
  - id: usu_045
    title: 'Utah State University Extension Forestry #045: Maple Tapping in Utah'
    resource: 'https://extension.usu.edu/forestry/publications/utah-forest-facts/045-maple-tapping-utah'
  - id: uw_climatology
    title: 'UW-Madison Nelson Institute Climatology: The Sweet Side of Wisconsin Forests'
    resource: 'https://climatology.nelson.wisc.edu/the-sweet-side-of-wisconsin-forests-maple-sap-tapping/'
  - id: cornell_beginner_maple
    title: 'Cornell / Maple Research: Beginner Maple Syrup Producer Notebook (1st Ed.)'
    resource: 'https://mapleresearch.org/wp-content/uploads/Beginner-Notebook-1st-Edition.pdf'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  category: aquatic-and-specialty
  taxon: 'Acer saccharum Marshall (Sapindaceae)'
  claims:
    - id: sugar-maple-taxonomy-and-sap
      kind: descriptive
      statement: 'Sugar maple (Acer saccharum Marshall, Sapindaceae) yields clear sucrose-rich spring xylem sap requiring roughly 30-60 volumes of raw sap (~40:1 average, ~10 gal sap per 1 qt syrup) per unit finished syrup.'
      quantity:
        property: sap_to_syrup_ratio
        unit: L/L
        min: 30
        max: 60
        basis: 'Raw sap volume needed per volume finished ~67% syrup (~40:1 typical average)'
      applicability:
        conditions: 'Sugar content varies among open-grown crowned trees, forest interiors, and maple species.'
      evidence:
        - source_id: grin_acersaccharum
          relation: supports
          locator: 'GRIN taxon record 409105 (Acer saccharum Marshall, Sapindaceae)'
        - source_id: uw_climatology
          relation: supports
          locator: '~40:1 average yield (~10 gal sap -> 1 qt ~67% syrup) and 1-3 gal/day flow'
        - source_id: usu_045
          relation: supports
          locator: '30-60:1 sap-to-syrup range across climate and tree sugar variation'
    - id: sugar-maple-minimum-dbh-and-tap-caps
      kind: recommendation
      statement: 'Never tap trees smaller than 25-30 cm (10-12 in) trunk diameter at breast height (DBH): traditional Eastern guides start 1 tap at 10 in (2 taps at 20-25 in, 3 max >25 in; Cornell 10-17 in single tap), UVM/OSU Proctor data favor >=12 in (~38 in girth) under high-vacuum tubing to keep >=90% functional sapwood, and arid Intermountain West guides restrict trees strictly to <=1 tap above 10 in DBH.'
      quantity:
        property: minimum_tapping_dbh
        unit: in
        min: 10
        max: 12
        basis: '10 in traditional gravity minimum (UMaine/Cornell/USU) vs 12 in conservative/vacuum cutoff (OSU/Proctor)'
      applicability:
        conditions: 'Tap only healthy, vigorous trees with clean crowns; skip damaged, heavily lean-stressed, or hollow trunks.'
      evidence:
        - source_id: umaine_7036
          relation: supports
          locator: '>=10 in DBH (10-20 in 1 tap, 20-25 in 2, >25 in max 3)'
        - source_id: osu_tapping_basics
          relation: qualifies
          locator: 'Proctor study 12 in DBH (~38 in circumference) preserving >=90% functional wood'
        - source_id: cornell_beginner_maple
          relation: supports
          locator: '10-17 in DBH single-tap guideline'
        - source_id: usu_045
          relation: qualifies
          locator: '>=10 in DBH minimum with strict 1-tap ceiling in drier Utah forests'
    - id: sugar-maple-freeze-thaw-window
      kind: descriptive
      statement: 'Spring sap flow depends on freeze-thaw temperature swings cycling between ~20-25 F (-7 to -4 C) freezing nights and >=40 F (4-7 C) sunny days across 32 F (0 C); enzymatic starch-to-sugar mobilization peaks near 40 F, while sustained >=45 F days and bud swell turn sap cloudy, yellowish, and off-flavored ("buddy" sap).'
      quantity:
        property: sap_flow_night_low
        unit: F
        min: 20
        max: 25
        basis: 'Overnight freeze recharging xylem pressure prior to >=40 F daytime thaw'
      applicability:
        conditions: 'Season timing shifts by latitude and elevation (typically late winter through early spring); cease collection immediately once buds break.'
      evidence:
        - source_id: uw_climatology
          relation: supports
          locator: 'Mid-20s F freeze / >=40 F thaw pressure mechanism'
        - source_id: usu_045
          relation: supports
          locator: 'Mid-20s F nights, >=40 F days, and bud-swell yellowish buddy-sap termination'
        - source_id: umaine_7036
          relation: supports
          locator: 'Enzymatic sugar mobilization around ~40 F and >=45 F end-of-season shutoff'
    - id: sugar-maple-lead-free-foodgrade-hardware
      kind: recommendation
      statement: 'Use exclusively lead-free food-grade spiles, food-grade plastic or aluminum buckets/liners, and welded or lead-free-soldered stainless steel evaporator pans; galvanized buckets and legacy lead-soldered equipment leach hazardous lead directly into acidic warm sap and syrup.'
      applicability:
        conditions: 'Also forbid non-food hardware buckets, chemical drums, scented food pails, or dairy sanitizers; inspect heirloom pans before boiling.'
      evidence:
        - source_id: umaine_7040
          relation: supports
          locator: 'Galvanized bucket lead-leaching warning and food-grade plastic/liner/aluminum rules'
        - source_id: cornell_beginner_maple
          relation: supports
          locator: 'Stainless steel evaporator pans with welded seams or lead-free solder'
        - source_id: umaine_7038
          relation: supports
          locator: 'Dedicated food-grade collection vessels and prohibition of dairy sanitizers'
    - id: sugar-maple-sap-holding-and-brix
      kind: recommendation
      statement: 'Store raw collected sap shaded at <=38 F (3.3 C), filter cleanly through coarse and fine cloths, and boil promptly to 66-67% Brix sugar—precisely 7.1-7.25 F (3.9-4.0 C) above local boiling water—hot-packing finished syrup at 185 F (85 C) since <66% sours and >68.9% crystallizes.'
      quantity:
        property: finished_syrup_brix
        unit: percent
        min: 66.0
        max: 67.0
        basis: 'Finished maple syrup soluble solids concentration (7.1-7.25 F above water boil)'
      applicability:
        conditions: 'Recalibrate water boiling temperature daily because barometric pressure and elevation alter boiling point.'
      evidence:
        - source_id: usu_045
          relation: supports
          locator: 'Store sap <=38 F and process quickly before bacterial growth'
        - source_id: umaine_7038
          relation: supports
          locator: 'North-side shaded tanks, two-stage sap filtration, and rapid shallow boiling'
        - source_id: umaine_7036
          relation: supports
          locator: '66-67% sugar, 7.1 F rise, >68.9% crystallization boundary, and 185 F hot-pack'
        - source_id: cornell_beginner_maple
          relation: qualifies
          locator: '7.25 F above local boiling water target for 66-67% Brix density'
---

# Sugar Maple

<a id="sugar-maple-taxonomy-and-sap"></a>**Sugar maple** (*Acer saccharum* Marshall, family Sapindaceae) is a slow-growing northern hardwood prized across eastern and upper-midwestern North America for clear, high-sugar spring xylem sap[^grin_acersaccharum][^uw_climatology]. Because fresh sap typically averages ~2% soluble sugar, concentrating finished maple syrup requires boiling off **30 to 60 parts raw sap to 1 part syrup** (roughly **40:1 on average**, or ~10 gallons of sap per quart of syrup), making tree health, conservative tap geometry, clean rapid sap handling, and strict lead-free cookware essential[^uw_climatology][^usu_045][^cornell_beginner_maple].

See linked procedures for [Inspecting, Sizing, and Tapping Sugar Maple Safely](../procedures/establish-sugar-maple.md) and [Collecting, Storing, Boiling, and Hot-Packing Maple Syrup](../procedures/harvest-sugar-maple.md), plus the evidence compilation in [Sugar Maple Research Notes](../sources/sugar-maple-research.md).

## Quick Reference

| Topic | Operational Guidance | Key Constraints / Evidence |
| --- | --- | --- |
| **Material** | Healthy mature *Acer saccharum* (sugar maple; black maple similar) with wide exposed sunlit crown[^grin_acersaccharum][^umaine_7036] | Sap sugar averages ~2% (~40:1 boil ratio; **30-60:1** field range)[^uw_climatology][^usu_045] |
| **Tree Size (DBH)** | **>=25-30 cm (10-12 in) DBH minimum** for first tap; measure trunk at 4.5 ft (~38 in circumference = 12 in DBH)[^umaine_7036][^osu_tapping_basics] | UMaine: 1 tap (10-20 in), 2 (20-25 in), 3 max (>25 in); OSU Proctor: >=12 in for high vacuum; USU dry West: **max 1 tap/tree**[^umaine_7036][^osu_tapping_basics][^usu_045] |
| **Tapping Geometry** | Drill clean **5/16 in** (small-bore health spout) **3.8 cm (1.5 in)** deep (up to 2 in legacy 7/16 in), angled slightly upward/drain-angled cleanly[^osu_tapping_basics][^umaine_7036][^usu_045] | Offset >=60 cm (2 ft) vertically & >=15 cm (6 in) sideways from old tapholes; **pull all spiles** cleanly at season's end[^umaine_7036][^cornell_beginner_maple] |
| **Freeze-Thaw Window** | Spring oscillation of **~20-25 F (-7 to -4 C)** nights and **>=40 F (4-7 C)** sunny days drives pressure-run sap (~1-3 gal/tap/day)[^uw_climatology][^usu_045] | Starch hydrolysis slows and off-flavors rise above ~45 F; **stop immediately** at bud swell or yellow "buddy" sap[^umaine_7036][^usu_045] |
| **Diagnostics / Health** | Yellow, cloudy, foul-smelling "buddy" sap signals irreversible spring bud-break amino/metabolite shifts (unfixable by boiling); dark stained deadwood zones signal oversized taps or crowded drop lengths[^usu_045][^osu_tapping_basics] | Keep tubing drop lines >=30 in so annual tapping reaches healthy new functional sapwood (>90%)[^osu_tapping_basics] |
| **Boiling & Density** | Keep sap cold (**<=38 F**) in shaded north-side food-grade tanks; filter coarse -> fine; boil promptly to **66-67% Brix** (**7.1-7.25 F** above water boil)[^usu_045][^umaine_7038][^umaine_7036][^cornell_beginner_maple] | **<66% sugar ferments/molds; >68.9% crystallizes** out as niter/rock candy; filter hot and pack into sterilized glass at **185 F**[^umaine_7036] |
| **Safety / Lead & Sanitize** | **Strictly lead-free hardware:** stainless welded/lead-free-solder pans, lead-free spiles, food-grade plastic or aluminum/lined buckets[^umaine_7040][^cornell_beginner_maple] | **Never use galvanized metal buckets** (leach lead), brass/leaded solder, box-store utility buckets, or dairy/soapy detergent residues[^umaine_7040][^umaine_7038][^umaine_7036] |
| **Sources / Gaps** | USDA-ARS GRIN, UMaine #7036/#7038/#7040, Ohio State Extension/UVM Proctor, USU #045, UW Climatology, Cornell Beginner Notebook | Controlled multi-decade yield trials on edge-planted backyard landscape sugar maples vs closed forest sugarbushes |

## Diameter Thresholds and Sustainable Sapwood Preservation

<a id="sugar-maple-minimum-dbh-and-tap-caps"></a>Every drilled taphole creates a vertical column of compartmentalized stained non-functional wood above and below the wound inside the maple trunk; sustainable sugaring depends on tapping conservatively enough that annual radial bark growth adds healthy clear xylem faster than tapping scars accumulate[^osu_tapping_basics][^cornell_beginner_maple]. Across North American extension systems, three closely related safeguards calibrate tap intensity to climate and collection pressure:

- **Traditional eastern gravity guidelines (UMaine #7036 & Cornell Beginner Notebook):** Begin with **1 tap at 10 in DBH** (10-20 in UMaine; 10-17 in Cornell), expanding to 2 taps at 20-25 in DBH and a hard ceiling of 3 taps only on healthy >25 in giants[^umaine_7036][^cornell_beginner_maple].
- **High-vacuum conservative benchmark (OSU / UVM Proctor Research Center):** Field dissections on high-vacuum (>20 in Hg) tubing systems demonstrated that starting below **12 in DBH (~38 in circumference)** reduces remaining live functional sapwood below the ~90% vigor threshold over a tree's life[^osu_tapping_basics]. Pairing small **5/16 in ("health") spiles at 1.5 in depth** with full **30-inch tubing drops** further cuts wound volume versus legacy 7/16 in x 2 in spouts[^osu_tapping_basics][^umaine_7036].
- **Arid Intermountain West limit (USU #045):** In drier, lower-growth-rate western landscapes, Utah State University restricts healthy sugar maples >=10 in DBH to a strict **maximum of 1 tap per tree** regardless of massive trunk diameter[^usu_045].

## Freeze-Thaw Flow Physics and Bud-Break Shutoff

<a id="sugar-maple-freeze-thaw-window"></a>Sugar maples do not flow continuously like wounded deciduous birches all winter: positive xylem pressure requires **freeze-thaw diurnal oscillation** across 32 F (0 C), specifically overnight freezes dropping into **~20-25 F (-7 to -4 C)** followed by clear sunny days warming to **>=40 F (4-7 C)**[^uw_climatology][^usu_045]. Freezing cools gases and draws soil water upward through stem tissues, while warming around ~40 F activates starch-to-sucrose enzymes and drives pressurized clear sap out at 1-3 gallons per tap per day[^umaine_7036][^uw_climatology].

Once spring nighttime frost disappears and afternoon warmth persists **>=45 F** alongside swelling tree buds, metabolism flips cleanly away from dormant sugar transport: rising amino acids and microbial growth turn sap cloudy, yellowish, and sharply unpleasant ("buddy" sap)[^umaine_7036][^usu_045]. No boiling trick can rescue buddy syrup—collectors must stop immediately and pull every spile so cambium closes neatly before summer leaves expand[^usu_045][^cornell_beginner_maple].

## Lead-Free Food Safety, Cold Holding, and Brix Finishing

<a id="sugar-maple-lead-free-foodgrade-hardware"></a>Maple sap is weakly acidic and stays in contact with collection surfaces and boiling pans for hours—making **heavy-metal leaching a primary toxicological risk**[^umaine_7040][^cornell_beginner_maple]. Extension quality control manuals warn producers to discard legacy **galvanized sap buckets** (unless fitted tightly with virgin food-grade plastic liners), suspect old brass spiles, and vintage tin/terneplate evaporators joined with **lead-bearing solder**, standardizing instead on **304 stainless steel pans with welded or verified lead-free solder seams**, food-grade polypropylene/nylon or stainless spiles, and dedicated food-grade buckets or aluminum pails[^umaine_7040][^cornell_beginner_maple][^umaine_7038]. Equally avoid non-food plastic utility buckets or reused pickle/chemical containers that leach plasticizers or taint subtle maple aromatics[^umaine_7040][^umaine_7038].

<a id="sugar-maple-sap-holding-and-brix"></a>Treat raw sap as perishable milk: situate tanks on shaded cool north/northwest exposures holding **<=38 F (3.3 C)**, run sap sequentially through coarse bark and fine particulate filters, and evaporate rapidly in shallow stainless batches[^usu_045][^umaine_7038]. Measure local pure water boiling point every boiling day (barometric pressure and altitude change baseline 212 F) and draw finished syrup exactly **7.1-7.25 F above site boiling water**, confirming **66-67% Brix** soluble sugar solids via calibrated syrup hydrometer or refractometer—below 66% permits mold/fermentation spoilage, while above ~68.9% precipitates gritty sucrose crystals[^umaine_7036][^cornell_beginner_maple]. Filter hot to strip cloudy sugar sand (calcium malate "niter") and hot-pack clean syrup into sterilized glass jars at **185 F (85 C)**[^umaine_7036].

## References

[^grin_acersaccharum]: [USDA-ARS GRIN-Global Taxonomy Detail: Acer saccharum Marshall](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=409105)
[^umaine_7036]: [UMaine Cooperative Extension Bulletin #7036: How to Tap Maple Trees (2024)](https://extension.umaine.edu/publications/wp-content/uploads/sites/52/2024/10/7036-How-to-Tap-Maple-Trees_2024_web.pdf)
[^umaine_7038]: [UMaine Cooperative Extension Bulletin #7038: Maple Syrup Quality Control Manual](https://holmes.osu.edu/sites/holmes/files/imce/Program_Pages/Maple/OMD2020Handouts/Maple%20Syrup%20Quality%20Control%20Manual%20ME.pdf)
[^umaine_7040]: [UMaine Cooperative Extension Bulletin #7040: Getting Geared Up for 50 to 500 Taps (2024)](https://extension.umaine.edu/publications/wp-content/uploads/sites/52/2024/10/7040-Getting-geard-up-50-to-500-taps_2024_WEB.pdf)
[^osu_tapping_basics]: [Ohio State University Extension: Maple Tapping Basics (L. Ober / UVM Proctor Study)](https://u.osu.edu/ohiomaple/2013/01/23/tapping-basics/)
[^usu_045]: [Utah State University Extension Forestry #045: Maple Tapping in Utah](https://extension.usu.edu/forestry/publications/utah-forest-facts/045-maple-tapping-utah)
[^uw_climatology]: [UW-Madison Nelson Institute Climatology: The Sweet Side of Wisconsin Forests](https://climatology.nelson.wisc.edu/the-sweet-side-of-wisconsin-forests-maple-sap-tapping/)
[^cornell_beginner_maple]: [Cornell / Maple Research: Beginner Maple Syrup Producer Notebook (1st Ed.)](https://mapleresearch.org/wp-content/uploads/Beginner-Notebook-1st-Edition.pdf)
