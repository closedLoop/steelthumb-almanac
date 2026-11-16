---
type: Procedure
title: 'Establish and Containerize Kumquat (Citrus japonica)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/kumquat.md
  claims:
    - id: establish-kumquat-rootstock-stock
      kind: recommendation
      statement: >-
        Purchase certified greenhouse-screened kumquat trees grafted onto Poncirus trifoliata
        (e.g., 'Rubidoux', 'Rich 16-6', or dwarfing 'Flying Dragon') or sour orange/calamondin
        rather than own-rooted seed/cutting plants, and avoid rough lemon in moist soils.
      evidence:
        - source_id: morton_kumquat
          relation: supports
        - source_id: nparks_kumquat
          relation: supports
        - source_id: uga_b804
          relation: supports
        - source_id: cct_protect
          relation: supports
    - id: establish-kumquat-spacing-site
      kind: recommendation
      statement: >-
        Plant in-ground kumquats in full sun and well-drained pH 6.0–6.5 soil with the root flare
        at or slightly above grade, spacing home trees 1.8–3.0 m (6–10 ft) apart or commercial
        trifoliate rows at 2.4–3.65 m (8–12 ft) or 1.5 × 3.65 m hedged.
      quantity:
        property: garden tree spacing
        min: 1.8
        max: 3.0
        unit: m
      evidence:
        - source_id: uga_b804
          relation: supports
        - source_id: morton_kumquat
          relation: supports
        - source_id: clemson_1364
          relation: supports
    - id: establish-kumquat-reduced-fertility
      kind: recommendation
      statement: >-
        Apply half or less of standard citrus nitrogen rates to slow-growing kumquats, withhold
        outdoor field nitrogen from August 1 through mid-February so dormant wood stays hard,
        and rely on regular balanced feeding without allowing container roots to become pot-bound.
      evidence:
        - source_id: uga_b804
          relation: supports
        - source_id: clemson_1364
          relation: supports
        - source_id: morton_kumquat
          relation: supports
    - id: establish-kumquat-container-overwinter
      kind: recommendation
      statement: >-
        Grow container kumquats in gritty pine-bark mixes (4–5 bark : 1 sand) with faithful
        water checks at 2.5–5 cm depth, shelter pots whenever hard freezes drop below -2.2 °C
        (28 °F) to protect rootballs (or keep cool greenhouses at least 7 °C / 45 °F), and allow
        a cool winter rest or 6–12 h bright sun indoors without routine fruit thinning.
      quantity:
        property: cool greenhouse winter minimum temperature
        value: 7
        unit: °C
      evidence:
        - source_id: msstate_container
          relation: supports
        - source_id: rhs_citrus
          relation: supports
        - source_id: umd_citrus
          relation: supports
        - source_id: umn_citrus
          relation: supports
sources:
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
  - id: umn_citrus
    resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-citrus-indoors
  - id: rhs_citrus
    resource: https://www.rhs.org.uk/fruit/citrus/grow-your-own
  - id: uc_phyt_root
    resource: https://ipm.ucanr.edu/agriculture/citrus/phytophthora-root-rot/
  - id: cct_protect
    resource: https://californiacitrusthreat.org/protect-your-citrus/
---

# Establish and Containerize Kumquat (*Citrus japonica*)

This procedure applies to [Kumquat](../crops/kumquat.md) (*Citrus japonica* / *Fortunella* spp.) grown outdoors in mild/marginal ground or in fruiting containers.

## 1. Grafted Stock & Rootstock Selection

<a id="establish-kumquat-rootstock-stock"></a>
1. **Specify trifoliate-family rootstocks and certified clean nursery plants**: Kumquats perform poorly from seed or own-rooted cuttings[^morton_kumquat]. Order certified screened-nursery trees grafted onto *Poncirus trifoliata* (`'Rubidoux'`, `'Rich 16-6'`) or dwarfing `'Flying Dragon'` for cold hardiness and container sizing, or onto sour orange / grapefruit / calamondin in frost-free sandy soils; avoid `'Rough lemon'` on moist soils where excessive vigor throws the slow scion out of balance[^morton_kumquat][^nparks_kumquat][^uga_b804][^msstate_container][^cct_protect].

## 2. Site, Soil, Spacing & Half-Rate Fertility

<a id="establish-kumquat-spacing-site"></a>
1. **Give hot summers and drained `6.0–6.5` soil**: Even though winter-dormant kumquats tolerate deeper frosts than other edible citrus, high summer heat (`26.7–37.8 °C`) produces larger, sweeter fruit[^morton_kumquat]. Set trees in full sun, digging a hole `2–3×` wider than the root ball and no deeper so the structural root flare sits at or above finished grade to ward off *Phytophthora* root rot[^clemson_1364][^uc_phyt_root].
2. **Space compactly**: Set grafted trees `1.8–3.0 m` (`6–10 ft`) apart in home gardens, `2.4–3.65 m` (`8–12 ft`) in standard trifoliate groves, or `1.5 × 3.65 m` (`5 × 12 ft`) in hedged rows[^uga_b804][^morton_kumquat]. Protect lower trunks on young marginal-zone outdoor plantings (`15 in` clean soil mound Nov–Mar for years 1–4)[^uga_b804][^clemson_1364].
<a id="establish-kumquat-reduced-fertility"></a>
3. **Cut nitrogen to `<=50%` of sweet-orange rates**: Over-fertilizing triggers excessive tender shoot flushes vulnerable to freezes and pests; apply half (or less) the nitrogen rate recommended for sweet citrus, and stop all in-ground fertilization from August 1 through February 15 (`clemson_1364` / `uga_b804`)[^uga_b804][^clemson_1364].

## 3. Container Potting, Root Health & Overwintering

<a id="establish-kumquat-container-overwinter"></a>
1. **Prevent pot-binding in coarse pine-bark mix**: Step plants from `2–3 gal` up toward `15 gal` or wood planter boxes over `3–5 yr` using `4–5 pine bark : 1 sand` or `1:1:1` airy mix (`msstate_container`, `umn_citrus`, `morton_kumquat`)—do NOT leave kumquats pot-bound, shaving outer circling roots cleanly every ~3 years at repotting[^morton_kumquat][^msstate_container][^umd_citrus][^umn_citrus].
2. **Water faithfully without soggy feet**: Kumquats dislike root drought yet rot in saturated saucers; water thoroughly once the top `2.5–5 cm` (`1–2 in`) turns dry and discard saucer runoff[^morton_kumquat][^msstate_container][^umd_citrus].
3. **Balance outdoor cold tolerance with pot root protection**: While dormant in-ground trees endure `-9.4 to -7.8 °C` (`15–18 °F`), containerized rootballs freeze sooner than garden soil, so pull pots into an unheated bright shed, `>=7 °C` (`45 °F`) greenhouse, or sunny sunroom whenever temperatures threaten `-2.2 °C` (`28 °F`) or deeper sustained cold[^msstate_container][^rhs_citrus][^uga_b804]. Inside heated rooms (`13–24 °C` / `55–75 °F`), supply `6–12 h` bright sun or grow lights, skip fruitlet thinning (small abundant fruits self-regulate), and transition outdoors across 2 weeks in bright shade[^umd_citrus][^rhs_citrus].

[^morton_kumquat]: Morton, J.F. (1987), *Kumquat*, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/kumquat.html
[^nparks_kumquat]: NParks Flora & Fauna Web, *Citrus japonica*, https://www.nparks.gov.sg/florafaunaweb/flora/6/0/6087
[^uga_b804]: UGA Extension Bulletin 804 (rev. Oct 2024), *Citrus Fruit for Southern and Coastal Georgia*, https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
[^clemson_1364]: Clemson HGIC 1364 (May 2024), *In-Ground Citrus Production*, https://hgic.clemson.edu/factsheet/in-ground-citrus-production/
[^msstate_container]: MSU Extension P2542, *Growing Citrus in Containers in Mississippi*, https://extension.msstate.edu/publications/growing-citrus-containers-mississippi
[^umd_citrus]: UMD Extension, *Growing Dwarf Citrus*, https://extension.umd.edu/resource/growing-dwarf-citrus
[^umn_citrus]: UMN Extension, *Growing Citrus Indoors*, https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-citrus-indoors
[^rhs_citrus]: RHS, *Citrus: grow your own*, https://www.rhs.org.uk/fruit/citrus/grow-your-own
[^uc_phyt_root]: UC IPM, *Citrus: Phytophthora Root Rot*, https://ipm.ucanr.edu/agriculture/citrus/phytophthora-root-rot/
[^cct_protect]: California Citrus Threat, *Protect Your Citrus*, https://californiacitrusthreat.org/protect-your-citrus/
