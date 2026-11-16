---
type: Source
title: 'Research Dossier — Mitsuba (Cryptotaenia japonica)'
description: Botanical, Japanese horticultural (JJSHS 1964), university extension, and retail seed-packet reconciliation for Cryptotaenia japonica, including explicit exclusion of misattributed parsley boilerplate.
status: draft
sources:
  - id: grin_cryptotaenia
    title: 'USDA ARS GRIN-Global — Cryptotaenia japonica Hassk.'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=12535'
  - id: ncsu_mitsuba
    title: 'NC State Extension Plant Toolbox — Cryptotaenia japonica'
    resource: 'https://plants.ces.ncsu.edu/plants/cryptotaenia-japonica/'
  - id: rhs_mitsuba
    title: 'RHS — Cryptotaenia japonica Plant Details'
    resource: 'https://www.rhs.org.uk/plants/42344/cryptotaenia-japonica/details'
  - id: imazu_oda_1964
    title: 'Imazu & Oda (1964) — Cultivated and Wild Mitsuba (Cryptotaenia japonica), JJSHS 33(2):117–124'
    resource: 'https://www.jstage.jst.go.jp/article/jjshs1925/33/2/33_2_117/_pdf'
  - id: nippon_mitsuba
    title: 'Nippon.com — Mitsuba: An Aromatic Leaf (Nemitsuba, Itomitsuba, Kirimitsuba)'
    resource: 'https://www.nippon.com/en/articles/-/13945'
  - id: uaf_herb_book
    title: 'UAF Cooperative Extension — Alaska Herb Book (FNH-00026 Table 1, p. 13)'
    resource: 'https://www.uaf.edu/news/archives/wordpress-images/2015/01/Herb-Book-11-3-14.pdf'
  - id: pfaf_mitsuba
    title: 'Plants For A Future — Cryptotaenia japonica'
    resource: 'https://pfaf.org/user/plant.aspx?LatinName=Cryptotaenia+japonica'
  - id: bplant_canadensis
    title: 'bplant.org — Native Comparison: Honewort (Cryptotaenia canadensis)'
    resource: 'https://bplant.org/plant/75'
  - id: baker_creek_mitsuba
    title: 'Baker Creek Heirloom Seeds — Japanese Mitsuba'
    resource: 'https://www.rareseeds.com/products/parsley-japanese-mitsuba'
  - id: aonsk_mitsuba
    title: 'Alliance of Native Seedkeepers — Japanese Mitsuba'
    resource: 'https://www.allianceofnativeseedkeepers.com/products/parsley-seeds-japanese-mitsuba'
  - id: fedco_seed_longevity
    title: 'Fedco Seeds — Seed Saving and Seed Longevity'
    resource: 'https://fedcoseeds.com/resources/charts-and-tools/seed-saving-and-longevity.htm'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: source-mitsuba-dormancy-reconciliation
      kind: descriptive
      statement: 'Apparent conflicts between UAF (no stratification, 3–5 day emergence at 25°C) and Baker Creek cold-chill guidance reflect cultivar domestication vs wild-ecotype dormancy documented by Imazu & Oda (1964): commercial green cultivars lack immediate seed dormancy while cool-climate wild accessions need 10–60 days at 5°C.'
      evidence:
        - source_id: imazu_oda_1964
          relation: supports
        - source_id: uaf_herb_book
          relation: supports
        - source_id: baker_creek_mitsuba
          relation: qualifies
    - id: source-mitsuba-packet-errors
      kind: descriptive
      statement: 'Two retail seed listings contain boilerplate contamination excluded from cultivation advice: Alliance of Native Seedkeepers flags "Full sun" against universal woodland-shade consensus (NC State, PFAF, Baker Creek), and Baker Creek lower FAQ text inserts biennial garden parsley (Petroselinum) seed-saving instructions beneath its perennial Cryptotaenia japonica header.'
      evidence:
        - source_id: aonsk_mitsuba
          relation: contradicts
        - source_id: baker_creek_mitsuba
          relation: contradicts
        - source_id: ncsu_mitsuba
          relation: supports
        - source_id: pfaf_mitsuba
          relation: supports
---

This dossier evaluates verified references supporting [Mitsuba](../crops/mitsuba.md), [Establish Mitsuba](../procedures/establish-mitsuba.md), and [Harvest and Prepare Mitsuba](../procedures/harvest-mitsuba.md).

## Source Reconciliation & Error Exclusion

<a id="source-mitsuba-dormancy-reconciliation"></a>
- **Dormancy & Germination Temperature:** UAF Cooperative Extension's Alaska Herb Book reports crisp `3–5 day` germination at `77°F` (`25°C`) with `8 weeks` to transplant (`similar to PFAF's 25°C optimal sowing`), whereas Baker Creek and UK/northern growers describe moist cold refrigeration before spring sowing[^uaf_herb_book][^pfaf_mitsuba][^baker_creek_mitsuba]. Imazu & Oda's 1964 *JJSHS* study directly resolves this: domesticated Japanese cultivars (*Ao-mitsuba* and *Shirokuki-mitsuba*) bred for year-round seeding exhibit virtually no postharvest dormancy, whereas wild accessions from cool northern/montane habitats retain genuine physiological dormancy relieved by `10–60 days` at `5°C`[^imazu_oda_1964].
- **Morphology & Perennial Turnover:** Both NC State's *Cryptotaenia japonica* profile and bplant.org's detailed *C. canadensis* lifecycle analysis establish how individual flowering stalks behave monocarpically after ripening late-summer seed while basal clonal buds (`ramets`) perpetuate the perennial crown—resolving why horticultural sheets sometimes label mitsuba "perennial" while annual commercial crops (`PFAF` notes annual harvest culture in Britain) pull or replant after bolting[^ncsu_mitsuba][^bplant_canadensis][^pfaf_mitsuba].

<a id="source-mitsuba-packet-errors"></a>
- **Excluded Seed-Packet Boilerplate:**
  1. Alliance of Native Seedkeepers renders a generic `"Full sun"` badge while practical extension/horticultural tests (`NC State`, `PFAF`, `Baker Creek`, `Nippon.com`) consistently show full hot sun triggers chlorosis, bitter stems, and bolting[^aonsk_mitsuba][^ncsu_mitsuba][^pfaf_mitsuba][^baker_creek_mitsuba][^nippon_mitsuba].
  2. Baker Creek's *"How to Save Seeds"* footer describes second-year biennial *parsley* (`Petroselinum crispum`) overwintering rather than *Cryptotaenia japonica*; that malformed footer was excluded completely from OKF claims[^baker_creek_mitsuba].
- **Missouri Botanical Garden Note:** MO Botanical Garden links (`taxonid=265469`) returned HTTP 302 empty shells during `fetch_source.py` verification and were deliberately omitted.

## Remaining Knowledge Gaps

- **Exact heat-bolting temperature and daylength critical curve (`°C` × photoperiod) for *Kansai* vs *Kanto* cultivars:** Imazu & Oda document earlier vs later bolting cohorts across Japanese sowing dates without a unified North American latitude/heat-degree table -> affects summer sowing cutoff outside mild maritime regions -> translate full Japanese text Tables 2–4 of Imazu & Oda (1964) or test Japanese forced-cultivation manuals.
- **Cold-storage germination drop curve specific to *C. japonica* (`1–2 yr`):** Currently inferred from Apiaceae/parsley-cohort longevity tables (`Fedco`) and horticultural seed-freshness advice rather than a multi-year *Cryptotaenia* controlled humidity aging trial -> affects seed-bank storage expectations -> inspect Japanese vegetable seed-longevity assays.
- **Controlled dermal/ingestion quantification for NC State caution:** NC State notes unidentified toxic principle / low-severity dermatitis on heavy repeated handling without chemical compound identification -> clarify whether falcarindiol/polyacetylenes or furanocoumarin trace levels underlie rare sensitivity.

---
[^grin_cryptotaenia]: [USDA ARS GRIN-Global — *Cryptotaenia japonica* Hassk.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=12535)
[^ncsu_mitsuba]: [NC State Extension Plant Toolbox — *Cryptotaenia japonica*](https://plants.ces.ncsu.edu/plants/cryptotaenia-japonica/)
[^rhs_mitsuba]: [RHS — *Cryptotaenia japonica* Plant Details](https://www.rhs.org.uk/plants/42344/cryptotaenia-japonica/details)
[^imazu_oda_1964]: [Imazu & Oda (1964) — Cultivated and Wild Mitsuba, *JJSHS* PDF](https://www.jstage.jst.go.jp/article/jjshs1925/33/2/33_2_117/_pdf)
[^nippon_mitsuba]: [Nippon.com — Mitsuba (*Nemitsuba*, *Itomitsuba*, *Kirimitsuba*)](https://www.nippon.com/en/articles/-/13945)
[^uaf_herb_book]: [UAF Cooperative Extension — Alaska Herb Book (FNH-00026 Table 1, p. 13)](https://www.uaf.edu/news/archives/wordpress-images/2015/01/Herb-Book-11-3-14.pdf)
[^pfaf_mitsuba]: [Plants For A Future — *Cryptotaenia japonica*](https://pfaf.org/user/plant.aspx?LatinName=Cryptotaenia+japonica)
[^bplant_canadensis]: [bplant.org — Native Comparison: Honewort (*Cryptotaenia canadensis*)](https://bplant.org/plant/75)
[^baker_creek_mitsuba]: [Baker Creek Heirloom Seeds — Japanese Mitsuba](https://www.rareseeds.com/products/parsley-japanese-mitsuba)
[^aonsk_mitsuba]: [Alliance of Native Seedkeepers — Japanese Mitsuba](https://www.allianceofnativeseedkeepers.com/products/parsley-seeds-japanese-mitsuba)
[^fedco_seed_longevity]: [Fedco Seeds — Seed Saving and Seed Longevity](https://fedcoseeds.com/resources/charts-and-tools/seed-saving-and-longevity.htm)
