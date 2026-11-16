---
type: Procedure
title: 'Harvest, store above chilling injury, diagnose, and apply furanocoumarin safety for grapefruit'
description: 'Judge grapefruit ripeness by taste after sustained summer heat units rather than yellow peel alone, avoid chilling injury below 50 °F, distinguish Star Ruby Phytophthora and alkaline chlorosis from HLB, and enforce strict CYP3A4/OATP drug-interaction precautions.'
status: draft
sources:
- id: uc-ipm-culture
  title: 'UC IPM — Cultural Tips for Growing Citrus'
  resource: https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-citrus/
- id: uc-santa-clara
  title: 'UC Master Gardeners of Santa Clara County — Growing Great Citrus'
  resource: https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/growing-great-citrus
- id: morton-grapefruit
  title: 'Purdue NewCROP / Morton (1987) — Grapefruit (Citrus paradisi)'
  resource: https://hort.purdue.edu/newcrop/morton/grapefruit.html
- id: az-1925
  title: 'University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo Production in Arizona'
  resource: https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf
- id: lsu-cold
  title: 'LSU AgCenter — Protect Your Citrus Trees From the Cold'
  resource: https://apps.lsuagcenter.com/news_archive/2014/January/headline_news/Protect-your-citrus-trees-from-the-cold.htm
- id: uf-hs132
  title: 'UF/IFAS Extension (HS132 / HS867) — Citrus Culture in the Home Landscape'
  resource: https://ask.ifas.ufl.edu/publication/HS132/pdf
- id: uc-ipm-hlb
  title: 'UC IPM — Huanglongbing (HLB) Pest Management Guidelines'
  resource: https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/
- id: uf-hs261
  title: 'UF/IFAS Extension (HS261 / HS-1015) — Field Diagnosis and Management of Phytophthora Diseases'
  resource: https://ask.ifas.ufl.edu/publication/HS261/pdf
- id: uf-cg009
  title: 'UF/IFAS Extension (CG009 / PP-156) — Phytophthora Foot Rot, Crown Rot, and Root Rot'
  resource: https://ask.ifas.ufl.edu/publication/CG009/pdf
- id: fda-grapefruit-drugs
  title: 'U.S. FDA Consumer Update — Grapefruit Juice and Medication Interactions'
  resource: https://www.fda.gov/consumers/consumer-updates/grapefruit-juice-and-some-drugs-dont-mix
- id: cmaj-pmc3589309
  title: 'Bailey et al. 2013 (CMAJ) — Grapefruit-Medication Interactions: Forbidden Fruit or Avoidable Consequences? (PMC3589309)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC3589309/
- id: uf-crec-914
  title: 'UF/IFAS News — Researchers Pinpoint Culprits in Grapefruit/Drug Interactions (UF 914 Hybrid)'
  resource: https://archive.news.ufl.edu/articles/2012/12/researchers-pinpoint-culprits-in-grapefruitdrug-interactions-ufifas-citrus-b.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: taste-maturity-after-heat-units
    kind: recommendation
    statement: 'Sample fruit taste directly once sufficient summer heat units accumulate rather than judging by yellow or pink peel color alone (7 to 8 months in hot deserts vs up to 13 months in cool valleys), harvest dry fruit cleanly off the tree ahead of 26 °F freezes, and leave remaining ripe crop stored on the tree for months where freezes stay rare.'
    quantity:
      property: fruit_freeze_threshold_f
      value: 26
      unit: °F
    applicability:
      conditions: Non-climacteric grapefruit never loses harsh acidity after picking; red-fleshed fruit left into warm late spring often tastes sweeter even when stem ends regreen.
    evidence:
    - source_id: uc-ipm-culture
      relation: supports
      locator: Harvesting and Storing
    - source_id: morton-grapefruit
      relation: supports
      locator: 'Season / Keeping Quality'
    - source_id: az-1925
      relation: supports
      locator: Heat Units and Harvest Maturity
    - source_id: uc-santa-clara
      relation: supports
      locator: 'Grapefruit / Harvesting'
    - source_id: lsu-cold
      relation: supports
      locator: Freeze Protection Fruit Thresholds
    - source_id: uf-hs132
      relation: supports
      locator: Harvesting On-Tree Storage
  - id: chilling-injury-and-storage
    kind: recommendation
    statement: 'Hold commercial harvested grapefruit unwashed at 50 to 59 °F (10 to 15 °C) rather than deep refrigeration below 50 °F, because cold temperatures induce sunken brown chilling-injury peel pitting unless fruit is preconditioned for 7 days at 60.8 °F (16 °C); domestic refrigerators hold fresh fruit for 2 to 3 weeks.'
    quantity:
      property: chilling_injury_threshold_f
      value: 50
      unit: °F
    applicability:
      conditions: Do not wash protective surface wax off home fruit until eating; excessive dry naringin bitterness peaks in under-heated early winter picks.
    evidence:
    - source_id: morton-grapefruit
      relation: supports
      locator: 'Keeping Quality (Storage and Chilling)'
    - source_id: az-1925
      relation: supports
      locator: Postharvest Storage
  - id: investigate
    kind: recommendation
    statement: 'Separate HLB (asymmetrical yellow leaf mottle, stunted shoots, sour lopsided fruit) from Swingle high-pH iron chlorosis (bright yellow new leaves with green veins), salinity tip burn, Phytophthora foot/brown rot (>10 to 20 propagules/cm3 soil, to which Star Ruby is especially susceptible), and < 50 °F chilling peel pitting.'
    quantity:
      property: phytophthora_soil_threshold
      min: 10
      max: 20
      unit: propagules/cm3
    applicability:
      conditions: Granulation or ricey dry vesicles can also develop on vigorous young trees or delayed desert picks when fall-to-spring stress dries juice sacs.
    evidence:
    - source_id: uc-ipm-hlb
      relation: supports
      locator: 'Symptoms / Diagnosis'
    - source_id: az-1925
      relation: supports
      locator: 'Star Ruby Sensitivity / Granulation / Chlorosis'
    - source_id: uf-hs261
      relation: supports
      locator: 'Field Diagnosis of Phytophthora'
    - source_id: uf-cg009
      relation: supports
      locator: Soil Propagule Thresholds
    - source_id: morton-grapefruit
      relation: supports
      locator: Chilling Peel Pitting
  - id: furanocoumarin-and-peel-safety
    kind: recommendation
    statement: 'Require medication screening before consuming grapefruit or its juice: a single whole fruit or 200 to 250 mL juice irreversibly inhibits gut CYP3A4 (persisting at ~25 percent inhibition 24 hours later, making dose-spacing ineffective) and suppresses OATP uptake of fexofenadine; also wear gloves during bulk peeling or juicing to prevent d-limonene dermatitis.'
    quantity:
      property: cyp3a4_residual_inhibition_24h_percent
      value: 25
      unit: '%'
    applicability:
      conditions: At-risk drug classes include oral statins (simvastatin, atorvastatin, lovastatin), calcium channel blockers (felodipine, nifedipine), antiarrhythmics (amiodarone), immunosuppressants (cyclosporine, tacrolimus), and blood thinners (apixaban, ticagrelor); low-furanocoumarin UF 914 remains investigational.
    evidence:
    - source_id: fda-grapefruit-drugs
      relation: supports
      locator: 'Affected Drugs / CYP3A4 and Transporters'
    - source_id: cmaj-pmc3589309
      relation: supports
      locator: 'Table 1 / Consumption Circumstances / Mechanism'
    - source_id: uf-crec-914
      relation: supports
      locator: Breeding UF 914
    - source_id: morton-grapefruit
      relation: supports
      locator: Toxicity (Peel Oils)
  relations:
  - predicate: applies_to
    target: /crops/grapefruit.md
---

# Harvest, store above chilling injury, diagnose, and apply furanocoumarin safety for grapefruit

Time [grapefruit](../crops/grapefruit.md) picking by direct flavor testing after warm heat-unit accumulation, protect thin-skinned harvested fruit from chilling injury below `50 °F`, and enforce clinical medication precautions before consumption or sharing.

## Heat-unit taste maturity and tree storage

<a id="taste-maturity-after-heat-units"></a>
Never pick an entire grapefruit tree simply because exteriors turned pale yellow or blushed pink: peel pigments follow autumn chill rather than juice sweetness, and unripe desert or coastal fruit picked too early stays harshly acidic and bitter with naringin because citrus is non-climacteric.[^uc-ipm-culture][^uc-santa-clara][^morton-grapefruit] Low-desert crops reach smooth sweetness in **`7–8 months`**, whereas cooler coastal/inland valleys require up to **`13 months`**.[^morton-grapefruit][^az-1925] Sample representative fruit monthly, pull-snap-twist dry fruit cleanly (or clip flush to save thin humid-grown rinds), strip mature fruit before forecasted **`26 °F` freezes**, and otherwise use the tree as living cold storage for **`4–6+ months`**, ignoring harmless spring stem-end regreening.[^uf-hs132][^lsu-cold][^uc-ipm-culture][^az-1925]

## Avoiding `< 50 °F` chilling injury in storage

<a id="chilling-injury-and-storage"></a>
Unlike sweet orange (`36–39 °F`) or mandarin (`41 °F`), grapefruit is **chilling-sensitive below `50 °F` (`10 °C`)**: extended cool holding below `50 °F` triggers sunken brown **peel pitting** and watery rind collapse unless fruit is preconditioned at **`60.8 °F` (`16 °C`) for `7 days`** prior to long commercial storage at **`50–59 °F` (`10–15 °C`)**.[^morton-grapefruit][^az-1925] Keep home-picked fruit unwashed until eating (`2–3 weeks` in household chillers without long-term storage damage).[^morton-grapefruit]

## Diagnostics and field investigation

<a id="investigate"></a>
Distinguish overlapping stress signatures systematically:

- **Asymmetrical HLB vs alkaline iron chlorosis:** Check yellow shoots across the midrib. Asymmetric blotchy mottling paired with sour lopsided fruit indicates **HLB** (report immediately and obey quarantine boundaries), whereas crisp bright-yellow new leaves etched with dark green veins signal alkaline/clay **iron chlorosis**—especially common where `'Swingle'` citrumelo was planted on calcareous soil.[^uc-ipm-hlb][^az-1925]
- **Foot rot, salinity burn, & brown rot:** `'Star Ruby'` scions and flooded crowns are particularly sensitive to *Phytophthora* gum lesions (`>10–20 propagules/cm³` soil) and rancid olive-brown splashed fruit rot, while coastal/well water salts scorch older leaf margins.[^az-1925][^uf-hs261][^uf-cg009]
- **Postharvest pitting vs tree-borne dry vesicles:** Sunken brown rinds emerging in `< 50 °F` cold storage point to chilling injury rather than decay, while ricey dry juice sacs late in the season reflect granulation or moisture deficits.[^morton-grapefruit][^az-1925]

## Dietary medication and peel-oil safety

<a id="furanocoumarin-and-peel-safety"></a>
Treat fresh grapefruit, frozen concentrate, juice, and marmalade as pharmacologically active items rather than neutral table fruit:[^fda-grapefruit-drugs][^cmaj-pmc3589309]

- **Irreversible CYP3A4 blockade:** One whole grapefruit or **`200–250 mL`** of juice supplies enough furanocoumarins to permanently inactivate intestinal **CYP3A4** enzymes (leaving **~`25%` residual suppression at `24 hours`** and requiring days of new enzyme synthesis to clear). Do **NOT** advise taking pills a few hours apart to bypass risk—check prescriptions with a clinician or pharmacist for high-risk substrates (atorvastatin, simvastatin, lovastatin; felodipine, nifedipine, amiodarone, apixaban, ticagrelor; cyclosporine, tacrolimus; buspirone, oral oxycodone/fentanyl).[^cmaj-pmc3589309][^fda-grapefruit-drugs]
- **Opposite OATP transporter suppression:** Grapefruit (along with orange and apple juice) inhibits uptake transporters for **fexofenadine** (Allegra), cutting blood levels and allergy efficacy.[^fda-grapefruit-drugs]
- **Related citrus & breeding:** [Pomelo](../crops/pomelo.md), Seville orange, and lime trigger similar furanocoumarin effects whereas [sweet orange](../crops/orange.md) and [mandarin](../crops/mandarin.md) do not; low-furanocoumarin pomelo-grapefruit hybrids such as **`UF 914`** show promise in enzyme assays yet remain under clinical evaluation before clearance for medicated patients.[^cmaj-pmc3589309][^az-1925][^uf-crec-914] Wear gloves when juicing or grating zest in volume to avoid terpene/limonene skin irritation.[^morton-grapefruit]

[^uc-ipm-culture]: [UC IPM — Cultural Tips for Growing Citrus](https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-citrus/).
[^uc-santa-clara]: [UC Master Gardeners of Santa Clara County — Growing Great Citrus](https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/growing-great-citrus).
[^morton-grapefruit]: [Purdue NewCROP / Morton (1987) — Grapefruit (Citrus paradisi)](https://hort.purdue.edu/newcrop/morton/grapefruit.html).
[^az-1925]: [University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo Production in Arizona](https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf).
[^lsu-cold]: [LSU AgCenter — Protect Your Citrus Trees From the Cold](https://apps.lsuagcenter.com/news_archive/2014/January/headline_news/Protect-your-citrus-trees-from-the-cold.htm).
[^uf-hs132]: [UF/IFAS Extension (HS132 / HS867) — Citrus Culture in the Home Landscape](https://ask.ifas.ufl.edu/publication/HS132/pdf).
[^uc-ipm-hlb]: [UC IPM — Huanglongbing (HLB) Pest Management Guidelines](https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/).
[^uf-hs261]: [UF/IFAS Extension (HS261 / HS-1015) — Field Diagnosis and Management of Phytophthora Diseases](https://ask.ifas.ufl.edu/publication/HS261/pdf).
[^uf-cg009]: [UF/IFAS Extension (CG009 / PP-156) — Phytophthora Foot Rot, Crown Rot, and Root Rot](https://ask.ifas.ufl.edu/publication/CG009/pdf).
[^fda-grapefruit-drugs]: [U.S. FDA Consumer Update — Grapefruit Juice and Medication Interactions](https://www.fda.gov/consumers/consumer-updates/grapefruit-juice-and-some-drugs-dont-mix).
[^cmaj-pmc3589309]: [Bailey et al. 2013 (CMAJ) — Grapefruit-Medication Interactions: Forbidden Fruit or Avoidable Consequences? (PMC3589309)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3589309/).
[^uf-crec-914]: [UF/IFAS News — Researchers Pinpoint Culprits in Grapefruit/Drug Interactions (UF 914 Hybrid)](https://archive.news.ufl.edu/articles/2012/12/researchers-pinpoint-culprits-in-grapefruitdrug-interactions-ufifas-citrus-b.html).
