---
type: Source
title: 'Hardy Kiwi (Actinidia arguta) Research Register'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: src-hk-regional-pruning-split
      kind: descriptive
      statement: >-
        Regional extension guides disagree on dormant pruning months for A. arguta: western
        Oregon recommends December to January pruning before late-winter sap rise, whereas
        Minnesota extension advises mid-to-late autumn pruning after soil freezes to avoid severe
        sap bleeding from late-winter wounds.
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: umn-kiwiberry
          relation: qualifies
    - id: src-hk-open-gaps
      kind: descriptive
      statement: >-
        Primary extension manuals document trellis load engineering, pollination ratios, and
        Brix windows for 'Ananasnaya', but lack standardized cultivar-by-cultivar chilling hour
        thresholds, minimum Brix cutoffs for newer red-fleshed/early selections, and systematic
        home-garden pruning bleed outcome data.
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: kabaluk-1997
          relation: supports
        - source_id: umn-kiwiberry
          relation: supports
sources:
  - id: osu-pnw507
    title: 'Growing Kiwifruit (PNW 507)'
    resource: 'https://ir.library.oregonstate.edu/downloads/0p096724p'
  - id: umn-kiwiberry
    title: 'Growing kiwiberry in the home garden — University of Minnesota Extension'
    resource: 'https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/kiwiberry'
  - id: cornell-hardy-kiwi
    title: 'Hardy Kiwi (Actinidia arguta) Crop Fact Sheet — Cornell Cooperative Extension'
    resource: 'http://hwwff.cce.cornell.edu/content/crop-fact-sheets/hardy-kiwi.pdf'
  - id: uw-kiwifruit
    title: 'Kiwifruit, Actinidia spp. — University of Wisconsin-Madison Horticulture'
    resource: 'https://hort.extension.wisc.edu/articles/kiwifruit-actinidia-spp/'
  - id: psu-hardy-kiwi
    title: 'Hardy Kiwi for Hearty Climes — Penn State Extension'
    resource: 'https://extension.psu.edu/programs/master-gardener/counties/adams/news/hardy-kiwi-for-hearty-climes'
  - id: kabaluk-1997
    title: 'Actinidia arguta — Characteristics Relevant to Commercial Production (Fruit Varieties Journal 51:117-122)'
    resource: 'https://journal.americanpomological.org/index.php/jofaps/article/download/2252/2256'
  - id: usda-grin-arguta
    title: 'GRIN-Global Taxon Profile: Actinidia arguta'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=1389'
---

Source catalog backing [hardy kiwi](../crops/hardy-kiwi.md) (*Actinidia arguta*), its [establishment and trellising](../procedures/establish-hardy-kiwi.md), [winter and summer pruning](../procedures/prune-hardy-kiwi.md), and [harvest and storage](../procedures/harvest-hardy-kiwi.md) procedures.

## Inspected primary sources

- **OSU Extension PNW 507** (*Growing Kiwifruit*, B.C. Strike, 2005): Primary commercial and home extension manual covering *A. arguta* vs *A. deliciosa* hardiness, spring shoot freeze lethal threshold (30 min at <=30 °F), 1 ft raised beds against >3-day waterlogging/*Phytophthora*, chloride sensitivity, industrial T-bar vs pergola specs, `'Ananasnaya'` (*A. arguta* vs Russian *A. kolomikta*) and `'Issai'` traits, 1:8–10 pollination + 3–4 beehives/acre, Dec–Jan dormant 70% pruning with 8–12 bud laterals, summer pruning, shoot-tip self-termination diagnostics, 10–14 °Brix firm vs 18–25 °Brix vine-ripe harvest, and <2 mo cold storage.[^osu-pnw507]
- **UMN Extension** (*Growing kiwiberry in the home garden*): Cold-continental climate guide contrasting autumn post-freeze pruning vs late-winter sap bleed, 1:6–8 pollination within 40–50 ft, pH 5.5–7.5 tolerance, mid-July summer pruning cutoff, cat stem protection, juglone avoidance, and 8–10 °Brix harvest.[^umn-kiwiberry]
- **Cornell Cooperative Extension** (*Hardy Kiwi Crop Fact Sheet*): Northeast cultivar performance, -30 °F dormant hardiness, 1:6 pollination ratio, and well-drained site requirements.[^cornell-hardy-kiwi]
- **UW-Madison Horticulture** (*Kiwifruit, Actinidia spp.*): Midwest home comparison of *A. arguta* vs *A. kolomikta*, 1:4 male:female ratio recommendation, and winter/spring frost risks.[^uw-kiwifruit]
- **Penn State Extension** (*Hardy Kiwi for Hearty Climes*): Trunk sunscald/frost wrap guidance and mid-Atlantic establishment notes.[^psu-hardy-kiwi]
- **Kabaluk et al. (1997)** (*Fruit Varieties Journal* 51:117–122): Four-year south coastal BC cultivar trial comparing winged 7-wire T-bar (`1.8 m × 2.1 m`), 1:6 pollination, `'Geneva'`/`'Dumbarton Oaks'`/`'Michigan State'`/`'Issai'`/`'Ananasnaya'` yields and fruit mass, `'Issai'` vitamin C (~155 mg/100 g), and 1 °C / 97% RH clamshell storage.[^kabaluk-1997]
- **USDA-ARS GRIN-Global** (*Actinidia arguta* taxon record): Nomenclature, native East Asian distribution, and common names.[^usda-grin-arguta]

## Key regional conflicts and evidence gaps

- <a id="src-hk-regional-pruning-split"></a>**Dormant pruning window:** Maritime Oregon recommends Dec–Jan winter pruning before February sap rise, whereas Minnesota warns against late-winter cuts in continental springs and recommends mid-to-late autumn pruning after soil freezes.[^osu-pnw507][^umn-kiwiberry]
- <a id="src-hk-open-gaps"></a>**Remaining gaps:** Cultivar-specific chilling hours for *A. arguta*, verified field yield response of `'Issai'` to male cross-pollination (noted anecdotally in Kabaluk 1997 as untested), and minimum Brix maturity tables across newer hardy kiwi cultivars remain open research needs.[^osu-pnw507][^kabaluk-1997][^umn-kiwiberry]

[^osu-pnw507]: Strike, B.C. (2005). Growing Kiwifruit (PNW 507). Oregon State University Extension. https://ir.library.oregonstate.edu/downloads/0p096724p
[^umn-kiwiberry]: University of Minnesota Extension. Growing kiwiberry in the home garden. https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/kiwiberry
[^cornell-hardy-kiwi]: Cornell Cooperative Extension. Hardy Kiwi (Actinidia arguta) Crop Fact Sheet. http://hwwff.cce.cornell.edu/content/crop-fact-sheets/hardy-kiwi.pdf
[^uw-kiwifruit]: University of Wisconsin-Madison Horticulture Extension. Kiwifruit, Actinidia spp. https://hort.extension.wisc.edu/articles/kiwifruit-actinidia-spp/
[^psu-hardy-kiwi]: Penn State Extension. Hardy Kiwi for Hearty Climes. https://extension.psu.edu/programs/master-gardener/counties/adams/news/hardy-kiwi-for-hearty-climes
[^kabaluk-1997]: Kabaluk, J.T., Kempler, C., & Toivonen, P.M.A. (1997). Actinidia arguta — Characteristics Relevant to Commercial Production. Fruit Varieties Journal 51(2):117–122. https://journal.americanpomological.org/index.php/jofaps/article/download/2252/2256
[^usda-grin-arguta]: USDA-ARS GRIN-Global. Actinidia arguta Taxon Profile. https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=1389
