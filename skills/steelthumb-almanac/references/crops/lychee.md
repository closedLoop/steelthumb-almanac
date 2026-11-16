---
type: Crop
title: 'Lychee (Litchi chinensis): Botanical Profile, Floral Induction, Diagnostics, and Safety'
status: draft
license: MIT
aliases:
  - Litchi
  - Litchi chinensis
sources:
  - id: grin_litchi
    kind: dataset
    title: 'USDA ARS GRIN-Global Taxonomy: Litchi chinensis Sonn.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=22399
  - id: ctahr_lychee_fn2
    kind: extension-guide
    title: 'UH-CTAHR F&N-2: Growing Lychee in Hawaii (Zee, Yen, and Nishina 1999)'
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-2.pdf
  - id: uf_hs6_lychee
    kind: extension-guide
    title: 'UF/IFAS Extension HS6: Lychee Growing in the Florida Home Landscape (Crane, Balerdi, and Maguire 2005)'
    resource: https://journals.flvc.org/edis/en/article/download/116068/114251
  - id: fao_lychee_prop
    kind: reference
    title: 'FAO: The Lychee Crop in Asia and the Pacific — Chapter 5: Propagation and Establishment'
    resource: https://www.fao.org/4/ac681e/ac681e07.htm
  - id: fao_lychee_mgmt
    kind: reference
    title: 'FAO: The Lychee Crop in Asia and the Pacific — Chapter 6: Orchard Management and Plant Husbandry'
    resource: https://www.fao.org/4/ac681e/ac681e08.htm
  - id: morton_lychee
    kind: reference
    title: 'Morton (1987) Fruits of Warm Climates: Lychee (Litchi chinensis)'
    resource: https://www.hort.purdue.edu/newcrop/morton/lychee.html
  - id: ctahr_lychee_fn29
    kind: extension-guide
    title: 'UH-CTAHR F&N-29: Lychee Postharvest Quality-Maintenance Guidelines (Paull, Chen, and Ketsa 2014)'
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-29.pdf
  - id: ctahr_fn49
    kind: extension-guide
    title: 'UH-CTAHR F&N-49: Tropical Fruit Tree Propagation Guide (Love, Bowen, and Fleming 2017)'
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
  - id: ctahr_pd86
    kind: extension-guide
    title: 'UH-CTAHR PD-86: Corky Bark Disease of Rambutan (Combs, Nickum, and Nelson 2012)'
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/pd-86.pdf
  - id: pmc_isenberg_2016
    kind: study
    title: 'Quantification of Toxins in Soapberry (Sapindaceae) Arils: Hypoglycin A and Methylenecyclopropylglycine (Isenberg et al. 2016)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5098216/
  - id: pmc_sinha_2020
    kind: study
    title: 'A recurring outbreak of litchi fruit consumption among children of Muzaffarpur, Bihar (Sinha et al. 2020)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7774918/
steelthumb:
  ontology_version: '0.2'
  claims:
    - id: lychee-botanical-taxonomy
      kind: descriptive
      statement: 'Lychee (Litchi chinensis Sonn.) is an evergreen subtropical Sapindaceae tree native to southern China and southeastern Asia bearing arillate drupes with three sequential flower types (M1 male, functionally female F, and M2 male) pollinated by bees, flies, and other insects.'
      evidence:
        - source_id: grin_litchi
          relation: supports
        - source_id: uf_hs6_lychee
          relation: supports
        - source_id: morton_lychee
          relation: supports
    - id: lychee-clonal-propagation-rule
      kind: recommendation
      statement: 'Propagate named lychee cultivars clonally by air-layering (marcotting) or grafting rather than seed because seedlings are genetically variable, recalcitrant (losing viability within 4 days out of fruit at low humidity), and take 10 or more years to fruit versus 3 to 5 years for air-layers.'
      evidence:
        - source_id: uf_hs6_lychee
          relation: supports
        - source_id: fao_lychee_prop
          relation: supports
        - source_id: ctahr_fn49
          relation: supports
    - id: lychee-winter-floral-induction
      kind: recommendation
      statement: 'Grow bearing lychee in climates providing 3 to 5 months of cool, dry, nonfreezing winter rest (below 15 C in Hawaii guidance) and avoid autumn-winter nitrogen or excessive irrigation after late fall flush maturation, because warm wet weather or late-season vegetative flushing suppresses spring panicle initiation.'
      quantity:
        property: winter_induction_max_temp
        unit: C
        value: 15
        basis: 'UH-CTAHR Oct-Feb cool-dry induction ceiling; UF/IFAS recommends 3-5 months cool dry nonfreezing winter'
      evidence:
        - source_id: ctahr_lychee_fn2
          relation: supports
        - source_id: uf_hs6_lychee
          relation: supports
        - source_id: fao_lychee_mgmt
          relation: supports
    - id: lychee-cold-freeze-limits
      kind: descriptive
      statement: 'Young lychee trees suffer cold injury at -2 to 0 C (28 to 32 F) and mature trees experience severe limb damage or death after several hours at -3 to -4 C (24 to 25 F), because lychee does not acclimate to freezes following cool nonfreezing exposure.'
      quantity:
        property: freeze_injury_threshold_mature
        unit: C
        min: -4
        max: -3
        basis: 'UF/IFAS South Florida multi-hour exposure damage/death range'
      evidence:
        - source_id: uf_hs6_lychee
          relation: supports
        - source_id: morton_lychee
          relation: qualifies
    - id: lychee-soil-ph-acid-hawaii
      kind: descriptive
      statement: 'Under Hawaii upland basaltic/acid conditions, extension guidance specifies fertile well-drained soils at pH 5.0 to 5.5, whereas Chinese literature recommends pH 6.0 to 7.0 and South Florida plantings tolerate high-pH oolitic limestone only with Fe-EDDHA chelate soil drenches and foliar micronutrient sprays.'
      quantity:
        property: soil_ph_acid_target
        unit: pH
        min: 5.0
        max: 5.5
        basis: 'UH-CTAHR Hawaii recommendation (retained separate from China pH 6.0-7.0 and FL limestone adaptation)'
      evidence:
        - source_id: ctahr_lychee_fn2
          relation: supports
        - source_id: morton_lychee
          relation: qualifies
        - source_id: uf_hs6_lychee
          relation: qualifies
    - id: lychee-nonclimacteric-harvest
      kind: recommendation
      statement: 'Harvest lychee non-climacteric fruit only after full cultivar-specific skin coloration and eating sweetness develop on the tree, cutting clusters with stem attached, because detached fruit do not gain sweetness or ripen further.'
      evidence:
        - source_id: ctahr_lychee_fn29
          relation: supports
        - source_id: uf_hs6_lychee
          relation: supports
    - id: lychee-diag-vegetative-flush-failure
      kind: descriptive
      statement: 'Poor spring bloom accompanied by vigorous autumn or early-winter dark-green or reddish shoot flushes indicates excess soil nitrogen, high leaf nitrogen above 1.8 to 1.85 percent, late tip-pruning after August, or warm wet winter conditions rather than cultivar sterility.'
      evidence:
        - source_id: ctahr_lychee_fn2
          relation: supports
        - source_id: uf_hs6_lychee
          relation: supports
        - source_id: fao_lychee_mgmt
          relation: supports
    - id: lychee-diag-splitting-and-corky-bark
      kind: descriptive
      statement: 'Longitudinal skin cracking during fruit swell points to erratic irrigation or hot dry winds following heavy rain, whereas raised beige-to-black fissured bark galls on limbs indicate corky bark disease (Dolabra nepheliae) requiring tool sanitization in 10 percent bleach rather than intercropping with rambutan.'
      evidence:
        - source_id: morton_lychee
          relation: supports
        - source_id: ctahr_pd86
          relation: supports
    - id: lychee-safety-hypoglycin-mcpg
      kind: recommendation
      statement: 'Never consume raw lychee seeds or allow undernourished or fasted children to eat unripe or excessive lychee arils on an empty stomach; both methylenecyclopropylglycine (MCPG) and hypoglycin A occur in lychee fruit (12.4 to 152 ug/g HGA and 44.9 to 220 ug/g MCPG dried weight in outbreak samples versus lower market aril levels) and block gluconeogenesis and fatty acid beta-oxidation, causing fatal hypoglycemic encephalopathy.'
      evidence:
        - source_id: pmc_isenberg_2016
          relation: supports
        - source_id: pmc_sinha_2020
          relation: supports
---
# Lychee (*Litchi chinensis*)

## Quick Reference Card

| Field | Guidance | Details |
| --- | --- | --- |
| Material | Clonal air-layer (`marcot`) or grafted nursery tree (`'Mauritius'`, `'Brewster'`, `'Kaimana'`, `'Hak Ip'`) | [Propagation Choice](#lychee-clonal-propagation-rule) |
| Site, Climate & Soil | Full sun, windbreak, frost-free cool dry winter (<15 °C induction; lethal near -3 to -4 °C); pH 5.0–5.5 (HI) / 6.0–7.0 (China) / amended calcareous (FL) | [Floral Induction](#lychee-winter-floral-induction), [Soil pH](#lychee-soil-ph-acid-hawaii) |
| Establishment & Spacing | Rooted marcot planted on raised mound if poorly drained; 6×6 m to 8×12 m standard (or 300–1,500 trees/ha heavily pruned); shade & wind protection first flush | [Establish Procedure](../procedures/establish-lychee.md) |
| Maintenance & Training | Feed only after first flush; stop N & heavy watering after Aug–Oct flush maturity; Fe-EDDHA drenches on calcareous soils; prune right after harvest | [Establish & Care](../procedures/establish-lychee.md#lychee-postharvest-flush-cutoff) |
| Diagnostics / Investigate | Heavy winter leaf flush = N/water too late; chlorosis on limestone = Fe deficiency; split fruit = uneven moisture/hot wind; raised black fissured bark = *Dolabra nepheliae* | [Diagnostics](#lychee-diag-vegetative-flush-failure), [Splitting & Corky Bark](#lychee-diag-splitting-and-corky-bark) |
| Harvest & Storage | Stop irrigation 2–3 wk pre-harvest; cut full-color sweet clusters non-climacterically; store in PE bags at 2–5 °C, 90–95% RH (3–5 wk); never use unapproved fresh SO2 | [Harvest Procedure](../procedures/harvest-lychee.md) |
| Safety / Toxins | Avoid unripe arils and never eat seeds; hypoglycin A & MCPG risk severe hypoglycemia in fasted or malnourished children; orchard OP pesticide exposure reported in Bihar | [Toxicity Caution](#lychee-safety-hypoglycin-mcpg) |
| Sources & Gaps | 11 primary extension, FAO, taxonomic & biomedical sources inspected; open gaps tracked separately | [Source Appraisal](../sources/lychee-research.md) |

---

## Botanical Profile and Propagules

<a id="lychee-botanical-taxonomy"></a>
*Litchi chinensis* Sonn. (Sapindaceae) is a dense, symmetrical, broad-canopied evergreen tree reaching up to 12 m in height if unpruned, native to lowland riverbanks and coastal hills of southern China and southeastern Asia[^grin_litchi][^uf_hs6_lychee][^morton_lychee]. Compound pinnate leaves flush reddish before maturing shiny dark green[^uf_hs6_lychee]. Terminal panicles (thyrses) bear hundreds of small greenish flowers opening in three overlapping functional waves—early staminate (`M1`), functionally female (`F`), and late staminate (`M2`, with the highest pollen viability)—requiring honeybees, flies, or wasps for effective pollination[^uf_hs6_lychee][^morton_lychee]. While single trees set fruit, planting mixed cultivars can raise fruit set[^uf_hs6_lychee]. Fruits are 25–38 mm rounded to heart-shaped drupes whose warty-protuberant leathery pericarp turns yellow, pinkish, or crimson over a crisp, translucent white aril and single glossy brown seed (or aborted "chicken-tongue" seed in prized lines like `'No Mai Chee'` and `'Kaimana'`)[^uf_hs6_lychee][^ctahr_lychee_fn2][^morton_lychee].

<a id="lychee-clonal-propagation-rule"></a>
Lychee **must be propagated clonally** for predictable orchard performance[^uf_hs6_lychee][^fao_lychee_prop][^ctahr_fn49]. Seeds lose germination capacity rapidly outside the fruit—showing measurable viability decline within 1 day and total failure after 4 days in dry air—while chicken-tongue seeds are non-viable[^fao_lychee_prop][^morton_lychee]. Seedling trees rarely replicate cultivar fruit quality and require 10 or more years (5–25 years historically reported) to bear, whereas air-layered (marcotted) or grafted clones fruit in 3 to 5 years[^uf_hs6_lychee][^fao_lychee_prop][^morton_lychee]. Commercial nurseries favor air-layering (>=80% strike rate) because rootstock-scion incompatibility occurs intermittently in cleft or splice grafts (e.g., `'Salathiel'` performs better on `'Wai Chee'` rootstock than on `'Tai So'` in Australia)[^fao_lychee_prop]. Because air-layered trees lack a deep taproot, windbreak protection and staking are essential during establishment (see [Establish Procedure](../procedures/establish-lychee.md))[^ctahr_fn49][^uf_hs6_lychee].

Cultivars differ sharply in alternate bearing and edaphic adaptation:
- `'Mauritius'` bears more reliably year-to-year in South Florida (23–58 kg multi-year tree average) than `'Brewster'`, though its fruit are more susceptible to *Colletotrichum* anthracnose[^uf_hs6_lychee].
- `'Brewster'` (`'Chen Zi'`) endures light winter frost better than strictly tropical selections, shows good fruit quality (91–136 kg in peak years), but bears good crops roughly 1 year in 3–4 without tight flush control and exhibits Fe chlorosis on unamended limestone[^uf_hs6_lychee][^morton_lychee].
- `'Bengal'` resists limestone chlorosis better than `'Brewster'`, while `'Kaimana'` and `'Bosworth 3'` (`'Kwai May Pink'`) remain compact commercial favorites in Hawaii and Australia[^uf_hs6_lychee][^ctahr_lychee_fn2][^morton_lychee].

---

## Climate, Floral Induction, and Site Soil Tension

<a id="lychee-winter-floral-induction"></a>
Unlike strictly equatorial Sapindaceae such as rambutan, lychee performs unreliably at warm humid equatorial sea level because floral initiation depends on a **3 to 5 month cool, dry, nonfreezing rest period**[^uf_hs6_lychee][^ctahr_lychee_fn2]. Hawaii extension guidance specifies winter temperatures below 15 °C (15 °C day / 10 °C night) paired with dry soil after the late-autumn vegetative flush matures so trees withhold vegetative shoots until panicles emerge to 10–13 cm in mid-winter[^ctahr_lychee_fn2]. Note that regional observations differ on exact chilling severity: while northern production zones experience crisp 0–5 °C spells, Indian researchers note `'Brewster'` and local selections fruit in Mauritius where temperatures never drop below 4.4 °C (40 °F), provided dry autumn soil halts vegetative flushing[^morton_lychee][^uf_hs6_lychee].

<a id="lychee-cold-freeze-limits"></a>
Lychee is intermediate in cold hardiness between mango (less hardy) and sweet orange (more hardy)[^uf_hs6_lychee][^morton_lychee]. Young trees suffer leaf and shoot damage at `-2 to 0 °C` (`28 to 32 °F`), and mature trees suffer extensive limb dieback, bark splitting, or death when exposed for several hours to `-3 to -4 °C` (`24 to 25 °F`)[^uf_hs6_lychee]. Crucially, lychee **does not cold-acclimate** in response to cool nonfreezing autumn weather, and warm winter spells that stimulate tender vegetative flushes leave trees vulnerable to even mild freezes[^uf_hs6_lychee][^morton_lychee]. Cold-air drainage, southern/coastal slopes, and wind shelter are decisive near subtropical latitude limits[^uf_hs6_lychee][^morton_lychee].

<a id="lychee-soil-ph-acid-hawaii"></a>
Soil pH recommendations diverge substantially across regions and should not be blended into a single synthetic average:
- **Hawaii uplands (`f_n-2.pdf`)**: Well-drained, fertile organic soils at **pH 5.0–5.5** with abundant organic matter[^ctahr_lychee_fn2].
- **Southern China & Australia (`morton`, `ac681e08`)**: Sandy/alluvial loams and well-drained river banks at **pH 6.0–7.0**, applying dolomite only if pH drops below 5.5 alongside low Mg[^morton_lychee][^fao_lychee_mgmt].
- **South Florida oolitic limestone (`HS6`)**: Calcareous high-pH rockland soils are tolerated only if trees receive **2 to 4 soil drenches of Fe-EDDHA chelate per year** plus foliar Mn, Zn, Mg, B, and Mo sprays during the warm season; sandy loams with low organic matter outperform rich mucks, because high-N muck soils drive excessive vegetative growth and barren canopies[^uf_hs6_lychee].

All regions agree lychee **cannot tolerate stagnant waterlogging** (maintain moving water tables at least 1.2–1.8 m deep or build 0.6–0.9 m planting mounds) or saline soils/irrigation[^uf_hs6_lychee][^morton_lychee].

---

## Harvest Physiology

<a id="lychee-nonclimacteric-harvest"></a>
Lychee fruit are **non-climacteric**, producing less than 1 nL/kg/h ethylene after detachment and failing to sweeten or color properly off the tree[^ctahr_lychee_fn29][^uf_hs6_lychee]. Harvesting immature green-shouldered fruit results in sour, insipid arils, whereas over-mature fruit turn flat and rapidly crack or decay[^ctahr_lychee_fn29][^uf_hs6_lychee]. Wait until the entire panicle reaches cultivar-characteristic bright red/pink-red pericarp color and sample-taste arils for sugar-acid balance before cutting clusters (see [Harvest Procedure](../procedures/harvest-lychee.md))[^ctahr_lychee_fn29][^uf_hs6_lychee].

---

## Diagnostics and Troubleshooting

<a id="lychee-diag-vegetative-flush-failure"></a>
### Symptom: Dense winter leaf flushes and sparse or absent spring panicles
- **Diagnostic check**: Inspect twig tips in late autumn–midwinter and test mature leaf N[^ctahr_lychee_fn2][^fao_lychee_mgmt]. Reddish/pale-green soft leaf flushes in Nov–Jan paired with leaf N above 1.8–1.85% indicate excess nitrogen (from late fertilizer, adjacent fertilized turf, or high-N muck soil), late-summer/fall tip pruning after August, or excessive autumn irrigation/warm rain[^ctahr_lychee_fn2][^uf_hs6_lychee][^fao_lychee_mgmt].
- **Differentiate from**: Normal alternate bearing following heavy previous crops or frost-killed terminal buds[^uf_hs6_lychee].
- **Action**: Cease all nitrogen fertilizer and routine irrigation after the late-summer/October flush matures (unless severe drought causes wilting); pinch unwanted late-November vegetative flushes back to a 2.5–5 cm stub rather than leaving full soft shoots[^ctahr_lychee_fn2][^uf_hs6_lychee]. Do not spray auxins or girdle trees expecting compensation if winter remains hot and wet[^fao_lychee_mgmt].

<a id="lychee-diag-splitting-and-corky-bark"></a>
### Symptom: Fruit pericarp splitting vs. raised black bark galls vs. panicle webbing
- **Longitudinal fruit skin splitting (especially sun-exposed fruit)**: Indicates abrupt water uptake during heavy rain after drought, or desiccating hot dry winds during rapid aril expansion[^morton_lychee]. Stabilize soil moisture uniformly from bloom through fruit swell (never drought-stress developing fruit) and shelter windward rows[^uf_hs6_lychee][^ctahr_lychee_fn2][^morton_lychee].
- **Raised beige-to-black fissured corky galls on trunk or limbs**: Suspect corky bark disease caused by *Dolabra nepheliae*, which infects lychee as well as rambutan and pulasan[^ctahr_pd86]. Prune severely gall-crusted limbs dry, remove prunings from the block, disinfest shears in **10% household bleach between cuts**, and **never intercrop lychee with rambutan or pulasan**[^ctahr_pd86].
- **Interveinal young-leaf yellowing on limestone/high-pH soil**: Iron chlorosis; treat with Fe-EDDHA soil drenches (foliar Fe sprays are ineffective)[^uf_hs6_lychee].
- **Dead emerging flower panicles with silk webbing**: Lychee webworm (*Crocidosema* sp.) during Feb–Apr bloom[^uf_hs6_lychee].
- **Sunken enlarging dark brown circular spots on ripening `'Mauritius'` fruit**: *Colletotrichum gloeosporioides* anthracnose[^uf_hs6_lychee].

---

## Food Safety and Toxin Cautions

<a id="lychee-safety-hypoglycin-mcpg"></a>
**Warning — Hypoglycin A and Methylenecyclopropylglycine (MCPG) toxicity in fasted or undernourished individuals and in seeds:**
1. **Compound and mechanism**: *Litchi chinensis* seeds and fruit arils contain the cyclopropylamino acids **methylenecyclopropylglycine (MCPG)** and **hypoglycin A (HGA)**, which are metabolized to inhibitors of fatty acid beta-oxidation and hepatic gluconeogenesis[^pmc_isenberg_2016][^pmc_sinha_2020]. When consumed by young, undernourished, or evening-fasted individuals lacking hepatic glycogen reserves, these toxins precipitate severe refractory hypoglycemia, aminoacidemia, and fatal acute encephalopathy (documented across Muzaffarpur, India; Bangladesh; and Vietnam, predominantly affecting children ages 1–10 with >20–30% case fatality)[^pmc_isenberg_2016][^pmc_sinha_2020].
2. **Concentration gradient (outbreak/unripe vs. commercial ripe arils)**: Isotope-dilution HPLC-MS/MS analysis documented dried commercial litchi arils ranging from `<1.00 to 9.73 ug/g` MCPG and `<1.00 to 21.2 ug/g` HGA, whereas six homogenized outbreak technical-assist litchi aril samples contained far higher levels (`44.9 to 220 ug/g` MCPG and `12.4 to 152 ug/g` HGA dry weight)[^pmc_isenberg_2016].
3. **Practical risk controls**:
   - **Discard seeds** — seeds carry higher baseline toxin loads than mature edible arils and must never be eaten raw[^pmc_sinha_2020][^pmc_isenberg_2016].
   - **Do not eat unripe fruit**, especially fallen unripe/green fruit, and **never give unripe or large quantities of lychee to hungry, malnourished, or fasted children without an evening meal / carbohydrate intake**[^pmc_sinha_2020].
   - Note co-factor context: Muzaffarpur urine surveillance also detected organophosphate (OP) diethyl phosphate metabolites alongside MCPG, reinforcing strict compliance with pre-harvest spray intervals in commercial orchards[^pmc_sinha_2020].

*(Nutrition per 100 g fresh raw aril per USDA reference cited by UF/IFAS: 82% water, 66 kcal, 16.5 g carbohydrate, 1.3 g dietary fiber, 0.83 g protein, 0.44 g fat, 171 mg K, 71.5 mg vitamin C[^uf_hs6_lychee].)*

[^grin_litchi]: USDA ARS GRIN-Global Taxonomy, *Litchi chinensis* Sonn. — https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=22399
[^ctahr_lychee_fn2]: Zee, Yen, & Nishina (1999), UH-CTAHR F&N-2 *Growing Lychee in Hawaii* — https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-2.pdf
[^uf_hs6_lychee]: Crane, Balerdi, & Maguire (2005), UF/IFAS Extension HS6 *Lychee Growing in the Florida Home Landscape* — https://journals.flvc.org/edis/en/article/download/116068/114251
[^fao_lychee_prop]: FAO *The Lychee Crop in Asia and the Pacific*, Ch. 5 Propagation and Establishment — https://www.fao.org/4/ac681e/ac681e07.htm
[^fao_lychee_mgmt]: FAO *The Lychee Crop in Asia and the Pacific*, Ch. 6 Orchard Management — https://www.fao.org/4/ac681e/ac681e08.htm
[^morton_lychee]: Morton (1987), *Fruits of Warm Climates*: Lychee — https://www.hort.purdue.edu/newcrop/morton/lychee.html
[^ctahr_lychee_fn29]: Paull, Chen, & Ketsa (2014), UH-CTAHR F&N-29 *Lychee Postharvest Quality-Maintenance Guidelines* — https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-29.pdf
[^ctahr_fn49]: Love, Bowen, & Fleming (2017), UH-CTAHR F&N-49 *Tropical Fruit Tree Propagation Guide* — https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
[^ctahr_pd86]: Combs, Nickum, & Nelson (2012), UH-CTAHR PD-86 *Corky Bark Disease of Rambutan* — https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/pd-86.pdf
[^pmc_isenberg_2016]: Isenberg et al. (2016), *Quantification of Toxins in Soapberry Arils*, PMC5098216 — https://pmc.ncbi.nlm.nih.gov/articles/PMC5098216/
[^pmc_sinha_2020]: Sinha et al. (2020), *Recurring Outbreak of Litchi Fruit Consumption in Muzaffarpur*, PMC7774918 — https://pmc.ncbi.nlm.nih.gov/articles/PMC7774918/
