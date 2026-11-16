---
type: Procedure
title: Harvest and handle acerola
description: Gloved early-morning harvest, orange-red vs. bright-red picking stage, shallow <=2-layer clamshell packing, dry rapid cooling (never water tanks), and seed-ingestion safety for Malpighia emarginata.
status: draft
tags:
- procedure
- harvest
- postharvest
- acerola
- food-safety
sources:
- id: morton-acerola
  title: 'Julia F. Morton — Barbados Cherry (Malpighia punicifolia / emarginata), Fruits of Warm Climates, 1987'
  resource: https://hort.purdue.edu/newcrop/morton/barbados_cherry.html
- id: ctahr-fn36
  title: 'Ken Love, Nancy Chen, and Robert Paull — Quick Harvest and Postharvest Tips for Better Quality and Longer Postharvest Life, UH-CTAHR F_N-36, July 2014'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
- id: icraf-glabra
  title: 'C. Orwa et al. — Agroforestree Database 4.0: Malpighia glabra L. (World Agroforestry, 2009)'
  resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Malpighia_glabra.PDF
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/acerola.md
  claims:
  - id: ripeness-split-pick
    kind: recommendation
    statement: 'Harvest acerolas every 1–3 days (~22 days from bloom) at the orange-red turning stage for processing or peak vitamin C retention (3,300–4,676 mg/100 g in unripe/half-ripe Barbados assays vs. ~2,000 mg/100 g full ripe), or almost fully bright red for fresh dessert eating.'
    applicability:
      conditions: 'Continuous cropping across rainy cycles; bright-red berries bruise within hours of softening.'
    evidence:
    - source_id: morton-acerola
      relation: supports
      locator: Propagation, Harvesting, and Food Value
    - source_id: ctahr-fn36
      relation: supports
      locator: Acerola, p. 1
    - source_id: icraf-glabra
      relation: supports
      locator: Biology, p. 1
  - id: gloved-morning-pick
    kind: recommendation
    statement: 'Pick gently by hand in the cool early morning while wearing gloves and long sleeves against irritating shoot hairs, keeping harvested lugs covered in shade and out of the sun within 3 hours to prevent rapid ascorbic acid degradation.'
    applicability:
      conditions: 'Hand harvest for fresh or frozen culinary use; ground-sheet shaking is limited to immediate commercial processing.'
    evidence:
    - source_id: morton-acerola
      relation: supports
      locator: Harvesting and Harmful Effects
    quantity:
      property: max_field_to_cool_hours
      unit: h
      value: 3
  - id: thin-skin-packing
    kind: recommendation
    statement: 'Field-pack intact cherries directly into shallow vented clamshells no more than 2 layers deep (a 3rd layer crushes bottom fruit) and transfer immediately into a pre-chilled cooler, increasing shelf life from ~3–4 days (at ~7 °C) up to ~10 days; never wash or transport in water tanks.'
    applicability:
      conditions: 'Water immersion leaches pigment and vitamin C; for storage past 1 week, freeze at -12.2 °C (10 °F) and consume refrigerated juice within 1 week.'
    evidence:
    - source_id: ctahr-fn36
      relation: supports
      locator: Acerola, p. 1
    - source_id: morton-acerola
      relation: supports
      locator: Keeping Quality
    quantity:
      property: maximum_clamshell_pack_layers
      unit: count
      value: 2
  - id: seed-removal-warning
    kind: recommendation
    statement: 'Do not swallow whole fruits or crushed stones: separate the 3 winged triangular seeds cleanly during eating or strain purees before serving to children to prevent seed-induced intestinal inflammation and obstruction.'
    applicability:
      conditions: 'Curaçao clinical pediatric reports document bowel obstruction after heavy whole-fruit ingestion.'
    evidence:
    - source_id: morton-acerola
      relation: supports
      locator: Description, Food Uses, and Harmful Effects
---

# Harvest and handle acerola

Applies to [acerola](../crops/acerola.md) (*Malpighia emarginata*).

## 1. Stage-matched picking (22 days from bloom)

<a id="ripeness-split-pick"></a>
Fruits develop fast—about 22 days (3–4 weeks) from open pink blossom to ripe cherry—and ripen continuously, requiring picking every 1–3 days.[^morton-acerola][^icraf-glabra]
- **For fresh table use:** Pick when skin reaches **almost fully to bright red** yet still holds subtle firmness before splitting.[^ctahr-fn36][^morton-acerola]
- **For juice, puree, jelly, or maximum vitamin C:** Pick slightly earlier as skins turn **yellow-to-orange-red**—firmness is higher and ascorbic acid peaks ahead of full overripening (assaying ~3,300–4,676 mg/100 g in green-to-half-ripe stage vs. ~2,000 mg/100 g dead ripe).[^morton-acerola]

## 2. Gloved harvest and <=2-layer dry cold chain

<a id="gloved-morning-pick"></a>
Wear **gloves and long sleeves** to shield wrists and forearms from fine white silky irritating hairs on young twigs and petioles.[^morton-acerola] Pick gently into shallow shaded trays in the cool early morning, cover lugs with canvas against heat/UV loss of vitamin C, and clear the field within 3 hours.[^morton-acerola]

<a id="thin-skin-packing"></a>
- **Maximum 2 layers deep:** Acerola skin tears and bruises under minimal weight; UH-CTAHR emphasizes field-packing directly into vented clamshells **no more than 2 layers deep** (a third layer crushes the bottom fruit).[^ctahr-fn36]
- **Never dunk in water tanks:** Water transport leaches both red anthocyanin pigment and water-soluble ascorbic acid.[^morton-acerola]
- **Pre-cool or freeze fast:** Standard cooled fruit (~7.2 °C / 45 °F) lasts <=3–4 days, whereas field pre-chilled clamshells extend postharvest life up to ~10 days.[^morton-acerola][^ctahr-fn36] Freeze surplus fruit promptly at -12.2 °C (10 °F), and keep thawed or fresh refrigerated juice/puree <=1 week (20% vitamin C loss in 18 d even chilled, vs. 53–80% loss in 1 mo ambient).[^morton-acerola]

## 3. Safe consumption and straining

<a id="seed-removal-warning"></a>
Separate and discard the **3 triangular corrugated stones** when eating out of hand, and sieve stewed fruit or puree before serving children—swallowing whole acerola stones in volume has repeatedly caused intestinal inflammation and obstruction in young children.[^morton-acerola] Cooking turns bright red juice brownish-orange yet preserves roughly 499–1,900 mg/100 g vitamin C in jelly.[^morton-acerola]

[^morton-acerola]: [Julia F. Morton — Barbados Cherry (Malpighia punicifolia / emarginata), Fruits of Warm Climates, 1987](https://hort.purdue.edu/newcrop/morton/barbados_cherry.html).
[^ctahr-fn36]: [Ken Love, Nancy Chen, and Robert Paull — Quick Harvest and Postharvest Tips for Better Quality and Longer Postharvest Life, UH-CTAHR F_N-36, July 2014](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf).
[^icraf-glabra]: [C. Orwa et al. — Agroforestree Database 4.0: Malpighia glabra L. (World Agroforestry, 2009)](https://apps.worldagroforestry.org/treedb/AFTPDFS/Malpighia_glabra.PDF).
