---
title: 'Establish and Manage Chestnut Orchards'
type: Procedure
status: draft
summary: 'Step-by-step establishment procedure for Castanea orchards covering species blight matching, deep acidic drained sites, 2+ cultivar cross-pollination spacing, graft compatibility, and canker scouting.'
tags:
  - establishment
  - chestnut
  - orchard-layout
  - blight-management
  - pollination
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
  - id: rhs_blight
    title: 'Sweet chestnut blight'
    resource: 'https://www.rhs.org.uk/disease/chestnut-blight'
    publisher: Royal Horticultural Society
  - id: fr_check
    title: 'Check a sweet chestnut this spring and summer'
    resource: 'https://www.forestresearch.gov.uk/news/check-a-sweet-chestnut-this-spring-and-summer/'
    publisher: Forest Research UK
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/chestnut.md
  claims:
    - id: establish-species-blight-match
      kind: recommendation
      statement: 'Select Castanea mollissima or blight-tolerant hybrids in humid regions where Cryphonectria parasitica and Phytophthora cinnamomi are endemic, reserving pure C. sativa or vulnerable hybrids for blight-free arid districts unless managing European hypovirulent stands.'
      evidence:
        - source_id: mu_af1007
          relation: supports
        - source_id: ucanr_8010
          relation: supports
        - source_id: rhs_blight
          relation: qualifies
    - id: establish-spacing-and-thinning
      kind: recommendation
      statement: 'Space permanent Chinese chestnut trees 40 to 50 ft (12 to 15 m) apart, or plant 30 x 30 ft (9 x 9 m) semi-intensive blocks with scheduled diagonal thinning before canopy closure.'
      quantity:
        property: tree_spacing
        min: 30
        max: 50
        unit: ft
      evidence:
        - source_id: mu_af1007
          relation: supports
        - source_id: ucanr_8010
          relation: qualifies
          note: 'California intensive plantings start at 20 to 40 ft spacing before selective removal'
    - id: establish-pollination-and-pollen-steriles
      kind: recommendation
      statement: 'Include at least two pollen-fertile cultivars with overlapping receptivity within 200 ft (61 m), placing one pollinizer per 8 to 10 main trees upwind in larger blocks and avoiding isolated pollen-sterile Colossal pairs.'
      quantity:
        property: pollinizer_tree_ratio
        min: 0.1
        max: 0.125
        unit: trees_per_main_tree
      evidence:
        - source_id: mu_af1007
          relation: supports
        - source_id: ucanr_8010
          relation: supports
    - id: establish-trunk-and-rootstock-protection
      kind: recommendation
      statement: 'Protect newly planted chestnut trunks against winter southwest sunscald with white interior latex paint and tube/wire guards against deer and rodents, and monitor grafted trees for delayed rootstock-scion incompatibility.'
      evidence:
        - source_id: mu_af1007
          relation: supports
        - source_id: ucanr_8010
          relation: supports
---

# Establish and Manage Chestnut Orchards

This procedure applies to [Chestnut (*Castanea* spp.)](../crops/chestnut.md) planted as backyard pairs, low-input agroforestry alleys, or commercial orchards.

## 1. Choose Species & Match Blight Risk

1. **Assess regional disease pressure:** <a id="establish-species-blight-match"></a>Where chestnut blight (*Cryphonectria parasitica*) or ink/root-rot disease (*Phytophthora cinnamomi*) occurs — including nearly all humid regions of eastern and midwestern North America — plant *Castanea mollissima* cultivars or blight/PRR-resistant hybrids rather than pure *C. sativa* or *C. dentata*[^mu_af1007][^ucanr_8010]. Reserve pure *C. sativa* or blight-susceptible European–Japanese selections for isolated, low-blight dry-summer climates (such as California)[^ucanr_8010], or areas where *CHV1* hypovirulence naturally suppresses blight severity[^rhs_blight].
2. **Verify grafted compatibility:** Grafted trees typically begin bearing earlier (`4–7 years`) than seedlings (`5–10 years`), but mismatched scion–rootstock seedlings can fail from delayed graft incompatibility after `2–8 years`; source grafted stock on closely matched/sibling rootstocks where available[^mu_af1007][^ucanr_8010].

## 2. Prepare Deep Acidic, Drained Ground

1. **Select upland slope sites:** Choose well-drained upland loam or sandy-loam soils free of hardpans, standing water, and low frost pockets that damage emerging spring shoots and trigger *Phytophthora* root decline[^mu_af1007][^ucanr_8010].
2. **Test and hold pH 5.5–6.5:** Adjust strongly acidic soil upward gently if `< 5.5`, and avoid alkaline/limed soils `> 6.5` that lock up iron and induce interveinal chlorosis[^mu_af1007]. Ensure wind protection and full sunlight[^ucanr_8010].

## 3. Lay Out Spacing & Cross-Pollination

1. **Set orchard spacing:** <a id="establish-spacing-and-thinning"></a>Space wide, permanent *C. mollissima* blocks **`40–50 ft`** (`12–15 m`) apart; alternatively, plant **`30 × 30 ft`** (`~48 trees/acre`) and thin diagonally to `42 × 42 ft`, then `50 × 50 ft` once lower branches begin shading out[^mu_af1007]. In irrigated California orchards, trees are often planted at `20–40 ft` spacing and thinned as crowns touch[^ucanr_8010].
2. **Pair compatible pollenizers:** <a id="establish-pollination-and-pollen-steriles"></a>Because chestnuts are wind-pollinated and self-incompatible, ensure **at least two genetically distinct pollen-fertile cultivars** with overlapping bloom sit within **`200 ft` (`61 m`)** of every tree (or **`1` pollinizer per `8–10` trees** positioned upwind in block plantings)[^mu_af1007][^ucanr_8010]. Never rely on two trees of a pollen-sterile clone like `'Colossal'` alone; add pollen-fertile companions such as `'Silverleaf'` or `'Nevada'`[^ucanr_8010].

## 4. Plant, Shield Young Trunks, and Scout Early

1. **Plant dormant stock early:** Set bare-root or container-grown trees in late fall or early spring (Feb–Apr depending on freeze window) with roots spread in wide holes at nursery crown depth, watering deeply (`1–2 inches/week` through dry periods during years `1–3`)[^mu_af1007][^ucanr_8010]. Keep weed-free circles (`3–4 ft` radius) with shallow mulch pulled off the trunk flare[^mu_af1007][^ucanr_8010].
2. **Guard against sunscald and wildlife:** <a id="establish-trunk-and-rootstock-protection"></a>Paint lower trunks on the south/west side with diluted white interior latex paint to reflect winter sun and prevent bark splitting (sunscald), and install `4–5 ft` welded-wire cages or ventilated tree shelters against deer browsing and vole girdling[^mu_af1007].
3. **Train and scout yearly:** Prune gradually in late winter to establish a central-leader or modified central-leader scaffold with wide crotch angles (`> 45°`), keeping lowest permanent scaffolds high enough for mowing and bur collection (`~4–5 ft` in commercial blocks)[^mu_af1007][^ucanr_8010]. Walk blocks each spring and summer to inspect trunks for orange-brown blight cankers, mycelial fans, or epicormic sprout clusters below lesions, and check unfolding buds for `5–20 mm` Asian chestnut gall wasp (*Dryocosmus kuriphilus*) galls[^rhs_blight][^fr_check].

[^mu_af1007]: University of Missouri Center for Agroforestry, AF1007-2022: <https://extension.missouri.edu/media/wysiwyg/Extensiondata/Pub/pdf/agguides/agroforestry/af1007.pdf>
[^ucanr_8010]: UC ANR Publication 8010: <https://ucanr.edu/sites/default/files/2010-06/18994.pdf>
[^rhs_blight]: RHS Sweet chestnut blight: <https://www.rhs.org.uk/disease/chestnut-blight>
[^fr_check]: Forest Research UK Check a sweet chestnut: <https://www.forestresearch.gov.uk/news/check-a-sweet-chestnut-this-spring-and-summer/>
