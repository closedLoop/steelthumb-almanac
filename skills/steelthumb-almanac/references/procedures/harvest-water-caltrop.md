---
id: /procedures/harvest-water-caltrop.md
title: 'Harvest, Store, and Safely Cook Water Caltrop Nuts'
type: Procedure
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop_group: aquatic-and-specialty
  relations:
    - predicate: applies_to
      target: /crops/water-caltrop.md
  claims:
    - id: wc-harv-rosette-pick-and-cold-water-storage
      kind: recommendation
      statement: >-
        Harvest full, firm submerged nuts beneath floating rosettes in
        autumn (late September to November in subtropical culture; mid-July
        to October ripening in temperate populations) while fruits remain crisp
        and attached before abscission, and preserve short-term fresh market
        quality by storing washed whole nuts submerged in chilled water
        around 10–15 °C (keeping weight loss near 3.5% at 2 weeks) rather
        than leaving them exposed to dry room air.
      quantity:
        property: fresh_submerged_storage_temperature
        min: 10
        max: 15
        unit: degC
      evidence:
        - source_id: jans-jana-2019
          relation: supports
          note: Reports late Sept–Nov harvest in India, cultivar yield (Green Spineless 12.24 t/ha) and Red Spineless 9.6°B TSS, plus submerged 10–15 °C storage achieving 3.51% physiological weight loss at 14 days.
        - source_id: usgs-nas-trapa
          relation: supports
          note: Documents temperate fruit maturation July through October prior to autumn abscission.
        - source_id: agris-trapa-dried
          relation: supports
          note: Documents dried Trapa bispinosa kernel moisture (9.25–10.10%) and susceptibility to lesser grain borer during dry bulk storage.
    - id: wc-harv-wash-and-boil-against-flukes
      kind: recommendation
      statement: >-
        Scrub freshly harvested Trapa shells thoroughly under clean potable
        water and boil or pressure-cook whole nuts completely before cracking
        shells by hand or tool; never bite raw hulls open with the teeth or
        eat raw pond nuts because contaminated husks carry Fasciolopsis buski
        fluke metacercariae and raw kernels contain heat-labile toxins.
      evidence:
        - source_id: cdc-fasciolopsis-lifecycle
          relation: supports
          note: Confirms encysted Fasciolopsis buski metacercariae adhere to water caltrop nut surfaces until ingested during shell cracking.
        - source_id: pmc-fasciolopsis-review
          relation: supports
          note: Identifies tooth-peeling raw freshwater caltrops as a direct human fasciolopsiasis infection route.
        - source_id: pmc-fasciolopsis-2009
          relation: supports
          note: Links planorbid snail habitat and raw aquatic plant consumption to Fasciolopsis buski outbreaks.
        - source_id: pfaf-trapa-natans
          relation: supports
          note: Notes cooking destroys toxic raw seed compounds alongside killing parasites.
sources:
  - id: jans-jana-2019
    title: 'Jana et al. (2019): Improved production technology of water chestnut (Trapa natans var. bispinosa)'
    resource: https://journals.ansfoundation.org/index.php/jans/article/download/2105/1807/4752
  - id: usgs-nas-trapa
    title: 'USGS Nonindigenous Aquatic Species: Trapa natans profile (#263)'
    resource: https://nas.er.usgs.gov/queries/factsheet.aspx?SpeciesID=263
  - id: agris-trapa-dried
    title: 'FAO AGRIS: Composition and storage pests of dried Trapa bispinosa'
    resource: https://agris.fao.org/search/en/providers/122535/records/65de97df4c5aef494fdc8ba8
  - id: cdc-fasciolopsis-lifecycle
    title: 'CDC PHIL #26718: Fasciolopsis buski transmission and life cycle'
    resource: https://wwwn.cdc.gov/phil/Details.aspx?pid=26718
  - id: pmc-fasciolopsis-review
    title: 'Wu et al. (2020): Fasciolopsis buski transmission and clinical review'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7695077/
  - id: pmc-fasciolopsis-2009
    title: 'Mas-Coma et al. (2009): Fasciolopsis buski snail hosts and aquatic plant infection'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC2769220/
  - id: pfaf-trapa-natans
    title: 'Plants For A Future (PFAF): Trapa natans plant database entry'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Trapa+natans
  - id: uwsp-water-chestnut
    title: 'UW-Stevens Point Extension Lakes: Water Chestnut (Trapa natans) fact sheet'
    resource: https://www.uwsp.edu/extension-lakes/wp-content/uploads/sites/39/2026/06/18WaterChestnut.pdf
---

# Harvest, Store, and Safely Cook Water Caltrop Nuts

Use this procedure to harvest submerged [Water caltrop](../crops/water-caltrop.md) nuts at peak kernel fill, hold fresh or dried lots safely, and eliminate parasite and mechanical hazards during preparation.

## Harvest Readiness & Selective Picking

<a id="wc-harv-rosette-pick-and-cold-water-storage"></a>
Harvest full, firm submerged nuts beneath floating rosettes in autumn (late September to November in subtropical culture; mid-July to October ripening in temperate populations) while fruits remain crisp and attached before abscission, and preserve short-term fresh market quality by storing washed whole nuts submerged in chilled water around `10–15 °C` (keeping weight loss near `3.5%` at 2 weeks) rather than leaving them exposed to dry room air[^jans-jana-2019][^usgs-nas-trapa][^agris-trapa-dried].

1. **Glove up against sharp horns**: Even cultivated spineless/blunt-horned *T. bicornis* selections warrant gloves during submerged cluster picking, while accidental four-spined wild *T. natans* fruits carry ~1-inch needle-sharp barbed spines capable of puncturing shoes and skin[^uwsp-water-chestnut].
2. **Lift rosettes carefully**: Gently tilt each floating rosette sideways in water to inspect the submerged dangling nuts underneath; twist or snip ripe firm fruits cleanly off peduncles and harvest before stems senesce and drop viable seeds into the pond mud[^usgs-nas-trapa][^jans-jana-2019].
3. **Separate fresh-culinary vs. dried flour lots**:
   - **Fresh nuts**: Wash off silt immediately and hold crisp fresh nuts submerged in clean cool `10–15 °C` water (`~3.51%` weight loss over 14 days in ICAR trials; note open-access PDF tables exhibit a probable formatting typo reading `40C` where refrigerated cold water was tested alongside `10–15 °C` and `25 °C`)[^jans-jana-2019].
   - **Dried storage / flour**: Peel and dry mature kernels down to `~9–10%` moisture in sealed jars/bins—high carbohydrate content (`~76.8%`) makes improperly sealed dried lots vulnerable to lesser grain borer infestation[^agris-trapa-dried].

## Mandatory Wash & Boil Food-Safety Protocol

<a id="wc-harv-wash-and-boil-against-flukes"></a>
Scrub freshly harvested *Trapa* shells thoroughly under clean potable water and boil or pressure-cook whole nuts completely before cracking shells by hand or tool; never bite raw hulls open with the teeth or eat raw pond nuts because contaminated husks carry *Fasciolopsis buski* fluke metacercariae and raw kernels contain heat-labile toxins[^cdc-fasciolopsis-lifecycle][^pmc-fasciolopsis-review][^pmc-fasciolopsis-2009][^pfaf-trapa-natans].

4. **Scrub and cull floaters**: Brush algae, mud, and any adhering freshwater snails off whole shells under clean running potable water; discard light hollow fruits or cracked damaged nuts.
5. **Boil completely before peeling**: Simmer or boil whole intact nuts thoroughly in plenty of water (e.g., salted rolling boil until shell darkens and kernel cooks through—boiling heat inactivates encysted *F. buski* metacercariae on the husk surface as well as heat-labile raw seed toxins)[^pmc-fasciolopsis-review][^pfaf-trapa-natans].
6. **Crack safely with a nutcracker or knife**: After drained nuts cool enough to handle comfortably, cut or crack open cooked shells by hand or tool—**never use teeth** on raw or inadequately heated shells[^pmc-fasciolopsis-review].

## Containment Cleanup & Waste Handling

- **Clear unharvested drop**: In temperate outdoor ponds where *Trapa* must not persist, dredge or hand-pull all spent rosettes and stray unharvested nuts before winter freeze so dropped seed cannot form a multi-year sediment bank[^uwsp-water-chestnut][^usgs-nas-trapa].
- **Dispose shells away from waterways**: Landfill or hot-compost spent shells far from drains and wetlands.

## Sources

[^jans-jana-2019]: [Jana et al. (2019): Production technology of water chestnut](https://journals.ansfoundation.org/index.php/jans/article/download/2105/1807/4752)
[^usgs-nas-trapa]: [USGS Nonindigenous Aquatic Species: Trapa natans (#263)](https://nas.er.usgs.gov/queries/factsheet.aspx?SpeciesID=263)
[^agris-trapa-dried]: [FAO AGRIS: Composition and storage pests of dried Trapa bispinosa](https://agris.fao.org/search/en/providers/122535/records/65de97df4c5aef494fdc8ba8)
[^cdc-fasciolopsis-lifecycle]: [CDC PHIL #26718: Fasciolopsis buski life cycle](https://wwwn.cdc.gov/phil/Details.aspx?pid=26718)
[^pmc-fasciolopsis-review]: [Wu et al. (2020): Fasciolopsis buski transmission and clinical review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7695077/)
[^pmc-fasciolopsis-2009]: [Mas-Coma et al. (2009): Fasciolopsis buski snail hosts and aquatic plant infection](https://pmc.ncbi.nlm.nih.gov/articles/PMC2769220/)
[^pfaf-trapa-natans]: [Plants For A Future (PFAF): Trapa natans](https://pfaf.org/user/Plant.aspx?LatinName=Trapa+natans)
[^uwsp-water-chestnut]: [UW-Stevens Point Extension Lakes: Water Chestnut fact sheet](https://www.uwsp.edu/extension-lakes/wp-content/uploads/sites/39/2026/06/18WaterChestnut.pdf)
