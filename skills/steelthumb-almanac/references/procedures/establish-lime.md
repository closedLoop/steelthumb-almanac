---
type: Procedure
title: 'Establish and Care for Persian and Key Lime'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/lime.md
  claims:
    - id: establish-lime-propagation-branch
      kind: recommendation
      statement: >-
        Propagate or buy Persian/Tahiti lime as virus-free clones ('USDA No. 1', 'USDA No. 2',
        'Bearss') budded on alemow or rough lemon or air-layered (never from erratic monoembryonic
        seeds), whereas polyembryonic Key lime seeds come true-to-type though budded/air-layered
        trees anchor better and fruit earlier than own-stem cuttings.
      evidence:
        - source_id: morton_tahiti
          relation: supports
        - source_id: morton_key
          relation: supports
        - source_id: cct_protect
          relation: supports
    - id: establish-lime-site-spacing
      kind: recommendation
      statement: >-
        Plant in-ground limes strictly on high-drainage sandy, gravelly, or mounded porous
        limestone sites (avoiding stiff clay), spacing Tahiti limes 3–4.5 × 6 m (up to 6 m apart
        for unhedged orchards) and wider-canopied Key limes 7.5 m (25 ft) apart with high root
        flares.
      quantity:
        property: Key lime orchard spacing
        value: 7.5
        unit: m
      evidence:
        - source_id: morton_tahiti
          relation: supports
        - source_id: morton_key
          relation: supports
        - source_id: uc_phyt_root
          relation: supports
        - source_id: clemson_1364
          relation: qualifies
    - id: establish-lime-split-nutrition
      kind: recommendation
      statement: >-
        Feed year-round fruiting limes cleanly in split doses (four annual splits or 4-6-6 NPK
        every 60 days on sandy/limestone field soils, avoiding twice-yearly heavy nitrogen blasts
        that induce Tahiti trunk bark lesions), and halt in-ground N after July in frost-marginal
        zones.
      quantity:
        property: minimum annual nitrogen split count for field Tahiti lime
        value: 4
        unit: applications/year
      evidence:
        - source_id: morton_tahiti
          relation: supports
        - source_id: clemson_1364
          relation: supports
        - source_id: uga_b804
          relation: supports
    - id: establish-lime-container-overwintering
      kind: recommendation
      statement: >-
        Pot container limes in coarse 4–5 pine bark : 1 sand or 1:1:1 gritty media, water only
        when the top 2.5–5 cm (1–2 in) dries with zero standing saucer water, bring inside before
        temperatures near -2.2 °C (28 °F), and maintain at least 10 °C (50 °F) in winter greenhouses
        or 6–12 h direct sun/grow lights indoors.
      quantity:
        property: greenhouse winter minimum temperature for lime
        value: 10
        unit: °C
      evidence:
        - source_id: msstate_container
          relation: supports
        - source_id: umd_citrus
          relation: supports
        - source_id: umn_citrus
          relation: supports
        - source_id: rhs_citrus
          relation: supports
sources:
  - id: morton_tahiti
    resource: https://hort.purdue.edu/newcrop/morton/tahiti_lime.html
  - id: morton_key
    resource: https://hort.purdue.edu/newcrop/morton/mexican_lime.html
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
  - id: cct_protect
    resource: https://californiacitrusthreat.org/protect-your-citrus/
  - id: cdfa_acp
    resource: https://www.cdfa.ca.gov/citrus/pests_diseases/acp/regulation.html
---

# Establish and Care for Persian and Key Lime

This procedure applies to [Lime](../crops/lime.md), branching management between triploid Persian/Tahiti lime (*Citrus × latifolia*) and seeded Key/Mexican lime (*Citrus × aurantiifolia*).

## 1. Quarantine-Safe Sourcing & Propagation Path

<a id="establish-lime-propagation-branch"></a>
1. **Buy screened certified nursery stock**: In ACP/HLB-regulated states or counties, obtain only certified enclosed-greenhouse plants and never bring backyard cuttings across quarantine boundaries[^cct_protect][^cdfa_acp][^uga_b804].
2. **Choose scion/stock by lime type**:
   - *Persian / Tahiti*: Never plant Tahiti seeds (scarcely monoembryonic; `<10%` of seedlings match parent form and grow fiercely thorny)[^morton_tahiti]. Select virus-free clones (`'USDA No. 1'`, `'USDA No. 2'`, `'Bearss'`) grafted onto alemow (*Citrus macrophylla*, outyielding rough lemon by ~90 lb vs 63 lb at 2.1 m tree size) or air-layers (`~40%` of Florida acreage; fruit 1 year earlier though lower mature tonnage)[^morton_tahiti].
   - *Key / Mexican*: Polyembryonic seeds come true to parent and fruit in `3–6 years`, though budded trees on sour orange (better storm wind-resistance) or air-layers avoid weak cutting root systems; spineless `'Yung'` or `'Palmetto'` must be budded or air-layered to preserve thornlessness[^morton_key].

## 2. Ground Drainage, Spacing & Nutrition

<a id="establish-lime-site-spacing"></a>
1. **Guarantee sharp drainage and expose the root flare**: Avoid heavy stiff clay where standing moisture kills feeder roots via *Phytophthora*[^morton_key][^uc_phyt_root]. Set in-ground plants into mounded beds or scarified limestone trenches (`40 cm` / `16 in` deep on calcareous rock without pulverizing excessive limestone directly into topsoil) with the topmost structural roots level or slightly above grade[^morton_tahiti][^morton_key][^clemson_1364][^uc_phyt_gum]. On deep low-pH mainland sands, apply periodic agricultural lime so Key limes do not set thin crops of coarse, low-juice fruit[^morton_key].
2. **Match spacing to canopy habit**: Plant compact, few-watersprout Tahiti limes at `3–4.5 × 6 m` (`10–15 × 20 ft`) for mechanical hedging every `2–3 yr`, or `6 × 6 m` (`20 × 20 ft`) for maximum yield; space vigorous Key lime trees `7.5 m` (`25 ft`) apart[^morton_tahiti][^morton_key].
<a id="establish-lime-split-nutrition"></a>
3. **Split nutrition rather than dumping heavy N twice yearly**: Year-round lime growth demands regular water and nutrient replacement, yet large infrequent nitrogen doses caused destructive trunk bark girdling in early Tahiti groves[^morton_tahiti]. Apply balanced `4-6-6` NPK (with potash and trace Fe/Mn/Zn) across `4` to `6` seasonal splits (~every 60 days in tropical groves), tapering and stopping outdoor in-ground nitrogen after July (`Aug 1–Feb 15` halt) in cooler marginal belts[^morton_tahiti][^clemson_1364][^uga_b804].

## 3. Container Culture & Warm Wintering

<a id="establish-lime-container-overwintering"></a>
1. **Use airy bark pots and step up gradually**: Start nursery liners in `2–3 gal` containers with `4–5 pine bark : 1 sand` (or `1:1:1` peat/perlite/potting soil), stepping up every `3–5 yr` to `15 gal` and root-pruning the outer `2.5–5 cm` every ~3 yr while keeping the bud union dry above the mix[^msstate_container][^umn_citrus][^umd_citrus].
2. **Water deeply then drain clean**: Probe `2.5–5 cm` (`1–2 in`) deep before watering, empty drip saucers immediately, and reduce winter watering frequency using tepid rainwater[^msstate_container][^umd_citrus][^rhs_citrus].
3. **Maintain higher winter heat than lemons**: Bring potted limes indoors well before frost (`<= -2.2 °C` / `28 °F` emergency cutoff)[^msstate_container]; hold dedicated winter glasshouses at or above `10 °C` (`50 °F`, warmer than true lemon's `5 °C`) or indoor rooms at `18–24 °C` (`65–75 °F`) day / `13–18 °C` (`55–65 °F`) night under `6–12 h` bright direct sun or LED lights, acclimating through 2 weeks of shade before returning outside[^rhs_citrus][^umd_citrus][^umn_citrus]. Hand-shake winter flowers indoors to compensate for absent pollinators[^umn_citrus].

[^morton_tahiti]: Morton, J.F. (1987), *Tahiti Lime*, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/tahiti_lime.html
[^morton_key]: Morton, J.F. (1987), *Mexican Lime*, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/mexican_lime.html
[^clemson_1364]: Clemson HGIC 1364 (May 2024), *In-Ground Citrus Production*, https://hgic.clemson.edu/factsheet/in-ground-citrus-production/
[^uga_b804]: UGA Extension Bulletin 804 (rev. Oct 2024), *Citrus Fruit for Southern and Coastal Georgia*, https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
[^msstate_container]: MSU Extension Publication P2542, *Growing Citrus in Containers in Mississippi*, https://extension.msstate.edu/publications/growing-citrus-containers-mississippi
[^umd_citrus]: UMD Extension, *Growing Dwarf Citrus*, https://extension.umd.edu/resource/growing-dwarf-citrus
[^umn_citrus]: UMN Extension, *Growing Citrus Indoors*, https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-citrus-indoors
[^rhs_citrus]: RHS, *Citrus: grow your own*, https://www.rhs.org.uk/fruit/citrus/grow-your-own
[^uc_phyt_root]: UC IPM, *Citrus: Phytophthora Root Rot*, https://ipm.ucanr.edu/agriculture/citrus/phytophthora-root-rot/
[^uc_phyt_gum]: UC IPM, *Citrus: Phytophthora Gummosis*, https://ipm.ucanr.edu/agriculture/citrus/phytophthora-gummosis/
[^cct_protect]: California Citrus Threat, *Protect Your Citrus*, https://californiacitrusthreat.org/protect-your-citrus/
[^cdfa_acp]: CDFA, *Asian Citrus Psyllid Regional Quarantine Zones*, https://www.cdfa.ca.gov/citrus/pests_diseases/acp/regulation.html
