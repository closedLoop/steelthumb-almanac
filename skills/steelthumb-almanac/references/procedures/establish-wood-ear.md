---
type: Procedure
title: 'Establish wood ear mushrooms (Auricularia spp.) on supplemented sawdust bags and hardwood logs'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/wood-ear.md
  claims:
    - id: est-wea-sawdust-formulation
      kind: recommendation
      statement: 'Blend primary hardwood sawdust (or regional corn straw/cob/cottonseed-hull substitutes) with wheat or rice bran and calcium carbonate/gypsum/lime to pH 6.5 to 7.0 and 58 to 70 percent moisture (for example 70 percent beech sawdust + 30 percent wheat bran with 1 percent CaCO3 at 70 percent water, yielding 131.7 g/bag and 53.1 percent biological efficiency in Auricularia cornea).'
      quantity:
        property: substrate_sterilization_temperature
        value: 121
        unit: degC
      evidence:
        - source_id: pmc_cornea_bag
          relation: supports
        - source_id: pmc_hybrid_auricularia
          relation: qualifies
        - source_id: pmc_heimuer_review
          relation: supports
    - id: est-wea-autoclave-spawn-run
      kind: recommendation
      statement: 'Autoclave filled polypropylene/polyethylene sawdust bags at 121 degrees C for 90 to 120 minutes, cool and inoculate cleanly with sawdust spawn, and incubate in the dark at ~28 degrees C for full colonization (19.7 days on optimal 70:30 beech:bran blocks) before fruiting.'
      quantity:
        property: bag_spawn_run_temperature
        value: 28
        unit: degC
      evidence:
        - source_id: pmc_cornea_bag
          relation: supports
        - source_id: pmc_hybrid_auricularia
          relation: supports
    - id: est-wea-pore-slit-cold-shock
      kind: recommendation
      statement: 'Upon full colonization, cut four vertical slits or punch V-shaped pores ~2 cm apart across the bag surface, optionally apply a 15 to 20 degrees C temperature shock for 3 days, and hold 22 to 28 degrees C with high misted humidity so primordia emerge in 7 to 9 days.'
      quantity:
        property: bag_v_pore_spacing
        value: 2
        unit: cm
      evidence:
        - source_id: pmc_cornea_bag
          relation: supports
        - source_id: pmc_hybrid_auricularia
          relation: supports
    - id: est-wea-log-inoculation-spec
      kind: recommendation
      statement: 'Cut healthy dormant deciduous logs 3 to 8 inches in diameter by 36 to 40 inches long, rest 2 to 8 weeks, drill 1-inch deep diamond-spaced holes (~50 holes per log up to 6 inches; 8.5 mm / 5/16 inch for plugs or 12.5 mm / 7/16 inch for sawdust spawn), seal only the holes with melted cheese wax (never waxing log ends), and stack shaded off leaf litter and bare soil.'
      quantity:
        property: log_diameter_range
        min: 3
        max: 8
        unit: inch
      evidence:
        - source_id: fieldforest_wood_ear_log
          relation: supports
sources:
  - id: pmc_cornea_bag
    title: 'PMC9942997: Modeling cultivation substrate of Auricularia cornea Native to Iran'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9942997/'
  - id: pmc_hybrid_auricularia
    title: 'PMC10643175: Interspecies hybridization between Auricularia cornea and Auricularia heimuer'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10643175/'
  - id: pmc_heimuer_review
    title: 'PMC9685806: Research progress of Auricularia heimuer on cultivation physiology and molecular biology'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9685806/'
  - id: fieldforest_wood_ear_log
    title: 'Field and Forest Products: How to Grow Wood Ear Mushrooms on Logs'
    resource: 'https://fieldforest.net/how-to-grow-wood-ear-mushrooms-on-logs/'
---

This establishment procedure applies to **[wood ear mushrooms (*Auricularia* spp.)](../crops/wood-ear.md)** (cultivated basidiomycete fungi fruiting bodies rather than true plants).

## Purpose

Inoculate uncomposted lignocellulosic hardwood substrates via either rapid-cycling **sterilized supplemented sawdust bags** (*A. cornea* / *A. heimuer*) or multi-year **dormant hardwood logs** (*Auricularia* outdoor spawn), avoiding competitor mold takeover during early colonization.[^pmc_cornea_bag][^pmc_heimuer_review][^fieldforest_wood_ear_log]

## Prerequisites

- **Verified hardwood/ag-waste species:** Use sound non-aromatic deciduous hardwoods (such as beech, hornbeam, oak/maple, or non-fungicidal agricultural co-products like corn cob, wheat/rice bran, or cotton stalks—not raw manure composts).[^pmc_cornea_bag][^pmc_heimuer_review]
- **Sterilization vs log tooling:** Autoclave / pressure sterilizer capable of `121 C` (`1.4 atm`) + clean laminar/glove-box transfer space for bags, OR drill (`8.5 mm / 5/16 in` plug bit or `12.5 mm / 7/16 in` sawdust bit), palm inoculator, and dedicated thermostatic wax pot (cheese wax flash point `450 F`) for outdoor logs.[^pmc_cornea_bag][^fieldforest_wood_ear_log]

## Pathway A: Sterilized Supplemented Sawdust Bags

### 1. Blend & Hydrate Wood-Bran Mix
- **Formulate primary wood + N bran (`C:N ~20:1` start):** Choose either a classic high-yielding mix (**`70%` beech sawdust + `30%` wheat bran + `1%` CaCO3**, `pH 6.5`, **`70%` moisture**, `825 g` per `40 × 15 cm` autoclavable polyethylene bag)[^pmc_cornea_bag] or a coarser structured mix (**`40%` `4×6 mm` flake hardwood sawdust + `37.5%` powdered sawdust + `11%` bran + `10%` corncob + `1%` gypsum + `0.5%` lime**, `pH 7`, **`58–60%` water**).[^pmc_hybrid_auricularia] Regional *A. heimuer* operations short on wood also substitute corn straw/cob blends (`32% corn straw + 18% corn cob + 32% wood chips`).<a id="est-wea-sawdust-formulation"></a>[^pmc_heimuer_review]

### 2. Sterilize & Incubate Dark (`~28 C`)
- **Autoclave to eliminate molds:** Unlike composted *Agaricus* beds, raw grain/bran-enriched sawdust must be heat-sterilized (**`121 C` for `90–120 minutes`**) so *Trichoderma*, *Penicillium*, *Aspergillus*, *Neurospora*, *Alternaria*, and *Mucor* cannot outrun slow wood-ear hyphae.<a id="est-wea-autoclave-spawn-run"></a>[^pmc_heimuer_review][^pmc_cornea_bag][^pmc_hybrid_auricularia]
- **Inoculate & run dark:** Cool sealed bags completely inside a clean area, add grain or sawdust spawn (`10 g` per `825 g` bag in *A. cornea* trials), re-tie cleanly, and incubate in the dark near **`28±1 C`** until bright white mycelium binds the entire block (`~19.7 days` on `70:30` beech:wheat bran).[^pmc_cornea_bag]

### 3. Slit / Punch Pores & Trigger Pinning
- **Open fruiting sites (`~2 cm` spacing):** When fully colonized, cut four vertical slits or punch evenly spaced **`V`-shaped pores (`~2 cm` apart)** through the poly film.<a id="est-wea-pore-slit-cold-shock"></a>[^pmc_cornea_bag][^pmc_hybrid_auricularia]
- **Cool shock & light/humidity transition:** Expose slit bags to **`15–20 C` for `3 days`** to stimulate synchronous primordia (`PMC9942997`) or shift into fruiting rooms at **`22–28 C`**, **`85–90% RH`**, airflow, and light (`2000 lux` `12 h/day`). Yellowish/brownish pins normally emerge through cuts within `7–9 days` (`7 d` *A. cornea* vs `9 d` *A. heimuer* parents; abandon sterile experimental blocks showing zero pins after `25 d`).[^pmc_cornea_bag][^pmc_hybrid_auricularia]

## Pathway B: Outdoor Dormant Hardwood Logs

- **Fell & rest (`2–8 weeks`):** Cut living healthy deciduous hardwood bolts **`3–8 inches` diameter × `36–40 inches` long** during tree dormancy (late winter/early spring) and rest **`2–8 weeks`** before plugging—minimum `2 weeks` lets residual live-tree antifungal defenses subside, while `>8 weeks` risks checking and wild fungal weed competition.<a id="est-wea-log-inoculation-spec"></a>[^fieldforest_wood_ear_log]
- **Drill & plug diamond grid:** Drill `1-inch` deep holes in a staggered diamond pattern (`~50 holes` per log up to `6 in` diameter, more on `6–8 in` logs) sized `8.5 mm (5/16 in)` for plug spawn or `12.5 mm (7/16 in)` for sawdust spawn, hammer/press spawn flush without crushing bark margins, and immediately seal holes with melted **cheese wax** (`flash point 450 F`: never overheat wax or smoke near the melter). **Leave log cut ends un-waxed.**[^fieldforest_wood_ear_log]
- **Elevate in shade:** Stack logs off leaf litter and bare soil on pallets or rails in cool dappled shade, covering with lightweight netting if woodpeckers probe plugged holes.[^fieldforest_wood_ear_log]

## Follow-up

Move newly slit sawdust blocks or stocked outdoor logs to [Care, Misting Humidity & Sanitation](../procedures/care-for-wood-ear.md) to manage `85–95% RH` wetness cycles, ventilation, mold triage, and weekly irrigation.

## Limits

- Do **not** pack wood ear spawn into cold wet composted manure or apply peat casing soil; *Auricularia* decomposes undecayed woody polysaccharides cleanly and only invites mold blooms in rich unsterilized compost.[^pmc_heimuer_review][^pmc_cornea_bag]
- Expect slow early runs outdoors compared with shiitake or oyster mushrooms—dormant logs pause in dry periods and require patient seasonal moisture.[^fieldforest_wood_ear_log]

## Footnotes

[^pmc_cornea_bag]: Jahedi et al. (2023) — *Modeling cultivation substrate of Auricularia cornea Native to Iran* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC9942997/`).
[^pmc_hybrid_auricularia]: Qian et al. (2023) — *Interspecies hybridization between Auricularia cornea and Auricularia heimuer* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC10643175/`).
[^pmc_heimuer_review]: Zhang & Wang (2022) — *Research progress of Auricularia heimuer on cultivation physiology and molecular biology* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC9685806/`).
[^fieldforest_wood_ear_log]: Field & Forest Products — *How to Grow Wood Ear Mushrooms on Logs* (`https://fieldforest.net/how-to-grow-wood-ear-mushrooms-on-logs/`).
