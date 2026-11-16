---
type: Procedure
title: 'Establish Mitsuba (Cryptotaenia japonica)'
description: Fresh seed germination (direct warm cultivar emergence vs 5°C stratification for wild dormant stocks), shallow sowing, cool dappled-shade siting, and moisture mulching.
status: draft
sources:
  - id: uaf_herb_book
    title: 'UAF Cooperative Extension — Alaska Herb Book (FNH-00026 Table 1, p. 13)'
    resource: 'https://www.uaf.edu/news/archives/wordpress-images/2015/01/Herb-Book-11-3-14.pdf'
  - id: imazu_oda_1964
    title: 'Imazu & Oda (1964) — Cultivated and Wild Mitsuba (Cryptotaenia japonica), JJSHS 33(2):117–124'
    resource: 'https://www.jstage.jst.go.jp/article/jjshs1925/33/2/33_2_117/_pdf'
  - id: baker_creek_mitsuba
    title: 'Baker Creek Heirloom Seeds — Japanese Mitsuba'
    resource: 'https://www.rareseeds.com/products/parsley-japanese-mitsuba'
  - id: aonsk_mitsuba
    title: 'Alliance of Native Seedkeepers — Japanese Mitsuba'
    resource: 'https://www.allianceofnativeseedkeepers.com/products/parsley-seeds-japanese-mitsuba'
  - id: ncsu_mitsuba
    title: 'NC State Extension Plant Toolbox — Cryptotaenia japonica'
    resource: 'https://plants.ces.ncsu.edu/plants/cryptotaenia-japonica/'
  - id: pfaf_mitsuba
    title: 'Plants For A Future — Cryptotaenia japonica'
    resource: 'https://pfaf.org/user/plant.aspx?LatinName=Cryptotaenia+japonica'
  - id: fedco_seed_longevity
    title: 'Fedco Seeds — Seed Saving and Seed Longevity'
    resource: 'https://fedcoseeds.com/resources/charts-and-tools/seed-saving-and-longevity.htm'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/mitsuba.md
  claims:
    - id: establish-mitsuba-fresh-seed
      kind: recommendation
      statement: 'Sow fresh mitsuba seed shallowly (~6 mm / 1/4 in deep) in evenly moist seed mix at 20–25°C (68–77°F) for 3–10 day emergence in cultivated lines (or up to 10–21 days outdoors); if sowing cool-climate wild seed or recalcitrant packets, cold-moist stratify at 5°C for 10–60 days first, and test >1–2 year stored seed before committing full trays.'
      quantity:
        property: germination_temperature
        unit: degC
        min: 20
        max: 25
      evidence:
        - source_id: uaf_herb_book
          relation: supports
        - source_id: pfaf_mitsuba
          relation: supports
        - source_id: baker_creek_mitsuba
          relation: supports
        - source_id: imazu_oda_1964
          relation: qualifies
        - source_id: aonsk_mitsuba
          relation: qualifies
        - source_id: fedco_seed_longevity
          relation: qualifies
    - id: establish-mitsuba-shade-spacing
      kind: recommendation
      statement: 'Set 8-week transplants or thin cool spring/fall stands into dappled-to-deep woodland shade beds with consistently moist, well-drained organic loam spaced 15–30 cm (6–12 in) apart, mulching roots immediately to protect cool surface moisture from heat bolting.'
      quantity:
        property: plant_spacing
        unit: cm
        min: 15
        max: 30
      evidence:
        - source_id: ncsu_mitsuba
          relation: supports
        - source_id: uaf_herb_book
          relation: supports
        - source_id: baker_creek_mitsuba
          relation: supports
        - source_id: aonsk_mitsuba
          relation: supports
        - source_id: pfaf_mitsuba
          relation: supports
---

This procedure covers seed freshness checks, warm vs cold-stratified germination, cool-shade siting, and bed establishment for [Mitsuba](../crops/mitsuba.md) (*Cryptotaenia japonica*).

## Pre-Sowing Seed & Bed Preparation

- **Seed freshness & storage:** Like many Apiaceae herbs (parsley, parsnip, chervil) that drop germination sharply after 1–2 years in warm rooms[^fedco_seed_longevity], inspect seed lot age and run a quick damp paper-towel test on older packets; keep saved seed dry in cool sealed jars (`fridge/freezer`) and let summer plants self-sow right onto damp woodland soil for fresh-seed autumn/spring regeneration[^fedco_seed_longevity][^pfaf_mitsuba].
- **Soil & slug defense:** Incorporate leaf mold or finished compost into friable loam/clay/sand beds under high filtered shade (or north/east building shadow) with crisp surface drainage, and stage physical copper/iron-phosphate slug protection before young leaves crack soil[^ncsu_mitsuba][^pfaf_mitsuba].

## Step-by-Step Establishment

<a id="establish-mitsuba-fresh-seed"></a>
1. **Match pre-treatment to seed origin (`20–25°C` direct vs `5°C` wild chill):**
   - *Standard cultivated vegetable seed:* Imazu & Oda showed cultivated mitsuba lacks deep dormancy right after harvest[^imazu_oda_1964]; sow shallowly (`~6 mm` / `1/4 in` deep) into moist seed mix held near `20–25°C` (`68–77°F`)[^uaf_herb_book][^pfaf_mitsuba][^baker_creek_mitsuba]. Indoor trays sprout rapidly in `3–5 days` at `25°C` (`77°F`) per UAF Extension[^uaf_herb_book] (`5–10 days` per Baker Creek, up to `10–21 days` in cooler spring outdoor soil[^aonsk_mitsuba]).
   - *Cool-region wild stocks or dormant packets:* Cold-temperate wild seed carries winter dormancy overcome by `10–60 days` of damp cold chilling at `5°C` (`~41°F`)[^imazu_oda_1964], or direct autumn sowing outdoors to stratify naturally over winter[^pfaf_mitsuba][^baker_creek_mitsuba].

<a id="establish-mitsuba-shade-spacing"></a>
2. **Transplant (`8 wk`) or thin under cool canopy (`15–30 cm`):** Move `8-week` indoor transplants out into mild spring weather (`or sow late summer for cool autumn growth`) once roots hold plug mix[^uaf_herb_book][^baker_creek_mitsuba], or divide established spring/autumn clumps cleanly[^pfaf_mitsuba]. Space plants `15–20 cm` (`6–8 in`) apart in intensive cutting patches[^baker_creek_mitsuba] up to `30 cm` (`12 in`) apart when allowing taller shaded foliage crowns to mature into seed-bearing clumps[^aonsk_mitsuba].
3. **Hold uniform woodland moisture:** Mulch between petioles with fine shredded bark or leaf mold and irrigate steadily through dry spells so soil never cakes out; dry topsoil combined with afternoon sun quickly stalls tender stem elongation and triggers premature yellowing and flower-stalk bolting[^ncsu_mitsuba][^pfaf_mitsuba].

## Follow-up Checks

- **Sun-scald troubleshooting:** If lower leaves pale yellow and taste acrid while stalks flatten or rocket upward prematurely, relocate containers or string `30–50%` summer shade cloth immediately over open garden beds[^ncsu_mitsuba][^pfaf_mitsuba].

---
[^uaf_herb_book]: [UAF Cooperative Extension — Alaska Herb Book (FNH-00026 Table 1, p. 13)](https://www.uaf.edu/news/archives/wordpress-images/2015/01/Herb-Book-11-3-14.pdf)
[^imazu_oda_1964]: [Imazu & Oda (1964) — Cultivated and Wild Mitsuba, *JJSHS* PDF](https://www.jstage.jst.go.jp/article/jjshs1925/33/2/33_2_117/_pdf)
[^baker_creek_mitsuba]: [Baker Creek Heirloom Seeds — Japanese Mitsuba](https://www.rareseeds.com/products/parsley-japanese-mitsuba)
[^aonsk_mitsuba]: [Alliance of Native Seedkeepers — Japanese Mitsuba](https://www.allianceofnativeseedkeepers.com/products/parsley-seeds-japanese-mitsuba)
[^ncsu_mitsuba]: [NC State Extension Plant Toolbox — *Cryptotaenia japonica*](https://plants.ces.ncsu.edu/plants/cryptotaenia-japonica/)
[^pfaf_mitsuba]: [Plants For A Future — *Cryptotaenia japonica*](https://pfaf.org/user/plant.aspx?LatinName=Cryptotaenia+japonica)
[^fedco_seed_longevity]: [Fedco Seeds — Seed Saving and Seed Longevity](https://fedcoseeds.com/resources/charts-and-tools/seed-saving-and-longevity.htm)
