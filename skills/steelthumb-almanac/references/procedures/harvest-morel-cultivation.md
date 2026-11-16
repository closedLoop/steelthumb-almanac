---
type: Procedure
title: Inspect, Harvest, Store, and Safely Cook Morels (Morchella spp.)
status: draft
sources:
  - id: kuo_morchellaceae
    title: 'MushroomExpert.com — Longitudinal Cross-Section Check (Morchella vs Verpa vs Gyromitra)'
    resource: https://www.mushroomexpert.com/morchellaceae.html
  - id: kuo_gyromitra_esculenta
    title: 'MushroomExpert.com — Gyromitra esculenta Morphology & Toxicity Warning'
    resource: https://www.mushroomexpert.com/gyromitra_esculenta.html
  - id: lagrange_2024_pmc
    title: 'Lagrange et al. (2024) — Gyromitrin / Monomethylhydrazine Acute & Genotoxic Risk'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11103407/
  - id: pilz_2007_usfs
    title: 'Pilz et al. (2007) — Morel Harvesting, Drying, Low-Acid Canning Ban, and MMH Vapor Risk'
    resource: https://www.fs.usda.gov/pnw/pubs/pnw_gtr710.pdf
  - id: fda_2023_morels
    title: 'US FDA (2023) — Montana Outbreak, Breathable <=40 F Storage, and Thorough Cooking Advisory'
    resource: https://www.fda.gov/food/outbreaks-foodborne-illness/investigation-illnesses-morel-mushrooms-may-2023
  - id: tesfai_2025_pmc
    title: 'Tesfai et al. — Toxicological Analysis of Raw/Lightly Cooked Cultivated Morels'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12820934/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/morel-cultivation.md
  claims:
    - id: harvest-morel-cross-section-test
      kind: recommendation
      statement: >-
        Cut fresh mushrooms cleanly above soil grit and inspect every single
        specimen with a full lengthwise vertical bisection: confirm an unbroken
        hollow cavity from cap apex to stem base and a lower cap margin attached
        directly to the stem, rejecting any specimen with free hanging cap
        skirts (Verpa) or brain-wrinkled, chambered, stuffed flesh (Gyromitra)
        to prevent deadly gyromitrin/MMH poisoning.
      evidence:
        - source_id: kuo_morchellaceae
          relation: supports
          locator: Full hollow longitudinal bisection & attachment test
        - source_id: kuo_gyromitra_esculenta
          relation: supports
          locator: Gyromitra brain-like folds and stuffed/chambered stem
        - source_id: lagrange_2024_pmc
          relation: supports
          locator: Gyromitrin -> MMH hepatic/neurological/genotoxic hazards
        - source_id: pilz_2007_usfs
          relation: supports
          locator: False-morel toxic vapor warning
    - id: harvest-morel-cold-handling
      kind: recommendation
      statement: >-
        Sort out bruised, insect-riddled, or slimy ascocarps immediately; pack
        clean sound morels loosely in breathable paper bags or perforated
        cardboard boxes at <=4 C (<=40 F) rather than sealed humid plastic, or
        slice and dehydrate cleanly for long-term storage without low-acid home
        canning.
      quantity:
        property: cold_storage_max_temp
        value: 4
        unit: degC
      evidence:
        - source_id: fda_2023_morels
          relation: supports
          locator: '<=40 F breathable paper/cardboard storage & discard damaged caps'
        - source_id: pilz_2007_usfs
          relation: supports
          locator: Drying preference & prohibition of unsafe low-acid canning
    - id: harvest-morel-mandatory-cooking
      kind: recommendation
      statement: >-
        Cook all true Morchella fruiting bodies—whether wild or cultivated—hot
        and thoroughly throughout before eating (never serve raw, lightly warm,
        or briefly marinated), as raw/undercooked cultivated Morchella sextelata
        caused 51 illnesses, 3 hospitalizations, and 2 deaths in 2023.
      evidence:
        - source_id: fda_2023_morels
          relation: supports
          locator: '2023 Montana outbreak (51 sick, 2 deaths) & FDA thorough cooking directive'
        - source_id: tesfai_2025_pmc
          relation: supports
          locator: Raw/lightly cooked dose toxicity vs well-cooked safety gradient
        - source_id: pilz_2007_usfs
          relation: supports
          locator: Cooking mushrooms for chitin digestibility and microbial safety
---

# Inspect, Harvest, Store, and Safely Cook Morels (*Morchella* spp.)

Outdoor mushroom beds can attract unintended volunteer saprotrophs alongside target strains, and true morels themselves are unsafe raw. Apply these strict identification, cold-chain, and cooking steps to all harvested fruiting bodies from [morel cultivation](../crops/morel-cultivation.md) (**fungi fruiting bodies rather than true plants**).

## 1. Cut clean and perform the mandatory vertical cross-section test

<a id="harvest-morel-cross-section-test"></a>Never assume every spring ascocarp emerging near an inoculated woodchip or ENB plot is the planted culture:

1. Trim ascocarps above dirt with a clean knife (avoid pulling up gritty root/mulch clumps onto neighboring caps).
2. **Bisect every mushroom vertically** from cap tip down to stem base before cooking or drying [^kuo_morchellaceae]:
   - **True *Morchella*:** Completely hollow inside from apex to stem base like a continuous tube, with pitted/ridged honeycomb exterior and the lower edge of the cap fused flush against the stalk [^kuo_morchellaceae].
   - **Reject *Verpa* (thimble morels):** Smooth or shallowly wrinkled cap attached *only* at the stem's very apex, hanging free like a thimble around a stem stuffed with cottony fibers [^kuo_morchellaceae].
   - **Reject *Gyromitra* (false morels):** Lobed, brain-like wrinkled caps with non-honeycomb crevices and chambered, folded, cottony interior tissue; toxic species such as *G. esculenta* contain gyromitrin, which hydrolyzes to carcinogenic, hepatotoxic, and neurotoxic monomethylhydrazine (MMH—whose fumes also poison cooks in poorly ventilated rooms) [^pilz_2007_usfs] [^kuo_gyromitra_esculenta] [^lagrange_2024_pmc].

## 2. Store cold and breathable, or dehydrate properly

<a id="harvest-morel-cold-handling"></a>Reject any broken, soggy, slime-coated, or foul-smelling specimens immediately [^fda_2023_morels]. Brush dirt lightly away, hold fresh caps at **<=4 °C (<=40 °F)** in breathable paper sacks or vented shallow boxes (never trapped wet inside sealed plastic bags), and use within a few days [^fda_2023_morels]. For longer storage, halve lengthwise, verify hollow cleanliness, and dehydrate thoroughly at low heat until crisp rather than attempting risky low-acid home canning [^pilz_2007_usfs].

## 3. Cook thoroughly before serving—never eat raw or lightly heated

<a id="harvest-morel-mandatory-cooking"></a>All *Morchella* fruiting bodies—including cultivated indoor and greenhouse harvests—contain heat-labile toxins/irritants when raw [^fda_2023_morels] [^tesfai_2025_pmc]. In the 2023 Montana restaurant outbreak linked to cultivated *Morchella sextelata*, 51 patrons fell ill, 3 were hospitalized, and 2 died after eating raw or lightly sauteed morel preparations, whereas thoroughly cooked dishes carried dramatically lower risk [^fda_2023_morels] [^tesfai_2025_pmc]. Sauté, simmer, or roast halved morels cleanly through with solid high-heat cooking time before serving, and try only a modest cooked amount on initial tasting [^pilz_2007_usfs] [^fda_2023_morels].

## Sources

[^kuo_morchellaceae]: Kuo, M., *MushroomExpert.com — The Morchellaceae* — [https://www.mushroomexpert.com/morchellaceae.html](https://www.mushroomexpert.com/morchellaceae.html)
[^kuo_gyromitra_esculenta]: Kuo, M., *MushroomExpert.com — Gyromitra esculenta* — [https://www.mushroomexpert.com/gyromitra_esculenta.html](https://www.mushroomexpert.com/gyromitra_esculenta.html)
[^lagrange_2024_pmc]: Lagrange et al. (2024), *PMC11103407* — [https://pmc.ncbi.nlm.nih.gov/articles/PMC11103407/](https://pmc.ncbi.nlm.nih.gov/articles/PMC11103407/)
[^pilz_2007_usfs]: Pilz et al. (2007), *USDA Forest Service PNW-GTR-710* — [https://www.fs.usda.gov/pnw/pubs/pnw_gtr710.pdf](https://www.fs.usda.gov/pnw/pubs/pnw_gtr710.pdf)
[^fda_2023_morels]: US FDA (2023), *Morel Mushroom Outbreak Investigation* — [https://www.fda.gov/food/outbreaks-foodborne-illness/investigation-illnesses-morel-mushrooms-may-2023](https://www.fda.gov/food/outbreaks-foodborne-illness/investigation-illnesses-morel-mushrooms-may-2023)
[^tesfai_2025_pmc]: Tesfai et al., *PMC12820934* — [https://pmc.ncbi.nlm.nih.gov/articles/PMC12820934/](https://pmc.ncbi.nlm.nih.gov/articles/PMC12820934/)
