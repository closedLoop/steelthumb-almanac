---
type: Source
title: 'Research compilation: Button, cremini, and portobello mushroom (Agaricus bisporus)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: src-bcp-psu-backbone
      kind: descriptive
      statement: 'Ten Penn State Extension publications cover full Phase I/II composting, ammonia toxicity limits, casing pH buffering, pinning environmental shifts, strain/grade splits (Hybrid White/Off-White vs Brown cremini/portobello), post-crop dual steam-off pasteurization, SMS salt weathering, and consumer/food-safety preservation.'
      evidence:
        - source_id: psu_basic_agaricus
          relation: supports
        - source_id: psu_substrate
          relation: supports
        - source_id: psu_steam_off
          relation: supports
        - source_id: psu_preserve
          relation: supports
    - id: src-bcp-ipm-diagnostics
      kind: descriptive
      statement: 'Penn State IPM manuals distinguish Verticillium dry bubble (dry globes, split stipes, gray-centered lesions, splash spread), Mycogone wet bubble (amber exudate drops), Pseudomonas bacterial blotch vs mummy, Trichoderma Th4 green mold, and spore-borne LaFrance virus.'
      evidence:
        - source_id: psu_dry_bubble
          relation: supports
        - source_id: psu_green_mold
          relation: supports
        - source_id: psu_blotch
          relation: supports
        - source_id: psu_ipm_organic
          relation: supports
    - id: src-bcp-postharvest-agaritine
      kind: descriptive
      statement: 'Peer-reviewed food preservation and contaminant stability studies establish refrigeration shelf life (5 to 7 days at 4 degrees C vs 1 to 3 days at 20 to 25 degrees C), enzymatic tyrosinase browning drivers, and quantitative agaritine reductions during storage, pan-frying, microwaving, baking, and boiling.'
      evidence:
        - source_id: pmc_fresh_preservation
          relation: supports
        - source_id: vscht_agaritine_cooking
          relation: supports
        - source_id: psu_peat_safety
          relation: qualifies
sources:
  - id: psu_basic_agaricus
    title: 'Penn State Extension: Basic Procedures for Agaricus Mushroom Growing'
    resource: 'https://extension.psu.edu/basic-procedures-for-agaricus-mushroom-growing'
  - id: psu_substrate
    title: 'Penn State Extension: Substrate Preparation for White Button Mushrooms'
    resource: 'https://extension.psu.edu/substrate-preparation-for-white-button-mushrooms'
  - id: psu_seeding
    title: 'Penn State Extension: Seeding Substrate and Management of Growing Agaricus bisporus'
    resource: 'https://extension.psu.edu/seeding-substrate-and-management-of-growing-agaricus-bisporus'
  - id: psu_microbial
    title: 'Penn State Extension: Growing Mushrooms — Microbial Activity in Substrate'
    resource: 'https://extension.psu.edu/growing-mushrooms-microbial-activity-in-substrate'
  - id: psu_dry_bubble
    title: 'Penn State Extension: Verticillium Dry Bubble'
    resource: 'https://extension.psu.edu/verticillium-dry-bubble'
  - id: psu_green_mold
    title: 'Penn State Extension: Green Mold of Mushrooms'
    resource: 'https://extension.psu.edu/green-mold-of-mushrooms'
  - id: psu_blotch
    title: 'Penn State Extension: Bacterial Blotch Disease'
    resource: 'https://extension.psu.edu/bacterial-blotch-disease'
  - id: psu_ipm_organic
    title: 'Penn State Extension: Basic IPM Practices for Organic Mushroom Farms — Bacterial and Viral Diseases'
    resource: 'https://extension.psu.edu/basic-ipm-practices-for-organic-mushroom-farms-bacterial-and-viral-diseases-of-mushrooms'
  - id: psu_steam_off
    title: 'Penn State Extension: Best Practices for Mushroom Post-Crop Sanitation: Steam-Off/Post-Crop Pasteurization'
    resource: 'https://extension.psu.edu/best-practices-for-mushroom-post-crop-sanitation-steam-off-post-crop-pasteurization'
  - id: psu_peat_safety
    title: 'Penn State Extension: Dark and Light Mushroom Peat Casing Soils Suppress Populations of Listeria and Salmonella'
    resource: 'https://extension.psu.edu/dark-and-light-mushroom-peat-casing-soils-suppress-populations-of-listeria-and-salmonella'
  - id: psu_sms
    title: 'Penn State Extension: Spent Mushroom Substrate'
    resource: 'https://extension.psu.edu/spent-mushroom-substrate'
  - id: psu_preserve
    title: 'Penn State Extension: Preparing and Preserving Mushrooms'
    resource: 'https://extension.psu.edu/preparing-and-preserving-mushrooms'
  - id: pmc_fresh_preservation
    title: 'PMC8465629: Fresh Mushroom Preservation Techniques'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8465629/'
  - id: vscht_agaritine_cooking
    title: 'Schulzova et al. (2002): Influence of storage and household processing on the agaritine content of the cultivated Agaricus mushroom'
    resource: 'https://web.vscht.cz/~hajslovj/publications/schuzlova_agaritine_fac_vol19_p853-862.pdf'
---

Research bundle supporting **[button, cremini, and portobello mushrooms (*Agaricus bisporus*)](../crops/button-cremini-portobello.md)**.

## Source Coverage Summary

- **Agronomy, Phase I/II substrate microbiology & casing:** Ten live Penn State Extension technical publications (`psu_basic_agaricus`[^psu_basic_agaricus], `psu_substrate`[^psu_substrate], `psu_seeding`[^psu_seeding], `psu_microbial`[^psu_microbial], `psu_steam_off`[^psu_steam_off], `psu_peat_safety`[^psu_peat_safety], `psu_sms`[^psu_sms], `psu_preserve`[^psu_preserve]) form the core commercial-and-extension reference for Phase I/II composting, ammonia clearance, sphagnum peat limestone neutralization (`pH 7.5`), rhizomorph pinning, post-crop pasteurization, and consumer preservation.<a id="src-bcp-psu-backbone"></a>
- **Pest, pathogen & disorder differential diagnostics:** Penn State mushroom pathology guides (`psu_dry_bubble`[^psu_dry_bubble], `psu_green_mold`[^psu_green_mold], `psu_blotch`[^psu_blotch], `psu_ipm_organic`[^psu_ipm_organic]) give concrete symptom differentiation and cultural/sanitation triggers across *Lecanicillium/Verticillium*, *Mycogone*, *Pseudomonas* (blotch vs mummy), *Trichoderma* Th4, and LaFrance mycovirus.<a id="src-bcp-ipm-diagnostics"></a>
- **Postharvest cold-chain & phenylhydrazine stability:** Peer-reviewed preservation review `PMC8465629`[^pmc_fresh_preservation] and cooking/storage analytical trials (`vscht_agaritine_cooking`[^vscht_agaritine_cooking]) establish refrigeration limits and household thermal reductions of agaritine across boiling, frying, microwaving, and baking.<a id="src-bcp-postharvest-agaritine"></a>

## Source Discrepancies & Unit Notes Preserved

1. **Pinning CO2 percentage parenthetical in Penn State Extension:** `psu_basic_agaricus`[^psu_basic_agaricus] specifies `"1,000–2,500 ppm (1–2.5 percent)"` — quantitatively `1,000–2,500 ppm` equals `0.1–0.25%`. Procedures retain `1,000–2,500 ppm` as the operational ventilation target and flag the `1–2.5%` parenthetical as a source erratum.
2. **Pinning temperature conversion:** `psu_basic_agaricus`[^psu_basic_agaricus] prints `60–66 F (15–17 C)` (whereas `60–66 F` strictly equals `15.6–18.9 C`); `psu_steam_off`[^psu_steam_off] recommends `>=150 F (66 C)` for `>=12 h` (filled) and `>=24 h` (empty), whereas `psu_basic_agaricus`[^psu_basic_agaricus] summarizes `140–150 F` for `8–24 h`. Both institutional figures are documented cleanly.
3. **Storage duration (retail/lab vs home paper bag):** `pmc_fresh_preservation`[^pmc_fresh_preservation] reports `5–7 days` shelf life at `4 C` vs `1–3 days` at `20–25 C`; Penn State consumer guidance (`psu_preserve`[^psu_preserve]) advises paper-bag refrigerator storage up to `3 days` post-purchase. Both are preserved rather than averaged.

## Remaining Gaps

- **Non-tunnel small-scale Phase II composting QA:** Most Penn State quantitative controls assume insulated beds, trays, or aerated tunnels; validated DIY barrel/tote pasteurization success rates and temperature-probe variance are not yet backed by controlled extension trials in this collection.
- **Strain-by-strain portobello pin thinning & casing alternatives:** Coir/biochar or spent-compost casing ratios vs pure Canadian/European sphagnum peat (specifically pH drift, heavy metals, and exact portobello pin-reduction air-drop curves per named spawn strain) need primary spawn-house manuals or peer-reviewed trials.

## Footnotes

[^psu_basic_agaricus]: Penn State Extension — *Basic Procedures for Agaricus Mushroom Growing* (`https://extension.psu.edu/basic-procedures-for-agaricus-mushroom-growing`).
[^psu_substrate]: Penn State Extension — *Substrate Preparation for White Button Mushrooms* (`https://extension.psu.edu/substrate-preparation-for-white-button-mushrooms`).
[^psu_seeding]: Penn State Extension — *Seeding Substrate and Management of Growing Agaricus bisporus* (`https://extension.psu.edu/seeding-substrate-and-management-of-growing-agaricus-bisporus`).
[^psu_microbial]: Penn State Extension — *Growing Mushrooms: Microbial Activity in Substrate* (`https://extension.psu.edu/growing-mushrooms-microbial-activity-in-substrate`).
[^psu_dry_bubble]: Penn State Extension — *Verticillium Dry Bubble* (`https://extension.psu.edu/verticillium-dry-bubble`).
[^psu_green_mold]: Penn State Extension — *Green Mold of Mushrooms* (`https://extension.psu.edu/green-mold-of-mushrooms`).
[^psu_blotch]: Penn State Extension — *Bacterial Blotch Disease* (`https://extension.psu.edu/bacterial-blotch-disease`).
[^psu_ipm_organic]: Penn State Extension — *Basic IPM Practices for Organic Mushroom Farms: Bacterial and Viral Diseases of Mushrooms* (`https://extension.psu.edu/basic-ipm-practices-for-organic-mushroom-farms-bacterial-and-viral-diseases-of-mushrooms`).
[^psu_steam_off]: Penn State Extension — *Best Practices for Mushroom Post-Crop Sanitation: Steam-Off/Post-Crop Pasteurization* (`https://extension.psu.edu/best-practices-for-mushroom-post-crop-sanitation-steam-off-post-crop-pasteurization`).
[^psu_peat_safety]: Penn State Extension — *Dark and Light Mushroom Peat Casing Soils Suppress Populations of Listeria and Salmonella* (`https://extension.psu.edu/dark-and-light-mushroom-peat-casing-soils-suppress-populations-of-listeria-and-salmonella`).
[^psu_sms]: Penn State Extension — *Spent Mushroom Substrate* (`https://extension.psu.edu/spent-mushroom-substrate`).
[^psu_preserve]: Penn State Extension — *Preparing and Preserving Mushrooms* (`https://extension.psu.edu/preparing-and-preserving-mushrooms`).
[^pmc_fresh_preservation]: PMC8465629 — *Fresh Mushroom Preservation Techniques* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC8465629/`).
[^vscht_agaritine_cooking]: Schulzova et al. (2002) — *Influence of storage and household processing on the agaritine content of the cultivated Agaricus mushroom*, *Food Additives & Contaminants* 19(9):853–862 (`https://web.vscht.cz/~hajslovj/publications/schuzlova_agaritine_fac_vol19_p853-862.pdf`).
