---
type: Procedure
title: 'Harvest, cure, diagnose, and manage medication safety for pomelo'
description: 'Time early pomelo picking before internal granulation and < 26 °F freezes, cure thick-peeled fruit 3 to 6+ months, separate granulation from HLB and Phytophthora, and apply furanocoumarin medication and peel-oil safety guards.'
status: draft
sources:
- id: az-1925
  title: 'University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo Production in Arizona'
  resource: https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf
- id: morton-pummelo
  title: 'Purdue NewCROP / Morton (1987) — Pummelo (Citrus maxima)'
  resource: https://hort.purdue.edu/newcrop/morton/pummelo.html
- id: ctahr-fn17
  title: 'University of Hawaii CTAHR (F&N-17) — Pummelo in Hawaii'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-17.pdf
- id: nparks-maxima
  title: 'NParks Singapore Flora&FaunaWeb — Citrus maxima (Burm.) Merr.'
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/2/8/2809
- id: lsu-cold
  title: 'LSU AgCenter — Protect Your Citrus Trees From the Cold'
  resource: https://apps.lsuagcenter.com/news_archive/2014/January/headline_news/Protect-your-citrus-trees-from-the-cold.htm
- id: uf-citrus-overview
  title: 'UF/IFAS Gardening Solutions — Citrus'
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/citrus/
- id: uc-ipm-hlb
  title: 'UC IPM — Huanglongbing (HLB) Pest Management Guidelines'
  resource: https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/
- id: uc-ipm-culture
  title: 'UC IPM — Cultural Tips for Growing Citrus'
  resource: https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-citrus/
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
  - id: early-harvest-before-granulation
    kind: recommendation
    statement: 'Harvest pomelo early once skin oil glands swell and turn yellow-green or rose-blushed and a cut test fruit shows crisp, juicy vesicles rather than waiting too late on the tree, because delayed picking causes severe internal vesicle granulation (dry, hard, tasteless sacs); clip thick woody stems flush ahead of 26 °F freezes.'
    quantity:
      property: fruit_freeze_threshold_f
      value: 26
      unit: °F
    applicability:
      conditions: Mature Hawaii trees yield 70 to 100 fruit per year across up to 4 harvest waves, whereas seasonal subtropics peak mainly around November through winter.
    evidence:
    - source_id: az-1925
      relation: supports
      locator: Early Harvest to Reduce Granulation
    - source_id: morton-pummelo
      relation: supports
      locator: 'Season / Harvest'
    - source_id: ctahr-fn17
      relation: supports
      locator: 'Harvest Frequency and Annual Yield'
    - source_id: lsu-cold
      relation: supports
      locator: Freeze Fruit Thresholds
    - source_id: uf-citrus-overview
      relation: supports
      locator: Clipping Thick Stems
  - id: thick-rind-curing-storage
    kind: descriptive
    statement: 'Protected by 1 to 4 cm thick spongy rinds, harvested pomelos cure cleanly in cool, dry, ventilated racks for 3 to 6 months or longer — shrinking and wrinkling slightly as flesh softens, membranes peel cleanly, and flavor concentrates without mold when kept dry and unbruised.'
    quantity:
      property: dry_curing_storage_months
      min: 3
      max: 6
      unit: mo
    applicability:
      conditions: Do not wash protective surface oils off unpeeled fruit prior to curing; avoid moisture condensation or mechanical bruising on storage shelves.
    evidence:
    - source_id: morton-pummelo
      relation: supports
      locator: Keeping Quality and Curing
    - source_id: nparks-maxima
      relation: supports
      locator: Fruit Description (1-4 cm Peel)
  - id: investigate
    kind: recommendation
    statement: 'Check internal dry ricey vesicles first to diagnose granulation (driven by Volkameriana/Macrophylla stocks, excess late N, or over-hanging) vs HLB asymmetrical leaf mottling and sour small fruit, Phytophthora foot rot or brown rot (>10 to 20 propagules/cm3 soil), and citrus leafminer serpentine flush mines.'
    quantity:
      property: phytophthora_soil_threshold
      min: 10
      max: 20
      unit: propagules/cm3
    applicability:
      conditions: Vigorous vegetative watersprouts on juvenile stems still show spines even on largely spineless clones, whereas broad winged petioles and downy young twigs are normal species anatomy.
    evidence:
    - source_id: az-1925
      relation: supports
      locator: Granulation Diagnosis
    - source_id: uc-ipm-hlb
      relation: supports
      locator: Symptoms and Quarantine
    - source_id: uf-hs261
      relation: supports
      locator: 'Trunk, Root, and Brown Rot Symptoms'
    - source_id: uf-cg009
      relation: supports
      locator: Soil Sampling Thresholds
    - source_id: uc-ipm-culture
      relation: supports
      locator: Canopy Pest Monitoring
  - id: medication-and-peel-safety
    kind: recommendation
    statement: 'Screen dietary medications before consuming fresh pomelo or pith/peel preserves because common pomelos inhibit intestinal CYP3A4 similarly to grapefruit; also wear gloves when cutting thick aromatic rinds or cooking candied albedo to prevent terpene/d-limonene irritant contact dermatitis.'
    applicability:
      conditions: Clinical pharmacology guidance explicitly classifies pomelo alongside grapefruit and Seville orange; although breeding teams selected low-furanocoumarin pomelo parents for experimental hybrid UF 914, retail and backyard cultivars remain uncertified for drug-safe dosing.
    evidence:
    - source_id: cmaj-pmc3589309
      relation: supports
      locator: Key Scientific Concepts (Other Interacting Citrus)
    - source_id: fda-grapefruit-drugs
      relation: supports
      locator: 'Related Citrus Warning'
    - source_id: az-1925
      relation: supports
      locator: Furanocoumarin Note
    - source_id: uf-crec-914
      relation: supports
      locator: Low-Furanocoumarin Parents
    - source_id: morton-pummelo
      relation: supports
      locator: Toxicity (Peel Oils)
  relations:
  - predicate: applies_to
    target: /crops/pomelo.md
---

# Harvest, cure, diagnose, and manage pomelo safety

Pick [pomelo](../crops/pomelo.md) early to prevent dry internal granulation, cure thick-peeled fruit cleanly across multi-month storage, separate physiological vesicle disorders from quarantine pathogens, and enforce drug and skin precautions.

## Picking early before granulation and freezes

<a id="early-harvest-before-granulation"></a>
Unlike winter oranges that improve by hanging months on the tree, subtropical pomelos left overly long on limbs develop severe **internal granulation** (hard, ricey, dried-out juice sacs).[^az-1925] Cut and taste-test an early sample once oil glands swell visibly and rinds shift from deep green toward pale yellow-green or rose: pick as soon as crisp sweet-tart flavor reaches balance (`November` main harvest in many northern subtropical regions, or across **up to `4` cycles/year** yielding `70–100` fruit/tree in Hawaii).[^az-1925][^morton-pummelo][^ctahr-fn17] Always **clip thick woody stems cleanly** flush to the calyx (pulling rips out stem bark) and clear trees ahead of **`26 °F` freezes**.[^uf-citrus-overview][^lsu-cold]

## Curing and multi-month storage

<a id="thick-rind-curing-storage"></a>
Because pomelos carry **`1–4 cm` of dense protective rind**, picked fruit does not need immediate eating or high refrigeration: cure dry, unwashed fruit in single layers on shaded ventilated slats at cool room/shed temperatures for **`3 to 6+ months`**.[^morton-pummelo][^nparks-maxima] During curing, skins gently wrinkle and soften while internal white membranes separate effortlessly from juicy vesicles and aromas mellow.[^morton-pummelo]

## Diagnostics and field investigation

<a id="investigate"></a>
Separate pomelo disorders cleanly before pruning or treating:

- **Dry ricey vesicles (`Granulation`):** Cut several mature fruit across the equator—crystallized, tasteless dry sacs indicate granulation from inappropriate `Volkameriana`/`Macrophylla` rootstocks, heavy late-season nitrogen, or delayed harvest rather than disease.[^az-1925]
- **Asymmetrical HLB vs leafminer & anatomy:** **Huanglongbing (HLB)** shows uneven blotchy leaf yellowing crossing the midrib with sour, small misshapen fruit; report immediately under quarantine rules.[^uc-ipm-hlb] Distinguish harmless broad winged petioles, downy young twigs, and juvenile trunk spines from silvery serpentine **citrus leafminer** trails on tender growth flushes.[^uc-ipm-culture][^morton-pummelo]
- **Gumming trunks & splashed bottom fruit:** Look for gum-soaked *Phytophthora* foot rot above/below the union, sloughing fibrous roots (`>10–20 propagules/cm³` soil), and rancid olive-brown lower fruit rot splashed after storms.[^uf-hs261][^uf-cg009]

## Medication interaction and thick-rind prep safety

<a id="medication-and-peel-safety"></a>
Clinical reviews explicitly list **pomelos (pummelos)** alongside [grapefruit](../crops/grapefruit.md), Seville orange, and limes as citrus containing furanocoumarins that inhibit intestinal **CYP3A4**, elevating systemic concentrations of susceptible prescription drugs (such as atorvastatin, simvastatin, felodipine, nifedipine, amiodarone, cyclosporine, tacrolimus, and buspirone).[^cmaj-pmc3589309][^fda-grapefruit-drugs][^az-1925] Verify prescriptions with a pharmacist rather than treating pomelo as a benign substitute (even though specific low-furanocoumarin pummelo selections helped breed UF/IFAS `'UF 914'`).[^uf-crec-914] When scoring, peeling, or candying the thick oil-rich rind in batches, wear waterproof kitchen/garden gloves to guard hands against **limonene/terpene irritant dermatitis**.[^morton-pummelo]

[^az-1925]: [University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo Production in Arizona](https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf).
[^morton-pummelo]: [Purdue NewCROP / Morton (1987) — Pummelo (Citrus maxima)](https://hort.purdue.edu/newcrop/morton/pummelo.html).
[^ctahr-fn17]: [University of Hawaii CTAHR (F&N-17) — Pummelo in Hawaii](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-17.pdf).
[^nparks-maxima]: [NParks Singapore Flora&FaunaWeb — Citrus maxima (Burm.) Merr.](https://www.nparks.gov.sg/florafaunaweb/flora/2/8/2809).
[^lsu-cold]: [LSU AgCenter — Protect Your Citrus Trees From the Cold](https://apps.lsuagcenter.com/news_archive/2014/January/headline_news/Protect-your-citrus-trees-from-the-cold.htm).
[^uf-citrus-overview]: [UF/IFAS Gardening Solutions — Citrus](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/citrus/).
[^uc-ipm-hlb]: [UC IPM — Huanglongbing (HLB) Pest Management Guidelines](https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/).
[^uc-ipm-culture]: [UC IPM — Cultural Tips for Growing Citrus](https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-citrus/).
[^uf-hs261]: [UF/IFAS Extension (HS261 / HS-1015) — Field Diagnosis and Management of Phytophthora Diseases](https://ask.ifas.ufl.edu/publication/HS261/pdf).
[^uf-cg009]: [UF/IFAS Extension (CG009 / PP-156) — Phytophthora Foot Rot, Crown Rot, and Root Rot](https://ask.ifas.ufl.edu/publication/CG009/pdf).
[^fda-grapefruit-drugs]: [U.S. FDA Consumer Update — Grapefruit Juice and Medication Interactions](https://www.fda.gov/consumers/consumer-updates/grapefruit-juice-and-some-drugs-dont-mix).
[^cmaj-pmc3589309]: [Bailey et al. 2013 (CMAJ) — Grapefruit-Medication Interactions: Forbidden Fruit or Avoidable Consequences? (PMC3589309)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3589309/).
[^uf-crec-914]: [UF/IFAS News — Researchers Pinpoint Culprits in Grapefruit/Drug Interactions (UF 914 Hybrid)](https://archive.news.ufl.edu/articles/2012/12/researchers-pinpoint-culprits-in-grapefruitdrug-interactions-ufifas-citrus-b.html).
