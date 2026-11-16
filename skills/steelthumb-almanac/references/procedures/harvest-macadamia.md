---
type: Procedure
title: 'Ground-Drop Harvest, 24-Hour Dehusking, Step-Down Drying, and Nutrient Diagnostics in Macadamia'
description: 'Harvest and postharvest handling procedure for macadamia: clean-floor drop pickup intervals, <=24-hour dehusking, two-stage drying to ~1.5% kernel moisture, P-induced iron chlorosis vs magnesium deficiency diagnostics, and dog toxicity containment.'
status: draft
sources:
- id: ctahr-c1-485
  title: 'Macadamia: Hawaii''s Dessert Nut (Hamilton, Ito & Chia, UH CTAHR Circular 485)'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/C1-485.pdf
- id: ctahr-res-112
  title: 'Common Problems of Macadamia Nut in Hawaii (Bittenbender & Hirae, UH CTAHR Research Extension Series 112)'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/RES-112.pdf
- id: ams-grow
  title: 'Australian Macadamia Society: Growing & Processing Macadamias'
  resource: https://australianmacadamias.org/industry/about-growers/growing-processing-macadamias
- id: aspca-macadamia
  title: 'ASPCA Animal Poison Control Alert: Macadamia Nuts Are Toxic to Dogs'
  resource: https://www.aspca.org/news/animal-poison-control-alert-macadamia-nuts-are-toxic-dogs
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: harv-mac-ground-pick
    kind: recommendation
    statement: 'Allow mature nuts to drop naturally onto clean weed-free ground and collect every 2-3 weeks (at least every 4 weeks) in rainy weather or monthly in dry spells to prevent mold, sprouting, tropical nut borer/shothole borer attack, and rat or feral-pig losses.'
    applicability:
      conditions: 'Bearing orchards during prolonged natural drop (Aug-Jan in Hawaii; Mar-Sept in Australia)'
    quantity:
      property: maximum rainy-weather ground pickup interval
      min: 2
      max: 4
      unit: weeks
      basis: 'CTAHR wet-weather collection cadence before ground spoilage and sprouting'
    evidence:
    - source_id: ctahr-c1-485
      relation: supports
      locator: 'pp. 12-13, mature natural drop, clean-floor maintenance, and rainy vs dry pickup cadence'
    - source_id: ctahr-res-112
      relation: supports
      locator: 'pp. 44-45, mold, germination, and shothole borer damage from slow ground pickup'
    - source_id: ams-grow
      relation: supports
      locator: 'Mar-Sept Australian drop window and regular orchard-floor harvesting'
  - id: harv-mac-dehusk-24h
    kind: recommendation
    statement: 'Dehusk freshly collected macadamia nuts within 24 hours of pickup and never hold wet unhusked nuts in burlap bags, bins, or boxes longer than 1 day because husk respiration rapidly generates heat, fermentation, and hidden rancid off-flavors.'
    applicability:
      conditions: 'Post-pickup field handling prior to drying'
    quantity:
      property: maximum pickup-to-dehusking delay
      value: 24
      unit: hours
      basis: 'CTAHR and AMS critical ceiling to prevent respiratory heating and fermented kernels'
    evidence:
    - source_id: ctahr-c1-485
      relation: supports
      locator: 'p. 13, never leave unhusked nuts >1 day in sacks/boxes; dehusk within 24 hours'
    - source_id: ctahr-res-112
      relation: supports
      locator: 'pp. 44-45, mold and hidden off-flavor spoilage in delayed dehusking'
    - source_id: ams-grow
      relation: supports
      locator: 'De-husking within 24 hours of collection'
  - id: harv-mac-step-dry
    kind: recommendation
    statement: 'Step-dry freshly dehusked inshell nuts from ~30% harvest moisture down to ~1.5% kernel moisture—using either ~2 weeks single-layer drying on shaded wire-bottomed trays or 3 days forced-air at 100 F followed by finishing bins at 125 F—so kernels shrink cleanly inside the shell for cracking and long storage.'
    applicability:
      conditions: 'Inshell curing after dehusking'
    quantity:
      property: final two-stage drying temperature ceiling
      value: 125
      unit: '°F'
      basis: 'CTAHR Stage 2 finishing temperature after Stage 1 ~100 F or shaded air-drying'
    evidence:
    - source_id: ctahr-c1-485
      relation: supports
      locator: 'p. 13, 30%->1.5% kernel moisture; 2-wk shaded trays or 3 days @ 100 F then 125 F bin finish'
    - source_id: ams-grow
      relation: supports
      locator: 'Gradual ambient/ventilated moisture reduction down to 1.5% over up to 3 weeks'
  - id: harv-mac-diagnostics
    kind: recommendation
    statement: 'Distinguish excess-phosphorus iron chlorosis (youngest flush leaves pale yellow to white while old leaves remain green; leaf P >=0.12% and Fe:P <600 ppm/%) from magnesium deficiency (older leaves yellow interveinally with green veins; leaf Mg <0.065%) and basal fungal rot (Kretzschmaria or Phytophthora); when excess-P iron chlorosis is confirmed, stop all phosphorus fertilization immediately and treat nursery seedlings with 1-3% iron sulfate foliage sprays if needed.'
    applicability:
      conditions: 'Foliar chlorosis and canopy decline triage in nurseries and bearing blocks'
    evidence:
    - source_id: ctahr-res-112
      relation: supports
      locator: 'pp. 18-24, Fe vs Mg leaf-age patterns, >=0.12% P cutoff, halt-P remedy, 1-3% FeSO4, and root rots'
    - source_id: ctahr-c1-485
      relation: supports
      locator: 'p. 11, iron chlorosis triggered by high-P fertilizer blends'
  - id: harv-mac-dog-safety
    kind: recommendation
    statement: 'Maintain pet-proof fencing and closed bins around harvesting, dehusking, drying trays, and cracking areas so dogs cannot ingest macadamia kernels, and seek veterinary or ASPCA APCC (+1-888-426-4435) assistance immediately if ingestion occurs.'
    applicability:
      conditions: 'Homesteads, small farms, and packing sheds with dogs present'
    evidence:
    - source_id: aspca-macadamia
      relation: supports
      locator: 'ASPCA APCC alert detailing canine toxicity signs (hind-leg weakness, tremors, hyperthermia) and hotline'
  relations:
  - predicate: applies_to
    target: /crops/macadamia.md
---

This procedure covers clean-floor ground pickup, rapid 24-hour dehusking, two-stage step-down drying, foliar chlorosis triage, and companion-animal safety for [macadamia](../crops/macadamia.md).

## 1. Ground-Drop Collection Cadence

<a id="harv-mac-ground-pick"></a>
1. Leave ripening nuts on the tree until they mature and drop naturally—picking green nuts off branches lowers oil content and yields shriveled, poor-quality kernels (Hawaii main drop runs August–January; Australia runs March–September)[^ctahr-c1-485][^ams-grow].
2. Mow weeds close and sweep dead leaves before drop starts so fallen nuts are easy to spot[^ctahr-c1-485].
3. Collect nuts from the ground every **2 to 3 weeks (never exceeding 4 weeks) in wet or humid weather**, and at least once per month during dry periods, to limit mold infection, germination, tropical nut/shothole borer entry, and losses to rats or pigs[^ctahr-c1-485][^ctahr-res-112].

## 2. Twenty-Four-Hour Dehusking

<a id="harv-mac-dehusk-24h"></a>
1. Transport harvested nuts immediately out of burlap sacks, buckets, or field trailers and **dehusk within 24 hours of pickup**[^ctahr-c1-485][^ams-grow].
2. **Never leave wet, unhusked macadamia nuts piled in bags or closed bins overnight**: living husks respire rapidly, building internal heat that ferments kernels, promotes mold, and creates hidden sour off-flavors even before shells visibly darken[^ctahr-c1-485][^ctahr-res-112].
3. Discard sprouted, bored, split, or rotten nuts during dehusking[^ctahr-res-112].

## 3. Step-Down Drying to 1.5% Kernel Moisture

<a id="harv-mac-step-dry"></a>
Freshly dehusked inshell macadamias leave the tree near **~30% moisture** and must be dried gradually rather than blasted with high heat on day one (excess early heat case-hardens or scorches sugars/oils)[^ctahr-c1-485][^ams-grow]:

1. **Stage 1 (Preliminary moisture drop)**: Spread dehusked nuts in shallow single layers on shaded wire-bottomed racks for roughly **2 weeks** in breezy dry air, OR run forced-air dryers at **100 °F for 3 days** (Australian commercial ambient/ventilated bins likewise step moisture down gently over up to 3 weeks)[^ctahr-c1-485][^ams-grow].
2. **Stage 2 (Finishing dry)**: Finish inshell nuts in heated drying bins at **125 °F** until kernels settle at **~1.5% moisture**, at which point the dried kernel rattles freely inside the shell for clean cracking and long storage[^ctahr-c1-485][^ams-grow].

## 4. Field Diagnostics: Phosphorus-Induced Fe Chlorosis vs Mg Deficiency vs Decline

<a id="harv-mac-diagnostics"></a>
| Observed Symptom | Most Likely Cause | Confirmatory Check & Immediate Action |
| --- | --- | --- |
| **Youngest flush leaves pale yellow to white** while older leaves remain dark green; stunted cluster roots | **Excess-P iron chlorosis** or high-pH Fe lockup (>pH 6.5)[^ctahr-res-112][^ctahr-c1-485] | Sample young mature flush leaves + root-zone soil: leaf P **>=0.12%** / **Fe:P <600 ppm/%**. **Stop all P fertilization immediately** until green flush returns; in nurseries, spray **1–3% iron sulfate**[^ctahr-res-112]. |
| **Older basal leaves yellow between veins** while veins stay green | **Magnesium deficiency**[^ctahr-res-112] | Foliar check (<0.065% Mg on Hawaii standards); correct with dolomitic lime or magnesium amendment without adding P[^ctahr-res-112]. |
| **Dieback from uppermost terminals downward** on strongly leached wet volcanic soils | True P or Zn/root stress in extreme P-fixing acid soil[^ctahr-res-112] | Check soil pH (<5.0 risks >200 ppm Al toxicity) and leaf P; lime toward 5.5–6.5 before targeted fertilization[^ctahr-c1-485][^ctahr-res-112]. |
| **Sudden canopy yellowing, limb dieback, or trunk-crotch blackening** | Root/trunk disease (*Kretzschmaria*, *Phytophthora*) or rough-shell overgrowth[^ctahr-res-112] | Inspect graft union for **scion overgrowth ("inverted bottleneck")** and root collar for fungal crusts or wet bark rot[^ctahr-res-112]. |

## 5. Companion Dog Containment

<a id="harv-mac-dog-safety"></a>
Because even small quantities of macadamia kernels are **toxic to dogs**—inducing hind-leg weakness, vomiting, ataxia, muscle tremors, hyperthermia, and rare pancreatitis up to 3 days post-ingestion—exclude dogs from orchard drop zones, dehusking aprons, drying racks, and cracking rooms, and contact a veterinarian or the ASPCA Animal Poison Control Center (**+1-888-426-4435**) immediately if a dog consumes nuts[^aspca-macadamia].

[^ctahr-c1-485]: [Macadamia: Hawaii's Dessert Nut (Hamilton, Ito & Chia, UH CTAHR Circular 485)](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/C1-485.pdf)
[^ctahr-res-112]: [Common Problems of Macadamia Nut in Hawaii (Bittenbender & Hirae, UH CTAHR Research Extension Series 112)](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/RES-112.pdf)
[^ams-grow]: [Australian Macadamia Society: Growing & Processing Macadamias](https://australianmacadamias.org/industry/about-growers/growing-processing-macadamias)
[^aspca-macadamia]: [ASPCA Animal Poison Control Alert: Macadamia Nuts Are Toxic to Dogs](https://www.aspca.org/news/animal-poison-control-alert-macadamia-nuts-are-toxic-dogs)
