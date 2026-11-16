---
type: Procedure
title: Harvest and Dry Garden Angelica
description: 'Part-specific harvest windows, pre-cut hemlock verification, furocoumarin PPE handling, coarse root washing, and low-heat drying for Angelica archangelica leaves, stems, roots, and fruits.'
status: draft
sources:
- id: kylin-2010
  title: Angelica archangelica L. (SLU Master Thesis Literature Review) — Mikaela Kylin (2010)
  resource: https://stud.epsilon.slu.se/818/4/Kylin_M_100128.pdf
- id: rhs-angelica-grow
  title: How to grow angelica — Royal Horticultural Society
  resource: https://www.rhs.org.uk/plants/angelica/how-to-grow-angelica
- id: ufl-angelica
  title: Angelica — Angelica archangelica L. (HS587) — UF/IFAS Extension EDIS
  resource: https://journals.flvc.org/edis/en/article/download/139436/144494
- id: ema-angelica-furocoumarin
  title: Final Reflection Paper on the Risks Associated with Furocoumarins Contained in Preparations of Angelica archangelica L. — EMA/HMPC/317913/2006
  resource: https://www.ema.europa.eu/en/documents/herbal-report/final-reflection-paper-risks-associated-furocoumarins-contained-preparations-angelica-archangelica-l_en.pdf
- id: umn-poison-hemlock
  title: Poison Hemlock (Conium maculatum) — University of Minnesota Extension
  resource: https://extension.umn.edu/natural-resources/forestry-and-wildlife/invasive-species/poison-hemlock
- id: psu-water-hemlock
  title: Not So Nice Native Plants (Water Hemlock & Cow Parsnip) — Penn State Extension
  resource: https://extension.psu.edu/not-so-nice-native-plants
- id: cfr-182-10
  title: '21 CFR 182.10: Spices and Other Natural Seasonings and Flavorings (GRAS) — US FDA / eCFR'
  resource: https://www.law.cornell.edu/cfr/text/21/182.10
- id: cfr-182-20
  title: '21 CFR 182.20: Essential Oils, Oleoresins, and Natural Extractives (GRAS) — US FDA / eCFR'
  resource: https://www.law.cornell.edu/cfr/text/21/182.20
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/angelica.md
  claims:
  - id: preharvest-botanical-ppe-check
    kind: recommendation
    statement: 'Before every harvest, positively verify green ribbed stems and celery-musky aroma of planted Angelica archangelica to rule out rogue Conium maculatum (purple-spotted smooth stems) or Cicuta maculata (veins terminating in leaf-tooth notches), and don waterproof gloves, long sleeves, and eye protection against phototoxic furocoumarin sap.'
    evidence:
    - source_id: umn-poison-hemlock
      relation: supports
      locator: Conium maculatum stem and leaf diagnostic markers
    - source_id: psu-water-hemlock
      relation: supports
      locator: Cicuta maculata venation and rootstock traits
    - source_id: ema-angelica-furocoumarin
      relation: supports
      locator: Section 3 Human furocoumarin phototoxicity
    - source_id: kylin-2010
      relation: supports
      locator: Section 10.7 Pruning worker PPE recommendation (p. 39)
  - id: leaf-stem-seed-harvest-timing
    kind: recommendation
    statement: 'Pick young first-year leaf blades beginning 3–4 weeks after emergence (leaving petioles attached), cut tender stems before woody bolting, and harvest yellow-brown ripe seed umbels in July–August of Year 2–3.'
    evidence:
    - source_id: kylin-2010
      relation: supports
      locator: Section 10.8.1 Leaf harvest and Section 10.8.3 Seed harvest (pp. 40, 42)
    - source_id: rhs-angelica-grow
      relation: supports
      locator: Harvesting stems and seeds
    - source_id: ufl-angelica
      relation: supports
      locator: Harvest of tender stems and roots
  - id: autumn-root-lifting-protocol
    kind: recommendation
    statement: 'Lift roots from strictly non-bolted plants during dry autumn weather (late September to mid-October of Year 1 if wide-spaced or Year 2), strip foliage cleanly (max 5% residual top material), cut roots only into 2–4 large pieces before cold washing to avoid aroma leaching, and dry promptly at 35–45 °C to 10% or lower moisture.'
    quantity:
      property: root_drying_temperature
      unit: degC
      min: 35
      max: 45
      basis: '35 °C for 3–4 days (Galambosi 1994) to 40–45 °C for 20–40 hours (Bomme 2001) to reach <=10% DAB moisture limit'
    evidence:
    - source_id: kylin-2010
      relation: supports
      locator: Section 10.8.2 Root harvest, Section 10.9.1 Washing, and Section 10.9.2 Drying (pp. 40–44)
    - source_id: cfr-182-10
      relation: supports
      locator: 21 CFR 182.10 Angelica archangelica root/seed food status
    - source_id: cfr-182-20
      relation: supports
      locator: 21 CFR 182.20 Angelica root, seed, and stem extractives
---

# Harvest and Dry Garden Angelica

This procedure applies to [Garden Angelica](../crops/angelica.md) (*Angelica archangelica* L.) cultivated cleanly for culinary, aromatic, or botanical beverage use.

## Step 1 — Pre-harvest botanical check and sap PPE

<a id="preharvest-botanical-ppe-check"></a>Inspect every plant at cutting time—especially near perimeter fences, field edges, or compost-amended beds where stray wild Apiaceae seedlings can establish[^umn-poison-hemlock][^psu-water-hemlock]:
- **Confirm *Angelica archangelica*:** Uniformly green, ridged/ribbed hollow stems (sometimes faint reddish flush at basal sheath only, **never** scattered irregular purple blotches on smooth waxy stems), broad `2–3`-pinnate leaves, and pleasant aromatic celery-musky scent[^kylin-2010][^umn-poison-hemlock].
- **Exclude poison & water hemlocks:** Reject and safely remove any smooth purple-spotted stem (*Conium maculatum*) or wetland plant whose leaf veins run into tooth notches rather than tips (*Cicuta maculata*)[^umn-poison-hemlock][^psu-water-hemlock].
- **Wear furocoumarin PPE:** Put on nitrile/rubber gloves, long sleeves, and eye protection before cutting wet or turgid stems and roots, and wash exposed skin thoroughly with soap and cool water before stepping into direct sunlight[^kylin-2010][^ema-angelica-furocoumarin].

## Step 2 — Leaves, stems, and seeds

<a id="leaf-stem-seed-harvest-timing"></a>Match cut timing to the target plant fraction (`21 CFR 182.10 / 182.20` recognizes root, seed, and stem for food flavoring)[^cfr-182-10][^cfr-182-20]:
- **Young leaves (`Year 1`):** Snip only young, un-fibrous leaf blades (`3–4 weeks` post-emergence onward before snow) when foliage is surface-dry so damp piles do not mold; leave petioles standing on the crown[^kylin-2010]. Dehydrate promptly at `30–40 °C` (`35–40 °C` also reduces surface microbial count; drying ratio ~`6:1` fresh-to-dry)[^kylin-2010].
- **Culinary stems:** Cut young tender petioles in spring/early summer (`RHS`, `EDIS`) prior to tough pithy bolting for poaching/candying (do not rely on raw unwashed stem handling in full sun)[^rhs-angelica-grow][^ufl-angelica].
- **Seeds (`Year 2–3`):** Harvest main and secondary umbels in July–August as schizocarps turn yellow-brown; hang or spread on screens in well-ventilated shade at ~`20 °C` for `~1 week` until fruits shatter cleanly, then refrigerate or sow immediately[^kylin-2010][^rhs-angelica-grow].

## Step 3 — Lifting, coarse washing, and low-heat root drying

<a id="autumn-root-lifting-protocol"></a>Dig roots carefully with a broad garden fork (or shrub-lifter / belt digger on field scale) during dry autumn weather between late September and mid-October when plants enter dormancy—avoid harvesting any plant that bolted that season because flowering drains oil reserves and leaves woody cores[^kylin-2010].
1. **Top & trim:** Strip foliage cleanly near the crown (German quality specs limit residual aerial shoots to `<=5%`), shake loose soil gently without snapping fragile adventitious rootlets (`~30 cm`), and remove stones wedged in crown forks[^kylin-2010].
2. **Coarse-cut before washing:** Halve or quarter thick roots into `2–4` large chunks—do **not** chop finely before washing or water-soluble aroma and oil fractions leach out—and wash briskly in cold water[^kylin-2010].
3. **Dry immediately at controlled low heat:** Spread drained large chunks or clean slices in forced-air dryers at `35 °C` (`3–4 days`, `Galambosi 1994`) or `40–45 °C` (`20–40 hours`, `Bomme 2001`), never exceeding `45 °C` so volatile oils (`0.5–1.0%` DM) do not volatilize. Target `<=10%` residual moisture (DAB pharmacopeial standard; typical fresh-to-dry ratio `3.5–4.3:1`)[^kylin-2010]. Store dried roots or derived oils/extractives (GRAS food-grade root spice/extractive status under `21 CFR 182.10` / `182.20`)[^cfr-182-10][^cfr-182-20] in airtight, light-blocking containers in cool dark conditions.

[^kylin-2010]: Angelica archangelica L. (SLU Master Thesis Literature Review) — Mikaela Kylin (2010) — [stud.epsilon.slu.se](https://stud.epsilon.slu.se/818/4/Kylin_M_100128.pdf)
[^rhs-angelica-grow]: How to grow angelica — Royal Horticultural Society — [rhs.org.uk](https://www.rhs.org.uk/plants/angelica/how-to-grow-angelica)
[^ufl-angelica]: Angelica — Angelica archangelica L. (HS587) — UF/IFAS Extension EDIS — [journals.flvc.org](https://journals.flvc.org/edis/en/article/download/139436/144494)
[^ema-angelica-furocoumarin]: Final Reflection Paper on the Risks Associated with Furocoumarins Contained in Preparations of Angelica archangelica L. — EMA/HMPC/317913/2006 — [ema.europa.eu](https://www.ema.europa.eu/en/documents/herbal-report/final-reflection-paper-risks-associated-furocoumarins-contained-preparations-angelica-archangelica-l_en.pdf)
[^umn-poison-hemlock]: Poison Hemlock (Conium maculatum) — University of Minnesota Extension — [extension.umn.edu](https://extension.umn.edu/natural-resources/forestry-and-wildlife/invasive-species/poison-hemlock)
[^psu-water-hemlock]: Not So Nice Native Plants (Water Hemlock & Cow Parsnip) — Penn State Extension — [extension.psu.edu](https://extension.psu.edu/not-so-nice-native-plants)
[^cfr-182-10]: 21 CFR 182.10 Spices and Other Natural Seasonings and Flavorings — US FDA / eCFR — [law.cornell.edu](https://www.law.cornell.edu/cfr/text/21/182.10)
[^cfr-182-20]: 21 CFR 182.20 Essential Oils, Oleoresins, and Natural Extractives — US FDA / eCFR — [law.cornell.edu](https://www.law.cornell.edu/cfr/text/21/182.20)
