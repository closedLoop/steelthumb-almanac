---
type: Crop
title: Pineapple (Ananas comosus)
description: 'Perennial bromeliad fruit crop propagated from cured vegetative crowns, slips, or suckers in sharp-drained acidic soil and harvested only after basal yellowing and eye flattening because sugar does not accumulate post-pick.'
status: draft
sources:
- id: grin_pineapple
  title: 'USDA-ARS GRIN-Global: Ananas comosus (L.) Merr.'
  resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3074'
- id: ctahr_fn7
  title: 'Pineapple Cultivation in Hawaii (UH-CTAHR F&N-7)'
  resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-7.pdf'
- id: ctahr_fn32
  title: 'Pineapple: Postharvest Quality-Maintenance Guidelines (UH-CTAHR F&N-32)'
  resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-32.pdf'
- id: ctahr_pd106
  title: 'Heart and Root Rots of Pineapple (UH-CTAHR PD-106)'
  resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-106.pdf'
- id: uf_pineapple
  title: 'Pineapple - UF/IFAS Gardening Solutions'
  resource: 'https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/pineapple/'
- id: morton_pineapple
  title: 'Fruits of Warm Climates: Pineapple (Julia F. Morton)'
  resource: 'https://hort.purdue.edu/newcrop/morton/pineapple.html'
- id: tnau_pineapple
  title: 'Horticulture :: Fruits :: Pineapple (TNAU Agritech Portal)'
  resource: 'https://agritech.tnau.ac.in/horticulture/horti_fruits_pineapple.html'
- id: nparks_pineapple
  title: 'Ananas comosus (L.) Merr. - NParks Flora & Fauna Web'
  resource: 'https://www.nparks.gov.sg/florafaunaweb/flora/1/6/1663'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: taxonomy
    kind: descriptive
    statement: 'Pineapple (Ananas comosus (L.) Merr.) is a terrestrial perennial herbaceous monocot in Bromeliaceae bearing a terminal multiple fruit (syncarp) on a peduncle; cross-pollination between cultivars produces seeded fruit whereas isolated monoclonal plantings set seedless fruit due to self-incompatibility.'
    applicability:
      conditions: 'Global cultivated germplasm'
    evidence:
    - source_id: grin_pineapple
      relation: supports
      locator: 'Taxon details: Ananas comosus (L.) Merr.'
    - source_id: uf_pineapple
      relation: supports
      locator: 'Characteristics (syncarp and self-incompatibility)'
    - source_id: ctahr_pd106
      relation: supports
      locator: 'Host section, p. 1'
    - source_id: nparks_pineapple
      relation: supports
      locator: 'Botanical description'
  - id: propagule-curing-and-types
    kind: recommendation
    statement: 'Propagate vegetatively from cured crowns (fruit tops with basal fruit flesh trimmed), slips (peduncle side shoots), hapas (stem-peduncle junction shoots), or suckers (axillary stem shoots), stripping lower leaves and air-drying 1 to 2 weeks in commercial Hawai''i practice (or 1 to 2 days in shaded home-garden practice) before planting to callus the base and suppress butt rot.'
    applicability:
      conditions: 'Vegetative field or container propagation'
    evidence:
    - source_id: ctahr_fn7
      relation: supports
      locator: 'Planting Material and Preparation section'
    - source_id: uf_pineapple
      relation: qualifies
      locator: 'Planting and Care (1-2 day shade drying for home pups)'
  - id: soil-ph-and-drainage
    kind: recommendation
    statement: 'Grow pineapple in coarse, sharply drained soil or on raised mounds with acidic pH 4.5 to 5.5 to suppress Pythium and Phytophthora root/heart rots and avoid calcium-induced iron chlorosis above pH 7.0.'
    applicability:
      conditions: 'Open-field and commercial cultivation; TNAU lists up to pH 5.5-7.0 when well drained with micronutrient management'
    quantity:
      property: soil_pH
      min: 4.5
      max: 5.5
      unit: pH
    evidence:
    - source_id: ctahr_fn7
      relation: supports
      locator: 'Site Selection and Soil Preparation (pH 4.5-5.5)'
    - source_id: ctahr_pd106
      relation: supports
      locator: 'Management Practices: Site selection and Cropping systems, pp. 5-6'
    - source_id: morton_pineapple
      relation: qualifies
      locator: 'Soil section (pH 4.5-6.5)'
    - source_id: tnau_pineapple
      relation: qualifies
      locator: 'Soil and climate (pH 5.5-7.0)'
  - id: cold-sensitivity-threshold
    kind: descriptive
    statement: 'Pineapple growth slows below 60 F (15.6 C) or above 90 F (32.2 C), and freezing temperatures below 28 F (-2.2 C) kill unprotected plants.'
    applicability:
      conditions: 'Outdoors or unheated containers in frost-prone subtropics'
    quantity:
      property: lethal_freeze_threshold
      value: 28
      unit: degF
    evidence:
    - source_id: uf_pineapple
      relation: supports
      locator: 'Planting and Care (temperature limits)'
  - id: harvest-non-climacteric
    kind: descriptive
    statement: 'Pineapple is a non-climacteric fruit whose soluble solids do not increase after harvest; although UF/IFAS home guidance describes picking full-sized green fruit to soften at room temperature, postharvest extension guidelines confirm fruit must reach eating sweetness on the plant before picking.'
    applicability:
      conditions: 'Postharvest physiology and fresh culinary quality'
    evidence:
    - source_id: ctahr_fn32
      relation: supports
      locator: 'Maturity Indices and Quality Characteristics'
    - source_id: morton_pineapple
      relation: supports
      locator: 'Harvesting section (sugar conversion late on plant)'
    - source_id: uf_pineapple
      relation: contradicts
      locator: 'Planting and Care (ripen mature green at room temp)'
  - id: safety-unripe-spines-bezoars
    kind: recommendation
    statement: 'Wear protective gloves around spiny-margined cultivars, never consume unripe green pineapple fruit (which causes severe throat irritation and acts as a drastic purgative), and discard tough fibrous central cores so swallowed fibers cannot form intestinal bezoars.'
    applicability:
      conditions: 'Field handling and kitchen preparation'
    evidence:
    - source_id: morton_pineapple
      relation: supports
      locator: 'Toxicity and Food Uses sections'
    - source_id: grin_pineapple
      relation: supports
      locator: 'Economic Uses (commercial bromelain protease source)'
---

# Pineapple (*Ananas comosus*)

<a id="taxonomy"></a>Pineapple (*Ananas comosus* (L.) Merr.) is a terrestrial perennial monocot in the family Bromeliaceae that forms a rosette of sword-like leaves around a short stem and produces a terminal, seedless multiple fruit (syncarp) unless cross-pollinated by another cultivar[^grin_pineapple][^uf_pineapple][^ctahr_pd106][^nparks_pineapple].

<a id="propagule-curing-and-types"></a>Plants propagate vegetatively via fruit-top crowns, peduncle slips, junction hapas, stem suckers, and subterranean ratoons; stripping lower leaves, trimming sugary fruit remnants on crowns, and curing propagules in shade for 1 to 2 weeks commercially (or 1 to 2 days in small home plantings) prevents basal rot at establishment[^ctahr_fn7][^uf_pineapple].

<a id="soil-ph-and-drainage"></a>Because *Pythium* and *Phytophthora* water molds devastate pineapple in wet or neutral-to-alkaline beds, <a id="cold-sensitivity-threshold"></a>optimal establishment pairs coarse raised beds or mounds in acidic soil (pH 4.5 to 5.5 commercially; up to 6.5–7.0 with sharp drainage) with full sun and protection from freezes below 28 °F (-2.2 °C)[^ctahr_fn7][^ctahr_pd106][^morton_pineapple][^tnau_pineapple][^uf_pineapple].

<a id="harvest-non-climacteric"></a>Because pineapple does not accumulate sugar after cutting, time harvest by basal yellowing and flattened, glossy fruitlet eyes on the plant rather than counting solely on off-vine color changes[^ctahr_fn32][^morton_pineapple]. <a id="safety-unripe-spines-bezoars"></a>Use gloves around spiny cultivars, avoid unripe fruit due to severe throat irritation and purgative effects, and remove the woody central core before serving[^morton_pineapple][^grin_pineapple].

## Navigation and Procedures

- **Establishment:** [Establish pineapple](../procedures/establish-pineapple.md) — propagule selection, basal trimming and curing, acidic sharp-drained bed/mound/container prep, planting depth, and spacing.
- **Harvest, Ratoon Management & Diagnostics:** [Harvest and manage pineapple](../procedures/harvest-pineapple.md) — non-climacteric maturity cues, storage temperature limits, single-ratoon selection, and distinguishing heart/root rot from mealybug wilt and micronutrient disorders.
- **Evidence Catalog:** [Pineapple research notes and gaps](../sources/pineapple-research.md).

## Quick Reference

| Aspect | Verified Baseline & Limits | Procedure / Source |
| :--- | :--- | :--- |
| **Material** | *Ananas comosus* (Bromeliaceae); `'Smooth Cayenne'`, `'MD-2'`/`'Del Monte Gold'`, `'Maui Gold'`, `'Red Spanish'`, `'Queen'`, `'Mauritius'`. Spiny margins on some lines. | [Establish pineapple](../procedures/establish-pineapple.md), [^grin_pineapple], [^uf_pineapple], [^tnau_pineapple] |
| **Site / Soil / pH** | Full sun (light shade reduces sunscald/Fe chlorosis in hot tropics). Coarse sandy loam or raised beds/mounds; pH 4.5–5.5 optimum (up to 6.5–7.0 if sharply drained). Kill <28 °F (-2.2 °C). | [Establish pineapple](../procedures/establish-pineapple.md), [^ctahr_fn7], [^uf_pineapple], [^morton_pineapple], [^tnau_pineapple] |
| **Planting / Propagules** | Vegetative crowns, slips, hapas, suckers (300–350 g), or ratoons. Strip lower leaves, trim crown butt, cure 1–2 wk (1–2 d home minimum); plant crowns ~2 in (`5 cm`) or slips/suckers ~3.5–4 in (`9–10 cm`) deep (`1–3 ft` apart or `3–7 gal` pots); keep soil out of heart. | [Establish pineapple](../procedures/establish-pineapple.md), [^ctahr_fn7], [^morton_pineapple], [^uf_pineapple], [^tnau_pineapple] |
| **Care & Ratooning** | Water weekly in sandy drought; avoid waterlogging. Flowering initiates around 35–80 leaves (14–22 mo plant crop; 18–32 mo home total). Keep 1–2 strong basal ratoons after harvest and prune excess slips/suckers. | [Harvest pineapple](../procedures/harvest-pineapple.md), [^uf_pineapple], [^ctahr_fn7], [^tnau_pineapple] |
| **Diagnostics / Investigate** | **Leaf-tug test:** soft rotting center leaves pulling cleanly = *Phytophthora* heart rot; whole plant uplifting with stripped blackened root cortex = *Phytophthora*/*Pythium* root rot; pink-bronze wilt + curling tips + ants = mealybug wilt; twisted neck = Zn crookneck. | [Harvest pineapple](../procedures/harvest-pineapple.md), [^ctahr_pd106], [^ctahr_fn7], [^morton_pineapple] |
| **Harvest & Postharvest** | 18–24 mo commercial (18–32 mo home). Pick when basal quarter turns yellow (skin-color varieties) and fruitlet eyes flatten/gloss; fruit **does NOT sweeten post-pick**. Store **7–12 °C** (85–95% RH); avoid <=7 °C (blackheart chilling injury). | [Harvest pineapple](../procedures/harvest-pineapple.md), [^ctahr_fn32], [^morton_pineapple], [^uf_pineapple] |
| **Safety / Toxins / Lookalikes** | Serrated leaf spines on `'Queen'`/`'Red Spanish'`; **unripe green fruit** is caustic to throat & strongly purgative; proteolytic bromelain can irritate oral mucosa; discard fibrous cores (bezoar risk). | [Harvest pineapple](../procedures/harvest-pineapple.md), [^morton_pineapple], [^grin_pineapple] |
| **Sources & Gaps** | Grounded in UH-CTAHR (`F&N-7`, `F&N-32`, `PD-106`), UF/IFAS, Julia Morton, TNAU, GRIN, NParks. Missing: cultivar-specific organic nutrition & non-chemical *Dysmicoccus* ant-exclusion thresholds. | [Pineapple research](../sources/pineapple-research.md) |

[^grin_pineapple]: [USDA-ARS GRIN-Global: Ananas comosus (L.) Merr.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3074)
[^ctahr_fn7]: [Pineapple Cultivation in Hawaii (UH-CTAHR F&N-7)](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-7.pdf)
[^ctahr_fn32]: [Pineapple: Postharvest Quality-Maintenance Guidelines (UH-CTAHR F&N-32)](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-32.pdf)
[^ctahr_pd106]: [Heart and Root Rots of Pineapple (UH-CTAHR PD-106)](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-106.pdf)
[^uf_pineapple]: [Pineapple - UF/IFAS Gardening Solutions](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/pineapple/)
[^morton_pineapple]: [Fruits of Warm Climates: Pineapple (Julia F. Morton)](https://hort.purdue.edu/newcrop/morton/pineapple.html)
[^tnau_pineapple]: [Horticulture :: Fruits :: Pineapple (TNAU Agritech Portal)](https://agritech.tnau.ac.in/horticulture/horti_fruits_pineapple.html)
[^nparks_pineapple]: [Ananas comosus (L.) Merr. - NParks Flora & Fauna Web](https://www.nparks.gov.sg/florafaunaweb/flora/1/6/1663)
