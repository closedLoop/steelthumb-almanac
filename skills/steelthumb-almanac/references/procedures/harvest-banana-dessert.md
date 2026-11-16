---
type: Procedure
title: "Harvest, de-latex, ripen, and store dessert banana"
description: "Male bud removal, mature-green angular-fullness harvest timing with a 6–9 inch stalk handle, overnight field-heat cooling, soap-bleach crown/latex washing, 58–64 °F off-plant ripening, and 55 °F chilling protection for Musa acuminata."
status: draft
sources:
  - id: uf-mg040
    title: "UF/IFAS Extension (MG040 / HS10) — Banana Growing in the Florida Home Landscape"
    resource: https://ask.ifas.ufl.edu/publication/MG040/pdf
  - id: morton-banana
    title: "Julia F. Morton, Fruits of Warm Climates — Banana"
    resource: https://hort.purdue.edu/newcrop/morton/banana.html
  - id: ctahr-ripening
    title: "University of Hawaii CTAHR — Banana Ripening and Bunch Management"
    resource: https://www3.ctahr.hawaii.edu/nelsons/banana/ripeningbunchmanagement.pdf
steelthumb:
  ontology_version: "0.2"
  license: MIT
  claims:
    - id: male-debudding-and-bagging
      kind: recommendation
      statement: "Snap off the sterile purple male flower bud once female hands finish opening and 6–9 in of bare rachis extends below the lowest hand so sap flows into fruit filling rather than endless male flowers."
      quantity:
        property: rachis_clearance_below_last_hand
        min: 6
        max: 9
        unit: in
      evidence:
        - source_id: uf-mg040
          relation: supports
          locator: "Male Flower Bud Removal"
        - source_id: ctahr-ripening
          relation: supports
          locator: "Bunch Management and Debudding"
    - id: harvest-angular-fullness
      kind: recommendation
      statement: "Harvest dessert banana bunches green—7 to 14 days before expected on-plant yellowing—once prominent ridges along the fingers round smoothly (roughly 'three-quarters full' for transit or plumper for local table ripening), cutting gently with a 6–9 in stalk handle and never letting bunches drop."
      quantity:
        property: days_before_plant_yellowing
        min: 7
        max: 14
        unit: days
      evidence:
        - source_id: uf-mg040
          relation: supports
          locator: "Harvest Timing (7–14 days early, finger plumpness)"
        - source_id: morton-banana
          relation: supports
          locator: "75% full cut, 6–9 in stalk handle"
    - id: delatex-wash-and-ripening-temp
      kind: recommendation
      statement: "Hang cut bunches in shade overnight to dissipate field heat and bleed heavy latex before de-handing with a sharp knife, rinse cut crowns in soapy water plus 0.5–1% household bleach to strip staining sap, ripen at 58–64 °F (15–17 °C) avoiding >73 °F ('boiled' dull peel), and never store green or ripening fruit below 55 °F (13 °C) lest smoky salt-and-pepper chilling injury spoil texture and color."
      quantity:
        property: optimum_ripening_temperature
        min: 58
        max: 64
        unit: degF
      evidence:
        - source_id: ctahr-ripening
          relation: supports
          locator: "Overnight cool, soap + 0.5–1% bleach wash, 58–64 °F vs <55 °F"
        - source_id: morton-banana
          relation: supports
          locator: "Latex washing and <13 °C chilling injury"
  relations:
    - predicate: applies_to
      target: /crops/banana-dessert.md
---

# Harvest, de-latex, ripen, and store dessert banana

Use these bunch-finishing, latex-control, and temperature-controlled ripening steps on [dessert banana](../crops/banana-dessert.md).

## Debudding and bunch finishing

<a id="male-debudding-and-bagging"></a>
Once all fruiting hands have emerged (`usually ~2–3 weeks` after bell opening) and **`6–9 in`** of bare flower stalk extends below the bottom female hand, snap or trim off the hanging purple **male flower bud (`bell`)** cleanly.[^uf-mg040][^ctahr-ripening] Removing the male bell prevents continued carbohydrate draw into useless male flowers, trims dead bracts that shelter thrips and cigar-end fungi, and eases wind drag on tall bunches.[^uf-mg040][^ctahr-ripening] Keep young bunches free from scraping dead leaves (`leaf rubbing scars`) and support leaning stems with angled wooden/bamboo crutches.[^ctahr-ripening]

## Judging mature-green angular fullness and cutting cleanly

<a id="harvest-angular-fullness"></a>
Dessert bananas allowed to turn yellow on the living plant often split longitudinally, turn floury at the core, and attract bats, rats, and birds.[^uf-mg040] Cut bunches **green (`7–14 days` before natural plant yellowing)**:[^uf-mg040]

1. **Inspect finger cross-section (`3/4 full` to plump):** Young fingers carry sharp longitudinal corners (`three-angled`). As pulp fills (`~75%` full or rounder), angles smooth out toward plump cylinders and withered flower tips snap cleanly off the blossom ends.[^uf-mg040][^morton-banana] (Cut closer to `75%` full if holding for shipping; wait until nearly rounded for immediate home counter ripening.)
2. **Two-person cut with a `6–9 in` handle:** Partially notch the tall pseudostem halfway up on the bunch side so the heavy stalk lowers gently onto a padded shoulder rather than crashing to the ground, then sever leaving a **`6–9 in` stalk stub** for carrying.[^morton-banana] Even slight drop bruising turns peel black within days (`maturity bronzing` / finger drop).[^ctahr-ripening]

## Overnight cooling, latex wash, ripening, and chilling floor

<a id="delatex-wash-and-ripening-temp"></a>
1. **Cool and de-hand after bleeding:** Hang freshly cut bunches overnight in a cool, airy shaded spot to release field heat and reduce pressurized sap flow (`latex`).[^ctahr-ripening] The next morning, slice clean clusters (`hands`) from the stalk using a sharp curved blade (`leave plenty of crown pad` so fingers don't snap off singly).
2. **Wash sap stains and crown-rot spores:** Submerge fresh-cut hands in cool **soapy water with `0.5–1%` household bleach** (`CTAHR` postharvest wash) to coagulate sticky brown-staining banana latex off peels and lower crown-rot/anthracnose inoculum; wear old clothes because banana sap permanently stains fabric.[^ctahr-ripening][^morton-banana]
3. **Ripen cool and keep out of refrigerators until soft:** Hold washed hands at **`58–64 °F` (`15–17 °C`)** in an enclosed paper bag or ventilated crate (an accompanying apple or ripe banana accelerates ethylene uniformity) until peel clears cleanly yellow; ripening above **`73 °F` (`23 °C`)** softens pulp prematurely while leaving skin dull grayish-green (`"boiled"` disorder).[^ctahr-ripening]
4. **Enforce the `55 °F` (`13 °C`) chilling floor:** Never chill green or turning dessert bananas below **`55 °F` (`13 °C`)**—refrigerator cold ruptures epidermal oil cells, causing smoky **`salt-and-pepper`** peel bronzing, dull browning, and stalled starch-to-sugar conversion.[^ctahr-ripening][^morton-banana] Only place **fully yellow, soft-eating fruit** briefly in a home fridge if slowing over-ripening.

[^uf-mg040]: [UF/IFAS Extension (MG040 / HS10) — Banana Growing in the Florida Home Landscape](https://ask.ifas.ufl.edu/publication/MG040/pdf).
[^morton-banana]: [Julia F. Morton, Fruits of Warm Climates — Banana](https://hort.purdue.edu/newcrop/morton/banana.html).
[^ctahr-ripening]: [University of Hawaii CTAHR — Banana Ripening and Bunch Management](https://www3.ctahr.hawaii.edu/nelsons/banana/ripeningbunchmanagement.pdf).
