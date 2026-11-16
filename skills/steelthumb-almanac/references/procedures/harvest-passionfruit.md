---
type: Procedure
title: 'Prune, Pollinate, and Harvest Passionfruit: Renewal Pruning, Carpenter-Bee Cross-Pollination, Diagnostics, and Drop Harvest'
description: 'How to manage current-season fruiting wood, protect morning vs. afternoon pollination by carpenter bees or hand brushes, diagnose Alternaria/woodiness/mites, harvest dropped or wrinkled fruit safely, and discard unripe cyanogenic fruit.'
status: draft
sources:
- id: uh_aec345
  title: 'Passion Fruit Culture in Hawaii (Circular 345, UH Cooperative Extension)'
  resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/AEC-345.pdf'
- id: fshs_morton_pf
  title: 'Yellow Passionfruit Ideal for Florida Home Gardens (Proc. Fla. State Hort. Soc. 80:320-330)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/100313/96281'
- id: fshs_knight_pf
  title: 'Characters Needed for Commercially Successful Passion Fruit (Proc. Fla. State Hort. Soc. 105:280-282)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/92925/89114/0'
- id: morton_pf
  title: 'Fruits of Warm Climates: Passionfruit (Julia F. Morton)'
  resource: 'https://hort.purdue.edu/newcrop/morton/passionfruit.html'
- id: frontiers_med_2026
  title: 'Tropical fruits in the Mediterranean Basin: current research status, priorities, and knowledge gaps (Frontiers in Plant Science 2026)'
  resource: 'https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1817537/full'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/passionfruit.md
  claims:
  - id: pf-pruning-renewal-conflict
    kind: descriptive
    statement: 'Passionfruit produces flowers singly at terminal leaf axils on current-season new wood; while annual late-winter/spring or post-harvest lateral pruning keeps curtains off the soil and renews fruiting shoots in Australian and garden systems, South African trial records cited by CTAHR found unpruned vines outyielded pruned vines by roughly 35% in years 3-4 and heavy dormant pruning can injure or kill vines.'
    applicability:
      conditions: 'Bearing vines in humid or subtropical production'
    evidence:
    - source_id: uh_aec345
      relation: supports
      locator: 'Flowering on current-season wood and South African unpruned yield data'
    - source_id: morton_pf
      relation: qualifies
      locator: 'Pruning section (annual lateral heading vs. dormancy sensitivity)'
  - id: pf-pollination-window-bees
    kind: recommendation
    statement: 'Purple passionfruit blooms open near dawn and close by noon, whereas yellow passionfruit blooms open around noon and close around 9-10 PM; carpenter bees (Xylocopa spp.) outperform smaller honeybees by brushing overhead anthers and stigmas cleanly, and water or sprays on open blooms burst pollen grains and harm pollinators.'
    applicability:
      conditions: 'Flowering vines during peak anthesis'
    evidence:
    - source_id: uh_aec345
      relation: supports
      locator: 'Floral opening schedule, Xylocopa sonorina efficiency, and wet pollen bursting'
    - source_id: fshs_morton_pf
      relation: supports
      locator: 'Hand pollination and carpenter bee observations'
  - id: pf-drop-harvest-interval
    kind: recommendation
    statement: 'In warm subtropical and tropical plantings, passionfruit takes roughly 70 days from bloom to natural abscission and should be gathered off clean ground 1-2 times per week; leaving dropped fruit uncollected causes 10-20% weight loss and fungal rot, though moderate skin wrinkling indicates peak aromatic maturity rather than spoilage.'
    applicability:
      conditions: 'Warm harvest season on weed-free alleys'
    quantity:
      property: bloom_to_drop_interval
      unit: d
      value: 70
    evidence:
    - source_id: uh_aec345
      relation: supports
      locator: 'Harvesting frequency, weight loss (10-20%), and skin wrinkling'
    - source_id: fshs_morton_pf
      relation: supports
      locator: 'p. 325 (~70-day bloom-to-drop cycle)'
    - source_id: morton_pf
      relation: supports
      locator: 'Harvesting section'
  - id: pf-unripe-vine-pick-rule
    kind: recommendation
    statement: 'Do not harvest green unripe passionfruit directly off the vine, as flavor remains sour and woody; note the regional exception that India and Israel sometimes vine-pick purple fruit once fully colored to prevent ground rot and insect losses.'
    applicability:
      conditions: 'Vine maturity evaluation'
    evidence:
    - source_id: uh_aec345
      relation: supports
      locator: 'Warning against picking unripe green fruit'
    - source_id: morton_pf
      relation: qualifies
      locator: 'Harvesting section (India/Israel full-color vine-pick exception)'
  - id: pf-cyanogenic-harvest-safety
    kind: recommendation
    statement: 'Unripe green passionfruit pulp contains elevated cyanogenic glycosides that drop to negligibly safe trace levels by full ripeness and natural fruit drop; consume only fully colored or fallen ripe fruit.'
    applicability:
      conditions: 'Culinary preparation and fresh consumption'
    evidence:
    - source_id: morton_pf
      relation: supports
      locator: 'Toxicity section (cyanogenic glycoside decline with ripening)'
---
This procedure guides pruning, pollination management, field diagnostics, and safe harvest of [passionfruit](../crops/passionfruit.md) (*Passiflora edulis*).

## 1. Manage Fruiting Wood & Renewal Pruning (Resolving Conflicting Evidence)

- **Flowering habit:** Flowers emerge **singly at leaf axils along the terminal zones of current-season vegetative growth**, so vines require active sunlit shoots each growing season.[^uh_aec345]
- <a id="pf-pruning-renewal-conflict"></a>**Annual renewal pruning vs. unpruned yield retention:**
  - **Renewal approach (Australia, New Zealand, Florida gardens):** Thin out dead/tangled older wood and head fruiting side shoots back toward main framework arms either immediately after winter harvest or as early spring sap/bud growth resumes, removing ground-trailing runners so sprayed coverage and fallen fruit remain unobstructed.[^uh_aec345][^morton_pf] Wait a couple of weeks after severing tangled laterals before stripping them off wires so dead tendrils dry and break cleanly without tearing living bark.[^uh_aec345]
  - **Preserved research conflict:** Avoid heavy cutting while vines are completely cold-dormant, which can severely set back or kill vines.[^uh_aec345][^morton_pf] Furthermore, CTAHR notes South African trials where **unpruned vines outyielded pruned vines by ~35% in years 3–4**, and Ceylon growers reported *f. flavicarpa* resents drastic pruning—limit pruning to clearing dead tangles and lifting low curtains off the ground unless disease pressure or wire overload requires renewal.[^uh_aec345]

## 2. Time Pollination & Spray Schedules Around Open Flowers

- <a id="pf-pollination-window-bees"></a>**Non-overlapping bloom hours:**
  - **Purple (*f. edulis*):** Flowers open around **dawn and close before noon**.[^uh_aec345]
  - **Yellow (*f. flavicarpa*):** Flowers open around **noon and close around 9–10 PM**.[^uh_aec345] Because bloom hours do not overlap, purple and yellow forms do not cross naturally without saved pollen transfer.[^uh_aec345]
- **Protect carpenter bees (*Xylocopa* spp.) and exposed pollen:** Large carpenter bees are vastly superior pollinators because their broad thoraces contact the elevated stamens and down-curved stigmas cleanly, whereas smaller honeybees and hover flies often steal nectar without touching stigmas.[^uh_aec345] Provide dry wooden nesting logs nearby for carpenter bees, and **never apply insecticides, fungicides, or overhead irrigation while blossoms are open** (morning for purple; afternoon/evening for yellow) because moisture bursts pollen grains immediately and chemical sprays repel or kill pollinators.[^uh_aec345]
- **Hand cross-pollination fallback:** Where carpenter bees are scarce on self-incompatible yellow *flavicarpa* vines, collect pollen from a genetically distinct compatible yellow clone on a dry finger, cotton swab, or soft camel-hair brush during afternoon/evening anthesis and dab evenly across each receptive flower's three stigmas (`'Possum Purple'` and similar self-compatible hybrids reduce this labor burden).[^uh_aec345][^fshs_morton_pf][^fshs_knight_pf]

## <a id="investigate"></a>3. Field Diagnostics (Inspect Before Reacting)

- **Sunken brown circular peel spots & concentric reddish-brown leaf rings -> *Alternaria* brown spot (*A. passiflorae*):** Look for prematurely dropping leaves and dark papery fruit lesions during warm rainy periods; necrotic rind flakes contaminate extracted pulp.[^uh_aec345][^morton_pf] Prune excess dense canopy tangles for airflow, collect fallen infected fruit promptly, and apply protective fungicides only when flowers are closed.[^uh_aec345]
- **Sudden vine wilting & blackened feeder roots -> *Pythium splendens*, collar rot, or *Fusarium* wilt:** Check whether standing water, deep mulch over a graft union, or mower/trimmer nicks injured the stem collar; confirm rootstock identity if an own-rooted purple vine collapses rapidly.[^uh_aec345][^fshs_morton_pf][^frontiers_med_2026]
- **Thickened hard bumpy rinds, puckered pulp cavity & leaf mottle -> Passionfruit woodiness virus complex (PWV / PeSV / PaCV / CMV):** Aphids vector viral woodiness rapidly and cuttings perpetuate infection; rogue severely deformed vines and replace only with virus-indexed stock.[^uh_aec345][^fshs_morton_pf][^frontiers_med_2026]
- **Stunted, curled, narrow pale terminal shoots -> Broad mites (*Hemitarsonemus latus*):** Inspect growing tips with a hand lens; distinguish broad-mite terminal distortion from tiny red spider mites colonizing mature leaf undersides during dry spells.[^uh_aec345]
- **Woody sunken peel craters on immature fruit -> Early fruit fly sting or coreid stinkbug:** Fruit flies puncture very young soft rinds (causing scarring or shriveling, though maturing rinds rarely harbor viable larvae), while in Florida the coreid bug *Chondrocera laticornis* pierces growing fruit.[^uh_aec345][^fshs_morton_pf]

## 4. Harvest Dropped Fruit, Store Ventilated & Respect Cyanogenic Safety

- <a id="pf-drop-harvest-interval"></a>**Gather off clean alleys 1–2x/week:** Fruit matures ~70 days after pollination and abscises naturally when fully ripe.[^uh_aec345][^fshs_morton_pf] Collect fallen fruit off dry weed-free strips **once to twice weekly**: leaving fruit on wet ground loses 10–20% fresh weight, invites soil fungi, and causes sun scald, whereas moderate skin wrinkling indicates normal moisture loss with concentrated sugar and aroma rather than spoilage.[^uh_aec345][^fshs_morton_pf]
- <a id="pf-unripe-vine-pick-rule"></a>**Avoid green vine-picking (with regional purple nuance):** Never pull green unripe fruit off the vine, because unpicked green passionfruit fails to develop proper aroma and remains woody and tart.[^uh_aec345] Where humid soil rot or insects ruin fallen crops—such as purple harvests in India and Israel—growers sometimes clip purple fruit directly from the vine only **after full purple coloration develops**.[^morton_pf]
- **Cool ventilated holding:** Place harvested fruit in slatted open lugs or mesh crates in cool dry shade; sealed unventilated poly bags or burlap sacks trap respiration heat and accelerate mold decay.[^uh_aec345][^fshs_morton_pf]
- <a id="pf-cyanogenic-harvest-safety"></a>**Cyanogenic glycoside food-safety rule:** Passionfruit pulp contains cyanogenic glycosides that peak in very young green unripe fruit and decline to negligibly safe trace concentrations by full ripeness and natural drop—consume only fully ripened/fallen fruit and discard unripe green pulp.[^morton_pf]

[^uh_aec345]: E. K. Akamine et al., *Passion Fruit Culture in Hawaii* (UH Cooperative Extension Circular 345) (`https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/AEC-345.pdf`).
[^fshs_morton_pf]: Julia F. Morton, *Yellow Passionfruit Ideal for Florida Home Gardens* (*Proc. Fla. State Hort. Soc.* 80:320-330, 1967) (`https://journals.flvc.org/fshs/en/article/download/100313/96281`).
[^fshs_knight_pf]: Robert J. Knight, Jr., *Characters Needed for Commercially Successful Passion Fruit* (*Proc. Fla. State Hort. Soc.* 105:280-282, 1992) (`https://journals.flvc.org/fshs/en/article/download/92925/89114/0`).
[^morton_pf]: Julia F. Morton, *Fruits of Warm Climates: Passionfruit* (Purdue NewCROP) (`https://hort.purdue.edu/newcrop/morton/passionfruit.html`).
[^frontiers_med_2026]: *Tropical fruits in the Mediterranean Basin: current research status, priorities, and knowledge gaps* (*Frontiers in Plant Science*, 2026) (`https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1817537/full`).
