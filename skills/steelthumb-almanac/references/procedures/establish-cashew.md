---
type: Procedure
title: Establishing Grafted Cashew Orchards on Drought-Prone Uplands
description: 'Orchard establishment procedure for Anacardium occidentale: selecting softwood-grafted stock over poorly anchored air-layers, siting on well-drained poor/sloping soils, spacing in 60 cm pits with >=5 cm graft clearance, single-trunk training (4-5 m cap), Bordeaux paste protection, and NPK feeding.'
status: draft
sources:
- id: grin-cashew
  title: 'USDA ARS GRIN-Global: Anacardium occidentale L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3060
- id: fao-cashew-india
  title: 'Integrated Production Practices of Cashew in India (Bhaskara Rao, FAO RAP)'
  resource: https://www.fao.org/4/ac451e/ac451e04.htm
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: est-cashew-softwood-spacing
    kind: recommendation
    statement: 'Plant clonal softwood-grafted Anacardium occidentale (~70% propagation success and strong taproot anchorage) rather than air-layers onto deep, sunny, well-drained poor or sloping soils without waterlogging; backfill 60 x 60 x 60 cm pits at 7.5 x 7.5 m, 8 x 8 m, 4 x 4 m (later thinned to 8 x 8 m), or 10 x 5 m hedgerow spacings while keeping the graft union >=5 cm above soil level.'
    applicability:
      conditions: 'Rainfed or supplemental-irrigated dry-season tropical hillside and sandy-laterite blocks'
    quantity:
      property: planting pit depth and width dimension
      value: 60
      unit: cm
      basis: 'FAO India 60 x 60 x 60 cm pit specification'
    evidence:
    - source_id: grin-cashew
      relation: supports
      locator: 'Taxon Anacardium occidentale L.'
    - source_id: fao-cashew-india
      relation: supports
      locator: '70% softwood grafting vs weak air-layer anchorage; 7.5-8 m / 4x4->8x8 / 10x5 m spacing; 60 cm pits; >=5 cm graft clearance'
  - id: est-cashew-training-nutrition
    kind: recommendation
    statement: 'Prune out rootstock side shoots to establish a single 0.75-1.0 m clear trunk below primary limbs, cap mature canopies at 4-5 m height with 10% Bordeaux paste on pruning cuts, and ramp nutrition to ~500:125:125 g N:P2O5:K2O/tree/year for full bearing.'
    applicability:
      conditions: 'Years 1-5 canopy framework shaping and mature basin fertilization'
    quantity:
      property: target clear single-trunk height below lowest scaffold branches
      min: 0.75
      max: 1.0
      unit: m
      basis: 'FAO India clear-stem training for airflow and stem-borer collar inspection'
    evidence:
    - source_id: fao-cashew-india
      relation: supports
      locator: '0.75-1.0 m clean stem, 4-5 m canopy topping, 10% Bordeaux paste, and 500:125:125 g NPK dose'
  relations:
  - predicate: applies_to
    target: /crops/cashew.md
---

This procedure guides stock selection, drainage siting, planting pit geometry, single-stem pruning, and fertility buildup for establishing [cashew](../crops/cashew.md).

## 1. Planting Material, Drainage, and Spacing

<a id="est-cashew-softwood-spacing"></a>
1. **Insist on softwood-grafted plants over air-layers**: Softwood grafting delivers ~70% nursery success, uniform clonal yields, and deep taproot anchorage resistant to tropical gales, whereas air-layered trees develop shallow fibrous systems prone to toppling[^fao-cashew-india].
2. **Verify soil drainage rather than fertility**: Cashews tolerate rocky, sandy, low-fertility slopes across drought-prone tropics (`Anacardium occidentale`) as long as seasonal rainfall drains freely—never plant into heavy waterlogged depressions[^grin-cashew][^fao-cashew-india].
3. **Prepare 60 × 60 × 60 cm pits and space by management goal**:
   - Standard permanent spacing: **7.5 × 7.5 m** or **8 × 8 m**[^fao-cashew-india].
   - High-density early yield / intercropping options: **4 × 4 m** (thinning alternate trees back to 8 × 8 m at canopy closure) or **10 × 5 m** hedgerow corridors[^fao-cashew-india].
   - Set grafts firmly with the **graft union >=5 cm above finished soil grade** so scion tissue cannot throw weak adventitious roots or contract collar rot[^fao-cashew-india].

## 2. Canopy Framework Training and Fertility Ramp

<a id="est-cashew-training-nutrition"></a>
1. **Shape a 0.75–1.0 m single clear trunk**: Rub off rootstock sprouts below the union immediately and remove low water-sprouts up to **0.75–1.0 m** from soil level—keeping ground visibility open for weekly nut collection and early stem-borer frass checks[^fao-cashew-india].
2. **Maintain compact 4–5 m canopies**: Top tall upright leaders around **4–5 m height** to aid pest monitoring and protect workers, sealing fresh cuts promptly with **10% Bordeaux paste**[^fao-cashew-india].
3. **Feed balanced nutrients**: Build annual applications up to **500 g N : 125 g P₂O₅ : 125 g K₂O per adult tree** split around moist soil basins, avoiding excessive nitrogen that fuels succulent shoots favored by tea mosquito bug[^fao-cashew-india].

[^grin-cashew]: [USDA ARS GRIN-Global: Anacardium occidentale L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3060)
[^fao-cashew-india]: [Integrated Production Practices of Cashew in India (Bhaskara Rao, FAO RAP)](https://www.fao.org/4/ac451e/ac451e04.htm)
