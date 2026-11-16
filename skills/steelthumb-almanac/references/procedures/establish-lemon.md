---
type: Procedure
title: 'Establish and Overwinter True Lemon (Citrus × limon)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/lemon.md
  claims:
    - id: establish-lemon-certified-stock
      kind: recommendation
      statement: >-
        Source only certified, insect-screened nursery-propagated grafted lemon trees rather than
        uncertified backyard cuttings or budwood to prevent spreading Huanglongbing (HLB) and
        Asian citrus psyllid across quarantine lines and ensure rootstock compatibility.
      evidence:
        - source_id: uga_b804
          relation: supports
        - source_id: cct_protect
          relation: supports
        - source_id: cdfa_acp
          relation: supports
        - source_id: morton_lemon
          relation: qualifies
    - id: establish-lemon-site-soil-ph
      kind: recommendation
      statement: >-
        Plant in-ground lemon trees in full sun on well-drained ground with soil pH 5.5–6.5
        (extension target 6.0–6.5), digging the hole no deeper than the root ball and keeping the
        root flare level with or slightly above surrounding grade.
      quantity:
        property: target soil pH
        min: 5.5
        max: 6.5
        unit: pH units
      evidence:
        - source_id: morton_lemon
          relation: supports
        - source_id: clemson_1364
          relation: supports
        - source_id: uc_phyt_root
          relation: supports
    - id: establish-lemon-field-spacing
      kind: recommendation
      statement: >-
        Space standard orchard lemon trees 7.5 m (25 ft) apart or compact home-garden trees
        2.4–4.5 m (8–15 ft) apart, keeping the graft union well above mulch and irrigated soil
        to prevent Phytophthora trunk gummosis.
      quantity:
        property: standard orchard tree spacing
        value: 7.5
        unit: m
      evidence:
        - source_id: morton_lemon
          relation: supports
        - source_id: uga_b804
          relation: qualifies
        - source_id: uc_phyt_gum
          relation: supports
    - id: establish-lemon-container-substrate
      kind: recommendation
      statement: >-
        Pot container lemons into fast-draining bark-rich media (such as 4–5 parts pine bark to
        1 part sand, or equal-part peat/perlite/potting mix with coarse grit) and pot up every 3–5 years
        to 15 gal or trim outer roots back cleanly rather than burying the crown.
      evidence:
        - source_id: msstate_container
          relation: supports
        - source_id: umd_citrus
          relation: supports
        - source_id: umn_citrus
          relation: supports
        - source_id: rhs_citrus
          relation: qualifies
    - id: establish-lemon-overwintering-light
      kind: recommendation
      statement: >-
        Move outdoor container lemons indoors or under frost-free protection before temperatures drop
        to -2.2 °C (28 °F); hold winter greenhouses at or above 5 °C (42 °F) with sparing tepid water,
        or heated living spaces at 13–24 °C (55–75 °F) with at least 6–8 hours of direct sun or grow
        lights and a 2-week transition in shade when moving outdoors.
      quantity:
        property: greenhouse winter minimum temperature
        value: 5
        unit: °C
      evidence:
        - source_id: msstate_container
          relation: supports
        - source_id: rhs_citrus
          relation: supports
        - source_id: umd_citrus
          relation: qualifies
        - source_id: clemson_1364
          relation: supports
sources:
  - id: morton_lemon
    resource: https://hort.purdue.edu/newcrop/morton/lemon.html
  - id: clemson_1364
    resource: https://hgic.clemson.edu/factsheet/in-ground-citrus-production/
  - id: uga_b804
    resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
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
  - id: uc_phyt_gum
    resource: https://ipm.ucanr.edu/agriculture/citrus/phytophthora-gummosis/
  - id: cct_hlb
    resource: https://californiacitrusthreat.org/pest-disease/huanglongbing-quarantine/
  - id: cct_protect
    resource: https://californiacitrusthreat.org/protect-your-citrus/
  - id: cdfa_acp
    resource: https://www.cdfa.ca.gov/citrus/pests_diseases/acp/regulation.html
---

# Establish and Overwinter True Lemon (*Citrus × limon*)

This procedure applies to [Lemon](../crops/lemon.md) (*Citrus × limon*) grown in warm-temperate ground or mobile containers.

## 1. Quarantine-Safe Stock & Rootstock Verification

<a id="establish-lemon-certified-stock"></a>
1. **Buy only certified enclosed-screen nursery trees**: Purchase nursery stock produced under USDA/state Huanglongbing (HLB) and Asian citrus psyllid exclusion protocols[^uga_b804][^cct_protect]. Never move uncertified citrus cuttings, budwood, or rooted plants out of quarantine zones, and check local state restrictions before ordering interstate stock[^cct_hlb][^cdfa_acp][^clemson_1364].
2. **Match scion and rootstock**: Avoid `'Eureka'` scions budded onto citrange (`'Carrizo'` / `'Troyer'`) rootstocks because a delayed bud-union crease frequently shortens tree life; `'Lisbon'` selections graft more reliably across citrange, *Poncirus* hybrids, or `'C-35'`, while dwarfing rootstocks (`'Flying Dragon'`) keep container size compact[^morton_lemon][^clemson_1364][^msstate_container].

## 2. In-Ground Site Preparation, Depth & Spacing

<a id="establish-lemon-site-soil-ph"></a>
1. **Verify drainage and pH (`5.5–6.5`)**: Choose an elevated, frost-sheltered south or southeast exposure with deep drainage; where clay or shallow water tables risk *Phytophthora* root rot, plant on wide mounds or raised beds rather than sunken basins[^morton_lemon][^clemson_1364][^uc_phyt_root]. Target slightly acidic soil pH `5.5–6.5` (`6.0–6.5` in Southeast clay/sandy soils)[^morton_lemon][^clemson_1364].
2. **Set root flare level or high**: Dig the planting hole 2–3× wider than the root ball and no deeper than the root ball itself so the topmost structural roots sit at or slightly above final grade; backfill with native soil without deep organic burial[^clemson_1364][^uc_phyt_gum].
<a id="establish-lemon-field-spacing"></a>
3. **Space and train clear trunks**: Space full-size commercial orchard trees `7.5 m` (25 ft) apart or hedged/dwarf home trees `2.4–4.5 m` (8–15 ft) from structures and neighboring trees[^morton_lemon][^uga_b804]. Train scaffold limbs above `45–50 cm` (18–20 in), keep turf/mulch back from the trunk bark, direct irrigation emitters off the trunk, and wrap or mound clean soil 38 cm (15 in) high up to the lower trunk (below tender high shoots) from November–March on young margin-zone trees (or run an 8 gph trunk microsprinkler during brief freezes)[^uga_b804][^clemson_1364][^uc_phyt_gum].

## 3. Container Potting, Watering & Overwintering

<a id="establish-lemon-container-substrate"></a>
1. **Use sharp-draining potting media**: Pot young dwarf trees initially in 2–3 gal drained containers, stepping up every 3–5 years to 15 gal (or 24-in wood boxes) using `4–5 parts pine bark : 1 part sand` (with optional small peat fraction) or `1:1:1 potting mix : perlite : peat` / John Innes plus 20% sharp grit[^msstate_container][^umn_citrus][^rhs_citrus]. At repotting every ~3 yr, shave 2.5–5 cm (1–2 in) off circling outer roots and refresh medium while keeping the root flare exposed[^umd_citrus].
2. **Water by finger probe, never on a fixed calendar**: Water deeply until draining, empty saucers immediately, and wait until the top `2.5–5 cm` (1–2 in) feels dry before re-watering; in winter greenhouses, use tepid rainwater and err dry between waterings to avoid cold root asphyxiation[^msstate_container][^umd_citrus][^rhs_citrus].
3. **Feed actively in spring–summer, stop late-season N**: Apply controlled-release or water-soluble citrus fertilizer (`2-1-1` / `3-1-1` or `12-6-6` with Fe, Mn, Zn) from spring into summer, shifting to lower-N winter maintenance indoors (`rhs_citrus`) and cutting off all in-ground nitrogen after July (Aug 1–Feb 15 halt) so tender autumn flushes harden before frost[^msstate_container][^umd_citrus][^rhs_citrus][^clemson_1364][^uga_b804].
<a id="establish-lemon-overwintering-light"></a>
4. **Overwinter before -2.2 °C (`28 °F`) and acclimate outdoors**: Move potted lemons inside whenever outdoor forecasts threaten -2.2 °C (28 °F)[^msstate_container]. In cool UK/coastal sunrooms or greenhouses, maintain at least 5 °C (42 °F) night minimum (`rhs_citrus`); inside heated homes, aim for 18–24 °C (65–75 °F) days, 13–18 °C (55–65 °F) nights, ~50% RH (dry radiator air promotes spider mites and leaf drop), and 6–12 h direct south/west sun or supplemental grow lights[^umd_citrus][^umn_citrus][^msstate_container]. Hand-shake or brush open winter blooms indoors because natural immature fruit drop can reach ~75% without pollination or light[^umd_citrus][^umn_citrus]. Acclimate plants in bright shade for 2 weeks each spring before full outdoor sun to avoid sunscald[^umd_citrus].

[^morton_lemon]: Morton, J.F. (1987), *Lemon* (*Citrus limon*), Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/lemon.html
[^clemson_1364]: Clemson Cooperative Extension HGIC 1364 (May 2024), *In-Ground Citrus Production*, https://hgic.clemson.edu/factsheet/in-ground-citrus-production/
[^uga_b804]: University of Georgia Extension Bulletin 804 (rev. Oct 2024), *Citrus Fruit for Southern and Coastal Georgia*, https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
[^msstate_container]: Mississippi State University Extension Publication P2542, *Growing Citrus in Containers in Mississippi*, https://extension.msstate.edu/publications/growing-citrus-containers-mississippi
[^umd_citrus]: University of Maryland Extension, *Growing Dwarf Citrus*, https://extension.umd.edu/resource/growing-dwarf-citrus
[^umn_citrus]: University of Minnesota Extension, *Growing Citrus Indoors*, https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-citrus-indoors
[^rhs_citrus]: Royal Horticultural Society (RHS), *Citrus: grow your own*, https://www.rhs.org.uk/fruit/citrus/grow-your-own
[^uc_phyt_root]: UC IPM Agriculture, *Citrus: Phytophthora Root Rot*, https://ipm.ucanr.edu/agriculture/citrus/phytophthora-root-rot/
[^uc_phyt_gum]: UC IPM Agriculture, *Citrus: Phytophthora Gummosis*, https://ipm.ucanr.edu/agriculture/citrus/phytophthora-gummosis/
[^cct_hlb]: California Citrus Threat, *Huanglongbing Quarantine*, https://californiacitrusthreat.org/pest-disease/huanglongbing-quarantine/
[^cct_protect]: California Citrus Threat, *Protect Your Citrus*, https://californiacitrusthreat.org/protect-your-citrus/
[^cdfa_acp]: California Department of Food and Agriculture (CDFA), *Asian Citrus Psyllid Regional Quarantine Zones*, https://www.cdfa.ca.gov/citrus/pests_diseases/acp/regulation.html
