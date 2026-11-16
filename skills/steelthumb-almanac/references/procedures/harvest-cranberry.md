---
type: Procedure
title: 'Harvest, diagnose, and store cranberries'
description: 'Time harvest around anthocyanin color and firmness, separate dry fresh-market raking from wet-flood processing harvest, diagnose Phytophthora versus Phomopsis and false blossom, and store or freeze safely.'
status: draft
sources:
- id: umass-cp08
  title: 'UMass Extension CP-08 — Cranberry Production: A Guide for Massachusetts'
  resource: https://www.umass.edu/agriculture-food-environment/sites/ag.umass.edu/files/pdf-doc-ppt/cranberry_production_guide.pdf
- id: umass-harvest-bmp
  title: 'UMass CAFE — Harvest and Post-harvest Management BMP'
  resource: https://www.umass.edu/agriculture-food-environment/sites/ag.umass.edu/files/pdf-doc-ppt/bmp_harvest_and_post-harvest_management_2000.pdf
- id: mofga-cranberries-2
  title: 'MOFGA — Cranberries Part 2 (Organic Dry Harvest and Bounce Cleaning)'
  resource: https://www.mofga.org/resources/cranberries/cranberries-2/
- id: cccga-dry-harvest
  title: 'Massachusetts Cranberries (CCCGA) — How Cranberries Grow: Dry Harvest'
  resource: https://www.cranberries.org/dry-harvest
- id: umass-diseases
  title: 'UMass CAFE — Cranberry Diseases'
  resource: https://www.umass.edu/agriculture-food-environment/services/pesticide-education/massachusetts-pesticide-certification-manual-cranberries-category-no-30/cranberry-diseases
- id: uw-upright-dieback
  title: 'UW-Madison Plant Pathology — Upright Dieback vs. Uprights Dying Back'
  resource: https://fruit.wisc.edu/wp-content/uploads/sites/36/2011/05/Upright-dieback-vs.-Uprights-dying-back.pdf
- id: umaine-fruit-rot
  title: 'UMaine Cooperative Extension — Fruit Rot'
  resource: https://extension.umaine.edu/cranberries/grower-services/diseases/fruit-rot/
- id: umaine-false-blossom
  title: 'UMaine Cooperative Extension — Cranberry False Blossom Disease'
  resource: https://extension.umaine.edu/cranberries/grower-services/diseases/cranberry-false-blossom-disease/
- id: psu-preserving-cranberries
  title: 'Penn State Extension — Preserving Cranberries'
  resource: https://extension.psu.edu/preserving-cranberries
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: readiness-cues
    kind: descriptive
    statement: 'Cranberries mature from bottom to top along each upright roughly 80 days after full bloom (mid-September through early November); pick at good ruby-red cultivar color while berries remain firm and glossy rather than overripe.'
    quantity:
      property: days_from_full_bloom
      value: 80
      unit: day
    applicability:
      conditions: Fresh-market berries continue coloring slightly in cool storage while retaining firmness; processed fruit targets peak anthocyanin color.
    evidence:
    - source_id: umass-cp08
      relation: supports
      locator: Botany and Basic Farm Features / Harvesting and Handling Cranberries
  - id: dry-harvest-protocol
    kind: recommendation
    statement: 'For fresh storage, dry-harvest only after morning dew, frost dampness, or rain has completely evaporated (typically afternoon, roughly 1 to 4 p.m.), rough-screen vine chaff, separate soft or bruised berries on bounce boards, and sanitize scoops or dry harvesters between beds to avoid moving Phytophthora or fairy ring vines.'
    applicability:
      conditions: Required in humid East Coast climates and upland home beds; mechanical dry pickers can leave up to 20 percent of berries behind.
    evidence:
    - source_id: cccga-dry-harvest
      relation: supports
      locator: 'How Cranberries Grow: Dry Harvest'
    - source_id: mofga-cranberries-2
      relation: supports
      locator: Organic cranberry harvest and separator
    - source_id: umass-harvest-bmp
      relation: supports
      locator: Dry-harvested beds
    - source_id: umass-cp08
      relation: supports
      locator: Dry Harvesting
  - id: wet-harvest-processing
    kind: recommendation
    statement: 'Commercial wet harvesting floods beds with 5 to 6 inches of water and runs rotating water reels ("beaters") to snap pedicels so buoyant berries float to booms and pumps; route wet-harvested berries strictly to freezing, sauce, juice, or drying rather than long fresh storage, and run floodwater from healthy beds to infested beds last.'
    quantity:
      property: wet_harvest_flood_depth
      min: 5
      max: 6
      unit: in
    applicability:
      conditions: Commercial diked bogs; historical dry-climate Wisconsin wet-raking occasionally dried berries, whereas water-reeled East Coast fruit suffers bruising and flood-spore entry through stem scars.
    evidence:
    - source_id: umass-cp08
      relation: supports
      locator: Water Harvesting
    - source_id: umass-diseases
      relation: supports
      locator: Fruit Rot
    - source_id: umass-harvest-bmp
      relation: supports
      locator: Water-harvested Beds
  - id: fresh-freeze-storage
    kind: recommendation
    statement: 'Sort and discard wrinkled or soft berries, refrigerate sound unwashed fresh fruit up to 2 weeks in ordinary cold trays (or up to 4 weeks in crisper bags, and 2 to 3 months in cool commercial fresh common storage), and blot washed berries completely dry before freezing in headspace containers or trays for up to 12 months.'
    quantity:
      property: home_freezer_storage_limit
      value: 12
      unit: month
    applicability:
      conditions: Sound dry-harvested berries; wet surface moisture left before freezing causes skin blistering and clumping.
    evidence:
    - source_id: psu-preserving-cranberries
      relation: supports
      locator: Fresh Cranberries / Freezing Cranberries
    - source_id: umass-cp08
      relation: supports
      locator: Dry Harvesting
  - id: investigate
    kind: recommendation
    statement: 'Distinguish cranberry decline by spatial pattern and stem/fruit inspection: scrape runner bark in sunken wet dieback patches for olive-green to dark-brown Phytophthora necrosis; separate mid-to-late-summer scattered salt-and-pepper upright death with intact roots (Phomopsis upright dieback or heat drought stress) from advancing circular arcs on dry ridges (fairy ring) and upright witches-broom non-fruiting shoots (false blossom phytoplasma); classify soft elastic blossom-end "poppers" (end rot), dry black 8-week fruit (black rot), bull’s-eye field lesions (early rot), or sticky viscid decay.'
    applicability:
      conditions: Field and storage diagnostic triage before fertilizing or applying fungicides.
    evidence:
    - source_id: umass-diseases
      relation: supports
      locator: Fruit Rot / Phytophthora Root Rot / Fairy Ring Disease
    - source_id: uw-upright-dieback
      relation: supports
      locator: Upright Dieback vs. Uprights Dying Back / Diagnosing the Problem
    - source_id: umaine-fruit-rot
      relation: supports
      locator: Symptoms / Pre-Harvest / Post-Harvest Storage rots
    - source_id: umaine-false-blossom
      relation: supports
      locator: Notes About False Blossom
  - id: sauce-canning-prep
    kind: recommendation
    statement: 'Cook fresh or unthawed frozen cranberries to a full boil so natural pectin and acid release to gel sauces (dried fruit lacks pectin for gelling), and process canned cranberry sauces or conserves in a boiling-water or atmospheric steam canner using tested acid recipes.'
    applicability:
      conditions: Home kitchen processing and pantry storage.
    evidence:
    - source_id: psu-preserving-cranberries
      relation: supports
      locator: Cooking with Cranberries / Cranberry Sauce / Canning Cranberries
  relations:
  - predicate: applies_to
    target: /crops/cranberry.md
---

# Harvest, diagnose, and store cranberries

Follow these steps to pick [cranberry](../crops/cranberry.md) beds at peak keeping quality, isolate bed diseases cleanly, and hold fresh or frozen fruit.

## Readiness and dry vs. wet harvest branches

<a id="readiness-cues"></a>
Cranberries mature from bottom to top along each upright roughly 80 days after full bloom (mid-September through early November); pick at good ruby-red cultivar color while berries remain firm and glossy rather than overripe.[^umass-cp08] Early coloring (`Early Black`, `Ben Lear`) differs markedly from later cultivars (`Howes`, `Pilgrim`).[^umass-cp08]

<a id="dry-harvest-protocol"></a>
**Dry-harvest route (home beds & commercial fresh market):** Wait until morning dew, frost moisture, or light rain completely clears—often an afternoon window around 1 to 4 p.m.—before combing or scooping vines.[^cccga-dry-harvest][^mofga-cranberries-2] Rough-screen leaves and cut runners promptly, drop-test or run a bounce separator so dense sound berries bounce over dividers while rotten or bruised berries drop out, and wash or sterilize tines and boots between beds so infected *Phytophthora* roots or fairy-ring runner fragments are not dragged to clean beds.[^mofga-cranberries-2][^umass-harvest-bmp][^umass-cp08] Follow commercial dry-harvests with a clean-up flood where containment dikes allow, to relieve picking stress and skim fallen inoculum leaf litter.[^umass-harvest-bmp]

<a id="wet-harvest-processing"></a>
**Wet-harvest route (diked commercial processing bogs):** Flood the bed 5 to 6 inches deep and pass rotating water reels ("beaters") over the canopy so buoyant four-chambered fruit snap free and float to floating booms and pumps.[^umass-cp08] Because water-reel impact bruises berries and flood water carries fruit-rot spores directly into stem ends and micro-punctures, never store wet-reeled fruit long-term for fresh table sale; move it rapidly to freezing or processing, and schedule floodwater movement so clean beds are harvested before *Phytophthora*-infested beds.[^umass-diseases][^umass-harvest-bmp][^umass-cp08]

## Storage, freezing, and culinary processing

<a id="fresh-freeze-storage"></a>
Sort and discard wrinkled or soft berries, refrigerate sound unwashed fresh fruit up to 2 weeks in ordinary cold trays (or up to 4 weeks in crisper bags, and 2 to 3 months in cool commercial fresh common storage), and blot washed berries completely dry before freezing in headspace containers or trays for up to 12 months.[^psu-preserving-cranberries][^umass-cp08] Residual wash water on frozen skins causes blistering and solid clumps.[^psu-preserving-cranberries]

<a id="sauce-canning-prep"></a>
Cook fresh or unthawed frozen cranberries to a full boil so natural pectin and acid release to gel sauces (dried fruit lacks pectin for gelling), and process canned cranberry sauces or conserves in a boiling-water or atmospheric steam canner using tested acid recipes.[^psu-preserving-cranberries]

## Diagnostics and field investigation

<a id="investigate"></a>
Do not automatically add nitrogen when cranberry patches stall or brown:

- **Sunken, water-puddling patches with premature late-summer reddening or slow spring green-up:** Scrape the outer bark off underground runners at the transition margin—olive-green to dark-brown internal wood necrosis confirms *Phytophthora* root rot rather than simple nitrogen shortage.[^umass-diseases] Fix low spots with tile drainage and coarse sand before replanting clean vines.[^umass-diseases]
- **Mid-to-late-summer scattered dead yellow-orange-brown uprights mixed among healthy green uprights ("salt-and-pepper" pattern):** Examine roots—if feeder roots and runner wood remain sound and stems are not chewed by girdler larvae, suspect *Phomopsis vaccinii* upright dieback emerging out of summer heat or drought stress rather than May–June winter injury.[^uw-upright-dieback]
- **Outwardly expanding circular arcs of dead vines on higher, drier ridges:** Check for fairy ring (expands ~1–2 ft/year while centers slowly re-vine); sterilize dry-picking gear and irrigate early mornings without ponding low pockets.[^umass-diseases]
- **Upward-pointing sterile flowers and witches'-broom uprights:** Suspect blunt-nosed leafhopper-vectored false blossom phytoplasma; rogue or mow out infected patches because no chemical cure exists.[^umaine-false-blossom][^umass-diseases]
- **Field and storage fruit rot symptoms:** Separate bull's-eye concentric preharvest rings (early rot, *Phyllosticta vaccinii*) from blossom-end elastic gas-filled "poppers" (end rot, *Godronia*/*Fusicoccum*), firm dry black storage mummies after ~8 weeks (black rot, *Allantophomopsis*/*Strasseria*), and soft sticky decay (*Phomopsis* viscid rot).[^umaine-fruit-rot][^umass-diseases] Open canopies, moderate ammonium N, and 5–50% bloom protectants matter because sprays applied after berry sizing cannot cure established infections.[^umaine-fruit-rot][^umass-diseases]

[^umass-cp08]: [UMass Extension CP-08 — Cranberry Production: A Guide for Massachusetts](https://www.umass.edu/agriculture-food-environment/sites/ag.umass.edu/files/pdf-doc-ppt/cranberry_production_guide.pdf).
[^umass-harvest-bmp]: [UMass CAFE — Harvest and Post-harvest Management BMP](https://www.umass.edu/agriculture-food-environment/sites/ag.umass.edu/files/pdf-doc-ppt/bmp_harvest_and_post-harvest_management_2000.pdf).
[^mofga-cranberries-2]: [MOFGA — Cranberries Part 2 (Organic Dry Harvest and Bounce Cleaning)](https://www.mofga.org/resources/cranberries/cranberries-2/).
[^cccga-dry-harvest]: [Massachusetts Cranberries (CCCGA) — How Cranberries Grow: Dry Harvest](https://www.cranberries.org/dry-harvest).
[^umass-diseases]: [UMass CAFE — Cranberry Diseases](https://www.umass.edu/agriculture-food-environment/services/pesticide-education/massachusetts-pesticide-certification-manual-cranberries-category-no-30/cranberry-diseases).
[^uw-upright-dieback]: [UW-Madison Plant Pathology — Upright Dieback vs. Uprights Dying Back](https://fruit.wisc.edu/wp-content/uploads/sites/36/2011/05/Upright-dieback-vs.-Uprights-dying-back.pdf).
[^umaine-fruit-rot]: [UMaine Cooperative Extension — Fruit Rot](https://extension.umaine.edu/cranberries/grower-services/diseases/fruit-rot/).
[^umaine-false-blossom]: [UMaine Cooperative Extension — Cranberry False Blossom Disease](https://extension.umaine.edu/cranberries/grower-services/diseases/cranberry-false-blossom-disease/).
[^psu-preserving-cranberries]: [Penn State Extension — Preserving Cranberries](https://extension.psu.edu/preserving-cranberries).
