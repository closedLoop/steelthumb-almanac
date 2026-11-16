---
type: Source
title: 'Research Dossier — Sweet Cicely (Myrrhis odorata)'
description: Botanical, germination/dormancy, extension cultivation, anethole chemistry, and deadly Apiaceae lookalike (Conium maculatum) sources supporting Myrrhis odorata.
status: draft
sources:
  - id: grin_myrrhis
    title: 'USDA ARS GRIN-Global — Myrrhis odorata (L.) Scop.'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=102117'
  - id: rhs_myrrhis
    title: 'RHS — Myrrhis odorata Plant Details'
    resource: 'https://www.rhs.org.uk/plants/11303/myrrhis-odorata/details'
  - id: cornell_myrrhis
    title: 'Cornell Home Gardening — Sweet Cicely (Myrrhis odorata)'
    resource: 'http://www.gardening.cornell.edu/homegardening/sceneb847.html'
  - id: mu_g6470
    title: 'University of Missouri Extension G6470 — Growing Herbs at Home'
    resource: 'https://extension.missouri.edu/publications/g6470'
  - id: uaf_herb_book
    title: 'UAF Cooperative Extension — Alaska Herb Book (FNH-00026 Table 1, p. 11)'
    resource: 'https://www.uaf.edu/news/archives/wordpress-images/2015/01/Herb-Book-11-3-14.pdf'
  - id: gobotany_myrrhis
    title: 'Native Plant Trust Go Botany — Myrrhis odorata (L.) Scop.'
    resource: 'https://gobotany.nativeplanttrust.org/species/myrrhis/odorata/'
  - id: botsoc_scot
    title: 'Botanical Society of Scotland — Myrrhis odorata (Sweet Cicely)'
    resource: 'https://botsoc.scot/2022/04/10/plant-of-the-week-11th-april-2022-sweet-cicely-myrrhis-odorata/'
  - id: foraging_sweet_cicely
    title: 'Foraging Course Company — Sweet Cicely (Myrrhis odorata) Identification'
    resource: 'https://www.foragingcoursecompany.co.uk/post/foraging-guide-sweet-cicely'
  - id: ncsu_conium
    title: 'NC State Extension Plant Toolbox — Poison Hemlock (Conium maculatum)'
    resource: 'https://plants.ces.ncsu.edu/plants/conium-maculatum/'
  - id: usda_conium
    title: 'USDA ARS Poisonous Plant Research — Poison Hemlock (Conium maculatum)'
    resource: 'https://www.ars.usda.gov/pacific-west-area/logan-ut/poisonous-plant-research/docs/poison-hemlock-conium-maculatum/'
  - id: isu_conium
    title: 'Iowa State University Extension — Poison Hemlock Identification'
    resource: 'https://crops.extension.iastate.edu/encyclopedia/poison-hemlock'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: source-sweet-cicely-dormancy-bounds
      kind: descriptive
      statement: 'Cornell, MU G6470, UAF Extension, and Botanical Society of Scotland converge on fresh autumn sowing vs deep winter chill (60–120 d moist cold stratification per UAF Table 1), explaining why warm spring sowing of dry glossy stored seed routinely stalls up to 90+ days.'
      evidence:
        - source_id: uaf_herb_book
          relation: supports
        - source_id: cornell_myrrhis
          relation: supports
        - source_id: mu_g6470
          relation: supports
        - source_id: botsoc_scot
          relation: qualifies
    - id: source-sweet-cicely-homonym-lookalike
      kind: descriptive
      statement: 'Taxonomy and lookalike evidence keeps Eurasian Myrrhis odorata strictly distinct from native North American Osmorhiza species sharing the common name "sweet cicely" and contrasts its four-part signature directly against deadly Conium maculatum piperidine-alkaloid poison hemlock.'
      evidence:
        - source_id: botsoc_scot
          relation: supports
        - source_id: grin_myrrhis
          relation: supports
        - source_id: ncsu_conium
          relation: supports
        - source_id: usda_conium
          relation: supports
        - source_id: isu_conium
          relation: supports
---

This dossier documents primary horticultural, botanical, seed-dormancy, and toxicology sources grounding [Sweet cicely](../crops/sweet-cicely.md), [Establish Sweet Cicely](../procedures/establish-sweet-cicely.md), and [Harvest and Prepare Sweet Cicely](../procedures/harvest-sweet-cicely.md).

## Evidence Assessment and Exclusions

<a id="source-sweet-cicely-dormancy-bounds"></a>
Establishment recommendations synthesize three US land-grant extensions (Cornell, Missouri G6470, and UAF Table 1) with RHS and Botanical Society of Scotland observations: Cornell stresses fresh seed sowing and refrigerator moist peat/sand stratification potting immediately upon radicle break, UAF quantifies `2–4 months` (`60–120 d`) cold stratification + `14–42 d` emergence at `65°F` (`~18°C`), and BotSoc Scotland adds practical explanation for slow dry stored seed (`~90 d` sluggish emergence from water-leachable inhibitors and shiny hardened seed coats)[^cornell_myrrhis][^mu_g6470][^uaf_herb_book][^rhs_myrrhis][^botsoc_scot].

<a id="source-sweet-cicely-homonym-lookalike"></a>
Taxonomy and lookalike diagnostics pair USDA ARS GRIN-Global (`Myrrhis odorata (L.) Scop.`) and Botanical Society of Scotland nomenclature separation (keeping Eurasian *M. odorata* distinct from North American *Osmorhiza* species also called "sweet cicely") with Go Botany (`12–25 mm` dry 2-mericarp schizocarps, plain unhooked stem hairs, sheathing alternate 2–3× pinnate blades) and Foraging Course Company (`white/grey paint splodges`, `downy circular hollow stems`, `persistent fruit styles`) directly against three US institutional *Conium maculatum* safety records (`NC State`, `USDA ARS`, `Iowa State`)[^grin_myrrhis][^botsoc_scot][^gobotany_myrrhis][^foraging_sweet_cicely][^ncsu_conium][^usda_conium][^isu_conium]. Several candidate web pages were explicitly **excluded** after fetch inspection failed quality checks: Missouri Botanical Garden (`taxonid=276029`) returned an HTTP 302 empty shell, Oxford Plants 400 truncated inside navigation markup before the species profile, PlantAtlas 2020 rendered JavaScript-empty, and MDPI (`2073-4395/13/5/1250`) returned HTTP 403.

## Remaining Knowledge Gaps

- **Open-access laboratory morphophysiological dormancy (`MPD`) germination curve:** Peer-reviewed MDPI/seed-ecology embryogenesis paper returned HTTP 403 -> exact warm-plus-cold alternation temperature thresholds (`e.g., 1°C vs 5°C embryo elongation timing`) rely on UAF/Cornell horticultural windows -> inspect open-access *Myrrhis odorata* embryo-growth germination studies.
- **Additional poisonous umbellifer lookalike table (*Aethusa cynapium*, *Anthriscus sylvestris*, *Cicuta* spp.):** Current lookalike differentiation centers on the top fatal hazard (*Conium maculatum*) plus *Osmorhiza* nomenclature -> expand comparative field key to distinguish fool's parsley and cow parsley when leaf white blotches are weak or faded.
- **Sugar-reduction culinary ratio & heat-zone upper limit (`Zones 8+`):** Cornell defines hardiness `Zones 3–7`; formal upper heat/humidity melt thresholds in southeastern Zone `7b–8` gardens remain anecdotal.

---
[^grin_myrrhis]: [USDA ARS GRIN-Global — *Myrrhis odorata*](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=102117)
[^rhs_myrrhis]: [RHS — *Myrrhis odorata* Plant Details](https://www.rhs.org.uk/plants/11303/myrrhis-odorata/details)
[^cornell_myrrhis]: [Cornell Home Gardening — Sweet Cicely](http://www.gardening.cornell.edu/homegardening/sceneb847.html)
[^mu_g6470]: [MU Extension G6470 — Growing Herbs at Home](https://extension.missouri.edu/publications/g6470)
[^uaf_herb_book]: [UAF Cooperative Extension — Alaska Herb Book (FNH-00026 Table 1, p. 11)](https://www.uaf.edu/news/archives/wordpress-images/2015/01/Herb-Book-11-3-14.pdf)
[^gobotany_myrrhis]: [Native Plant Trust Go Botany — *Myrrhis odorata*](https://gobotany.nativeplanttrust.org/species/myrrhis/odorata/)
[^botsoc_scot]: [Botanical Society of Scotland — Sweet Cicely](https://botsoc.scot/2022/04/10/plant-of-the-week-11th-april-2022-sweet-cicely-myrrhis-odorata/)
[^foraging_sweet_cicely]: [Foraging Course Company — Sweet Cicely Identification](https://www.foragingcoursecompany.co.uk/post/foraging-guide-sweet-cicely)
[^ncsu_conium]: [NC State Extension Plant Toolbox — Poison Hemlock (*Conium maculatum*)](https://plants.ces.ncsu.edu/plants/conium-maculatum/)
[^usda_conium]: [USDA ARS — Poison Hemlock (*Conium maculatum*)](https://www.ars.usda.gov/pacific-west-area/logan-ut/poisonous-plant-research/docs/poison-hemlock-conium-maculatum/)
[^isu_conium]: [ISU Extension — Poison Hemlock](https://crops.extension.iastate.edu/encyclopedia/poison-hemlock)
