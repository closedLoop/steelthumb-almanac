---
type: Crop
title: 'Kumquat: Cold-Hardy Edible-Rind Citrus (Citrus japonica)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  botanical: >-
    Citrus japonica Thunb. (syn. Fortunella margarita, F. japonica, F. crassifolia, F. hindsii),
    Rutaceae
  classification: Fruit and nut trees (cold-hardy evergreen container and marginal-zone citrus)
  cultivar_note: >-
    Major fruiting types span oblong tart 'Nagami' (F. margarita), round sweet-pulped 'Meiwa'
    (F. crassifolia), cold-hardy small round 'Marumi' (F. japonica), 'Fukushu'/'Changshou',
    and thorny ornamental 'Hong Kong' (F. hindsii).
  claims:
    - id: kumquat-edible-peel-cultivars
      kind: descriptive
      statement: >-
        Kumquat (Citrus japonica) is a slow-growing 2–5 m compact citrus eaten whole because its
        sweet, fleshy, aromatic peel contrasts with a scant, tart-to-subacid 3–7-segmented pulp;
        'Meiwa' provides the sweetest fresh-eating balance whereas oblong 'Nagami' has spicier
        rind and tarter juice suited to preserves and pickling.
      quantity:
        property: mature tree height
        min: 2.0
        max: 5.0
        unit: m
      evidence:
        - source_id: grin_kumquat
          relation: supports
        - source_id: nparks_kumquat
          relation: supports
        - source_id: morton_kumquat
          relation: supports
    - id: kumquat-dormancy-cold-hardiness
      kind: descriptive
      statement: >-
        Profound winter dormancy keeps kumquats from breaking bud during midwinter warm spells,
        letting hardened in-ground trees survive -9.4 to -7.8 °C (15–18 °F; 'Meiwa' 16.3 °F in
        controlled Clemson tests) outdoors where true lemons and limes suffer severe freeze kill,
        while summer heat (26.7–37.8 °C) remains necessary for large, sweet fruit.
      quantity:
        property: outdoor winter cold survival limit
        min: -9.4
        max: -7.8
        unit: °C
      evidence:
        - source_id: morton_kumquat
          relation: supports
        - source_id: uga_b804
          relation: supports
        - source_id: clemson_1364
          relation: supports
        - source_id: uf_cold_citrus
          relation: supports
        - source_id: rhs_citrus
          relation: qualifies
    - id: kumquat-rootstock-and-spacing
      kind: recommendation
      statement: >-
        Graft kumquats onto Poncirus trifoliata (or dwarfing 'Flying Dragon' for pots and cold
        zones) rather than growing slow own-rooted cuttings or overly vigorous rough lemon; space
        trees 1.8–3.0 m apart in gardens (1.5 × 3.65 m hedged) and apply half or less the
        nitrogen rate of standard citrus.
      quantity:
        property: compact garden tree spacing
        min: 1.8
        max: 3.0
        unit: m
      evidence:
        - source_id: morton_kumquat
          relation: supports
        - source_id: nparks_kumquat
          relation: supports
        - source_id: uga_b804
          relation: supports
        - source_id: msstate_container
          relation: supports
    - id: kumquat-canker-vs-scab
      kind: descriptive
      statement: >-
        Kumquat cultivars ('Meiwa', 'Marumi', 'Nagami') are highly resistant or immune to
        bacterial citrus canker (Xanthomonas citri subsp. citri), contrasting sharply with
        susceptible Mexican lime, yet remain vulnerable to fungal citrus scab (Elsinoë fawcettii),
        algal spot, and indoor mealybugs.
      evidence:
        - source_id: morton_kumquat
          relation: supports
        - source_id: pmc_canker
          relation: supports
        - source_id: pmc_scab
          relation: supports
    - id: kumquat-harvest-thinning-keeping
      kind: recommendation
      statement: >-
        Skip routine fruit thinning on container kumquats, clip ripe golden-orange fruit with
        2–3 attached leaves only on vigorous trees (clip flush without leaf depletion on weaker
        potted or cool-climate trees), and handle thick-peeled fruit dry for sturdy short-to-medium
        fresh keeping or whole-fruit candying, pickling, and marmalade.
      evidence:
        - source_id: rhs_citrus
          relation: supports
        - source_id: morton_kumquat
          relation: supports
        - source_id: uf_citrus
          relation: supports
    - id: kumquat-hlb-quarantine
      kind: recommendation
      statement: >-
        Although cold-hardy in marginal yards, kumquats remain susceptible to Asian citrus psyllid
        and Huanglongbing (HLB); buy only certified screened nursery trees, distinguish asymmetrical
        HLB leaf mottling from micronutrient chlorosis, and never move leafed sprigs or cuttings
        across quarantine boundaries.
      evidence:
        - source_id: uf_hlb
          relation: supports
        - source_id: cct_hlb
          relation: supports
        - source_id: cct_protect
          relation: supports
        - source_id: uga_b804
          relation: supports
sources:
  - id: grin_kumquat
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10724
  - id: morton_kumquat
    resource: https://hort.purdue.edu/newcrop/morton/kumquat.html
  - id: nparks_kumquat
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/6/0/6087
  - id: uga_b804
    resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
  - id: clemson_1364
    resource: https://hgic.clemson.edu/factsheet/in-ground-citrus-production/
  - id: msstate_container
    resource: https://extension.msstate.edu/publications/growing-citrus-containers-mississippi
  - id: umd_citrus
    resource: https://extension.umd.edu/resource/growing-dwarf-citrus
  - id: rhs_citrus
    resource: https://www.rhs.org.uk/fruit/citrus/grow-your-own
  - id: uf_cold_citrus
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/cold-hardy-citrus/
  - id: uf_citrus
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/citrus/
  - id: uf_hlb
    resource: https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
  - id: pmc_canker
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11788333/
  - id: pmc_scab
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8200574/
  - id: cct_hlb
    resource: https://californiacitrusthreat.org/pest-disease/huanglongbing-quarantine/
  - id: cct_protect
    resource: https://californiacitrusthreat.org/protect-your-citrus/
---

# Kumquat: Cold-Hardy Edible-Rind Citrus (*Citrus japonica*)

<a id="kumquat-edible-peel-cultivars"></a>
Kumquat (*Citrus japonica* Thunb., treated across classic pomology as *Fortunella* spp.) is a compact, slow-growing evergreen tree `2–5 m` (`6.5–15 ft`) tall whose culinary structure inverts that of [lemon](lemon.md) and [lime](lime.md): its thick, fleshy golden-to-reddish-orange peel is sweet and spicy while its 3–7 inner segments are scant and tart-to-subacid, designed to be eaten whole raw or preserved whole[^grin_kumquat][^morton_kumquat][^nparks_kumquat]. Major cultivars diverge clearly in fruit form, thorns, sweetness, and hardiness:

- **`'Nagami'` (syn. *F. margarita*)**: Oval-oblong (`<=4.5 × 3 cm`), Oct–Mar peak season, 2–5 seeds, spicy-sweet peel paired with tart pulp; the standard commercial U.S. variety[^morton_kumquat][^uf_cold_citrus].
- **`'Meiwa'` (syn. *F. crassifolia*)**: Large round (`~4 cm`), nearly thornless, stiff folded leaves, very thick sweet peel and relatively sweet subacid 7-segment pulp often nearly seedless—**best choice for fresh out-of-hand eating** and exceptionally cold-hardy[^morton_kumquat][^clemson_1364].
- **`'Marumi'` (syn. *F. japonica*)**: Small round (`~3.2 cm`), golden thin spicy peel, slightly spiny, **more cold-tolerant than `'Nagami'`**[^morton_kumquat].
- **`'Fukushu'` (`'Changshou'`) & `'Hong Kong'` (*F. hindsii*)**: Compact container cultivars (`'Fukushu'`) and the tiny (`1.6–2 cm`), very spiny ornamental `'Hong Kong'` pot kumquat[^nparks_kumquat][^morton_kumquat].

## Quick Reference

| Aspect | Practice / Threshold | Source |
| :--- | :--- | :--- |
| **Material** | *Citrus japonica* (`'Meiwa'` sweet fresh, `'Nagami'` tart/preserves, `'Marumi'` hardy round, `'Fukushu'`); grafted on *Poncirus trifoliata* / `'Flying Dragon'` | [^grin_kumquat][^morton_kumquat][^nparks_kumquat] |
| **Site / Soil / pH** | Hot sunny summer (`26.7–37.8 °C`) builds fruit size & sweetness; full sun (`>=6–8 h` pots); well-drained soil pH `6.0–6.5` (no soggy roots) | [^morton_kumquat][^clemson_1364][^umd_citrus] |
| **Planting / Spacing / Propagules** | Garden `1.8–3.0 m` (`6–10 ft`), orchard `2.4–3.65 m` (`8–12 ft`) or `1.5 × 3.65 m` hedgerow; pot `2–3` to `15 gal` (`3–5 yr` step-up); skip own-rooted cuttings/seeds | [^uga_b804][^morton_kumquat][^msstate_container] |
| **Care / Cold / Pruning** | Profound winter dormancy survives `-9.4 to -7.8 °C` (`15–18 °F`; `'Meiwa'` `16.3 °F`) in-ground; cut N to `<=50%` of standard citrus and stop after July; skip fruit thinning in pots | [^morton_kumquat][^uga_b804][^clemson_1364][^rhs_citrus] |
| **Diagnostics / Investigate** | Immune/highly resistant to bacterial canker; monitor fungal *Elsinoë fawcettii* scab, green scurf (*Cephaleuros*), indoor mealybugs, and HLB blotchy mottle | [^morton_kumquat][^pmc_canker][^pmc_scab][^uf_hlb] |
| **Harvest & Keeping** | Clip golden-orange ripe fruit with 2–3 leaves (vigorous warm-climate trees) or flush-clip without defoliating cool/potted trees; thick peel holds shipping well; leave unwashed until eaten | [^morton_kumquat][^uf_citrus] |
| **Safety / Toxins / Quarantine** | Whole fruit eaten fresh; HLB/ACP quarantine prohibits moving leaf-sprig harvests or cuttings out of quarantine zones; watch short spines on `'Marumi'` / `'Hong Kong'` | [^morton_kumquat][^cct_hlb][^cct_protect] |
| **Sources / Gaps** | Strong cold-tolerance, canker/scab, and cultivar coverage; commercial cultivar-specific cellar cold-storage temperature/RH curves remain a documented gap (`sources/kumquat-research.md`) | — |

<a id="kumquat-dormancy-cold-hardiness"></a>
## Profound Dormancy vs Container Cold Thresholds

Unlike true [lemon](lemon.md) and [lime](lime.md)—whose buds stir quickly in warm winter breaks and freeze at `-2.2 °C` (`28 °F`) to mid-20s °F—kumquats enter a deep winter quiescence that resists flushing during midwinter warm spells[^morton_kumquat][^uga_b804]. Winter-hardened in-ground trees tolerate `-9.4 to -8.3 °C` (`15–17 °F`) in Georgia, `-8.9 °C` (`16 °F`) Oct–Mar in northern Florida, and `-8.7 °C` (`16.3 °F` on `'Meiwa'`) in controlled Clemson freeze tests (`msstate_container` rates hardened container kumquat canopies down to `18–20 °F`, though exposed container rootballs still need shelter at hard freezes `<= -2.2 °C` / `28 °F`)[^uga_b804][^uf_cold_citrus][^clemson_1364][^msstate_container]. In contrast, cool UK greenhouse growers hold indoor decorative pots `>=7 °C` (`45 °F`) in winter rather than exposing pots outdoors, noting warm `26.7–37.8 °C` summers remain critical for full sweetness and fruit size[^rhs_citrus][^morton_kumquat].

<a id="kumquat-rootstock-and-spacing"></a>
## Rootstock Choice, Reduced Feeding & Container Fruiting

Kumquats grow poorly from seed or on their own roots; graft onto *Poncirus trifoliata* (including `'Rubidoux'` and dwarfing `'Flying Dragon'`) for cold areas and patios, or sour orange / grapefruit / [calamansi](calamansi.md) in mild sites—avoiding rough lemon in moist soils where it forces overly lush, imbalance-prone growth[^morton_kumquat][^nparks_kumquat][^uga_b804][^msstate_container]. Slow-growing canopies fit tightly at `1.8–3.0 m` (`6–10 ft`) in yards or `1.5 × 3.65 m` (`5 × 12 ft`) hedgerows and require **half or less** the field nitrogen applied to vigorous citrus, halted completely after July (`Aug 1–Feb 15`) outdoors[^uga_b804][^morton_kumquat][^clemson_1364]. In containers, kumquats are self-fertile, fruit heavily for small windowsills/patios, and **do not require fruitlet thinning**, unlike large-fruited lemons[^rhs_citrus][^umd_citrus].

## Core Workflows

- **[Establish Kumquat](../procedures/establish-kumquat.md)** — Selecting *Poncirus trifoliata* / `'Flying Dragon'` stock, reduced N fertilization, `1.8–3.0 m` field spacing, pot-bound prevention in pine-bark mixes, winter dormancy vs indoor light care.
- **[Harvest and Preserve Kumquat](../procedures/harvest-kumquat.md)** — Judging full orange peel color and aroma, safe stem- vs sprig-clipping without depleting weak trees, HLB leaf-sprig quarantine rules, scab vs canker diagnosis, and whole-fruit brining/candying/50:50 calamondin marmalade.

<a id="kumquat-canker-vs-scab"></a>
<a id="kumquat-harvest-thinning-keeping"></a>
<a id="kumquat-hlb-quarantine"></a>
## Disease Contrast, Harvest Clipping & Quarantine

- **Canker Immunity vs Fungal Scab**: Controlled inoculations and field pathology confirm `'Meiwa'`, `'Marumi'`, and `'Nagami'` kumquats possess strong resistance or immunity to *Xanthomonas citri* subsp. *citri* canker[^morton_kumquat][^pmc_canker], yet damp foliage still develops raised corky *Elsinoë fawcettii* scab warts, *Cephaleuros virescens* green scurf/algal spot, and greasy spot, while indoor plants commonly harbor mealybugs[^morton_kumquat][^pmc_scab].
- **Clipping & Quarantine**: Harvest golden-orange ripe fruit with clippers rather than tearing the thick sweet rind; while traditional Florida markets clip 2–3 attached leaves or short decorative twigs, skip twig clipping on young/cool-climate potted trees to preserve photosynthetic capacity[^morton_kumquat], and **never ship leaf-and-stem sprigs out of Asian citrus psyllid or HLB quarantine areas** (`cct_hlb` mandates leaf-and-stem-free washed fruit even when sharing locally)[^cct_hlb][^uf_hlb][^cct_protect].

[^grin_kumquat]: USDA ARS GRIN-Global Taxonomy, *Citrus japonica* Thunb. (Taxon 10724), https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10724
[^morton_kumquat]: Morton, J.F. (1987), *Kumquat* (*Fortunella* sp.), Fruits of Warm Climates, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/kumquat.html
[^nparks_kumquat]: Singapore NParks Flora & Fauna Web, *Citrus japonica*, https://www.nparks.gov.sg/florafaunaweb/flora/6/0/6087
[^uga_b804]: University of Georgia Extension Bulletin 804 (rev. Oct 2024), *Citrus Fruit for Southern and Coastal Georgia*, https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
[^clemson_1364]: Clemson Cooperative Extension HGIC 1364 (May 2024), *In-Ground Citrus Production*, https://hgic.clemson.edu/factsheet/in-ground-citrus-production/
[^msstate_container]: Mississippi State University Extension Publication P2542, *Growing Citrus in Containers in Mississippi*, https://extension.msstate.edu/publications/growing-citrus-containers-mississippi
[^umd_citrus]: University of Maryland Extension, *Growing Dwarf Citrus*, https://extension.umd.edu/resource/growing-dwarf-citrus
[^rhs_citrus]: Royal Horticultural Society (RHS), *Citrus: grow your own*, https://www.rhs.org.uk/fruit/citrus/grow-your-own
[^uf_cold_citrus]: UF/IFAS Gardening Solutions, *Cold-Hardy Citrus*, https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/cold-hardy-citrus/
[^uf_citrus]: UF/IFAS Gardening Solutions, *Citrus*, https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/citrus/
[^uf_hlb]: UF/IFAS Gardening Solutions, *Citrus Greening FAQs*, https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
[^pmc_canker]: *Xanthomonas citri* subsp. *citri* resistance across 'Meiwa', 'Marumi', and 'Nagami' kumquats vs Mexican lime (PMC11788333), https://pmc.ncbi.nlm.nih.gov/articles/PMC11788333/
[^pmc_scab]: Hyun et al. (PMC8200574), *Elsinoë fawcettii* citrus scab lesion timing, https://pmc.ncbi.nlm.nih.gov/articles/PMC8200574/
[^cct_hlb]: California Citrus Threat, *Huanglongbing Quarantine*, https://californiacitrusthreat.org/pest-disease/huanglongbing-quarantine/
[^cct_protect]: California Citrus Threat, *Protect Your Citrus*, https://californiacitrusthreat.org/protect-your-citrus/
