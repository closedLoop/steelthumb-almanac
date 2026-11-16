---
type: Crop
title: "Avocado (Persea americana)"
description: "Subtropical and tropical Lauraceae tree with Mexican, Guatemalan, and West Indian races; requires synchronous Type A/B dichogamy management, Phytophthora-free mounded drainage with gypsum, mature dry-matter/oil harvesting for off-tree ripening, and strict persin containment around birds, livestock, and pets."
status: draft
sources:
  - id: grin-avocado
    title: "USDA-ARS GRIN-Global Taxonomy — Persea americana Mill."
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=27393
  - id: uf-mg213
    title: "UF/IFAS Extension (MG213 / CIR1034) — Avocado Growing in the Florida Home Landscape"
    resource: https://ask.ifas.ufl.edu/publication/MG213/pdf
  - id: uf-crec-avocado
    title: "UF/IFAS Citrus Research and Education Center — Avocado Specialty Crop Overview"
    resource: https://crec.ifas.ufl.edu/extension/specialty-crops/Avocado/
  - id: ucr-flowering
    title: "UC Riverside Avocado Variety Collection — Avocado Flowering Basics"
    resource: https://avocado.ucr.edu/avocado-flowering-basics
  - id: ucr-dry-matter
    title: "UC Riverside Avocado Variety Collection — Avocado Dry Matter Maturity Testing"
    resource: https://avocado.ucr.edu/dry-matter
  - id: uc-ipm-avocado
    title: "UC IPM — Avocado Pest Management Guidelines"
    resource: https://ipm.ucanr.edu/agriculture/avocado/
  - id: uc-ipm-root-rot
    title: "UC IPM — Phytophthora Root Rot of Avocado"
    resource: https://ipm.ucanr.edu/agriculture/avocado/phytophthora-root-rot/
  - id: uc-ipm-culture
    title: "UC IPM — Cultural Tips for Growing Avocado"
    resource: https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-avocado/
  - id: ucanr-303453
    title: "UCCE San Diego / Bender — Phytophthora Root Rot of Avocado Management"
    resource: https://ucanr.edu/sites/default/files/2019-05/303453.pdf
  - id: ucanr-plant-pdf
    title: "UC Master Gardeners of Orange County — Avocado Tree: How to Plant"
    resource: https://ucanr.edu/sites/default/files/2025-03/Avocado_Tree_How_to_Plant.pdf
  - id: morton-avocado
    title: "Purdue NewCROP / Morton (1987) — Avocado (Persea americana)"
    resource: https://hort.purdue.edu/newcrop/morton/avocado_ars.html
  - id: merck-persin
    title: "Merck Veterinary Manual — Avocado (Persea spp.) Toxicosis in Animals"
    resource: https://www.merckvetmanual.com/toxicology/food-hazards/avocado-persea-spp-toxicosis-in-animals
  - id: aspca-avocado
    title: "ASPCA — The Scoop on Avocado and Your Pets"
    resource: https://www.aspca.org/news/scoop-avocado-and-your-pets
steelthumb:
  ontology_version: "0.2"
  license: MIT
  claims:
    - id: botanical-races
      kind: descriptive
      statement: "Avocado (Persea americana Mill., Lauraceae) spans three distinct ecogeographical races plus interracial hybrids: Mexican (var. drymifolia; anise-scented leaves, thin smooth skin, highest oil, hardiest down to 24–28 °F), Guatemalan (var. guatemalensis; woody pebbled skin, 10–20 percent oil, injured around 26–30 °F), and West Indian (var. americana; tropical lowlands, low 3–10 percent oil, thin glossy skin, freeze-injured below 28–32 °F, superior calcareous/saline rootstock tolerance)."
      applicability:
        conditions: "Match race and interracial scion (e.g., Hass, Lamb Hass, Reed, Fuerte, Zutano, Bacon in Mediterranean subtropical California vs. Lula, Choquette, Monroe, Simmonds, Donnie in humid tropical Florida) to regional humidity, night chills, and winter freeze minima."
      evidence:
        - source_id: grin-avocado
          relation: supports
          locator: "Taxon Detail"
        - source_id: morton-avocado
          relation: supports
          locator: "Description / Varieties / Climate / Soil"
        - source_id: uf-mg213
          relation: supports
          locator: "Types / Table 1 / Cold Tolerance"
        - source_id: uf-crec-avocado
          relation: supports
          locator: "Varieties / Florida vs. California"
    - id: type-ab-dichogamy
      kind: recommendation
      statement: "Because each bisexual avocado flower exhibits protogynous synchronous dichogamy—opening twice over 2 days with male and female stages separated by roughly half a day—pair Type A cultivars (Day 1 morning female, Day 2 afternoon male; e.g., Hass, Reed, Lamb Hass, Pinkerton, Gwen, Lula, Waldin, Simmonds, Choquette) within bee-foraging range (1–4 trees) of complementary Type B cultivars (Day 1 afternoon female, Day 2 morning male; e.g., Fuerte, Bacon, Zutano, Ettinger, Sharwil, Pollock, Monroe, Booth 8) to stabilize fruit set when cool springs narrow floral overlap."
      applicability:
        conditions: "Warm spring blooms allow partial intra-tree phase overlap so isolated Hass trees can still crop in mild coastal sites, whereas cool or fluctuating spring temperatures make cross-pollination partners and honeybees substantially boost set."
      evidence:
        - source_id: ucr-flowering
          relation: supports
          locator: "The Flower / Practical Ramifications / Table 1"
        - source_id: uf-mg213
          relation: supports
          locator: "Pollination / Table 2"
        - source_id: uf-crec-avocado
          relation: supports
          locator: "Flowering Behavior"
        - source_id: morton-avocado
          relation: supports
          locator: "Pollination"
    - id: phytophthora-mound-gypsum
      kind: recommendation
      statement: "Avocado roots have zero tolerance for saturated, poorly aerated soils invaded by Phytophthora cinnamomi: establish trees on clonal root-rot-tolerant rootstocks (Dusa, Zentmyer, Uzi, Latas, or Duke 7), plant 1 inch proud atop well-drained mounds or berms (1–2 ft high by 3–5 ft wide on clay; 2–3 ft by 4–10 ft on flatwoods/high-water-table sand), apply 10–25 lb of agricultural gypsum per tree to inhibit zoospore infection via soluble calcium, and keep 4–6 in of coarse organic mulch pulled clear of the trunk."
      quantity:
        property: gypsum_application_per_tree
        min: 10
        max: 25
        unit: lb
      applicability:
        conditions: "Mounding and gypsum supplement—not replace—internal soil permeability and clean certified nursery stock free of P. cinnamomi and sunblotch viroid."
      evidence:
        - source_id: uc-ipm-root-rot
          relation: supports
          locator: "Rootstocks / Cultural Practices / Management"
        - source_id: ucanr-303453
          relation: supports
          locator: "Calcium and Phytophthora / Mulch / Mounds"
        - source_id: ucanr-plant-pdf
          relation: supports
          locator: "Drainage / Planting on a Mound / Soil Amendments"
        - source_id: uc-ipm-culture
          relation: supports
          locator: "Planting / Irrigation / Mulch"
        - source_id: uf-mg213
          relation: supports
          locator: "Site Selection / Planting / Root Rot"
    - id: on-tree-storage-dry-matter
      kind: descriptive
      statement: "Avocado fruits do not soften or ripen while hanging on the tree, allowing growers to store mature fruit on-tree for weeks to months, but fruit harvested immature will shrivel, turn rubbery, and fail to ripen cleanly at room temperature; confirm physiological maturity via percent dry matter (or California oil benchmarks versus Florida weight/date windows) plus seed-coat browning before clipping and ripening at 60–75 °F for 3–8 days."
      quantity:
        property: ripening_temperature
        min: 60
        max: 75
        unit: degF
      applicability:
        conditions: "West Indian cultivars store safely no colder than 55 °F before ripening, whereas Guatemalan and Mexican cultivars tolerate 40–45 °F; refrigerating ripe soft fruit holds quality several days, but premature chilling causes mesocarp graying."
      evidence:
        - source_id: ucr-dry-matter
          relation: supports
          locator: "Dry Matter Testing / Seed Coat"
        - source_id: uf-mg213
          relation: supports
          locator: "Harvest / Storage and Ripening"
        - source_id: morton-avocado
          relation: supports
          locator: "Maturity and Harvesting / Storage"
        - source_id: uc-ipm-culture
          relation: supports
          locator: "Harvesting"
    - id: persin-and-laurel-wilt-hazards
      kind: recommendation
      statement: "Keep avocado leaves, stems, bark, seeds, and culled fruit strictly away from caged birds (lethal myocardial necrosis documented in budgerigars at 8.7 g fruit), rodents, rabbits, horses, sheep, and lactating goats or cattle (sterile mastitis and ~75 percent milk drop within 24 hours at 20–30 g leaves/kg), and keep intact pits out of dogs' reach to prevent gastrointestinal foreign-body obstruction; concurrently monitor Southeast US and humid groves for lethal laurel wilt (Raffaelea lauricola)."
      applicability:
        conditions: "Guatemalan varieties are most frequently implicated in livestock/avian persin toxicosis; dogs are comparatively more resistant to systemic persin than birds and ruminants yet still suffer GI upset and acute choking or pit blockage."
      evidence:
        - source_id: merck-persin
          relation: supports
          locator: "Etiology / Clinical Findings / Key Points"
        - source_id: aspca-avocado
          relation: supports
          locator: "Toxicity Across Species"
        - source_id: morton-avocado
          relation: supports
          locator: "Toxicity"
        - source_id: uf-crec-avocado
          relation: supports
          locator: "Laurel Wilt Disease"
        - source_id: uc-ipm-avocado
          relation: supports
          locator: "Avocado Sunblotch / Sanitation"
---

# Avocado (*Persea americana*)

<a id="botanical-races"></a>
Avocado (*Persea americana* Mill., family Lauraceae) is a long-lived subtropical-to-tropical evergreen tree grown across three distinct horticultural races and their interracial hybrids: **Mexican** (*P. americana* var. *drymifolia*; thin smooth purplish-black skin, anise-scented leaves, highest oil up to `20–26%`, hardiest to `24–28 °F`), **Guatemalan** (*P. americana* var. *guatemalensis*; thick granular/pebbled skin, `10–20%` oil, hardy to `26–30 °F`), and **West Indian** (*P. americana* var. *americana*; large glossy low-oil `3–10%` fruit suited to humid lowlands, injured below `28–32 °F`, and offering superior salinity and high-pH calcareous lime tolerance as rootstocks).[^grin-avocado][^morton-avocado][^uf-mg213] Modern orchards divide sharply between California/Mediterranean high-oil Guatemalan × Mexican cultivars (`'Hass'`, `'Lamb Hass'`, `'Reed'`, `'Fuerte'`, `'Zutano'`, `'Bacon'`) and warm-humid Florida West Indian and Guatemalan × West Indian cultivars (`'Donnie'`, `'Pollock'`, `'Simmonds'`, `'Waldin'`, `'Lula'`, `'Choquette'`, `'Monroe'`).[^uf-mg213][^uf-crec-avocado][^morton-avocado]

<a id="type-ab-dichogamy"></a>
Avocado flowers are bisexual yet functionally outcrossing via **protogynous synchronous dichogamy**: each flower opens twice over two consecutive days for `2–4 h` per opening, first female (receptive white stigma) and later male (dehiscent anthers), with cultivars falling into complementary **Type A** and **Type B** clocks.[^ucr-flowering][^uf-mg213] **Type A** cultivars (`'Hass'`, `'Reed'`, `'Lamb Hass'`, `'Pinkerton'`, `'Gwen'`, `'Lula'`, `'Waldin'`, `'Simmonds'`, `'Choquette'`) open female Day 1 morning, close midday, and reopen male Day 2 afternoon; **Type B** cultivars (`'Fuerte'`, `'Bacon'`, `'Zutano'`, `'Sharwil'`, `'Ettinger'`, `'Pollock'`, `'Booth 8'`, `'Monroe'`, `'Brogdon'`, `'Brookslate'`) open female Day 1 afternoon and reopen male Day 2 morning.[^ucr-flowering][^uf-mg213] Interplanting an A + B pair within `1–4` tree rows for honeybees improves fruit set under cool or erratic spring weather when single-cultivar overlap fails, though mild coastal temperatures often smear opening schedules enough for isolated trees to crop modestly.[^ucr-flowering][^uf-crec-avocado][^morton-avocado]

<a id="phytophthora-mound-gypsum"></a>
*Phytophthora cinnamomi* root rot is the premier existential threat on poorly drained, compacted, or periodically waterlogged ground.[^uc-ipm-root-rot][^morton-avocado] Always purchase certified pathogen-free clonal trees grafted onto root-rot-tolerant clonal rootstocks (`'Dusa'`, `'Zentmyer'`, `'Uzi'`, `'Latas'`, `'Duke 7'`) on heavier soils—or West Indian seedlings on calcareous rockland/high-pH sites—plant `1 in` proud atop a sloped mound/berm (`1–2 × 3–5 ft` on clay per UCCE Orange County; `2–3 × 4–10 ft` on flatwoods/high-water-table sand per UF/IFAS), incorporate `10–25 lb` of agricultural gypsum (`CaSO4`) into the root zone to suppress *P. cinnamomi* sporangia and zoospores, and maintain `4–6 in` of coarse yard-waste/wood-chip mulch pulled back from the trunk collar.[^uc-ipm-root-rot][^ucanr-303453][^ucanr-plant-pdf][^uc-ipm-culture][^uf-mg213]

<a id="on-tree-storage-dry-matter"></a>
Unlike peaches or citrus, mature avocados never soften on the tree because an endogenous stem inhibitor blocks ripening until detached, making the canopy a multi-week living pantry—yet fruits picked immature turn rubbery, shriveled, and rancid rather than creamy.[^morton-avocado][^ucr-dry-matter] Confirm maturity via cultivar `%` dry matter (`21%+` dry weight correlates with rich oil in California cultivars, whereas low-oil Florida West Indian cultivars rely on fruit weight/calendar release windows) or brown papery seed coats rather than fleshly white coats, clip fruits leaving a short stem stub to deter stem-end rot, and ripen on the counter at `60–75 °F` for `3–8 days`.[^ucr-dry-matter][^uf-mg213][^morton-avocado][^uc-ipm-culture] Pre-ripe storage requires caution: West Indian fruit suffers chilling injury (`gray/brown` mesocarp) below `55 °F`, whereas cold-hardier types tolerate `40–45 °F`.[^uf-mg213][^morton-avocado]

<a id="persin-and-laurel-wilt-hazards"></a>
Treat pruning brush, fallen leaves, bark, and cull fruit as hazardous around animals: avocado foliage, stems, seeds, and fruit (especially Guatemalan types) contain **persin**, causing sterile mastitis (`~75%` milk drop within `24 h`) and cardiac injury in lactating goats (`20–30 g leaves/kg`), cattle, sheep, and horses (`head/tongue` edema), and fatal myocardial necrosis in caged birds (budgerigars dead within `48 h` after `8.7 g` fruit), chickens, and rodents.[^merck-persin][^aspca-avocado][^morton-avocado] Although dogs are comparatively resistant to systemic persin relative to livestock and birds, ingestion triggers GI upset and intact pits cause severe gastric/intestinal obstruction.[^merck-persin][^aspca-avocado] Simultaneously quarantine against **laurel wilt** (*Raffaelea lauricola*, spread by *Xyleborus glabratus* in the Southeastern US) and **avocado sunblotch viroid** (ASBVd) via certified scions and disinfected pruning blades.[^uf-crec-avocado][^uc-ipm-avocado]

## Quick reference

| Decision | Guidance |
| --- | --- |
| Material | Grafted certified pathogen-free trees matching climate and floral type: **Type A** (`'Hass'`, `'Lamb Hass'`, `'Reed'`, `'Gwen'`, `'Lula'`, `'Simmonds'`, `'Waldin'`, `'Choquette'`) paired within bee flight (`1–4` trees) of **Type B** (`'Fuerte'`, `'Bacon'`, `'Zutano'`, `'Sharwil'`, `'Monroe'`, `'Pollock'`, `'Booth 8'`); use clonal `'Dusa'`/`'Zentmyer'`/`'Uzi'`/`'Latas'`/`'Duke 7'` rootstocks on root-rot risk sites or West Indian stocks on high-pH/saline soils; see [Establish, mound, and protect avocado trees](../procedures/establish-avocado.md) |
| Site / Soil / pH | Full sun, windbreak protection, frost-free thermal slope (`24–32 °F` race cold limit); deep aerated soil `pH 6.0–6.5` optimal (tolerates `7.2–8.3` Florida limestone with chelated FeEDDHA `138`), water table `>=3 ft` deep, zero hardpan; avoid *Phytophthora*-infested sites without mounding + gypsum in [Establish, mound, and protect avocado trees](../procedures/establish-avocado.md) |
| Planting / Spacing | Space standard groves `23–30+ ft` apart (`12–15 ft` height-pruned yard trees); set root ball `1 in` proud atop `1–2 × 3–5 ft` clay berm or `2–3 × 4–10 ft` sandy mound, apply `10–25 lb` gypsum + `4–6 in` coarse mulch kept clear of trunk, paint exposed young bark `50:50` white latex against sunburn in [Establish, mound, and protect avocado trees](../procedures/establish-avocado.md) |
| Fertility & Irrigation | Water deeply so soil stays moist without saturation (`~2 in/wk` summer equivalent or cyclic wetting/drying check to `4–6 in`), avoiding trunk wetting; ramp N from `1 tbsp x 3` (`Yr 1`) up to `~1 lb` actual N/yr (`Yr 5+`) in sandy/mineral soils (or split `6-6-6-2` / `8-3-9-2` + Zn + chelated Fe on limestone), and skip bloom-time excess N; maintain `10–15 ft` canopy height after harvest in [Establish, mound, and protect avocado trees](../procedures/establish-avocado.md) |
| Diagnostics / Investigate | Distinguish *Phytophthora cinnamomi* root rot (black brittle feeder roots, sparse pale drooping leaves despite wet soil, twig dieback) from underwatering/salt tipburn, asymmetric wilted red-streaked sapwood of **laurel wilt**, necrotic bark lesions of Cercospora/anthracnose, or yellow streaks/sunken fruit scars of sunblotch viroid in [Harvest, test maturity, ripen, and diagnose avocado](../procedures/harvest-avocado.md) |
| Harvest & Storage | Never wait for natural windfall—clip mature fruit leaving a short stem stub once microwave `%` dry matter (`~21%+` CA types) or cultivar weight/calendar (`3–15%` oil FL types) + brown papery seed coat confirm maturity; hold unpicked crop on tree or refrigerate unripe no colder than `55 °F` (West Indian) / `40–45 °F` (cold-hardy), then ripen off-tree at `60–75 °F` (`3–8 d`) in [Harvest, test maturity, ripen, and diagnose avocado](../procedures/harvest-avocado.md) |
| Safety / Toxins | **Persin toxicosis hazard:** fence orchards and composted prunings away from goats, cattle, horses, sheep, caged birds (`8.7 g` budgerigar fatality documented), rodents, and dogs (GI upset + acute pit obstruction); sanitize pruning shears between trees against ASBVd |
| Sources & Gaps | [Source inspection](../sources/avocado-research.md) logs USDA GRIN, UF/IFAS `MG213` & CREC, UC Riverside, UC IPM/UCCE, Purdue Morton, Merck Vet Manual, and ASPCA sources plus remaining cultivar-specific `%` dry-matter tables outside California |

No supplied firsthand garden report is attached to this draft profile.

[^grin-avocado]: [USDA-ARS GRIN-Global Taxonomy — Persea americana Mill.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=27393).
[^uf-mg213]: [UF/IFAS Extension (MG213 / CIR1034) — Avocado Growing in the Florida Home Landscape](https://ask.ifas.ufl.edu/publication/MG213/pdf).
[^uf-crec-avocado]: [UF/IFAS Citrus Research and Education Center — Avocado Specialty Crop Overview](https://crec.ifas.ufl.edu/extension/specialty-crops/Avocado/).
[^ucr-flowering]: [UC Riverside Avocado Variety Collection — Avocado Flowering Basics](https://avocado.ucr.edu/avocado-flowering-basics).
[^ucr-dry-matter]: [UC Riverside Avocado Variety Collection — Avocado Dry Matter Maturity Testing](https://avocado.ucr.edu/dry-matter).
[^uc-ipm-avocado]: [UC IPM — Avocado Pest Management Guidelines](https://ipm.ucanr.edu/agriculture/avocado/).
[^uc-ipm-root-rot]: [UC IPM — Phytophthora Root Rot of Avocado](https://ipm.ucanr.edu/agriculture/avocado/phytophthora-root-rot/).
[^uc-ipm-culture]: [UC IPM — Cultural Tips for Growing Avocado](https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-avocado/).
[^ucanr-303453]: [UCCE San Diego / Bender — Phytophthora Root Rot of Avocado Management](https://ucanr.edu/sites/default/files/2019-05/303453.pdf).
[^ucanr-plant-pdf]: [UC Master Gardeners of Orange County — Avocado Tree: How to Plant](https://ucanr.edu/sites/default/files/2025-03/Avocado_Tree_How_to_Plant.pdf).
[^morton-avocado]: [Purdue NewCROP / Morton (1987) — Avocado (Persea americana)](https://hort.purdue.edu/newcrop/morton/avocado_ars.html).
[^merck-persin]: [Merck Veterinary Manual — Avocado (Persea spp.) Toxicosis in Animals](https://www.merckvetmanual.com/toxicology/food-hazards/avocado-persea-spp-toxicosis-in-animals).
[^aspca-avocado]: [ASPCA — The Scoop on Avocado and Your Pets](https://www.aspca.org/news/scoop-avocado-and-your-pets).
