---
type: Crop
title: 'Calamansi: Compact Acid Hybrid Citrus (Citrus × microcarpa)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  botanical: >-
    Citrus × microcarpa Bunge (Citrus japonica × Citrus reticulata; syn. × Citrofortunella
    microcarpa, Citrus mitis Blanco, Citrus madurensis Lour.), Rutaceae
  classification: Fruit and nut trees (compact everbearing sour mandarin × kumquat hybrid)
  cultivar_note: >-
    Grown in Southeast Asia primarily for culinary acid juice ('calamansi') and in temperate
    continents as a self-fertile container houseplant ('calamondin', including variegated
    'Peters').
  claims:
    - id: calamansi-hybrid-identity
      kind: descriptive
      statement: >-
        Calamansi (Citrus × microcarpa) is a compact, self-fertile 2–7.5 m sour mandarin × kumquat
        hybrid with nearly spineless twigs, a deep taproot, and round 2–4.5 cm fruits combining
        very acid 6–10-segment juice (5.52% citric acid; ~47.5% juice fraction) with thin, tender,
        edible orange peel.
      quantity:
        property: mature tree height
        min: 2.0
        max: 7.5
        unit: m
      evidence:
        - source_id: grin_calamansi
          relation: supports
        - source_id: morton_calamondin
          relation: supports
        - source_id: nparks_calamansi
          relation: supports
        - source_id: da_ati_calamansi
          relation: supports
        - source_id: pmc_calamansi
          relation: supports
    - id: calamansi-cold-vs-greenhouse
      kind: descriptive
      statement: >-
        Outdoors in the US Gulf South, hardened calamansi survives near satsuma cold limits around
        -7.8 to -5.6 °C (18–22 °F; less hardy than kumquat's 15–17 °F yet much hardier than lemons
        and limes), whereas UK greenhouse schedules keep indoor decorative pots at or above 13 °C
        (55 °F) to prevent chill drop of foliage and fruit.
      quantity:
        property: outdoor hardened freeze threshold
        min: -7.8
        max: -5.6
        unit: °C
      evidence:
        - source_id: morton_calamondin
          relation: supports
        - source_id: uga_b804
          relation: supports
        - source_id: uf_cold_citrus
          relation: supports
        - source_id: msstate_container
          relation: qualifies
        - source_id: rhs_citrus
          relation: qualifies
    - id: calamansi-propagation-container-fruiting
      kind: recommendation
      statement: >-
        Propagate container calamansi by mist-rooted stem cuttings (fruiting within ~2 years at
        45–60 cm) or bud orchard trees onto calamansi seedlings, avoiding polyembryonic seed
        delay unless establishing rootstocks, and maintain steady moisture to prevent mesophyll
        leaf collapse.
      quantity:
        property: cutting-to-abundant fruiting timeline
        value: 2
        unit: years
      evidence:
        - source_id: morton_calamondin
          relation: supports
        - source_id: da_ati_calamansi
          relation: qualifies
        - source_id: msstate_container
          relation: supports
    - id: calamansi-green-vs-orange-harvest
      kind: recommendation
      statement: >-
        Harvest green-to-yellow-tinged culinary calamansi at 78–84 days after anthesis (94–101 days
        from flower bud) for peak sour juice and bright-green preserves, or hold until full orange
        color for sweeter thin edible peel and winter ornamental display without letting fruit
        turn insipid and soft.
      quantity:
        property: culinary maturity from anthesis
        min: 78
        max: 84
        unit: days
      evidence:
        - source_id: pmc_calamansi
          relation: supports
        - source_id: da_ati_calamansi
          relation: supports
        - source_id: morton_calamondin
          relation: qualifies
    - id: calamansi-clip-and-storage
      kind: recommendation
      statement: >-
        Always clip calamansi stems with scissors rather than pulling—preventing stem-end rind
        tearing—and cool quickly because unrefrigerated fruit spoils in ~1 week while cold
        storage at 8.9–10 °C (48–50 °F) and 90% RH holds quality for ~2 weeks.
      quantity:
        property: refrigerated storage duration at 48–50 °F
        value: 14
        unit: days
      evidence:
        - source_id: pmc_calamansi
          relation: supports
        - source_id: da_ati_calamansi
          relation: supports
        - source_id: morton_calamondin
          relation: supports
        - source_id: uf_cold_citrus
          relation: supports
    - id: calamansi-pest-quarantine-contrast
      kind: recommendation
      statement: >-
        Maintain awareness that calamondin shows strong canker/scab immunity in subtropical U.S.
        trials while humid Philippine orchard guidance still monitors bark borers, gummosis, scab,
        and canker; recognize its high susceptibility to Mediterranean/Caribbean fruit flies and
        comply strictly with ACP/HLB houseplant quarantine rules.
      evidence:
        - source_id: morton_calamondin
          relation: supports
        - source_id: pmc_canker
          relation: supports
        - source_id: da_ati_calamansi
          relation: qualifies
        - source_id: cct_hlb
          relation: supports
        - source_id: cdfa_acp
          relation: supports
sources:
  - id: grin_calamansi
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=313480
  - id: morton_calamondin
    resource: https://hort.purdue.edu/newcrop/morton/calamondin.html
  - id: nparks_calamansi
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/3/3351
  - id: da_ati_calamansi
    resource: https://ati2.da.gov.ph/ati-4b/content/sites/default/files/2022-12/calamansi_final.pdf
  - id: pmc_calamansi
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10146261/
  - id: pmc_canker
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11788333/
  - id: uga_b804
    resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
  - id: uf_cold_citrus
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/cold-hardy-citrus/
  - id: msstate_container
    resource: https://extension.msstate.edu/publications/growing-citrus-containers-mississippi
  - id: umd_citrus
    resource: https://extension.umd.edu/resource/growing-dwarf-citrus
  - id: rhs_citrus
    resource: https://www.rhs.org.uk/fruit/citrus/grow-your-own
  - id: uf_hlb
    resource: https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
  - id: cct_hlb
    resource: https://californiacitrusthreat.org/pest-disease/huanglongbing-quarantine/
  - id: cdfa_acp
    resource: https://www.cdfa.ca.gov/citrus/pests_diseases/acp/regulation.html
---

# Calamansi: Compact Acid Hybrid Citrus (*Citrus × microcarpa*)

<a id="calamansi-hybrid-identity"></a>
Calamansi (*Citrus × microcarpa* Bunge; mandarin *C. reticulata* × kumquat *C. japonica*), called calamondin across temperate container culture, is a slender, densely branched, lightly spined hybrid reaching `2–7.5 m` (`6.5–25 ft`) outdoors (`3–4 m` compact standard) with an unusually deep taproot and self-fertile white blossoms[^grin_calamansi][^morton_calamondin][^nparks_calamansi][^da_ati_calamansi]. Unlike thick-skinned [kumquat](kumquat.md) eaten chiefly for its sweet rind, or thin-skinned [lemon](lemon.md) and [lime](lime.md) trees grown strictly for juice, calamansi yields small `2–4.5 cm` round-oblate fruit with `47.5%` bright sour juice (`5.52%` citric acid) inside a thin, tender, sweet-aromatic peel rich in ascorbic acid (`130–173.9 mg/100 g` in peel vs `30–31.5 mg/100 g` in juice)[^morton_calamondin][^pmc_calamansi][^da_ati_calamansi].

## Quick Reference

| Aspect | Practice / Threshold | Source |
| :--- | :--- | :--- |
| **Material** | *Citrus × microcarpa* (sour mandarin × kumquat); mist-rooted cuttings (containers) or budded seedlings (orchards); variegated `'Peters'` form | [^grin_calamansi][^morton_calamondin][^da_ati_calamansi] |
| **Site / Soil / pH** | Full sun to light tropical semi-shade (`>=6–8 h` indoor sun/lights); well-drained clay-loam, sand, limestone, or `4–5 pine bark : 1 sand` (zero waterlogging) | [^nparks_calamansi][^morton_calamondin][^da_ati_calamansi][^msstate_container] |
| **Planting / Spacing / Propagules** | Tropical orchard `5 m` (`40 × 40 cm` hole, rainy-season start); container `2–3` to `15 gal`; self-fertile mist cuttings fruit at `~2 yr` | [^da_ati_calamansi][^morton_calamondin][^msstate_container] |
| **Care / Cold / Watering** | Field Satsuma-class hardiness (`-7.8 to -5.6 °C` / `18–22 °F` hardened) vs greenhouse ornamental `>=13 °C` (`55 °F`); steady moisture prevents mesophyll leaf collapse | [^uga_b804][^uf_cold_citrus][^rhs_citrus][^morton_calamondin] |
| **Diagnostics / Investigate** | Resistant to canker/scab in FL/lab assays yet monitor wet-tropic bark borers, gummosis, scab, asymmetrical HLB mottle, and Med/Caribbean fruit flies | [^morton_calamondin][^pmc_canker][^da_ati_calamansi][^uf_hlb] |
| **Harvest & Storage** | Culinary acid green/breaker pick `78–84 d` from anthesis vs orange ornamental/marmalade ripe; **clip with scissors** (short stem); `~1 wk` ambient or `14 d` at `8.9–10 °C` (`48–50 °F`), `90% RH` | [^pmc_calamansi][^morton_calamondin][^da_ati_calamansi][^uf_cold_citrus] |
| **Safety & Quarantine** | High fruit-fly host risk; strict ACP/HLB ban on moving indoor potted plants or leafed fruit across quarantine borders; use non-reactive cookware (not unlined copper) for acid preserves | [^morton_calamondin][^cct_hlb][^cdfa_acp][^da_ati_calamansi] |
| **Sources / Gaps** | Comprehensive GRIN/Morton/NParks/Philippine DA-ATI/PMC phenology coverage; US modern HLB-tolerant rootstock comparisons remain sparse (`sources/calamansi-research.md`) | — |

<a id="calamansi-cold-vs-greenhouse"></a>
## Cold Tolerance vs Greenhouse Ornamental Expectations

Field tolerances and ornamental houseplant targets diverge sharply by production goal:

- **Marginal outdoor freeze survival (`-7.8 to -5.6 °C`)**: On the U.S. Gulf Coast, hardened calamansi ranks near satsuma mandarins—surviving the low 20s °F (`uf_cold_citrus`: `22 °F`, `uga_b804`: low 20s °F, `msstate_container`: `18–20 °F` canopy rating)—making it considerably hardier than true [lemon](lemon.md) or [lime](lime.md) yet less deeply dormant than [kumquat](kumquat.md) (`15–17 °F`)[^uf_cold_citrus][^uga_b804][^msstate_container]. Potted roots still require shelter below `-2.2 °C` (`28 °F`)[^msstate_container].
- **Indoor conservatory target (`>=13 °C`)**: UK RHS conservatory recommendations hold ornamental fruiting calamondin warmer (`>=13 °C` / `55 °F`, vs `5 °C` lemon or `7 °C` kumquat) to keep continuous flowers, foliage, and bright fruit intact indoors[^rhs_citrus], while shipping studies note potted ornamentals endure `2 weeks` of transit darkness at `12 °C` (`53.6 °F`) without leaf or fruit drop[^morton_calamondin].

<a id="calamansi-propagation-container-fruiting"></a>
## Propagation, Deep Taproot Care & Steady Moisture

Although calamansi seeds are polyembryonic (`3–5 embryos` per seed), Philippine commercial farms bud selected scions onto calamondin seedling rootstocks (bought from certified agencies such as BPI), whereas North American and European pot nurseries root mist stem cuttings (or even leaf cuttings) that reach `45–60 cm` in `10.5 months` and bear heavily by `2 years` without needing cross-pollination[^morton_calamondin][^da_ati_calamansi]. Because calamansi forms an unusually deep taproot in nature, repot container plants steadily (`2–3` to `15 gal` in porous `4–5 pine bark : 1 sand` or `1:1:1` mixes) and avoid waterlogging or erratic dry winds, which trigger **mesophyll leaf collapse** and fruit drop[^morton_calamondin][^da_ati_calamansi][^msstate_container].

## Core Workflows

- **[Establish Calamansi](../procedures/establish-calamansi.md)** — Cutting vs budded propagation, Philippine `5 m` (`40 × 40 cm` hole) establishment and progressive N-P-K scaling vs container bark mixes, mesophyll-collapse moisture balance, and winter thresholds.
- **[Harvest and Preserve Calamansi](../procedures/harvest-calamansi.md)** — Dual green-culinary (`78–84 d` anthesis) vs orange ornamental picking, compulsory scissor clipping to prevent stem-end peel tears, `2-week` `8.9–10 °C` cold holding, fruit-fly/borer/gummosis diagnostics, and non-reactive cookware safety for preserves and nip.

<a id="calamansi-green-vs-orange-harvest"></a>
<a id="calamansi-clip-and-storage"></a>
<a id="calamansi-pest-quarantine-contrast"></a>
## Dual Pick Stages, Short Keeping & Regional Disease Contrasts

- **Acid Green Culinary vs Orange Ornamental Ripe**: For bright sour juice, Filipino culinary marinades, and green candied preserves, harvest fruit still green to breaker yellow-tinged roughly `78–84 days` from anthesis (`94–101 days` from flower bud); holding fruit on ornamental pots until vivid orange produces sweeter tender peel suited to marmalades (often blended half-and-half with kumquat), though prolonged tree hang softens flesh and lowers sourness[^pmc_calamansi][^da_ati_calamansi][^morton_calamondin].
- **Scissor-Clip & Short Storage**: Pull-picking tears the thin stem-end peel; clip leaving a neat short stem/button[^pmc_calamansi][^da_ati_calamansi]. Unrefrigerated fruit holds barely `~1 week`, extending to `2 weeks` at `8.9–10 °C` (`48–50 °F`) and `90%` RH (`~6.5%` weight loss)[^pmc_calamansi][^uf_cold_citrus][^morton_calamondin].
- **Pest & Quarantine Boundaries**: While lab/Florida evaluations classify calamondin as immune or resistant to bacterial canker and scab[^morton_calamondin][^pmc_canker], rainy Philippine production guides continue warning growers to scout citrus bark borer (zigzag bark tunnels), aphids, scales, gummosis, scab, and canker[^da_ati_calamansi]. Calamansi is also a prime host for Mediterranean and Caribbean fruit flies and fully subject to HLB/ACP potted-citrus movement restrictions[^morton_calamondin][^cct_hlb][^cdfa_acp][^uf_hlb].

[^grin_calamansi]: USDA ARS GRIN-Global Taxonomy, *Citrus × microcarpa* Bunge (Taxon 313480), https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=313480
[^morton_calamondin]: Morton, J.F. (1987), *Calamondin* (*Citrus mitis* / *× Citrofortunella mitis*), Fruits of Warm Climates, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/calamondin.html
[^nparks_calamansi]: Singapore NParks Flora & Fauna Web, *Citrus × microcarpa*, https://www.nparks.gov.sg/florafaunaweb/flora/3/3/3351
[^da_ati_calamansi]: Philippine Department of Agriculture — Agricultural Training Institute (DA-ATI Region 4B), *Calamansi* Production and Processing Guide, https://ati2.da.gov.ph/ati-4b/content/sites/default/files/2022-12/calamansi_final.pdf
[^pmc_calamansi]: Calamondin (*Citrus × microcarpa*) growth phenology, harvest timing, stem-clipping, and short ambient life (PMC10146261), https://pmc.ncbi.nlm.nih.gov/articles/PMC10146261/
[^pmc_canker]: *Xanthomonas citri* subsp. *citri* canker resistance across calamondin and kumquats (PMC11788333), https://pmc.ncbi.nlm.nih.gov/articles/PMC11788333/
[^uga_b804]: University of Georgia Extension Bulletin 804 (rev. Oct 2024), *Citrus Fruit for Southern and Coastal Georgia*, https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
[^uf_cold_citrus]: UF/IFAS Gardening Solutions, *Cold-Hardy Citrus*, https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/cold-hardy-citrus/
[^msstate_container]: Mississippi State University Extension Publication P2542, *Growing Citrus in Containers in Mississippi*, https://extension.msstate.edu/publications/growing-citrus-containers-mississippi
[^umd_citrus]: University of Maryland Extension, *Growing Dwarf Citrus*, https://extension.umd.edu/resource/growing-dwarf-citrus
[^rhs_citrus]: Royal Horticultural Society (RHS), *Citrus: grow your own*, https://www.rhs.org.uk/fruit/citrus/grow-your-own
[^uf_hlb]: UF/IFAS Gardening Solutions, *Citrus Greening FAQs*, https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
[^cct_hlb]: California Citrus Threat, *Huanglongbing Quarantine*, https://californiacitrusthreat.org/pest-disease/huanglongbing-quarantine/
[^cdfa_acp]: California Department of Food and Agriculture (CDFA), *Asian Citrus Psyllid Regional Quarantine Zones*, https://www.cdfa.ca.gov/citrus/pests_diseases/acp/regulation.html
