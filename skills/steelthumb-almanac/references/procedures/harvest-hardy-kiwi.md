---
type: Procedure
title: 'Harvest, Ripen, and Store Hardy Kiwi (Actinidia arguta)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/hardy-kiwi.md
  claims:
    - id: hrv-hk-brix-window
      kind: recommendation
      statement: >-
        Harvest hardy kiwi berries firm for fresh shipping and cold storage once soluble solids
        reach 8 to 14 degrees Brix (10 to 14 Brix cited for Oregon commercial harvest of 'Ananasnaya';
        8 to 10 Brix in Minnesota home guidance), or allow berries to ripen on the vine up to
        18 to 25 degrees Brix for peak aroma and immediate eating.
      quantity:
        property: harvest_soluble_solids_firm
        unit: Brix
        min: 8
        max: 14
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: umn-kiwiberry
          relation: qualifies
          note: UMN allows picking at 8 to 10 Brix or soft-green stage when seeds turn black for countertop ripening.
        - source_id: kabaluk-1997
          relation: supports
    - id: hrv-hk-cold-storage-limit
      kind: recommendation
      statement: >-
        Pack intact smooth-skinned berries in shallow ventilated clamshells or flats and
        refrigerate rapidly near 0 to 2 C (32 to 35.5 F) at high relative humidity (~90 to 97%);
        unlike fuzzy kiwifruit, hardy kiwi has a short cold-storage life of less than 2 months.
      quantity:
        property: cold_storage_temperature
        unit: degC
        min: 0
        max: 2
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: kabaluk-1997
          relation: supports
    - id: hrv-hk-issai-picking-habit
      kind: descriptive
      statement: >-
        Cultivars vary in harvest ease: 'Issai' yields smaller, pointed fruit that ripen unevenly
        within clusters and benefit from sequential selective picks, whereas 'Ananasnaya' and
        'Geneva' color and size more uniformly and detach cleanly when mature.
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: kabaluk-1997
          relation: supports
    - id: hrv-hk-edible-skin-quality
      kind: descriptive
      statement: >-
        Hardy kiwi fruits weigh roughly 5 to 14 g with smooth, hairless edible skins (frequently
        developing a purple-red sun blush on exposed 'Ananasnaya' berries) and high vitamin C
        levels—exceeding 150 mg per 100 g fresh weight in 'Issai' in British Columbia evaluations.
      quantity:
        property: fruit_mass
        unit: g
        min: 5
        max: 14
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: kabaluk-1997
          relation: supports
sources:
  - id: osu-pnw507
    title: 'Growing Kiwifruit (PNW 507)'
    resource: 'https://ir.library.oregonstate.edu/downloads/0p096724p'
  - id: umn-kiwiberry
    title: 'Growing kiwiberry in the home garden — University of Minnesota Extension'
    resource: 'https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/kiwiberry'
  - id: psu-hardy-kiwi
    title: 'Hardy Kiwi for Hearty Climes — Penn State Extension'
    resource: 'https://extension.psu.edu/programs/master-gardener/counties/adams/news/hardy-kiwi-for-hearty-climes'
  - id: kabaluk-1997
    title: 'Actinidia arguta — Characteristics Relevant to Commercial Production (Fruit Varieties Journal 51:117-122)'
    resource: 'https://journal.americanpomological.org/index.php/jofaps/article/download/2252/2256'
---

[Hardy kiwi](../crops/hardy-kiwi.md) (*Actinidia arguta*) ripens far faster and has a much tighter harvest and storage window than thick-skinned fuzzy kiwifruit, making field sugar checks and gentle container handling essential.

## Harvest maturity cues and Brix indexing

1. **Test soluble solids and seed color:** Slice representative berries across sunlit and shaded canopy zones to check for dark brown-to-black seeds and measure soluble solids with a handheld refractometer.[^umn-kiwiberry][^kabaluk-1997]
2. **Choose between firm-storage and vine-ripe picking:** <a id="hrv-hk-brix-window"></a>For commercial handling or multi-week storage, pick berries while still firm at **8 to 14 °Brix** (Oregon commercial harvests of `'Ananasnaya'` target **10 to 14 °Brix**, while Minnesota home guidance harvests firm green fruit around **8 to 10 °Brix** before frost).[^osu-pnw507][^umn-kiwiberry] For immediate home eating with maximum tropical aroma, leave berries on the vine until slightly yielding to thumb pressure, when sugars climb to **18 to 25 °Brix**—accepting rapid softening and minimal shelf life.[^osu-pnw507]
3. **Account for cultivar cluster habits:** <a id="hrv-hk-issai-picking-habit"></a>Pick `'Issai'` selectively across multiple passes because berries within a single cluster soften unevenly; `'Ananasnaya'` (mid-to-late September in Oregon, October in south coastal BC) and earlier `'Geneva'` or `'Dumbarton Oaks'` color and ripen more evenly.[^osu-pnw507][^kabaluk-1997]

## Field handling and stem-free vs. pedicel-on picking

- <a id="hrv-hk-edible-skin-quality"></a>Because ripe berries weigh only **5 to 14 g** (`'Michigan State'` ~12 g, `'Geneva'`/`'Dumbarton Oaks'`/`'74-75'` 7.6–7.9 g, `'Ananasnaya'` 6–14 g) and lack protective fuzz, pick directly into shallow ventilated clamshells or shallow lug trays to prevent bottom-layer crushing.[^osu-pnw507][^kabaluk-1997]
- Avoid harvesting bruised or over-soft fruit into storage bins; thin translucent skins tear easily when stems pull flesh from underripe fruit, though clean stemless abscission becomes easier as sugars pass ~10 °Brix.[^osu-pnw507][^psu-hardy-kiwi]

## Cooling, short cold storage, and countertop ripening

1. **Cool immediately:** <a id="hrv-hk-cold-storage-limit"></a>Move filled ventilated clamshells promptly into cold storage held at **0 to 2 °C (32 to 35.5 °F)** and high humidity (~90 to 97% RH) free of ethylene gas from apples or pears.[^osu-pnw507][^kabaluk-1997]
2. **Expect <2 months total storage life:** Even under optimal refrigeration, hardy kiwi softens, dehydrates, and shrivels much sooner than *A. deliciosa* (`'Hayward'`), limiting reliable fresh storage to **less than 2 months**.[^osu-pnw507]
3. **Postharvest ripening:** Bring chilled firm fruit (picked >=8 °Brix) to room temperature (~20 °C) in covered vented containers for several days until soft to gentle finger pressure; eat berries whole once supple and aromatic (refrigerated or room-temperature ripening with an apple accelerates softening via ethylene).[^osu-pnw507][^umn-kiwiberry]

[^osu-pnw507]: Strike, B.C. (2005). Growing Kiwifruit (PNW 507). Oregon State University Extension. https://ir.library.oregonstate.edu/downloads/0p096724p
[^umn-kiwiberry]: University of Minnesota Extension. Growing kiwiberry in the home garden. https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/kiwiberry
[^psu-hardy-kiwi]: Penn State Extension. Hardy Kiwi for Hearty Climes. https://extension.psu.edu/programs/master-gardener/counties/adams/news/hardy-kiwi-for-hearty-climes
[^kabaluk-1997]: Kabaluk, J.T., Kempler, C., & Toivonen, P.M.A. (1997). Actinidia arguta — Characteristics Relevant to Commercial Production. Fruit Varieties Journal 51(2):117–122. https://journal.americanpomological.org/index.php/jofaps/article/download/2252/2256
