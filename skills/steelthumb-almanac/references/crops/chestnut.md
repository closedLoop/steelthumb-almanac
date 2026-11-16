---
title: 'Chestnut (Castanea spp.)'
type: Crop
status: draft
summary: 'Temperate tree nut genus prized for low-fat, starchy chestnuts that require species blight selection, 2+ compatible cross-pollinators, and cold-humid apple-like postharvest storage.'
tags:
  - fruit-and-nut
  - temperate-tree-nut
  - agroforestry
  - cross-pollinated
  - perishable-starchy-nut
sources:
  - id: mu_af1007
    title: 'Growing Chinese Chestnuts in Missouri (AF1007-2022)'
    resource: 'https://extension.missouri.edu/media/wysiwyg/Extensiondata/Pub/pdf/agguides/agroforestry/af1007.pdf'
    publisher: University of Missouri Center for Agroforestry
    year: 2022
  - id: ucanr_8010
    title: 'Chestnut Culture in California (Publication 8010)'
    resource: 'https://ucanr.edu/sites/default/files/2010-06/18994.pdf'
    publisher: University of California Agriculture and Natural Resources
    year: 2000
  - id: ucfs_8406
    title: 'Nuts: Safe Methods for Consumers to Handle, Store, and Enjoy (ANR Publication 8406)'
    resource: 'https://ucfoodsafety.ucdavis.edu/sites/g/files/dgvnsk7366/files/inline-files/44384.pdf'
    publisher: University of California Agriculture and Natural Resources
    year: 2010
  - id: rhs_blight
    title: 'Sweet chestnut blight'
    resource: 'https://www.rhs.org.uk/disease/chestnut-blight'
    publisher: Royal Horticultural Society
  - id: rhs_check
    title: 'Check a sweet chestnut'
    resource: 'https://www.rhs.org.uk/science/help-our-research/check-a-sweet-chestnut'
    publisher: Royal Horticultural Society
  - id: fr_check
    title: 'Check a sweet chestnut this spring and summer'
    resource: 'https://www.forestresearch.gov.uk/news/check-a-sweet-chestnut-this-spring-and-summer/'
    publisher: Forest Research UK
  - id: purdue_aesculus
    title: 'Aesculus hippocastanum (Horsechestnut)'
    resource: 'https://www.arboretum.purdue.edu/explorer/plants/62/'
    publisher: Purdue University Arboretum
  - id: tacf_brownrot
    title: "Impact of 'brown rot' caused by Gnomoniopsis castanea on chestnut fruits during the post-harvest process: critical phases and proposed solutions"
    resource: 'https://tacf.org/wp-content/uploads/2021/07/PostHarvestSterilizationToControlChestnutBrownRot.pdf'
    publisher: 'Journal of the Science of Food and Agriculture (archived by The American Chestnut Foundation)'
    year: 2021
steelthumb:
  ontology_version: '0.2'
  license: MIT
  taxon: 'Castanea spp. (Fagaceae)'
  crop_group: fruit-and-nut
  claims:
    - id: blight-resistance-by-species
      kind: descriptive
      statement: 'Susceptibility to chestnut blight (Cryphonectria parasitica) and Phytophthora root rot varies sharply across Castanea species: C. mollissima (Chinese) is highly blight-tolerant and PRR-tolerant, C. crenata (Japanese) shows intermediate blight tolerance and some PRR resistance, C. sativa (European) has low blight tolerance and PRR susceptibility in humid eastern regions, and C. dentata (American) is highly susceptible to both.'
      evidence:
        - source_id: mu_af1007
          relation: supports
          note: 'Species resistance and cold-hardiness comparison for Missouri and eastern North America'
        - source_id: ucanr_8010
          relation: supports
          note: 'Species table rating C. dentata none, C. sativa very little, C. crenata some, and C. mollissima very resistant to blight'
        - source_id: rhs_blight
          relation: qualifies
          note: 'Notes hypovirulent mycovirus (CHV1) reduces blight severity on C. sativa in parts of Europe'
    - id: soil-ph-drainage
      kind: recommendation
      statement: 'Site chestnuts in full sun on deep, well-drained loam or sandy loam with slightly acidic soil pH (5.5 to 6.5), avoiding heavy clay, high water tables, calcareous soils, and frost pockets.'
      quantity:
        property: soil_pH
        min: 5.5
        max: 6.5
        unit: pH
      evidence:
        - source_id: mu_af1007
          relation: supports
        - source_id: ucanr_8010
          relation: qualifies
          note: 'California plantings tolerate slightly broader pH if well-drained, though alkaline soils induce iron chlorosis'
    - id: cross-pollination-and-pollen-sterility
      kind: recommendation
      statement: 'Plant at least two genetically distinct, bloom-overlapping pollen-fertile Castanea cultivars within 200 ft (61 m) for wind-driven cross-pollination, and never pair only pollen-sterile large-nut hybrids such as Colossal.'
      quantity:
        property: max_pollinizer_distance
        value: 200
        unit: ft
      evidence:
        - source_id: mu_af1007
          relation: supports
        - source_id: ucanr_8010
          relation: supports
          note: 'Documents astamine/pollen-sterile Colossal needing Nevada or Silverleaf pollinizers at 1 per 8-10 trees upwind'
    - id: wet-starchy-perishable-storage
      kind: descriptive
      statement: 'Fresh chestnuts are starchy, low-fat nuts (~44% water, ~49% carbohydrate, ~1% fat) rather than oil-rich nuts, so they mold or dry into rock-hard kernels at room temperature and must be refrigerated rapidly at 32 to 40 F (0 to 4 C) with high humidity.'
      quantity:
        property: water_content_fresh
        value: 44
        unit: percent
      evidence:
        - source_id: ucanr_8010
          relation: supports
        - source_id: ucfs_8406
          relation: supports
          note: 'Compares fresh chestnut handling to potatoes and apples, noting mold within 2 weeks above 50 F'
        - source_id: mu_af1007
          relation: supports
    - id: blight-and-gall-wasp-diagnostics
      kind: descriptive
      statement: 'Distinguish chestnut blight (orange-brown sunken or swollen bark cankers with yellow-orange fruiting pustules, buff mycelial fans under bark, and epicormic shoots sprouting below the canker) from Asian chestnut gall wasp galls and internal Gnomoniopsis brown rot inside sound-looking shells.'
      evidence:
        - source_id: rhs_blight
          relation: supports
        - source_id: fr_check
          relation: supports
        - source_id: tacf_brownrot
          relation: supports
    - id: toxic-horse-chestnut-distinction
      kind: descriptive
      statement: 'Never confuse true edible chestnuts (Castanea spp., alternate simple toothed leaves, densely bristled burs, tufted nuts) with toxic horse chestnut or buckeye seeds (Aesculus hippocastanum, opposite palmate leaves, sparsely spined leathery husks, smooth untufted conkers), which are poisonous to humans and livestock.'
      evidence:
        - source_id: rhs_check
          relation: supports
        - source_id: purdue_aesculus
          relation: supports
---

# Chestnut (*Castanea* spp.)

Sweet and orchard **chestnuts** are temperate hardwood trees in the family Fagaceae (*Castanea* spp.), grown for starchy, subtly sweet kernels distinct from oil-dense nuts such as pecan or walnut[^mu_af1007][^ucfs_8406]. (Note: *Eleocharis dulcis*, "Chinese water chestnut," is an unrelated aquatic sedge tuber rather than a tree nut.)

Orchard outcomes hinge on three core decisions: choosing blight-tolerant species matched to local disease pressure[^mu_af1007][^ucanr_8010], pairing **two or more pollen-fertile cultivars** for wind cross-pollination[^mu_af1007][^ucanr_8010], and refrigerating harvested nuts promptly in high-humidity cold storage rather than warm room-temperature bins[^ucfs_8406][^ucanr_8010].

## Quick Reference Card

| Aspect | Practical Specification | Primary Basis |
| --- | --- | --- |
| **Material** | Chinese (*C. mollissima*, Hardy Zones 5–8), European (*C. sativa*), Japanese (*C. crenata*), *sativa×crenata* / *mollissima* hybrids, American (*C. dentata*); clonal grafted cultivars or selected seedlings | [^mu_af1007][^ucanr_8010] |
| **Site / Soil / pH** | Full sun, elevated air/water drainage (no frost pockets or wet clay); deep loam/sandy loam, **pH 5.5–6.5** (avoid calcareous/high-pH iron-chlorosis soils) | [^mu_af1007][^ucanr_8010] |
| **Planting & Spacing** | `40–50 ft` permanent spacing (or `30 × 30 ft` semi-intensive thinned diagonally to `42 × 42 ft`, then `50 × 50 ft`; `20–40 ft` in arid California); plant **2+ compatible cultivars within 200 ft** (`1` pollinizer per `8–10` trees upwind); check for **pollen-sterile** hybrids (`'Colossal'`) | [^mu_af1007][^ucanr_8010] |
| **Care / Training** | White latex trunk paint on lower south/west side against winter sunscald; deer/rodent tree guards; inspect spring buds and trunks; watch for scion/rootstock graft incompatibility | [^mu_af1007][^ucanr_8010] |
| **Diagnostics / Investigate** | **Chestnut blight** (*Cryphonectria parasitica*): sunken/swollen orange-brown cankers, pinhead orange pustules, buff mycelial fans under bark, epicormic shoots below canker. **Gall wasp** (*Dryocosmus kuriphilus*): `5–20 mm` spring bud/leaf-midrib galls. **Brown rot** (*Gnomoniopsis castanea*): hidden internal kernel decay inside clean-looking shells | [^rhs_blight][^fr_check][^tacf_brownrot] |
| **Harvest & Postharvest** | Sept–Oct bur drop; pick off ground every **1–2 days** wearing leather gloves (`~44%` fresh water, `~49%` carb, `~1%` fat); refrigerate immediately at **`32–40 °F` (`0–4 °C`)** & high RH in vented/closed plastic bags (`1–3 months`), or shell & freeze at `0 °F` (`-18 °C`) `>= 1 yr` | [^mu_af1007][^ucanr_8010][^ucfs_8406] |
| **Safety / Lookalikes** | **Do not eat *Aesculus hippocastanum* ("horse chestnut / conker"):** opposite palmate leaves, thick knobby husks with sparse stiff spines, smooth glossy round seeds — **toxic**. True *Castanea* has alternate simple toothed leaves, densely bristled hedgehog burs, and tufted flattened-sided nuts | [^rhs_check][^purdue_aesculus] |
| **Sources & Gaps** | 8 verified primary sources; U.S. cultivar trials & regional rootstock-compatibility tables vary between humid Midwest/East and dry Western production | [Research dossier](../sources/chestnut-research.md) |

## Linked Workflow Guides

- [Establish and Manage Chestnut Orchards](../procedures/establish-chestnut.md) — site selection, species/blight trade-offs, cross-pollination layout, planting, and orchard diagnostics.
- [Harvest, Cure, and Store Chestnuts](../procedures/harvest-chestnut.md) — spiny bur collection cadence, optional cool-water curing or warm-water weevil/brown-rot baths, and refrigerated humid storage.
- [Chestnut Research Sources](../sources/chestnut-research.md) — primary institutional literature, blight/postharvest evidence, and open gaps.

## Key Claims & Botanical Context

### Species Blight Resistance & Adaptation

<a id="blight-resistance-by-species"></a>Chestnut species diverge sharply in disease tolerance and winter cold hardiness[^mu_af1007][^ucanr_8010]:

- ***Castanea mollissima* (Chinese chestnut):** Widely used in humid eastern and midwestern North America because of strong genetic tolerance to both chestnut blight (*Cryphonectria parasitica*) and *Phytophthora cinnamomi* root rot, paired with cold hardiness down to `-20 °F` (`-28.9 °C`) and compact orchard stature (`30–40 ft` in orchard settings)[^mu_af1007][^ucanr_8010].
- ***Castanea crenata* (Japanese chestnut):** Carries moderate blight tolerance (lower than *C. mollissima*) and useful root-rot resistance, though cold hardiness is weaker and nuts often require peeling of astringent pellicles[^mu_af1007][^ucanr_8010].
- ***Castanea sativa* (European/sweet chestnut):** Prized for large, clean-peeling nuts and tall timber form, yet carries very little blight resistance and is susceptible to *Phytophthora* root rot in warm wet soils east of the Rockies[^mu_af1007][^ucanr_8010]. Commercial culture remains viable in blight-free or blight-isolated dry-summer regions such as California[^ucanr_8010], and in parts of Europe where hypovirulent *CHV1* mycoviruses naturally weaken *C. parasitica* cankers[^rhs_blight].
- ***Castanea dentata* (American chestnut) & chinkapins:** Native eastern North American species exhibit little to no practical resistance to blight or root rot (`C. dentata` killed back repeatedly by cankers in orchard settings unless bred/backcrossed)[^mu_af1007][^ucanr_8010].

### Site, Soil, and Cross-Pollination

<a id="soil-ph-drainage"></a>Root rot driven by *Phytophthora cinnamomi* makes internal soil drainage non-negotiable: choose upland slopes or deep sandy-loam/loam profiles at **pH 5.5–6.5** and avoid frost pockets or calcareous sites prone to iron chlorosis[^mu_af1007][^ucanr_8010]. California growers on mild-climate sites sometimes tolerate slightly broader mineral soils provided drainage stays rapid and leaf iron is monitored[^ucanr_8010].

<a id="cross-pollination-and-pollen-sterility"></a>Chestnuts are monoecious yet functionally **self-incompatible**, relying mainly on wind (supplemented marginally by insects) to move pollen from cream-colored catkins to female pistillate flowers at the base of bisexually arranged catkins[^mu_af1007][^ucanr_8010]. Plant **at least two genetically distinct cultivars with overlapping bloom within `200 ft` (`61 m`)** — or interplant `1` pollinizer per `8–10` main-crop trees upwind[^mu_af1007][^ucanr_8010]. Crucially, major *C. sativa × C. crenata* commercial hybrids such as `'Colossal'` produce **pollen-sterile** (astamine) catkins and therefore set zero crop if paired only with another pollen-sterile clone; pair them with proven pollenizers such as `'Silverleaf'` or `'Nevada'`[^ucanr_8010].

### Perishable Wet-Starchy Composition & Storage

<a id="wet-starchy-perishable-storage"></a>Fresh chestnuts differ fundamentally from high-lipid tree nuts (pecans, walnuts, stone pine kernels): raw kernels contain roughly **`44%` water, `49%` carbohydrate, `4%` protein, and only `1%` fat** (`40–55%` fresh moisture range across cultivars)[^ucanr_8010]. Left at room temperature (`> 50 °F` / `10 °C`), fresh chestnuts typically develop surface mold within **2 weeks** or lose water (`> 1%` weight/day in warm moving air) and turn rock-hard and unroastable[^ucfs_8406][^ucanr_8010]. Refrigerate within **1–2 days** of harvest at `32–40 °F` (`0–4 °C`, commercial optimum `32–33 °F`) and `>= 90%` relative humidity in ventilated or closed plastic bags — maintaining moisture without anaerobic fermentation — for **1–3 months**, or peel and freeze at `0 °F` (`-18 °C`) for **1 year or longer**[^ucfs_8406][^ucanr_8010][^mu_af1007].

### Disease & Pest Diagnostics vs Toxic Lookalike

<a id="blight-and-gall-wasp-diagnostics"></a>Inspect bark and buds systematically each spring and summer:

- **Chestnut blight (*Cryphonectria parasitica*):** Look for sunken or swollen orange-brown cankers splitting the bark lengthwise, pinhead yellow-orange spore pustules erupting in bark fissures, pale buff fan-shaped fungal mycelium beneath the outer bark, dead wilted foliage flags above the girdle, and clusters of healthy epicormic water sprouts erupting directly *below* the canker[^rhs_blight][^fr_check].
- **Asian chestnut gall wasp (*Dryocosmus kuriphilus*):** Inspect swelling buds and midribs in late spring for `5–20 mm` round green-to-pink galls that deform shoots and depress nut set[^fr_check][^rhs_check].
- **Brown rot (*Gnomoniopsis castanea*, syn. *G. smithogilvyi*):** Causes chalky-to-dark-brown internal kernel necrosis inside externally clean-looking shells during storage; warm-water baths around `50 °C` (`122 °F`) for `45 min` followed by cooling can inactivate internal *G. castanea* inoculum, though temperatures above `50 °C` degrade flavor and external storage molds still require clean cold storage[^tacf_brownrot].

<a id="toxic-horse-chestnut-distinction"></a>Foragers and home growers must never confuse edible *Castanea* with **horse chestnut (*Aesculus hippocastanum*, Sapindaceae)** or buckeyes: *Aesculus* bears **opposite palmate leaves** (5–7 leaflets radiating from one point) and leathery green capsules with short sparse conical spines containing smooth glossy round "conkers" with no apical tassel, and is **poisonous/toxic** to humans and animals[^rhs_check][^purdue_aesculus]. Edible *Castanea* has **alternate simple coarsely toothed leaves** and densely needle-spined "hedgehog" burs enclosing 2–3 flattened-sided nuts tipped with a pointed hair tuft[^rhs_check].

[^mu_af1007]: University of Missouri Center for Agroforestry, AF1007-2022: <https://extension.missouri.edu/media/wysiwyg/Extensiondata/Pub/pdf/agguides/agroforestry/af1007.pdf>
[^ucanr_8010]: UC ANR Publication 8010: <https://ucanr.edu/sites/default/files/2010-06/18994.pdf>
[^ucfs_8406]: UC ANR Publication 8406: <https://ucfoodsafety.ucdavis.edu/sites/g/files/dgvnsk7366/files/inline-files/44384.pdf>
[^rhs_blight]: RHS Sweet chestnut blight: <https://www.rhs.org.uk/disease/chestnut-blight>
[^rhs_check]: RHS Check a sweet chestnut: <https://www.rhs.org.uk/science/help-our-research/check-a-sweet-chestnut>
[^fr_check]: Forest Research UK Check a sweet chestnut: <https://www.forestresearch.gov.uk/news/check-a-sweet-chestnut-this-spring-and-summer/>
[^purdue_aesculus]: Purdue Arboretum *Aesculus hippocastanum*: <https://www.arboretum.purdue.edu/explorer/plants/62/>
[^tacf_brownrot]: Morales-Rodriguez et al. (2021) / TACF *Gnomoniopsis* Brown Rot: <https://tacf.org/wp-content/uploads/2021/07/PostHarvestSterilizationToControlChestnutBrownRot.pdf>
