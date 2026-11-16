---
type: Procedure
title: Harvest, Dry-Husk Store, and Prepare Cape Gooseberry
status: draft
sources:
  - id: morton_1987_cape_gooseberry
    title: 'Morton, J. 1987. Cape Gooseberry (Fruits of Warm Climates, Purdue NewCROP)'
    resource: https://hort.purdue.edu/newcrop/morton/cape_gooseberry.html
  - id: uaex_cape_gooseberry
    title: 'University of Arkansas Division of Agriculture: Physalis peruviana (Cape Gooseberry / Golden Berry)'
    resource: https://www.uaex.uada.edu/yard-garden/resource-library/plant-week/Physalis-peruviana-Cape-Gooseberry-Golden-Berry-Inca-Berry-01-12-2018.aspx
  - id: psu_ground_cherries
    title: 'Penn State Extension: Growing Ground Cherries'
    resource: https://extension.psu.edu/growing-ground-cherries
  - id: ncsu_physalis_poison
    title: 'NC State Cooperative Extension Plant Toolbox: Physalis (Solanaceae Toxicity)'
    resource: https://plants.ces.ncsu.edu/plants/physalis/
  - id: nparks_cape_gooseberry
    title: 'NParks Singapore Flora & Fauna Web: Physalis peruviana L.'
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/6/7/6742
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/cape-gooseberry.md
  claims:
    - id: cape-gooseberry-green-fruit-prohibition
      kind: recommendation
      statement: 'Pick only dry, fully straw-tan papery husks whose enclosed 1.5 to 2.5 cm berries have turned deep golden-orange; reject and never consume green unripe fruits because unripe Physalis berries contain toxic solanine and solanidine alkaloids.'
      evidence:
        - source_id: ncsu_physalis_poison
          relation: supports
          locator: 'Poison Part / Toxic Principle'
        - source_id: psu_ground_cherries
          relation: supports
          locator: 'Harvest and toxicity warning'
        - source_id: morton_1987_cape_gooseberry
          relation: supports
          locator: 'Toxicity / Harvesting'
        - source_id: uaex_cape_gooseberry
          relation: supports
          locator: 'Fruit description'
    - id: cape-gooseberry-dry-harvest-husk-storage
      kind: recommendation
      statement: 'Never harvest Cape gooseberries wet from dew or rain unless immediately sun-dried; clean dry berries left inside intact papery husks store for several months in cool, dry, ventilated containers.'
      evidence:
        - source_id: morton_1987_cape_gooseberry
          relation: supports
          locator: 'Harvesting & Keeping Quality'
        - source_id: uaex_cape_gooseberry
          relation: supports
          locator: 'Storage life'
    - id: cape-gooseberry-sticky-skin-culinary-prep
      kind: recommendation
      statement: 'Strip and discard the bitter papery calyx husk right before eating or cooking and wash the ripe berry thoroughly to remove the harmless but tacky withanolide-glycoside surface coating before serving fresh or making jams and sauces.'
      evidence:
        - source_id: uaex_cape_gooseberry
          relation: supports
          locator: 'Fruit texture & culinary use'
        - source_id: morton_1987_cape_gooseberry
          relation: supports
          locator: 'Food Uses'
        - source_id: nparks_cape_gooseberry
          relation: supports
          locator: 'Ethnobotanical Uses'
---

Dry-weather picking, toxin-safe ripeness sorting, long in-husk keeping, and kitchen prep for [Cape Gooseberry](../crops/cape-gooseberry.md).

## Timing and Pre-Pick Safety Screening

- **Season onset:** In warm-temperate summer culture, plants can begin fruiting around `70–80 days` after planting (`uaex.uada.edu`), whereas cooler northern gardens require early indoor starts because *P. peruviana* matures much slower than annual *P. pruinosa* (`10–11` weeks from seed/transplant)[^uaex_cape_gooseberry][^psu_ground_cherries].
- **Strict ripeness safety gate:** <a id="cape-gooseberry-green-fruit-prohibition"></a>Wait until each inflated balloon calyx dries from green to **pale straw-tan papery parchment** AND confirm through the husk mouth or seam that the `1.5–2.5 cm` berry inside is **completely golden-orange**[^uaex_cape_gooseberry][^morton_1987_cape_gooseberry][^nparks_cape_gooseberry]. Never eat or cook green berries—unripe *Physalis* fruits (along with leaves, stems, and bitter husks) carry toxic **solanine/solanidine alkaloids** that cause severe poisoning[^ncsu_physalis_poison][^psu_ground_cherries][^morton_1987_cape_gooseberry].

## Steps

1. **Wait for dry foliage—never pick in dew or rain:** <a id="cape-gooseberry-dry-harvest-husk-storage"></a>Allow morning dew or rain to evaporate completely before picking husks (or, if emergency-picked wet before frost, spread single-layer in sun/warm dry air immediately until parchment husks rustle dry), because trapped moisture molds stored husks quickly[^morton_1987_cape_gooseberry].
2. **Sort dropped vs. bush-picked husks:** Unlike [Ground cherry](../crops/ground-cherry.md), which drops mostly clean dry husks onto mulched soil, tall staked Cape gooseberry is commonly hand-picked off the branches by the dry husk—inspect any ground-fallen husks individually and discard split, moldy, or unripe green berries[^psu_ground_cherries][^morton_1987_cape_gooseberry].
3. **Store long-term inside intact husks:** Keep dry, defect-free berries inside their closed papery calyces in ventilated baskets or shallow boxes at cool, dry ambient or cellar temperatures; Morton and UADA both note sound husked fruit holds cleanly for **several months** without refrigeration mold when kept dry[^morton_1987_cape_gooseberry][^uaex_cape_gooseberry].
4. **Dehusk and wash right before table or kettle prep:** <a id="cape-gooseberry-sticky-skin-culinary-prep"></a>Strip off and discard the bitter inedible papery husk right before eating or cooking[^morton_1987_cape_gooseberry]. Note that goldenberry skins feel slightly sticky from natural **withanolide glycosides** inside the calyx; rinse dehusked berries briskly under cool water and dry before serving fresh, dipping in chocolate, simmering into tarts/preserves/jams, or blending savory salsas[^uaex_cape_gooseberry][^nparks_cape_gooseberry].

## Quality Checks

- Every berry entering kitchen bowls is glossy orange-gold with zero green tinge and zero husk bitterness/debris.
- Stored husked fruit rustles dry without black calyx mildew.

[^morton_1987_cape_gooseberry]: https://hort.purdue.edu/newcrop/morton/cape_gooseberry.html
[^uaex_cape_gooseberry]: https://www.uaex.uada.edu/yard-garden/resource-library/plant-week/Physalis-peruviana-Cape-Gooseberry-Golden-Berry-Inca-Berry-01-12-2018.aspx
[^psu_ground_cherries]: https://extension.psu.edu/growing-ground-cherries
[^ncsu_physalis_poison]: https://plants.ces.ncsu.edu/plants/physalis/
[^nparks_cape_gooseberry]: https://www.nparks.gov.sg/florafaunaweb/flora/6/7/6742
