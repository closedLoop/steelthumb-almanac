---
type: Procedure
title: 'Collect, Chill, Evaporate, and Hot-Pack Sugar Maple Sap into Syrup'
description: 'Freeze-thaw daily sap pickup, cold storage <=38 F, two-stage filtration, lead-free boiling to 66-67% Brix (7.1-7.25 F rise), hot-pack at 185 F, and bud-swell spile removal.'
status: draft
sources:
  - id: umaine_7036
    title: 'UMaine Extension Bulletin #7036: How to Tap Maple Trees (2024)'
    resource: 'https://extension.umaine.edu/publications/wp-content/uploads/sites/52/2024/10/7036-How-to-Tap-Maple-Trees_2024_web.pdf'
  - id: umaine_7038
    title: 'UMaine Extension Bulletin #7038: Maple Syrup Quality Control Manual (OSU Mirror)'
    resource: 'https://holmes.osu.edu/sites/holmes/files/imce/Program_Pages/Maple/OMD2020Handouts/Maple%20Syrup%20Quality%20Control%20Manual%20ME.pdf'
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
  relations:
    - predicate: applies_to
      target: /crops/sugar-maple.md
  claims:
    - id: harvest-sugar-maple-chill-and-filter
      kind: recommendation
      statement: 'Empty covered sap buckets or bags frequently during freeze-thaw runs (~25 F nights / >=40 F days), hold raw sap in shaded north-side food-grade tanks kept <=38 F (3.3 C), and strain through clean coarse and fine filters before boiling promptly.'
      quantity:
        property: raw_sap_storage_max_temp
        unit: F
        value: 38
        basis: 'Upper safe cold-holding threshold before microbial souring and grade loss accelerate'
      applicability:
        conditions: 'Above-freezing holding degrades syrup darkness and flavor rapidly; protect tanks from exhaust, dust, and rainwater.'
      evidence:
        - source_id: usu_045
          relation: supports
          locator: '<=38 F cold holding and prompt boiling instructions'
        - source_id: umaine_7038
          relation: supports
          locator: 'North/northwest shaded tanks, two-stage coarse/fine filtering, exhaust contamination ban'
        - source_id: uw_climatology
          relation: supports
          locator: 'Freeze-thaw flow trigger (~25 F to >=40 F) and daily ~1-3 gal sap flow'
    - id: harvest-sugar-maple-leadfree-boil-brix
      kind: recommendation
      statement: 'Evaporate filtered sap in stainless steel pans with welded or lead-free-solder seams until temperature reaches 7.1-7.25 F (3.9-4.0 C) above local boiling water—verifying 66-67% sugar density via calibrated hydrometer or refractometer—then filter hot to clear sugar sand and hot-pack at 185 F (85 C).'
      quantity:
        property: boiling_point_elevation_over_water
        unit: F
        min: 7.1
        max: 7.25
        basis: 'Temperature rise above site water boiling point marking 66-67% soluble sugar (~40:1 average yield)'
      applicability:
        conditions: 'Do not finish below 66% (ferments/molds) or exceed 68.9% (sugar crystallizes); finish final dense boil off roaring flames cleanly.'
      evidence:
        - source_id: cornell_beginner_maple
          relation: supports
          locator: 'Lead-free welded/soldered stainless pans and 7.25 F boiling-point target'
        - source_id: umaine_7036
          relation: qualifies
          locator: '7.1 F above boiling water, 66-67% sugar window, >68.9% crystal limit, 185 F hot-pack'
    - id: harvest-sugar-maple-buddy-shutoff-pull-spiles
      kind: recommendation
      statement: 'Terminate sap harvest as soon as daytime warmth stays >=45 F, tree buds begin to swell, or sap turns yellowish, cloudy, or foul-smelling ("buddy" sap), pulling every spile gently afterward and leaving clean empty holes unplugged to heal.'
      quantity:
        property: buddy_sap_cutoff_day_temp
        unit: F
        value: 45
        basis: 'Sustained spring temperature/bud-break cue ending clean culinary sap runs'
      applicability:
        conditions: 'Never boil off-odor bud-break sap; pull spiles straight after season close to avoid trapping decay behind bark.'
      evidence:
        - source_id: umaine_7036
          relation: supports
          locator: 'Stop collection around >=45 F sustained warmth and hot-water post-season wash'
        - source_id: usu_045
          relation: supports
          locator: 'Bud swell and yellowish/cloudy off-odor buddy sap warning'
        - source_id: cornell_beginner_maple
          relation: supports
          locator: 'Prompt end-of-season spile removal for bark closure'
---

# Collect, Chill, Evaporate, and Hot-Pack Sugar Maple Sap into Syrup

Applies to: [Sugar Maple](../crops/sugar-maple.md).

## Freeze-Thaw Pickup, Cold Holding, and Two-Stage Filtering

1. <a id="harvest-sugar-maple-chill-and-filter"></a>**Catch freeze-thaw flows cleanly:** Watch springs nights dropping to **~20-25 F** followed by sunny **>=40 F** days that trigger **~1-3 gallons of sap per tap daily**[^uw_climatology][^usu_045]. Empty fitted lids and covered bags daily (or twice daily during peak runs) into dedicated clean food-grade hauling pails free of chemical, food-pickle, or tractor exhaust contamination[^umaine_7038].
2. **Keep sap cold (<=38 F):** Locate collection holding tanks outdoors on cool **north or northwest shaded walls** or pack buckets in clean snow/ice so sap stays **<=38 F (3.3 C)** until evaporated[^umaine_7038][^usu_045]. Sap held warm above freezing clouds rapidly and produces dark, off-flavored syrup[^umaine_7038]. (If surface ice forms inside buckets, optionally test melted ice for residual sugar before discarding[^umaine_7038].)
3. **Coarse-to-fine pre-boil filtration:** Pour gathered sap first through a coarse mesh screen to catch bark flakes and wood shavings, then through a fine synthetic sap pre-filter—cleanly pre-filtering cold sap routinely lifts finished syrup flavor and clarity[^umaine_7038].

## Lead-Free Boiling, Brix Verification, and Hot-Packing

1. **Use verified lead-free stainless equipment:** Boil only in clean **stainless steel pans with welded seams or verified lead-free solder** (using shallow continuous sap depth and brisk heat for pale, clean caramelization rather than stewing large dead volumes outdoors)[^cornell_beginner_maple][^umaine_7038]. Never use galvanized pans, lead-soldered tins, or soap/detergent-washed pots[^cornell_beginner_maple][^umaine_7036].
2. **Calibrate local boiling water daily:** At the start of boiling, boil clean potable water right in a small test pot at your exact elevation and barometric pressure to log today's baseline boiling temperature.
3. <a id="harvest-sugar-maple-leadfree-boil-brix"></a>**Finish at 66-67% Brix (7.1-7.25 F rise):** Track the **~30-60:1 concentration** (typically **~40:1**) gently toward the end over controlled stove or finishing heat so syrup never scorches[^uw_climatology][^usu_045]. Pull off heat when boiling syrup hits **7.1-7.25 F (3.9-4.0 C) above today's water boil** and verify **66-67% sugar density** using a calibrated hot-test syrup hydrometer or optical Brix refractometer—**below 66% invites mold and souring, while above ~68.9% triggers hard sugar crystals in storage jars**[^umaine_7036][^cornell_beginner_maple].
4. **Filter niter hot & pack at 185 F:** Pass finished hot syrup gently through dampened food-grade wool/Orlon felt syrup filters (pre-rinsed cleanly in pure hot boiling water—no soap!) to remove gritty calcium malate "sugar sand" without squeezing sediment through, then rewarm cleanly if needed and **hot-pack directly at >=185 F (85 C)** into clean pre-warmed glass jars and cap immediately[^umaine_7036].

## End-of-Season Buddy-Sap Shutoff and Spile Removal

1. <a id="harvest-sugar-maple-buddy-shutoff-pull-spiles"></a>**Watch bud break & >=45 F weather:** Immediately halt tapping when daytime air stays **>=45 F**, tree buds swell visibly, or fresh sap runs cloudy, yellowish, or cabbage-/musty-smelling ("buddy" sap)—buddy off-flavors concentrate intensely during boiling and ruin whole batches[^umaine_7036][^usu_045].
2. **Pull spiles & wash cleanly:** Twist and pull every spile straight out gently after the final sap run so bark cambium closes cleanly over open empty holes (do not hammer wooden dowels into empty holes)[^cornell_beginner_maple]. Wash and sanitize buckets, filters (hot water only for felt), and stainless pans, rinsing all 1:20 bleach residues completely before dry storage[^umaine_7038][^umaine_7036].

## References

[^umaine_7036]: [UMaine Cooperative Extension Bulletin #7036: How to Tap Maple Trees (2024)](https://extension.umaine.edu/publications/wp-content/uploads/sites/52/2024/10/7036-How-to-Tap-Maple-Trees_2024_web.pdf)
[^umaine_7038]: [UMaine Cooperative Extension Bulletin #7038: Maple Syrup Quality Control Manual](https://holmes.osu.edu/sites/holmes/files/imce/Program_Pages/Maple/OMD2020Handouts/Maple%20Syrup%20Quality%20Control%20Manual%20ME.pdf)
[^usu_045]: [Utah State University Extension Forestry #045: Maple Tapping in Utah](https://extension.usu.edu/forestry/publications/utah-forest-facts/045-maple-tapping-utah)
[^uw_climatology]: [UW-Madison Nelson Institute Climatology: The Sweet Side of Wisconsin Forests](https://climatology.nelson.wisc.edu/the-sweet-side-of-wisconsin-forests-maple-sap-tapping/)
[^cornell_beginner_maple]: [Cornell / Maple Research: Beginner Maple Syrup Producer Notebook (1st Ed.)](https://mapleresearch.org/wp-content/uploads/Beginner-Notebook-1st-Edition.pdf)
