---
type: Crop
title: 'Sweet Cicely (Myrrhis odorata)'
description: Hardy deep-taprooted cool-shade Apiaceae perennial rich in sweet anise-scented anethole, propagated via fresh autumn or cold-stratified seed and strictly separated from deadly Conium maculatum hemlock lookalikes.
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
  crop_group: herb-spice-flower
  claims:
    - id: sweet-cicely-taxon-perennial
      kind: descriptive
      statement: 'Myrrhis odorata (L.) Scop. (garden myrrh, sweet chervil, European sweet cicely) is a hardy deep-taprooted Apiaceae perennial (USDA Zones 3–7; 0.9–1.8 m / 3–6 ft tall by 0.6–1.5 m spread), distinct from native North American Osmorhiza species also called sweet cicely.'
      evidence:
        - source_id: grin_myrrhis
          relation: supports
        - source_id: rhs_myrrhis
          relation: supports
        - source_id: cornell_myrrhis
          relation: supports
        - source_id: botsoc_scot
          relation: supports
    - id: sweet-cicely-anethole-sweetness
      kind: descriptive
      statement: 'Crushed leaves, stems, young taproots, and unripe green spindle seeds of Myrrhis odorata contain volatile anethole, yielding a strong sweet aniseed flavor used traditionally to soften tart fruits with minimal added sugar.'
      evidence:
        - source_id: botsoc_scot
          relation: supports
        - source_id: foraging_sweet_cicely
          relation: supports
        - source_id: mu_g6470
          relation: supports
        - source_id: gobotany_myrrhis
          relation: supports
    - id: sweet-cicely-deadly-hemlock-lookalikes
      kind: descriptive
      statement: 'Sweet cicely belongs to Apiaceae and must never be harvested ambiguously by leaf cut alone due to fatal lookalikes including Conium maculatum (poison hemlock, containing respiratory-paralyzing coniine alkaloids); confirm all four positive markers—strong aniseed scent, downy-hairy green unspotted hollow stems, soft hairy 2–3-pinnate leaves often with whitish paint-splodge patches, and long 12–25 mm deeply ribbed spindle fruits.'
      evidence:
        - source_id: foraging_sweet_cicely
          relation: supports
        - source_id: botsoc_scot
          relation: supports
        - source_id: gobotany_myrrhis
          relation: supports
        - source_id: ncsu_conium
          relation: supports
        - source_id: usda_conium
          relation: supports
        - source_id: isu_conium
          relation: supports
    - id: sweet-cicely-site-pests
      kind: descriptive
      statement: 'Establish in partial or dappled cool shade (such as north foundations or open woodland edges) on deep, damp yet well-drained organic soil across pH 4.5–7.4; deadhead excess flower umbels to control ready self-seeding.'
      quantity:
        property: soil_pH_range
        unit: pH
        min: 4.5
        max: 7.4
      evidence:
        - source_id: cornell_myrrhis
          relation: supports
        - source_id: mu_g6470
          relation: supports
        - source_id: botsoc_scot
          relation: qualifies
---

**Sweet cicely** (*Myrrhis odorata* (L.) Scop.) is a deeply taprooted, early-emerging European perennial herb valued for its naturally sweet aniseed-scented feathery foliage, green seed pods, and shaded perennial vigor.

> [!CAUTION]
> **Deadly Apiaceae Lookalike Warning:** *Myrrhis odorata* grows in moist partial shade and disturbed hedgebanks where **poison hemlock (*Conium maculatum*)** also establishes—a lethal plant containing piperidine alkaloids (`coniine`, `gamma-coniceine`) that cause respiratory paralysis and fatal human poisoning when leaves, roots, or seeds are mistaken for parsley, parsnip, or anise[^usda_conium][^ncsu_conium][^isu_conium]. Never sample unlabeled wild umbels without verifying **all four** positive traits below[^foraging_sweet_cicely][^botsoc_scot].

## Botanical Identity, Sweetness, and Lookalike Safety

<a id="sweet-cicely-taxon-perennial"></a>
USDA GRIN and RHS recognize *Myrrhis odorata* (L.) Scop. (Apiaceae; garden myrrh, sweet chervil) as a long-lived European mountain-pasture perennial (archaeophyte across Britain and occasionally naturalized in cool North America) hardy across USDA Zones `3–7`, forming large feathery clumps `0.9–1.8 m` (`3–6 ft`, up to `2 m` in flower) tall and `0.6–1.5 m` (`2–5 ft`) wide above a thick tapering taproot[^grin_myrrhis][^rhs_myrrhis][^cornell_myrrhis][^gobotany_myrrhis]. North American gardeners must distinguish cultivated European *M. odorata* from native North American woodland *Osmorhiza* species that share the vernacular name `"sweet cicely"`[^botsoc_scot].

<a id="sweet-cicely-anethole-sweetness"></a>
Botanical Society of Scotland notes that *Myrrhis odorata* is among the earliest flowering European Apiaceae and owes its lingering sweet licorice/aniseed aroma to **anethole** (the same sweet essential oil dominant in *Pimpinella anisum* and *Foeniculum vulgare*), allowing cooks to sweeten stewed tart apples, rhubarb, and gooseberries without extra cane sugar[^botsoc_scot][^mu_g6470][^foraging_sweet_cicely].

<a id="sweet-cicely-deadly-hemlock-lookalikes"></a>
| Feature | Sweet Cicely (*Myrrhis odorata*) | Poison Hemlock (*Conium maculatum*) — DEADLY |
| --- | --- | --- |
| **Crushed Odor** | Intense, sweet **aniseed / licorice** scent throughout leaves, stems, and seeds[^botsoc_scot][^foraging_sweet_cicely][^gobotany_myrrhis]. | Foul, **mousy / musty** odor when crushed; zero aniseed smell[^ncsu_conium]. |
| **Stem Texture & Color** | Hollow green circular stems covered in **downy plain hairs**; **NO purple spots**[^gobotany_myrrhis][^foraging_sweet_cicely]. | Smooth, completely **hairless (`glabrous`), waxy-bloomed** hollow stems speckled with **purple or red blotches/spots**[^ncsu_conium][^isu_conium][^usda_conium]. |
| **Foliage Markings & Feel** | Soft, **hairy** 2–3× pinnate ferny leaves often marked with irregular **whitish/grey paint-splodge patches**[^foraging_sweet_cicely][^botsoc_scot]. | Hairless, uniformly dark glossy green finely dissected leaves (`no white blotches`)[^ncsu_conium][^isu_conium]. |
| **Fruits / Seeds** | Long (`12–25 mm`), slender, **deeply ridged/grooved spindle mericarps** ripening green to dark brown-black with persistent apical styles[^gobotany_myrrhis][^foraging_sweet_cicely]. | Small, ovoid, laterally compressed green->gray-brown fruits with wavy/knobby ribs (`no 25 mm spindle elongation`)[^ncsu_conium][^usda_conium]. |

## Quick Reference

| Topic | Operational Summary | Authoritative Claim / Guide |
| --- | --- | --- |
| **Material** | Freshly collected *M. odorata* seed or young divided crown eyes (`not Osmorhiza`); verify dry commercial seed receives cold moist chill before spring sowing. | [`#sweet-cicely-taxon-perennial`](#sweet-cicely-taxon-perennial), [Establish Sweet Cicely](../procedures/establish-sweet-cicely.md) |
| **Site, Soil & pH** | Partial/dappled shade or cool north wall shelter; deep, damp, well-drained humus-rich soil (`pH 4.5–7.4`). | [`#sweet-cicely-site-pests`](#sweet-cicely-site-pests), [Establish Sweet Cicely](../procedures/establish-sweet-cicely.md) |
| **Stratification & Spacing** | Sow fresh autumn seed outdoors immediately **or** cold-moist stratify `60–120 d` (`2–4 mo`) at `1–5°C` before `~18°C` emergence (`14–42 d`); space `60–150 cm` (`2–5 ft`). | [Establish Sweet Cicely](../procedures/establish-sweet-cicely.md) |
| **Care & Division** | Keep cool-moist until deep taproot anchors; divide young crowns (`>= 1 eye/bud`) spring/fall; deadhead spent umbels to boost leafy vigor & contain self-seeding. | [Establish Sweet Cicely](../procedures/establish-sweet-cicely.md), [Harvest Sweet Cicely](../procedures/harvest-sweet-cicely.md) |
| **Diagnostics / Investigate** | Check midsummer yellowing in hot dry sun -> add shade/water. Check slow stored-seed failure -> chilled stratification needed (not rotten seed unless mushy). **Zero-doubt check** against smooth purple-spotted hemlock before harvest. | [`#sweet-cicely-deadly-hemlock-lookalikes`](#sweet-cicely-deadly-hemlock-lookalikes), [`#sweet-cicely-site-pests`](#sweet-cicely-site-pests) |
| **Harvest & Postharvest** | Pick fresh leaves (`best sweet aroma pre-bloom`) spring–fall; crisp unripe green `12–25 mm` grooved seeds early summer for fruit stews/candies; fresh autumn seed directly back to soil. | [Harvest Sweet Cicely](../procedures/harvest-sweet-cicely.md) |
| **Safety & Lookalikes** | **HIGH-RISK LOOKALIKE FAMILY (Apiaceae):** Confirm downy hairy unspotted green stems + white leaf splodges + sweet aniseed odor vs smooth purple-spotted foul-smelling *Conium maculatum*. | [`#sweet-cicely-deadly-hemlock-lookalikes`](#sweet-cicely-deadly-hemlock-lookalikes) |
| **Sources & Gaps** | 11 fetched sources (GRIN, RHS, Cornell, MU, UAF, Go Botany, BotSoc Scot, NC State, USDA ARS, ISU, UK ID); excludes empty `mobot` 302. | [Research Dossier](../sources/sweet-cicely-research.md) |

## Site Ecology

<a id="sweet-cicely-site-pests"></a>
Cornell Home Gardening and Missouri Extension note that *M. odorata* flourishes in moist, organic-rich, well-drained loam across `pH 4.5–7.4` in partial or light dappled shade (`north foundation exposures` suit hot summers well)[^cornell_myrrhis][^mu_g6470]. Botanical Society of Scotland observes it thrives in fertile hedgerows and riverbanks while avoiding extreme drought or stagnant wet extremes[^botsoc_scot]. Once established, clumps need minimal feeding and self-seed profusely if umbels mature undisturbed—trim flower stalks after green-seed harvest whenever containment is preferred[^cornell_myrrhis].

---
[^grin_myrrhis]: [USDA ARS GRIN-Global — *Myrrhis odorata* Taxon Detail](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=102117)
[^rhs_myrrhis]: [RHS — *Myrrhis odorata* Plant Details](https://www.rhs.org.uk/plants/11303/myrrhis-odorata/details)
[^cornell_myrrhis]: [Cornell Home Gardening — Sweet Cicely](http://www.gardening.cornell.edu/homegardening/sceneb847.html)
[^mu_g6470]: [MU Extension G6470 — Growing Herbs at Home](https://extension.missouri.edu/publications/g6470)
[^gobotany_myrrhis]: [Native Plant Trust Go Botany — *Myrrhis odorata*](https://gobotany.nativeplanttrust.org/species/myrrhis/odorata/)
[^botsoc_scot]: [Botanical Society of Scotland — Sweet Cicely](https://botsoc.scot/2022/04/10/plant-of-the-week-11th-april-2022-sweet-cicely-myrrhis-odorata/)
[^foraging_sweet_cicely]: [Foraging Course Company — Sweet Cicely Identification](https://www.foragingcoursecompany.co.uk/post/foraging-guide-sweet-cicely)
[^ncsu_conium]: [NC State Extension Plant Toolbox — Poison Hemlock (*Conium maculatum*)](https://plants.ces.ncsu.edu/plants/conium-maculatum/)
[^usda_conium]: [USDA ARS — Poison Hemlock (*Conium maculatum*)](https://www.ars.usda.gov/pacific-west-area/logan-ut/poisonous-plant-research/docs/poison-hemlock-conium-maculatum/)
[^isu_conium]: [ISU Extension — Poison Hemlock](https://crops.extension.iastate.edu/encyclopedia/poison-hemlock)
