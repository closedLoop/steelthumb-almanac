---
id: /procedures/harvest-konjac.md
title: 'Harvest, Dry-Store, and Process Konjac Safely into Konnyaku'
type: Procedure
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop_group: root-and-allium
  relations:
    - predicate: applies_to
      target: /crops/konjac.md
  claims:
    - id: kj-harv-natural-dieback-and-dry-winter-storage
      kind: recommendation
      statement: >-
        Wait for konjac foliage to senesce and brown completely before cutting
        or digging corms so mother reserves finish transferring into the
        glucomannan-rich daughter corm, cease all irrigation (tipping
        containers dry), lift undamaged corms carefully to block wound-borne
        Pectobacterium soft rot, and store clean bone-dry corms over winter
        around 45–50 °F (7–10 °C; respecting UW-Madison's 42–50 °F range
        while avoiding damp chilling below 45 °F that risks cellar rot).
      quantity:
        property: dormant_dry_storage_safe_floor
        min: 45
        max: 50
        unit: degF
      evidence:
        - source_id: uw-extension-konjac
          relation: supports
          note: Recommends letting foliage brown naturally, tipping containers dry, and storing completely dry in pot or dry peat moss at 42–50 °F.
        - source_id: pmc-single-leaf-growth
          relation: supports
          note: Shows late-season translocation of carbohydrates from decaying mother tissue into maturing KGM-rich daughter corms.
        - source_id: frontiers-pectobacterium-rot
          relation: supports
          note: Establishes mechanical harvest wounds plus damp storage drive rapid Pectobacterium aroidearum bacterial collapse.
        - source_id: ncsu-konjac
          relation: supports
          note: Reinforces cutting back winter moisture cleanly during dormancy to prevent rot.
    - id: kj-harv-glove-process-alkaline-konnyaku
      kind: recommendation
      statement: >-
        Never eat fresh or dried konjac tissues raw and always wear protective
        gloves when peeling, slicing, or grating corms to guard skin and eyes
        against toxic calcium oxalate raphides and druses (idioblasts up to
        650 um); convert edible corms solely by thorough washing, slicing,
        drying/milling into konjac flour (49–60% KGM) or clean grating,
        hydrating, reacting with alkaline calcium hydroxide (slaked lime),
        and boiling into coagulated ~97%-water konnyaku gel—then serve firmly
        hydrated and well-chewed.
      evidence:
        - source_id: pmc-jain-2025-kgm
          relation: supports
          note: Details washing, slicing, drying, milling steps, 650 um calcium oxalate idioblasts, and choking/GI precautions.
        - source_id: pmc-shimokawa-2025
          relation: supports
          note: Documents alkaline calcium hydroxide (Ca(OH)2) coagulation plus heat deacetylation producing firm konnyaku gel.
        - source_id: pmc-pillay-2020-poisoning
          relation: supports
          note: Records emergency vomiting and oral burns from raw A. konjac ingestion plus dried konjac noodle gastric obstruction risks.
        - source_id: pfaf-konjac
          relation: supports
          note: Summarizes traditional boiling/drying and dissolved limestone coagulation into edible konnyaku.
sources:
  - id: uw-extension-konjac
    title: 'UW-Madison Horticulture Extension: Voodoo Lily, Amorphophallus konjac'
    resource: https://hort.extension.wisc.edu/articles/voodoo-lily-amorphophallus-konjac/
  - id: pmc-single-leaf-growth
    title: 'PMC (2023): Corm carbohydrate turnover and single-leaf 4–6x expansion in A. konjac'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10619727/
  - id: frontiers-pectobacterium-rot
    title: 'Zhang et al. (2022): Pectobacterium aroidearum bacterial soft rot in A. konjac'
    resource: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2022.868709/full
  - id: ncsu-konjac
    title: 'NC State Extension Gardener Plant Toolbox: Amorphophallus konjac'
    resource: https://plants.ces.ncsu.edu/plants/amorphophallus-konjac/
  - id: pmc-jain-2025-kgm
    title: 'Jain et al. (2025): Konjac glucomannan chemistry, 650 um oxalate idioblasts, and processing'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11885276/
  - id: pmc-shimokawa-2025
    title: 'Shimokawa et al. (2025): Alkaline calcium hydroxide coagulation into konnyaku gel'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12029870/
  - id: pmc-pillay-2020-poisoning
    title: 'Pillay et al. (2020): Raw Amorphophallus konjac calcium oxalate poisoning & GI cautions'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7790319/
  - id: pfaf-konjac
    title: 'Plants For A Future (PFAF): Amorphophallus konjac database entry'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Amorphophallus+konjac
---

# Harvest, Dry-Store, and Process Konjac Safely into *Konnyaku*

Use this procedure to judge autumn dieback, safely dry-overwinter resting planting stock, and transform toxic raw [Konjac](../crops/konjac.md) corms into safe alkaline-coagulated *konnyaku*.

## Natural Senescence, Lifting & Cool-Dry Overwintering

<a id="kj-harv-natural-dieback-and-dry-winter-storage"></a>
Wait for konjac foliage to senesce and brown completely before cutting or digging corms so mother reserves finish transferring into the glucomannan-rich daughter corm, cease all irrigation (tipping containers dry), lift undamaged corms carefully to block wound-borne *Pectobacterium* soft rot, and store clean bone-dry corms over winter around `45–50 °F` (`7–10 °C`; respecting UW-Madison's `42–50 °F` range while avoiding damp chilling below `45 °F` that risks cellar rot)[^uw-extension-konjac][^pmc-single-leaf-growth][^frontiers-pectobacterium-rot][^ncsu-konjac].

1. **Let the single leaf wither completely**: Allow yellowing autumn petioles to dry back naturally rather than snipping green leaves early; cut off only dead brown stalks flush once withered, stopping all irrigation immediately[^uw-extension-konjac][^ncsu-konjac][^pmc-single-leaf-growth].
2. **Lift bruise-free or leave potted dry**: For outdoor raised beds or repotting, dig wide outside the corm radius after soil dries slightly so shovels never gouge fragile skins (*Pectobacterium aroidearum* invades freshly nicked tissue rapidly)[^frontiers-pectobacterium-rot]. Brush off dry dirt gently without washing culinary stock destined for long storage, or keep undisturbed corms inside tipped-dry pots[^uw-extension-konjac].
3. **Hold dry above chill threshold**: Bury cured, blemish-free planting corms inside barely dry peat moss, perlite, or dry open slatted crates at cool darkness around `45–50 °F` (`7–10 °C`, avoiding temperatures below `42 °F` or damp condensation) until buds reawaken in spring[^uw-extension-konjac].

## Mandatory Oxalate Detoxification & Alkaline *Konnyaku* Preparation

<a id="kj-harv-glove-process-alkaline-konnyaku"></a>
**Never eat fresh or dried konjac tissues raw** and always wear protective gloves when peeling, slicing, or grating corms to guard skin and eyes against toxic calcium oxalate raphides and druses (`idioblasts up to 650 um`); convert edible corms solely by thorough washing, slicing, drying/milling into konjac flour (`49–60% KGM`) or clean grating, hydrating, reacting with alkaline calcium hydroxide (slaked lime), and boiling into coagulated `~97%`-water *konnyaku* gel—then serve firmly hydrated and well-chewed[^pmc-jain-2025-kgm][^pmc-shimokawa-2025][^pmc-pillay-2020-poisoning][^pfaf-konjac].

4. **Glove up & isolate processing gear**: Wear waterproof kitchen gloves and wash hands/surfaces thoroughly—never rub eyes after touching peeled corm slime or grated pulp, which sheds piercing oxalate needles (`up to 650 um`) causing painful mucosal inflammation and vomiting if ingested raw[^pmc-jain-2025-kgm][^pmc-pillay-2020-poisoning].
5. **Peel, slice/dry/mill, or boil-and-grate thoroughly**: Peel clean culinary corms completely free of dark rind and buds, wash well, and either dehydrate thin slices for dry milling/sieving into refined glucomannan flour (which reduces irritating outer/idioblast oxalate fractions and concentrates `49–60%` KGM) or thoroughly pre-boil/simmer grated paste cleanly before alkaline setting[^pmc-jain-2025-kgm][^pfaf-konjac].
6. **Hydrate & coagulate with alkaline food-grade calcium hydroxide**: Whisk konjac paste or refined konjac flour steadily into water until fully swollen and smooth, stir in dissolved food-grade **calcium hydroxide (`slaked lime` / dissolved limestone)** so alkalinity deacetylates KGM acetyl groups, mold, and boil/simmer firmly into an elastic, insoluble `~97%`-water *konnyaku* block (discarding cooking water and rinsing cooled slices cleanly)[^pmc-shimokawa-2025][^pfaf-konjac].
7. **Chew thoroughly & keep water alongside**: Never swallow intact tough konjac jelly cubes unchewed (choking risk noted in regulatory reviews) and never consume dry dehydrated konjac noodles or raw supplements without abundant water (`GI obstruction / gastric bezoar hazard`)[^pmc-jain-2025-kgm][^pmc-pillay-2020-poisoning].

## Sources

[^uw-extension-konjac]: [UW-Madison Horticulture Extension: Voodoo Lily, Amorphophallus konjac](https://hort.extension.wisc.edu/articles/voodoo-lily-amorphophallus-konjac/)
[^pmc-single-leaf-growth]: [PMC10619727: Single-leaf corm turnover in A. konjac](https://pmc.ncbi.nlm.nih.gov/articles/PMC10619727/)
[^frontiers-pectobacterium-rot]: [Zhang et al. (2022): Pectobacterium aroidearum soft rot in konjac](https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2022.868709/full)
[^ncsu-konjac]: [NC State Extension Gardener: Amorphophallus konjac](https://plants.ces.ncsu.edu/plants/amorphophallus-konjac/)
[^pmc-jain-2025-kgm]: [Jain et al. (2025): Konjac glucomannan chemistry & processing](https://pmc.ncbi.nlm.nih.gov/articles/PMC11885276/)
[^pmc-shimokawa-2025]: [Shimokawa et al. (2025): Calcium hydroxide konnyaku gelation](https://pmc.ncbi.nlm.nih.gov/articles/PMC12029870/)
[^pmc-pillay-2020-poisoning]: [Pillay et al. (2020): Raw A. konjac poisoning & GI cautions](https://pmc.ncbi.nlm.nih.gov/articles/PMC7790319/)
[^pfaf-konjac]: [Plants For A Future (PFAF): Amorphophallus konjac](https://pfaf.org/user/Plant.aspx?LatinName=Amorphophallus+konjac)
