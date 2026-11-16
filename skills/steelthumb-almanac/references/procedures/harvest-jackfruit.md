---
type: Procedure
title: Harvest, Clean Latex, and Prepare Jackfruit
description: Separating young immature green vegetable harvests from sweet golden ripe aril maturity using spine flattening, yellowing peduncle leaves, and hollow taps, with mid-day cutting, rope lowering, oiled-blade latex cleanup, and safe seed cooking.
status: draft
sources:
- id: elevitch-2006
  title: "Artocarpus heterophyllus (jackfruit) — Elevitch & Manner (2006)"
  resource: https://www.growables.org/information/TropicalFruit/documents/Jackfruit.pdf
- id: ctahr-fn19
  title: "Jackfruit (F_N-19) — Love & Paull (2011), UH-CTAHR"
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-19.pdf
- id: stfc-jackfruit
  title: "Jackfruit (Artocarpus heterophyllus) — Sub-Tropical Fruit Club of Queensland"
  resource: https://stfc.org.au/articles/jackfruit-artocarpus-heterophyllus/
- id: morton-1965
  title: "The Jackfruit (Artocarpus heterophyllus Lam.): Its Culture, Varieties and Utilization — Morton (1965), FSHS"
  resource: https://journals.flvc.org/fshs/en/article/download/100549/96504
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/jackfruit.md
  claims:
  - id: young-vegetable-vs-ripe-windows
    kind: descriptive
    statement: 'Immature small green syncarps are harvested early (~2–3 months) as a firm, neutral vegetable cooked in curries, soups, or canned/brined as meat substitute, whereas sweet golden ripe dessert fruit require 90–180 days (3–8 months by cultivar and elevation) from flowering.'
    quantity:
      property: ripe_harvest_days_from_flowering
      unit: days
      min: 90
      max: 180
      basis: typical warm-tropical maturation window (extending up to ~8 months in cooler subtropics)
    evidence:
    - source_id: elevitch-2006
      relation: supports
      locator: Immature fruit vegetable use vs 3–8 month ripe development (pp. 10–11)
    - source_id: ctahr-fn19
      relation: supports
      locator: Harvest maturity window 90–180 days (p. 3)
  - id: multi-cue-ripeness-test
    kind: recommendation
    statement: 'Confirm dessert ripeness using at least two physical indicators rather than days alone: skin shifts from pale green toward yellowish or brownish-green, closely packed pointed spines flatten and widen while yielding slightly under thumb pressure, the final leaf on the peduncle turns yellow, and tapping sounds dull and hollow.'
    evidence:
    - source_id: elevitch-2006
      relation: supports
      locator: Harvest maturity indicators (p. 10)
    - source_id: stfc-jackfruit
      relation: supports
      locator: Four ripeness criteria and multi-cue rule
    - source_id: ctahr-fn19
      relation: supports
      locator: Skin color, flattened spines, peduncle leaf yellowing, hollow sound (p. 3)
  - id: rope-lowering-and-timing
    kind: recommendation
    statement: 'Cut heavy trunk- and scaffold-borne fruit (4.5–30+ kg) and lower them by rope or sling rather than dropping, scheduling orchard picking from mid-morning to late afternoon when plant turgor and white latex exudation diminish.'
    evidence:
    - source_id: elevitch-2006
      relation: supports
      locator: Rope lowering heavy fruit and mid-morning to late afternoon cut timing (pp. 10–11)
    - source_id: stfc-jackfruit
      relation: supports
      locator: Lowering heavy syncarps without bruising
  - id: oiled-knife-and-latex-drain
    kind: recommendation
    statement: 'Before slicing fresh jackfruit, coat knife blades, hands, and cutting surfaces liberally with edible cooking oil (coconut, olive, or vegetable oil) or wear surgical gloves; optional 3 shallow vertical rind cuts made 30–60 minutes before splitting—plus standing sliced halves inverted or trimming out the central fibrous core—prevent sticky white latex from fouling golden arils.'
    evidence:
    - source_id: elevitch-2006
      relation: supports
      locator: Coconut-oil blade/hand coating and core trimming (p. 11)
    - source_id: stfc-jackfruit
      relation: supports
      locator: Three shallow drain cuts, olive oil on knives, gloves, and oil hand cleanup
  - id: cold-storage-and-seed-prep
    kind: recommendation
    statement: 'Ripen harvested mature-green fruit at ambient warmth (24–27 °C, 3–10 days) or store whole ripe fruit at 11–13 °C (52–55 °F) and 85–95% RH for 3–6 weeks; separate starchy 2–3 cm seeds from raw crisp husks and boil or sun-crack/score tough seed coats prior to dry roasting so seeds do not burst violently when heated.'
    quantity:
      property: postharvest_storage_temp
      unit: degC
      min: 11
      max: 13
      basis: recommended chilled holding temperature band (52–55 °F) for whole jackfruit
    evidence:
    - source_id: stfc-jackfruit
      relation: supports
      locator: Storage 52–55 °F (11–13 °C) 3–6 weeks and sun-cracking seed husks before boiling/roasting
    - source_id: elevitch-2006
      relation: supports
      locator: Ambient ripening 3–10 days and cooked chestnut-like seed prep (pp. 10–12)
    - source_id: morton-1965
      relation: supports
      locator: Boiling/roasting seeds and storage limits
---

# Harvest, Clean Latex, and Prepare Jackfruit

Separating immature green vegetable harvests from golden dessert maturity, checking multi-cue ripeness, mitigating thick resinous latex with cooking oil, and preparing starchy seeds for [jackfruit](../crops/jackfruit.md).

## Young green vegetable vs ripe dessert windows

<a id="young-vegetable-vs-ripe-windows"></a>
Jackfruit occupies two distinct culinary stages:
- **Young green vegetable stage (`~2–3 months`):** Pick small, firm, immature syncarps before aril sugar accumulation and seed hardening for curries, simmering, brining, or shredded meat-alternative cooking.[^elevitch-2006]
- **Mature dessert fruit (`90–180 days`, up to `~8 months` in cool subtropics):** Wait for sweet, aromatic golden-yellow arils (`25–40%` edible aril weight plus `~12%` edible seeds).[^elevitch-2006][^ctahr-fn19]

## Multi-cue ripeness check

<a id="multi-cue-ripeness-test"></a>
Do not pick by fruit size alone; verify **at least two to three concurrent maturity signs**:
1. Skin color shifts from bright leaf-green to dull yellowish-green or brownish-green.[^elevitch-2006][^ctahr-fn19]
2. Tight conical spines flatten, spread apart, and yield slightly under firm thumb pressure.[^stfc-jackfruit][^ctahr-fn19]
3. The final leaf subtending the fruiting peduncle turns bright yellow.[^elevitch-2006][^stfc-jackfruit]
4. Rapping the rind shifts from a solid flat thud to a deep, **dull hollow resonance** (accompanied by sweet fruity aroma at full ripeness).[^elevitch-2006][^ctahr-fn19][^stfc-jackfruit]

## Cutting timing, lowering, and oiled-blade latex prep

<a id="rope-lowering-and-timing"></a>
Harvest between **mid-morning and late afternoon**, when sap pressure and white latex exudation abate compared to dawn picking.[^elevitch-2006] Heavy trunk or high scaffold syncarps (`4.5–30+ kg`) bruise badly and pose injury risk if dropped: saw or snip the stout peduncle and lower large fruit gently with a sling or rope basket, then lay stems cut-side down on cardboard or leaves to bleed excess sap.[^elevitch-2006][^stfc-jackfruit]

<a id="oiled-knife-and-latex-drain"></a>
<a id="handling-cautions"></a>
Because sticky resinous white latex adheres aggressively to hands, steel knives, and clothes:
- Optionally score `3` shallow longitudinal drain cuts along the outer rind roughly `30–60 min` before splitting, then wipe exuded sap away.[^stfc-jackfruit]
- Coat knife blades, cutting boards, and bare hands liberally with **edible cooking oil** (coconut, olive, or vegetable oil)—or wear disposable surgical gloves—before bisecting the fruit lengthwise.[^elevitch-2006][^stfc-jackfruit]
- Cut out or lever away the central fibrous latex core cleanly with oiled blades before popping out whole intact golden arils (`fruitlets`) and enclosed seeds; remove residual latex from skin with extra cooking oil before washing with soap.[^elevitch-2006][^stfc-jackfruit]

## Ripening, cold storage, and safe seed cooking

<a id="cold-storage-and-seed-prep"></a>
Mature-green harvested fruit soften in **`3–10 days` at `24–27 °C`** ambient room warmth; whole ripe fruit hold **`3–6 weeks` at `11–13 °C` (`52–55 °F`) and `85–95% RH`** (while separated arils freeze cleanly for months).[^elevitch-2006][^stfc-jackfruit] Rinse the `100–500` large (`2–3 cm`) starchy seeds (`rich in carbohydrate and protein`), peel off the slippery fibrous aril envelope, and **sun-crack or knife-score dried tough seed husks—or boil seeds in salted water (`~20–30 min`)**—before dry roasting so trapped steam never explodes sealed shells.[^elevitch-2006][^stfc-jackfruit][^morton-1965]

[^elevitch-2006]: [Elevitch & Manner (2006) — Artocarpus heterophyllus (jackfruit), Species Profiles for Pacific Island Agroforestry](https://www.growables.org/information/TropicalFruit/documents/Jackfruit.pdf)
[^ctahr-fn19]: [Love & Paull (2011) — Jackfruit, UH-CTAHR F_N-19](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-19.pdf)
[^stfc-jackfruit]: [Sub-Tropical Fruit Club of Queensland — Jackfruit (Artocarpus heterophyllus)](https://stfc.org.au/articles/jackfruit-artocarpus-heterophyllus/)
[^morton-1965]: [Morton (1965) — The Jackfruit: Its Culture, Varieties and Utilization, Proc. Fla. State Hort. Soc. 78](https://journals.flvc.org/fshs/en/article/download/100549/96504)
