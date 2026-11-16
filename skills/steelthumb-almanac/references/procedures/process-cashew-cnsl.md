---
type: Procedure
title: Safe Outdoor High-Heat CNSL Roasting, Shelling PPE, and Allergen Separation in Cashew
description: 'Safety-critical processing procedure for raw Anacardium occidentale nuts: never biting/cracking raw shells or roasting indoors; neutralizing caustic urushiol-related CNSL (anacardic acids and cardol) via ventilated outdoor ~180-185 C roasting or steam extraction, protective PPE, kernel testa peeling, and preserving the CNSL-free cashew apple vs persistent heat-stable IgE nut-allergen warning.'
status: draft
sources:
- id: fao-minor-oil-cashew
  title: 'Cashew Processing and Thermal Shelling Specifications (FAO Minor Oil Crops)'
  resource: https://www.fao.org/4/x5043e/x5043e06.htm
- id: fao-nandi-cashew
  title: 'Cashew Nut Nutritional Quality, Vitamin C in Cashew Apple, and CNSL Composition (Nandi, FAO RAP)'
  resource: https://www.fao.org/4/ac451e/ac451e0b.htm
- id: embrapa-cnsl
  title: 'Researchers Extract Antimicrobial Substances from Cashew Nut Shell (Embrapa Tropical Agroindustry)'
  resource: https://www.embrapa.br/en/busca-de-noticias/-/noticia/43218047/researchers-extract-antimicrobial-substance-from-cashew-nut-shell
- id: pmc-cnsl-toxicity
  title: 'Acute Toxicity, Dermal Burns, and Chemical Pneumonitis from Cashew Nut Shell Liquid (PMC4759998)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC4759998/
- id: pmc-kerala-occupational
  title: 'Occupational Contact Dermatitis and Respiratory Illness Among Cashew Shelling Workers (PMC11606556)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11606556/
- id: usda-mattison-2017
  title: 'Cashew Allergen Persistence Across Heat and Enzymatic Processing (Mattison, USDA ARS, 2017)'
  resource: https://www.ars.usda.gov/research/publications/publication/?seqNo115=338604
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: proc-cashew-never-raw-indoor
    kind: recommendation
    statement: 'CRITICAL PROHIBITION: NEVER crack, peel, or bite raw cashew shells with teeth or ungloved hands, and NEVER pan-roast or burn raw cashew shells indoors or in confined poorly ventilated areas; raw shell honeycomb cavities hold caustic CNSL (~60%+ anacardic acids plus cardol) related to urushiol that causes acute dermal/mucosal burns, vesicant blistering dermatitis, and severe chemical pneumonitis from toxic fumes.'
    applicability:
      conditions: 'Home kitchens, backyard workshops, and artisanal shelling rooms'
    evidence:
    - source_id: pmc-cnsl-toxicity
      relation: supports
      locator: 'Acute urushiol-like mucosal/skin burns and chemical pneumonitis from CNSL smoke inhalation'
    - source_id: pmc-kerala-occupational
      relation: supports
      locator: 'Severe occupational contact dermatitis and airway damage among cashew workers'
    - source_id: embrapa-cnsl
      relation: supports
      locator: 'Toxic smoke release when burning untreated cashew shells'
    - source_id: fao-nandi-cashew
      relation: supports
      locator: 'Anacardic acid (~60%+) and cardol phenolic composition of raw CNSL'
  - id: proc-cashew-outdoor-roast-ppe
    kind: recommendation
    statement: 'Before shelling raw dry (~8% moisture) inshell cashews, neutralize and expel caustic CNSL outdoors under full downwind/mechanical fume exhaust—either via hot CNSL/oil-bath drum roasting near 180-185 C or industrial high-pressure steam roasting—wear chemical-resistant gloves, eye protection, and particulate/organic-vapor protection during shelling, and dry/peel the inner testa before consumption.'
    applicability:
      conditions: 'Controlled commercial or properly equipped outdoor small-lot cashew nut processing'
    quantity:
      property: controlled thermal roasting bath/drum temperature freeing and decarboxylating CNSL
      min: 180
      max: 185
      unit: '°C'
      basis: 'FAO Minor Oil Crops oil-bath roasting window prior to centrifugation and shelling'
    evidence:
    - source_id: fao-minor-oil-cashew
      relation: supports
      locator: '~8% dry nut conditioning, 180-185 C oil-bath/drum roasting or steam extraction, cracking, and testa peeling'
    - source_id: pmc-kerala-occupational
      relation: supports
      locator: 'Mandatory barrier gloves and respiratory protection preventing dermatitis and lung disease'
    - source_id: pmc-cnsl-toxicity
      relation: supports
      locator: 'Outdoor fume containment requirement preventing inhalation pneumonitis'
  - id: proc-cashew-apple-vs-kernel-allergen
    kind: descriptive
    statement: 'Distinguish two completely separate food profiles: (1) fresh swollen cashew apples contain zero caustic CNSL and can be eaten raw or pressed safely once separated cleanly from the raw nut shell, whereas (2) safely shelled and heat-roasted/steamed cashew kernels remain unsafe for cashew-allergic individuals because IgE-binding storage proteins resist thermal processing.'
    applicability:
      conditions: 'Consumer labeling, kitchen preparation, and allergy risk communication'
    evidence:
    - source_id: fao-nandi-cashew
      relation: supports
      locator: 'Contrast between wholesome CNSL-free cashew apple pulp and caustic shell oil fraction'
    - source_id: usda-mattison-2017
      relation: supports
      locator: 'Heat-resistant IgE allergenic cashew kernel proteins persisting after roasting'
  relations:
  - predicate: applies_to
    target: /crops/cashew.md
---

This safety-critical protocol prevents caustic burns, toxic smoke inhalation, and allergen confusion when processing raw nuts and eating fresh fruit from [cashew](../crops/cashew.md).

## 1. Absolute Prohibitions: Never Bite Raw Shells or Roast Indoors

<a id="proc-cashew-never-raw-indoor"></a>
Unlike thin almond or walnut shells, a raw *Anacardium occidentale* shell is a leaky sponge loaded with **cashew nutshell liquid (CNSL)** (~60%+ **anacardic acids** plus **cardol** and **cardanol**—corrosive phenolic lipids related to poison-ivy **urushiol**)[^fao-nandi-cashew][^embrapa-cnsl][^pmc-cnsl-toxicity]:
- **NEVER attempt to pry open, bite, hammer, or crack raw unroasted nuts indoors or with bare hands/teeth**: raw CNSL splattering onto skin, lips, tongue, or eyes inflicts immediate corrosive chemical burns, weeping blisters, and severe dermatitis[^pmc-cnsl-toxicity][^pmc-kerala-occupational].
- **NEVER roast or burn raw cashew shells on an indoor stove, backyard grill without exhaust, or home oven**: heating CNSL volatilizes toxic acrid phenolic smoke capable of causing severe **chemical pneumonitis** and lung injury[^pmc-cnsl-toxicity][^pmc-kerala-occupational][^embrapa-cnsl].

## 2. Controlled Outdoor High-Heat CNSL Extraction and Shelling PPE

<a id="proc-cashew-outdoor-roast-ppe"></a>
Where equipped for safe small-lot or commercial nut extraction (otherwise send dried `~8%` inshell nuts to a certified steam-shelling plant)[^fao-minor-oil-cashew]:
1. **Condition dry nuts (~8% moisture)** with brief pre-wetting per roasting method to make shells brittle without scorching the white kernel[^fao-minor-oil-cashew].
2. **Apply controlled outdoor thermal neutralization with chimney/downwind containment**:
   - Commercial **oil-bath / drum roasting at 180–185 °C** cleanly ruptures honeycomb cells so caustic CNSL drains into recovery sumps and decarboxylates, OR commercial **pressurized steam roasting** softens shells cleanly with minimal smoke[^fao-minor-oil-cashew]. Keep bystanders and upwind habitations completely clear of exhaust plumes[^pmc-cnsl-toxicity][^embrapa-cnsl].
3. **Mandate shelling PPE**: Wear thick chemical-resistant **nitrile/neoprene gloves**, sealed safety goggles/face shield, long sleeves, and fume/particulate respiratory protection during cooling, centrifugal de-oiling, and cracking; keep clean barrier powder/water washes available and avoid touching face/eyes[^fao-minor-oil-cashew][^pmc-kerala-occupational].
4. **Hearth-dry and peel the inner testa**: Lightly oven-dry extracted kernels so the thin brown skin (*testa*) shrinks and peels cleanly, removing any trace residual oil before packaging[^fao-minor-oil-cashew].

## 3. Contrasting Safe Cashew Apple Use vs. Roasted Kernel Allergens

<a id="proc-cashew-apple-vs-kernel-allergen"></a>
| Organ / Product | Caustic CNSL Present? | Safe Consumption & Allergy Status |
| --- | --- | --- |
| **Fresh swollen cashew apple** | **No** (when twisted cleanly off untouched shell)[^fao-nandi-cashew] | Safe raw or juiced fresh (~240 mg/100 g Vit C), provided shell sap never drips onto cut apple surfaces[^fao-nandi-cashew]. |
| **Raw unroasted inshell nut** | **YES — HIGH VESICANT HAZARD**[^pmc-cnsl-toxicity] | **INEDIBLE / HAZARDOUS AS-IS**: NEVER open raw by hand/mouth; requires outdoor `180–185 °C` roasting or steam processing first[^fao-minor-oil-cashew][^pmc-cnsl-toxicity]. |
| **Safely roasted / steamed kernel ("raw" market cashew)** | **Neutralized & removed**[^fao-minor-oil-cashew] | Safe from caustic shell burns, **HOWEVER heat-stable kernel storage proteins remain potent IgE tree-nut allergens** capable of causing severe systemic anaphylaxis in sensitized individuals[^usda-mattison-2017]. |

[^fao-minor-oil-cashew]: [Cashew Processing and Thermal Shelling Specifications (FAO Minor Oil Crops)](https://www.fao.org/4/x5043e/x5043e06.htm)
[^fao-nandi-cashew]: [Cashew Nut Nutritional Quality, Vitamin C in Cashew Apple, and CNSL Composition (Nandi, FAO RAP)](https://www.fao.org/4/ac451e/ac451e0b.htm)
[^embrapa-cnsl]: [Researchers Extract Antimicrobial Substances from Cashew Nut Shell (Embrapa Tropical Agroindustry)](https://www.embrapa.br/en/busca-de-noticias/-/noticia/43218047/researchers-extract-antimicrobial-substance-from-cashew-nut-shell)
[^pmc-cnsl-toxicity]: [Acute Toxicity, Dermal Burns, and Chemical Pneumonitis from Cashew Nut Shell Liquid (PMC4759998)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4759998/)
[^pmc-kerala-occupational]: [Occupational Contact Dermatitis and Respiratory Illness Among Cashew Shelling Workers (PMC11606556)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11606556/)
[^usda-mattison-2017]: [Cashew Allergen Persistence Across Heat and Enzymatic Processing (Mattison, USDA ARS, 2017)](https://www.ars.usda.gov/research/publications/publication/?seqNo115=338604)
