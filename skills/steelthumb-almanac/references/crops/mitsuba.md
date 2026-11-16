---
type: Crop
title: 'Mitsuba (Cryptotaenia japonica)'
description: Cool-woodland shade Apiaceae herb grown for crisp trifoliate stems, roots, and parsley-celery-cilantro aromatics; rapid heat bolting, fresh-seed establishment, and slug/lookalike cautions.
status: draft
sources:
  - id: grin_cryptotaenia
    title: 'USDA ARS GRIN-Global — Cryptotaenia japonica Hassk.'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=12535'
  - id: ncsu_mitsuba
    title: 'NC State Extension Plant Toolbox — Cryptotaenia japonica'
    resource: 'https://plants.ces.ncsu.edu/plants/cryptotaenia-japonica/'
  - id: rhs_mitsuba
    title: 'RHS — Cryptotaenia japonica Plant Details'
    resource: 'https://www.rhs.org.uk/plants/42344/cryptotaenia-japonica/details'
  - id: imazu_oda_1964
    title: 'Imazu & Oda (1964) — Cultivated and Wild Mitsuba (Cryptotaenia japonica), JJSHS 33(2):117–124'
    resource: 'https://www.jstage.jst.go.jp/article/jjshs1925/33/2/33_2_117/_pdf'
  - id: nippon_mitsuba
    title: 'Nippon.com — Mitsuba: An Aromatic Leaf (Nemitsuba, Itomitsuba, Kirimitsuba)'
    resource: 'https://www.nippon.com/en/articles/-/13945'
  - id: pfaf_mitsuba
    title: 'Plants For A Future — Cryptotaenia japonica'
    resource: 'https://pfaf.org/user/plant.aspx?LatinName=Cryptotaenia+japonica'
  - id: bplant_canadensis
    title: 'bplant.org — Native Comparison: Honewort (Cryptotaenia canadensis)'
    resource: 'https://bplant.org/plant/75'
  - id: baker_creek_mitsuba
    title: 'Baker Creek Heirloom Seeds — Japanese Mitsuba'
    resource: 'https://www.rareseeds.com/products/parsley-japanese-mitsuba'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop_group: leaf-and-stem
  claims:
    - id: mitsuba-taxon-habit
      kind: descriptive
      statement: 'Mitsuba (Cryptotaenia japonica Hassk., Apiaceae) is a clump-forming shade herb native to temperate East Asia (USDA Zones 4–8, tolerating short freezes down to -10°C) that maintains perennial crowns via basal clonal ramets even as individual bolted flower stalks (>90 cm) die after seed set; cultivars divide into early-bolting Kansai Ao-mitsuba and late-bolting Kanto Shirokuki-mitsuba.'
      quantity:
        property: winter_minimum_survival_temp
        unit: degC
        value: -10
      evidence:
        - source_id: grin_cryptotaenia
          relation: supports
        - source_id: rhs_mitsuba
          relation: supports
        - source_id: ncsu_mitsuba
          relation: supports
        - source_id: imazu_oda_1964
          relation: supports
        - source_id: pfaf_mitsuba
          relation: supports
        - source_id: bplant_canadensis
          relation: qualifies
    - id: mitsuba-shade-moisture
      kind: descriptive
      statement: 'Cryptotaenia japonica thrives in cool partial, dappled, or deep woodland shade with consistently moist, well-drained, organic-rich soil (tolerating acid to alkaline pH); full hot sunlight or drought quickly turns leaves yellow and bitter, stunts growth, and accelerates summer bolting.'
      evidence:
        - source_id: ncsu_mitsuba
          relation: supports
        - source_id: pfaf_mitsuba
          relation: supports
        - source_id: baker_creek_mitsuba
          relation: supports
        - source_id: bplant_canadensis
          relation: qualifies
    - id: mitsuba-cultivation-forms
      kind: descriptive
      statement: 'Japanese culinary growers distinguish outdoor root-earthed spring Nemitsuba (pungent, crisp), hydroponic green Itomitsuba, and dark-forced blanched Kirimitsuba (tender white stems low in bitterness for raw garnishes).'
      evidence:
        - source_id: nippon_mitsuba
          relation: supports
        - source_id: imazu_oda_1964
          relation: qualifies
    - id: mitsuba-diagnostics-safety
      kind: descriptive
      statement: 'Scout outdoors for heavy slug and snail feeding on emerging shoots, and check indoor/damp plantings for whiteflies and gray mold; handle sap cautiously if prone to Apiaceae contact dermatitis, verify 3-leaflet toothed identity before eating wild self-sowns, and limit raw consumption to normal culinary garnish amounts.'
      evidence:
        - source_id: ncsu_mitsuba
          relation: supports
        - source_id: pfaf_mitsuba
          relation: supports
        - source_id: bplant_canadensis
          relation: qualifies
---

**Mitsuba** (*Cryptotaenia japonica* Hassk.)—literally *"three-leaf"* Japanese honeywort or wild parsley—is a crisp, aromatic cool-shade Apiaceae perennial prized for bright parsley-celery-cilantro flavor across stems, trifoliate leaves, roots, and seeds.

## Botany, Cultivar Types, and Cool-Shade Ecology

<a id="mitsuba-taxon-habit"></a>
USDA GRIN and RHS recognize *Cryptotaenia japonica* Hassk. (native across Japan, China, Korea, Taiwan, and the southern Kuriles) as an East Asian species related to—yet taxonomically distinct from—North American woodland honewort *C. canadensis*, distinguished by larger flowers and fewer blossoms per umbellet[^grin_cryptotaenia][^rhs_mitsuba][^bplant_canadensis]. Hardy roughly across USDA Zones `4–8` (withstanding short frosts to `-10°C`), plants carry foliage rosettes `~15–45 cm` high topped in summer by `90+ cm` (`3+ ft`) white flower stalks[^ncsu_mitsuba][^pfaf_mitsuba][^baker_creek_mitsuba]. Like *C. canadensis*, individual bolted stalks die back after ripening seed while basal vegetative buds (`ramets`) perpetuate the clump[^ncsu_mitsuba][^bplant_canadensis]. Classic Japanese horticulture (Imazu & Oda) splits edible green upright cultivars into two bolting groups: early-bolting **Kansai Ao-mitsuba** versus late-bolting **Kanto Shirokuki-mitsuba** suited to extended cool-spring leaf harvests[^imazu_oda_1964].

<a id="mitsuba-shade-moisture"></a>
**Heat, Sun, and Moisture Sensitivity:** Unlike heat-loving culinary herbs, wild *C. japonica* inhabits shaded mountain streamsides[^nippon_mitsuba][^pfaf_mitsuba]. NC State Extension Toolbox and PFAF both document that partial, dappled, or deep woodland shade with consistently moist (never stagnant or parched), organic-rich, drained clay, loam, or sandy soil (`acid`, `neutral`, or `alkaline`) sustains tall emerald stems—whereas hot full sun or soil drought stresses crowns into prostrate, yellowed, bitter foliage that bolts prematurely into seed[^ncsu_mitsuba][^pfaf_mitsuba][^baker_creek_mitsuba]. *(Note: occasional retail seed-packet "Full sun" icons conflict with woodland shade evidence and apply poorly outside cool maritime summers.)*

<a id="mitsuba-cultivation-forms"></a>
In Japan, growers tailor shading and blanching to produce three market forms[^nippon_mitsuba]:
- ***Nemitsuba*:** Outdoor spring beds earthed up at the stem base to blanch crisp white lower petioles, harvested with whole clean edible roots intact[^nippon_mitsuba].
- ***Itomitsuba*:** Hydroponically grown slender green shoots harvested year-round with sponge root-plugs[^nippon_mitsuba].
- ***Kirimitsuba*:** Dark-forced greenhouse stalks cut rootless with low bitterness for delicate raw garnishes[^nippon_mitsuba].

## Quick Reference

| Topic | Operational Summary | Authoritative Claim / Guide |
| --- | --- | --- |
| **Material** | Cultivated green *C. japonica* seed (`Kanto` late-bolt types slow bolting vs `Kansai` or purple-tinged wild/ornamental lines); use **fresh seed** (`~1–2 yr` viability). | [`#mitsuba-taxon-habit`](#mitsuba-taxon-habit), [Establish Mitsuba](../procedures/establish-mitsuba.md) |
| **Site, Soil & pH** | Dappled/partial to deep shade; consistently moist, humus-rich, drained soil (`acid–neutral–alkaline`); mulch to cool roots and hold moisture. | [`#mitsuba-shade-moisture`](#mitsuba-shade-moisture), [Establish Mitsuba](../procedures/establish-mitsuba.md) |
| **Planting & Spacing** | Sow shallowly (`~6 mm` / `1/4 in`) at `20–25°C` (`3–10 d` germ in cultivars; cold-stratify `5°C` `10–60 d` for wild/dormant lots); space `15–30 cm` (`6–12 in`). | [Establish Mitsuba](../procedures/establish-mitsuba.md) |
| **Care & Shade/Bolting** | Water evenly in warm snaps; snap premature `3 ft` flower stalks (or reserve a corner to self-sow fresh clumps); ridge spring soil gently to blanch stems if making *Nemitsuba*. | [Harvest Mitsuba](../procedures/harvest-mitsuba.md) |
| **Diagnostics / Investigate** | **Leaves yellowing, bitter & prostrate:** full sun/heat/drought stress -> shade & irrigate. **Ragged spring shoots:** slugs/snails -> protect emerging crowns. **Indoor webbing/mold:** whiteflies & gray mold -> thin/ventilate. | [`#mitsuba-shade-moisture`](#mitsuba-shade-moisture), [`#mitsuba-diagnostics-safety`](#mitsuba-diagnostics-safety) |
| **Harvest & Postharvest** | Cut-and-come-again outer trifoliate petioles from `50–69 d` above central crown; consume fresh raw or brief `<1–2 min` finish (`suimono`, `oyakodon`); autumn/spring roots for *kinpira*. | [Harvest Mitsuba](../procedures/harvest-mitsuba.md) |
| **Safety & Lookalikes** | **Apiaceae caution:** rare contact dermatitis from repeated sap contact & digestive upset in excessive doses; never confuse wild Apiaceae when foraging uncultivated plants. | [`#mitsuba-diagnostics-safety`](#mitsuba-diagnostics-safety) |
| **Sources & Gaps** | 11 inspected sources across USDA GRIN, NC State, UAF, JJSHS 1964, Nippon.com, RHS, PFAF, Fedco, Baker Creek, AONSK; packet boilerplate errors excluded. | [Research Dossier](../sources/mitsuba-research.md) |

## Pests, Diagnostics, and Apiaceae Handling Caution

<a id="mitsuba-diagnostics-safety"></a>
Slugs and snails heavily target tender emerging spring foliage outdoors and require early slug barriers around young transplants[^ncsu_mitsuba][^pfaf_mitsuba]. Under protected greenhouse culture or dense damp stands, scout undersides for whiteflies and soft brown *Botrytis* gray mold rot[^ncsu_mitsuba]. On human safety, NC State Extension notes low-severity poison/contact-dermatitis flagging (historically documented in PFAF comments referencing skin irritation from repeated heavy leaf handling and advising against ingesting massive quantities), alongside general Apiaceae sensitivity and wild-umbellifer lookalike prudence if harvesting naturalized seedlings outside labeled garden beds[^ncsu_mitsuba][^pfaf_mitsuba][^bplant_canadensis].

---
[^grin_cryptotaenia]: [USDA ARS GRIN-Global — *Cryptotaenia japonica* Hassk.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=12535)
[^ncsu_mitsuba]: [NC State Extension Plant Toolbox — *Cryptotaenia japonica*](https://plants.ces.ncsu.edu/plants/cryptotaenia-japonica/)
[^rhs_mitsuba]: [RHS — *Cryptotaenia japonica* Plant Details](https://www.rhs.org.uk/plants/42344/cryptotaenia-japonica/details)
[^imazu_oda_1964]: [Imazu & Oda (1964) — Cultivated and Wild Mitsuba, *JJSHS* PDF](https://www.jstage.jst.go.jp/article/jjshs1925/33/2/33_2_117/_pdf)
[^nippon_mitsuba]: [Nippon.com — Mitsuba (*Nemitsuba*, *Itomitsuba*, *Kirimitsuba*)](https://www.nippon.com/en/articles/-/13945)
[^pfaf_mitsuba]: [Plants For A Future — *Cryptotaenia japonica*](https://pfaf.org/user/plant.aspx?LatinName=Cryptotaenia+japonica)
[^bplant_canadensis]: [bplant.org — Native Comparison: Honewort (*Cryptotaenia canadensis*)](https://bplant.org/plant/75)
[^baker_creek_mitsuba]: [Baker Creek Heirloom Seeds — Japanese Mitsuba](https://www.rareseeds.com/products/parsley-japanese-mitsuba)
