---
type: Crop
title: Bitter Orange
description: 'High-pectin sour/Seville orange (Citrus × aurantium) prized for marmalade rind, neroli blossoms, and calcareous/Phytophthora-tolerant rootstocks—morphologically distinct from sweet orange and sharply vulnerable to CTV quick decline.'
status: draft
sources:
- id: grin-aurantium
  title: 'USDA ARS GRIN-Global Taxon: Citrus × aurantium L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10684
- id: morton-sour-orange
  title: 'Morton (1987), Sour Orange, Fruits of Warm Climates (Purdue NewCROP)'
  resource: https://hort.purdue.edu/newcrop/morton/sour_orange.html
- id: usda-citrus-id
  title: 'USDA APHIS Citrus ID: Sour Oranges (Citrus aurantium)'
  resource: https://idtools.org/citrus_id/index.cfm?packageID=1179&entityID=8827
- id: ucr-seville
  title: 'UCR Givaudan Citrus Variety Collection: Seville Sour Orange (CRC 3856)'
  resource: https://citrusvariety.ucr.edu/crc3856
- id: ucr-smooth-flat-seville
  title: 'UCR Givaudan Citrus Variety Collection: Smooth Flat Seville (CRC 4079)'
  resource: https://citrusvariety.ucr.edu/crc4079
- id: ncsu-aurantium
  title: 'NC State Extension Gardener Plant Toolbox: Citrus × aurantium'
  resource: https://plants.ces.ncsu.edu/plants/citrus-x-aurantium/
- id: frontiers-bowman-2021
  title: 'Bowman et al. (2021), SuperSour Citrus Rootstock Hybrids and Sour Orange Context, Front. Plant Sci.'
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2021.741009/pdf
- id: pmc-ctv-2731079
  title: 'Citrus tristeza virus characterization and sour orange decline (PMC2731079 EPMC XML)'
  resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2731079/fullTextXML
- id: nccih-bitter-orange
  title: 'NIH NCCIH: Bitter Orange Usefulness and Safety'
  resource: https://www.nccih.nih.gov/health/bitter-orange
- id: pmc-phytophotodermatitis
  title: 'Phytophotodermatitis from Rutaceae furanocoumarins review (PMC11355232)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11355232/
- id: rhs-citrus
  title: 'RHS: How to grow citrus'
  resource: https://www.rhs.org.uk/fruit/citrus/grow-your-own
- id: ucipm-fertilizing
  title: 'UC IPM Home and Landscape: Fertilizing Citrus'
  resource: https://ipm.ucanr.edu/home-and-landscape/fertilizing-citrus/
- id: ucipm-pruning
  title: 'UC IPM Home and Landscape: Training, Pruning, and Thinning Citrus'
  resource: https://ipm.ucanr.edu/home-and-landscape/training-pruning-and-thinning-citrus/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: bitter-orange-sweet-orange-distinction
    kind: descriptive
    statement: Bitter orange (Citrus × aurantium, pummelo × mandarin hybrid) differs diagnostically from dessert sweet orange (C. sinensis) by prominently broad-winged petioles (~63% longer, averaging 25.89 mm vs. 15.91 mm), sunken peel oil glands, 5–12% staminate male flowers (vs. 0%), a hollow ripe fruit center, high-pectin bitter/sour pulp, and 0.4–1.0% methyl anthranilate in neroli blossom oil; U.S. 'Bouquet' sour orange sold as "bergamot" is not Calabrian C. bergamia.
    quantity:
      property: average winged petiole length
      value: 25.89
      unit: mm
    evidence:
    - source_id: usda-citrus-id
      relation: supports
      locator: Winged petiole measurements, sunken glands, staminate flower %, and methyl anthranilate
    - source_id: morton-sour-orange
      relation: supports
      locator: Hollow ripe center, bitter/sour 10-12 segments, and 'Bouquet' vs bergamot clarification
    - source_id: grin-aurantium
      relation: supports
      locator: Hybrid origin and synonymy (Seville, bigarade, sour orange, daidai)
  - id: bitter-orange-cultivars-and-uses
    kind: descriptive
    statement: Select scions by product goal rather than eating out of hand—'Seville' and high-pectin Florida selections such as 'Oklawaha' for thick-rind bitter marmalade, 'Bouquet' ('Riche Défouille') for fragrant neroli blossoms and petitgrain shoots, or dried green/ripe peel (including Curaçao liqueurs)—while Australian selections 'Smooth Flat Seville' and 'Fraser Seville' offer improved CTV tolerance.
    evidence:
    - source_id: morton-sour-orange
      relation: supports
      locator: "'Oklawaha', 'Bouquet', Seville export fruit, Curaçao peel, and neroli/petitgrain cultivars"
    - source_id: ucr-seville
      relation: supports
      locator: "'Seville' sour orange January–March ripening profile"
    - source_id: ucr-smooth-flat-seville
      relation: supports
      locator: "'Smooth Flat Seville' CTV tolerance and reduced (~<=60%) nucellar embryony"
  - id: bitter-orange-site-climate-tolerance
    kind: descriptive
    statement: Trees reach 3–9 m upright with 2.5–8 cm thorns, thrive in full sun (>=6 hours/day) across acid (<6.0) to alkaline (>8.0) clay, loam, or silt soils, withstand wet/high-water-table and mildly saline sites better than sweet orange, and show greater brief-frost tolerance outdoors in USDA Zones 8a–11b while preferring minimal root disturbance at planting.
    quantity:
      property: mature tree height outdoors
      min: 3
      max: 9
      unit: m
    applicability:
      conditions: Field-grown warm-subtropical or Mediterranean landscapes; grow in free-draining containers overwintered at 5–13 °C in freezing climates.
    evidence:
    - source_id: morton-sour-orange
      relation: supports
      locator: 3–9 m height, 2.5–8 cm thorns, brief frost tolerance, and low/rich/high-water-table soils
    - source_id: ncsu-aurantium
      relation: supports
      locator: Full sun >=6 hr, acid-to-alkaline pH tolerance, USDA Zones 8a–11b, and transplant disturbance sensitivity
    - source_id: rhs-citrus
      relation: supports
      locator: Container culture and 5–13 °C frost-free winter protection in cold climates
  - id: bitter-orange-rootstock-vs-ctv
    kind: recommendation
    statement: Sour orange excels as a traditional uniform apomictic polyembryonic seedling rootstock on calcareous, high-pH, or seasonally wet soils because it resists Phytophthora foot rot and elevates scion Brix/acid quality, but avoid standard sour orange rootstock wherever Citrus tristeza virus (CTV) or its efficient brown citrus aphid vector (Toxoptera citricida) is present because lethal CTV quick decline destroys trees within weeks.
    evidence:
    - source_id: frontiers-bowman-2021
      relation: supports
      locator: Nucellar uniformity, high-pH/Phytophthora/quality strengths vs lethal CTV quick decline
    - source_id: pmc-ctv-2731079
      relation: supports
      locator: Quick decline on C. aurantium rootstock and brown citrus aphid spread
    - source_id: morton-sour-orange
      relation: supports
      locator: 1–2 yr seedling budding, mal di gomma foot-rot resistance, and sour orange scab (Elsinoe fawcettii) susceptibility
  - id: bitter-orange-diagnostics
    kind: recommendation
    statement: When a tree on sour orange rootstock suddenly wilts with heavy small fruit crop and scarce trunk shoots, cut a small bark window across the bud union to check for dark brown staining and inner-bark "honeycombing" (pinholes below the union diagnostic of CTV quick decline) and inspect young shoots for raised warty corky lesions caused by sour orange scab (Elsinoe fawcettii), which attacks sour orange strongly unlike sweet orange.
    evidence:
    - source_id: pmc-ctv-2731079
      relation: supports
      locator: Pinholing/honeycombing below the bud union under CTV decline
    - source_id: morton-sour-orange
      relation: supports
      locator: Sour orange scab (Elsinoe fawcettii) susceptibility vs sweet orange resistance
  - id: bitter-orange-care-and-feeding
    kind: recommendation
    statement: Protect shallow roots when transplanting, split nitrogen in January/February, May, and June (or use March–October high-N liquid citrus feed in pots), treat spring interveinal chlorosis with foliar chelated zinc and iron, paint exposed limbs with 50:50 latex/water whitewash, and strip thorny rootstock shoots below grafted cultivars—noting that trees grown strictly on their own roots lack a graft union.
    evidence:
    - source_id: ncsu-aurantium
      relation: supports
      locator: Intolerance of root disturbance during establishment
    - source_id: ucipm-fertilizing
      relation: supports
      locator: Split Jan/Feb-May-June nitrogen and spring foliar Zn/Fe correction
    - source_id: ucipm-pruning
      relation: supports
      locator: Rootstock sucker removal on grafted trees and 50:50 whitewash sunburn shield
    - source_id: rhs-citrus
      relation: supports
      locator: Container spring–autumn vs winter feeding cycle
  - id: bitter-orange-harvest-and-processing
    kind: descriptive
    statement: Clip thick, rough reddish-orange marmalade fruits (7–8 cm diameter) when peel turns bright orange-red and pectin/essential-oil levels peak—typically January–March in Riverside California or winter Seville seasons—or gather freshly opened blossoms for steam/enfleurage neroli oil and pruned twigs/leaves for petitgrain; keep harvested fruit cool and dry or process promptly.
    quantity:
      property: typical ripe fruit diameter
      min: 7
      max: 8
      unit: cm
    evidence:
    - source_id: morton-sour-orange
      relation: supports
      locator: 7–8 cm reddish-orange rough peel fruit, 10–12 segments, marmalade, and neroli/petitgrain harvests
    - source_id: ucr-seville
      relation: supports
      locator: "'Seville' sour orange January–March ripening season"
    - source_id: rhs-citrus
      relation: supports
      locator: Clipped short-stem harvest and cool ventilated storage
  - id: bitter-orange-safety-cautions
    kind: recommendation
    statement: Wear gloves and wash skin promptly before sunlight when expressing bitter orange peel or harvesting oil-rich shoots to prevent UVA-activated (320–380 nm) furanocoumarin phytophotodermatitis; keep all plant parts away from dogs, cats, and horses; and treat dietary-supplement bitter orange extracts as distinct from culinary marmalade/peel because supplements contain p-synephrine (banned by NCAA, linked to blood-pressure/cardiovascular interaction concerns, avoided in pregnancy/lactation, and frequently mislabeled or adulterated).
    evidence:
    - source_id: pmc-phytophotodermatitis
      relation: supports
      locator: Citrus furanocoumarin UVA phytophotodermatitis skin reactions
    - source_id: ncsu-aurantium
      relation: supports
      locator: Toxicity warning for cats, dogs, and horses
    - source_id: nccih-bitter-orange
      relation: supports
      locator: Culinary food safety vs p-synephrine supplement cardiovascular, drug-interaction, pregnancy/lactation, and FDA adulteration risks
---
Bitter orange (*Citrus × aurantium* L.; syn. sour orange, Seville orange, *bigaradier*, *daidai*) is an ancient pummelo × mandarin hybrid grown not for fresh dessert eating—its acidic pulp and bitter membranes remain far too sour raw—but for high-pectin marmalade peel, Curaçao rind, neroli blossom oil, and hardy citrus rootstocks.[^grin-aurantium][^morton-sour-orange] Diagnostically, bitter orange separates cleanly from sweet orange (*C. sinensis*) by **~63% longer, broadly winged petioles** (mean **25.89 mm** vs. 15.91 mm), **sunken peel oil glands** (vs. convex), **5–12% staminate flowers**, a **hollow central fruit core** at ripeness, and **0.4–1.0% methyl anthranilate** in neroli oil; U.S. nurseries sometimes mislabel ornamental `'Bouquet'` sour orange as "bergamot," though it is true *C. aurantium* rather than Calabrian *C. bergamia*.<a id="bitter-orange-sweet-orange-distinction"></a>[^usda-citrus-id][^morton-sour-orange]

| Aspect | Practical Bitter Orange Summary | Go Deeper / Next Action |
|---|---|---|
| **Material & Cultivars** | Choose **'Seville'** or high-pectin **'Oklawaha'** for thick-peel marmalade, **'Bouquet' ('Riche Défouille')** for neroli blossoms/petitgrain, or CTV-tolerant Australian selections (**'Smooth Flat Seville'**, <=60% nucellar; **'Fraser Seville'**). Unbudded polyembryonic seedlings grow mostly true to seed (~1–2 yr to bud as rootstock), whereas named scions require budding/grafting.<a id="bitter-orange-cultivars-and-uses"></a>[^morton-sour-orange][^ucr-seville][^ucr-smooth-flat-seville] | [Establishment SOP](../procedures/establish-bitter-orange.md#choose-propagule-by-goal-and-ctv-risk) |
| **Rootstock vs. CTV Conflict** | Traditional sour orange seedling stock tolerates calcareous high-pH and wet soils and resists *Phytophthora* foot rot while boosting scion Brix/acid—**but suffers catastrophic Citrus tristeza virus (CTV) quick decline**, especially where brown citrus aphid (*Toxoptera citricida*) spreads severe strains. Avoid standard sour orange rootstock in CTV zones.<a id="bitter-orange-rootstock-vs-ctv"></a>[^frontiers-bowman-2021][^pmc-ctv-2731079][^morton-sour-orange] | Inspect budwood certification and rootstock choice before planting[^frontiers-bowman-2021] |
| **Site, Climate & Soil/pH** | Compact upright thorny tree (**3–9 m** tall, thorns **2.5–8 cm**), thriving in **>=6 hr sun** outdoors across **USDA Zones 8a–11b** (stands brief frost better than sweet orange), tolerant of **acid (<6.0) to alkaline (>8.0) clay, loam, or silt** and seasonally moist soils; move pots indoors (**5–13 °C** cool bright frost-free shelter) in cold winters.<a id="bitter-orange-site-climate-tolerance"></a>[^morton-sour-orange][^ncsu-aurantium][^rhs-citrus] | [Establishment SOP](../procedures/establish-bitter-orange.md#transplant-without-root-disturbance) |
| **Care, Training & Nutrition** | Avoid disturbing roots when planting. Outdoors split nitrogen **Jan/Feb, May, June**; in pots feed **Mar–Oct** high-N citrus feed and switch to winter feed **Nov–mid-Mar**. Foliar spray chelated **Zn/Fe** in spring flush if chlorotic; brush sun-exposed bark with **50:50 latex/water whitewash**; remove rootstock suckers on budded trees.<a id="bitter-orange-care-and-feeding"></a>[^ncsu-aurantium][^ucipm-fertilizing][^ucipm-pruning][^rhs-citrus] | Wear thick thorn-proof sleeves/gloves for 2.5–8 cm spines[^morton-sour-orange] |
| **Diagnostics & Investigate** | **If a tree on sour orange rootstock wilts abruptly with heavy small fruit:** slice a small bark flap across the graft union—pinholing (**"honeycombing"**) and brown staining just below the union confirm CTV decline rather than trunk foot rot. **If twigs/fruitlets show raised corky warts:** check for **sour orange scab (*Elsinoe fawcettii*)**, which hits sour orange hard unlike sweet orange.<a id="bitter-orange-diagnostics"></a>[^pmc-ctv-2731079][^morton-sour-orange] | Separate CTV union honeycombing from root wetness before fertilizing[^pmc-ctv-2731079] |
| **Harvest & Postharvest** | Clip **7–8 cm** reddish-orange rough fruits with a short stem at full winter color (**Jan–Mar** at Riverside) when pectin and peel volatiles peak; pick fresh open blossoms cleanly for neroli distillation or hydrosols and dry excess peel away from mold; store whole intact fruit cool and airy.<a id="bitter-orange-harvest-and-processing"></a>[^morton-sour-orange][^ucr-seville][^rhs-citrus] | [Harvest & Processing SOP](../procedures/harvest-bitter-orange.md#clip-bitter-orange-for-marmalade-and-peel) |
| **Safety, Toxins & Lookalikes** | Wear nitrile gloves and wash exposed skin before UVA daylight (**320–380 nm**) when grating/expressing peel oils (furanocoumarin phytophotodermatitis). Keep foliage/fruit out of reach of **dogs, cats, and horses**. Culinary marmalade/peel is far safer than concentrated bitter orange weight-loss supplements containing ***p*-synephrine** (NCAA banned stimulant; blood pressure/drug interactions; pregnancy/lactation caution; FDA survey documented frequent label errors/synthetic amine adulteration).<a id="bitter-orange-safety-cautions"></a>[^pmc-phytophotodermatitis][^ncsu-aurantium][^nccih-bitter-orange] | [Peel PPE & Extract Safety](../procedures/harvest-bitter-orange.md#separate-culinary-peel-from-synephrine-extracts-and-protect-skin) |
| **Sources & Known Gaps** | *Gaps:* Exact cold-hardiness degree cutoff separating leaf drop vs. cambium kill across *C. aurantium* scions (`'Seville'` vs. `'Bouquet'`) -> sets unprotected outdoor planting boundaries in Zone 8a/8b -> freeze-chamber cultivar test; verified quantitative peel/flower essential-oil yield per tree for backyard pruning harvests -> prevents over-thinning blossom crops -> weighed neroli/marmalade yield logs; container substrate salinity tolerance ceilings -> guides salty coastal water irrigation -> leachate-EC pot trial. | [Source & Gap Dossier](../sources/bitter-orange-research.md) |

## Rootstock Paradox: Soil Vigor vs. CTV Decline

Sour orange remained the benchmark citrus rootstock across the Mediterranean and Americas for over a century because apomictic polyembryonic seed lines grow uniform rootstocks tolerant of **alkaline calcareous soils, elevated water tables, mild salinity, and *Phytophthora* foot rot (*mal di gomma*)**, while boosting soluble solids and acidity in scion fruit.[^morton-sour-orange][^frontiers-bowman-2021] However, its fatal susceptibility to severe **Citrus tristeza virus (CTV)** strains vectored by brown citrus aphid (*Toxoptera citricida*) causes sudden tree wilt ("quick decline") and sieve-tube necrosis marked by inner-bark honeycombing below the bud union, forcing modern nurseries in CTV regions onto CTV-tolerant alternatives (`'Smooth Flat Seville'`, `'Fraser Seville'`, or modern trifoliate/SuperSour hybrids).[^frontiers-bowman-2021][^pmc-ctv-2731079][^ucr-smooth-flat-seville]

## Distinguishing Culinary Uses from Supplement Risks

Traditional Seville marmalade, Curaçao zest, and orange-flower water use low food-grade amounts of rind and blossom generally recognized as safe in foods, whereas concentrated bitter orange extract pills concentrate adrenergic ***p*-synephrine** and structurally ephedrine-like amines linked with cardiovascular interaction warnings, NCAA stimulant bans, pregnancy/breastfeeding cautions, and widespread supplement mislabeling/adulteration documented by FDA testing.[^nccih-bitter-orange] Meanwhile, cold-expressing fresh peel oils carries citrus furanocoumarin UVA phytophotodermatitis risk, and foliage/fruit is toxic to dogs, cats, and horses.[^pmc-phytophotodermatitis][^ncsu-aurantium]

---
[^grin-aurantium]: USDA ARS GRIN-Global. Taxon: *Citrus × aurantium* L. https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10684
[^morton-sour-orange]: Morton, J. F. (1987). Sour Orange (*Citrus aurantium*). In *Fruits of Warm Climates* (Purdue NewCROP). https://hort.purdue.edu/newcrop/morton/sour_orange.html
[^usda-citrus-id]: USDA APHIS Citrus ID Tool. Sour Oranges (*Citrus aurantium*). https://idtools.org/citrus_id/index.cfm?packageID=1179&entityID=8827
[^ucr-seville]: University of California Riverside Givaudan Citrus Variety Collection. Seville sour orange (CRC 3856). https://citrusvariety.ucr.edu/crc3856
[^ucr-smooth-flat-seville]: University of California Riverside Givaudan Citrus Variety Collection. Smooth Flat Seville (CRC 4079). https://citrusvariety.ucr.edu/crc4079
[^ncsu-aurantium]: NC State Extension Gardener Plant Toolbox. *Citrus × aurantium*. https://plants.ces.ncsu.edu/plants/citrus-x-aurantium/
[^frontiers-bowman-2021]: Bowman, K. D. et al. (2021). SuperSour: A new strategy for breeding superior citrus rootstocks. *Frontiers in Plant Science*, 12, 741009. https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2021.741009/pdf
[^pmc-ctv-2731079]: Citrus tristeza virus characterization on sour orange rootstock (PMC2731079 EPMC REST fullTextXML). https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2731079/fullTextXML
[^nccih-bitter-orange]: NIH National Center for Complementary and Integrative Health (NCCIH). Bitter Orange: Usefulness and Safety. https://www.nccih.nih.gov/health/bitter-orange
[^pmc-phytophotodermatitis]: Phytophotodermatitis review of Rutaceae furanocoumarins and cutaneous UVA injury (PMC11355232). https://pmc.ncbi.nlm.nih.gov/articles/PMC11355232/
[^rhs-citrus]: Royal Horticultural Society (RHS). How to grow citrus. https://www.rhs.org.uk/fruit/citrus/grow-your-own
[^ucipm-fertilizing]: University of California IPM. Fertilizing Citrus. https://ipm.ucanr.edu/home-and-landscape/fertilizing-citrus/
[^ucipm-pruning]: University of California IPM. Training, Pruning, and Thinning Citrus. https://ipm.ucanr.edu/home-and-landscape/training-pruning-and-thinning-citrus/
