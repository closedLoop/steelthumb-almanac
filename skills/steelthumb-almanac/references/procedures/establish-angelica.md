---
type: Procedure
title: Establish and Maintain Garden Angelica
description: Propagating short-lived photoblastic Angelica archangelica seed via fresh autumn sowing or cold stratification, siting in moist deep loam, preventing premature bolting, and managing Sclerotinia and stem-borer risks.
status: draft
sources:
- id: rhs-angelica-grow
  title: How to grow angelica — Royal Horticultural Society
  resource: https://www.rhs.org.uk/plants/angelica/how-to-grow-angelica
- id: ncsu-angelica
  title: Angelica archangelica — NC State Extension Gardener Plant Toolbox
  resource: https://plants.ces.ncsu.edu/plants/angelica-archangelica/
- id: ufl-angelica
  title: Angelica — Angelica archangelica L. (HS587) — UF/IFAS Extension EDIS
  resource: https://journals.flvc.org/edis/en/article/download/139436/144494
- id: kylin-2010
  title: Angelica archangelica L. (SLU Master Thesis Literature Review) — Mikaela Kylin (2010)
  resource: https://stud.epsilon.slu.se/818/4/Kylin_M_100128.pdf
- id: ema-angelica-furocoumarin
  title: Final Reflection Paper on the Risks Associated with Furocoumarins Contained in Preparations of Angelica archangelica L. — EMA/HMPC/317913/2006
  resource: https://www.ema.europa.eu/en/documents/herbal-report/final-reflection-paper-risks-associated-furocoumarins-contained-preparations-angelica-archangelica-l_en.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/angelica.md
  claims:
  - id: provenance-seed-viability-sowing
    kind: recommendation
    statement: 'Source verified Angelica archangelica seed of the current harvest season and sow shallowly at 0–1 cm depth onto moist seedbeds or trays so light promotes germination; refrigerate unplanted dry seed immediately or moist-stratify for 4–6 weeks at 4 °C (or 1–4 weeks at 5–10 °C pre-swelled).'
    quantity:
      property: sowing_depth
      unit: cm
      min: 0.0
      max: 1.0
      basis: surface sowing (RHS) to 0.5–1.0 cm shallow press (Dachler & Pelzmann in Kylin 2010)
    evidence:
    - source_id: rhs-angelica-grow
      relation: supports
      locator: Sowing fresh seed and cold stratification
    - source_id: kylin-2010
      relation: supports
      locator: Section 10.1 and Section 10.6.3 Direct sowing (pp. 32, 38)
  - id: field-spacing-transplant-size
    kind: recommendation
    statement: 'Transplant young angelica plantlets when 10–25 cm tall in March–April or August–September into deep-loosened (30–35 cm) humic beds spaced 50–75 cm between rows and 30–60 cm in-row (or 60–90 cm specimen spacing), avoiding oversized transplants above 25 cm that bolt prematurely and avoiding containers.'
    quantity:
      property: transplant_plantlet_height
      unit: cm
      min: 10
      max: 25
      basis: Galambosi (1994) optimal plantlet range to minimize premature flowering and root yield loss
    evidence:
    - source_id: kylin-2010
      relation: supports
      locator: Section 10.6.3 Sowing and planting — Plantlets (pp. 38–39)
    - source_id: rhs-angelica-grow
      relation: supports
      locator: Planting out and Container Warning
    - source_id: ncsu-angelica
      relation: supports
      locator: Available Space and Care
    - source_id: ufl-angelica
      relation: supports
      locator: Culture and Spacing
  - id: moisture-stalk-pinching-care
    kind: recommendation
    statement: 'Irrigate evenly through May and June so dry stress does not force early flowering, and cut emerging flower stalks at the base wearing gloves and long sleeves before buds open whenever root quality or extra-year perennial longevity is desired.'
    evidence:
    - source_id: kylin-2010
      relation: supports
      locator: Section 10.5 Water and Section 10.7 Pruning (pp. 36, 39)
    - source_id: rhs-angelica-grow
      relation: supports
      locator: Watering, Feeding, and Deadheading
    - source_id: ema-angelica-furocoumarin
      relation: supports
      locator: Section 3 Human furocoumarin phototoxicity caution
  - id: rotation-sclerotinia-borer-prevention
    kind: recommendation
    statement: 'Maintain a 5–6 year rotation fallow between angelica crops, exclude rapeseed and clover as preceding crops that build Sclerotinia stem rot, separate young seedlings from overwintered plants, and use early-season mesh covers where Dasypolia templi crown borers occur.'
    quantity:
      property: crop_rotation_fallow_years
      unit: year
      min: 5
      max: 6
      basis: Dachler & Pelzmann (1999) fallow interval against Sclerotinia and crown pathogens
    evidence:
    - source_id: kylin-2010
      relation: supports
      locator: Section 10.10.3–10.10.6 Pests, Diseases, and Prevention (pp. 48–50)
---

# Establish and Maintain Garden Angelica

This cultivation procedure applies to [Garden Angelica](../crops/angelica.md) (*Angelica archangelica* L.) grown in open temperate garden beds or field plots for roots, leafy stems, or seed.

## Step 1 — Seed sourcing, cold stratification, and shallow sowing

<a id="provenance-seed-viability-sowing"></a>Because *Angelica archangelica* seed loses germination power rapidly at warm ambient storage temperatures and requires light to trigger germination, obtain verified seed harvested within the current season (never unlabeled wild-foraged Apiaceae seed)[^rhs-angelica-grow][^kylin-2010].
1. **Fresh late-summer sow (preferred):** Collect mature yellow-brown seed in July–August and sow immediately onto cool, moist, fine-tilth soil or modular plug mix at `0–1 cm` depth (firming seed onto the surface without deep burial)[^rhs-angelica-grow][^kylin-2010].
2. **Stored seed cold stratification:** If sowing spring flats from dry stored seed, chill dry seed in sealed cool storage until use, then either stratify moist sown pots/flats at `4 °C` for `4–6 weeks` (`RHS`) or pre-soak seeds `24 h` and hold damp at `5–10 °C` for `1–4 weeks` (`Bomme 2001`), keeping media evenly damp until cotyledons appear (~`4 weeks` outdoors; ~`16 °C` daytime nursery temperature once emerged)[^rhs-angelica-grow][^kylin-2010].

## Step 2 — Bed preparation, deep cultivation, and spacing

<a id="field-spacing-transplant-size"></a>Prepare deep-tilled (`30–35 cm`), stone-free, humus-rich loam (`pH 4.5–7.3`, ideal `~6.3–6.8`) in cool partial shade or moist open sun; do **not** sow or grow long-term angelica in containers or drought-prone coarse sand where taproots fork, stall, or desiccate[^rhs-angelica-grow][^kylin-2010][^ncsu-angelica].
- **Direct field sowing:** Drill late August to September at `0.5–1 cm` depth in `50–75 cm` rows (`4 kg/ha` up to `18–20 kg/ha` depending on seed germination test) and press lightly with a roller for seed-soil contact[^kylin-2010].
- **Transplanting nursery plantlets:** Plant out in March–April or August–September strictly when seedlings measure `10–25 cm` tall (`>25 cm` plants risk premature bolting and yield drop) at `62.5 × 30 cm` (`30 × 30 cm` in high-density single-season root trials) or `60–90 cm` apart in garden beds (`2–3 ft` per `EDIS`/`NCSU`)[^kylin-2010][^ufl-angelica][^ncsu-angelica]. Keep root crowns flush with soil level without bending the taproot.

## Step 3 — Moisture maintenance and bolt control

<a id="moisture-stalk-pinching-care"></a>Maintain continuous soil moisture through late spring and early summer (especially May–June); water deficits trigger premature bolting that ruins root quality and ends plant life after seed set[^kylin-2010][^rhs-angelica-grow].
- Inspect crowns weekly from May onward. If the goal is vegetative leaf or root harvest rather than seed saving, cut emerging flower stalks cleanly near the base before umbels expand; removing flower stalks keeps plants alive roughly one extra growing season and concentrates essential oil in the taproot[^rhs-angelica-grow][^kylin-2010].
- **Furocoumarin PPE:** Wear waterproof gloves, long sleeves, and eye protection during stalk removal, and wash sap off skin before going into direct sunlight to prevent phototoxic blistering[^kylin-2010][^ema-angelica-furocoumarin].

## Step 4 — Rotation, sanitation, and pest/disease scouting

<a id="rotation-sclerotinia-borer-prevention"></a>Prevent buildup of soilborne crown fungi and moth borers through multi-year hygiene[^kylin-2010]:
- **Crop rotation:** Leave `5–6 years` between angelica crops on the same plot, and avoid planting after rapeseed or clover (both amplify *Sclerotinia* root/stalk rot); prefer root crops or cereals before angelica[^kylin-2010].
- **Cohort separation:** Keep first-year beds physically separate from overwintering second-year stands to avoid pest spillover[^kylin-2010].
- **Field diagnostics & cover:** Split collapsing, top-down-wilted flowering stalks to check for hard black fungal *Sclerotinia* sclerotia inside the pith and remove affected plants intact. Cover young spring plantings with fine insect netting where adult *Dasypolia templi* moths lay crown-boring eggs (`16 °C` vs `21 °C` day greenhouse control reduces attacks in propagation), and scout umbel buds for *Aphis fabae* or seed-destroying *Phaulernis fulvigutella* larvae[^kylin-2010].

[^rhs-angelica-grow]: How to grow angelica — Royal Horticultural Society — [rhs.org.uk](https://www.rhs.org.uk/plants/angelica/how-to-grow-angelica)
[^ncsu-angelica]: Angelica archangelica — NC State Extension Gardener Plant Toolbox — [plants.ces.ncsu.edu](https://plants.ces.ncsu.edu/plants/angelica-archangelica/)
[^ufl-angelica]: Angelica — Angelica archangelica L. (HS587) — UF/IFAS Extension EDIS — [journals.flvc.org](https://journals.flvc.org/edis/en/article/download/139436/144494)
[^kylin-2010]: Angelica archangelica L. (SLU Master Thesis Literature Review) — Mikaela Kylin (2010) — [stud.epsilon.slu.se](https://stud.epsilon.slu.se/818/4/Kylin_M_100128.pdf)
[^ema-angelica-furocoumarin]: Final Reflection Paper on the Risks Associated with Furocoumarins Contained in Preparations of Angelica archangelica L. — EMA/HMPC/317913/2006 — [ema.europa.eu](https://www.ema.europa.eu/en/documents/herbal-report/final-reflection-paper-risks-associated-furocoumarins-contained-preparations-angelica-archangelica-l_en.pdf)
