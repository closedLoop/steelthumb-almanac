---
type: Procedure
title: 'Prune Hardy Kiwi (Actinidia arguta) Winter and Summer Canopy'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/hardy-kiwi.md
  claims:
    - id: prn-hk-sap-bleed-timing
      kind: recommendation
      statement: >-
        Time dormant pruning of female hardy kiwi vines before late-winter sap rise: prune
        in December to January in mild maritime climates like western Oregon, or in mid-to-late
        autumn once soil freezes in cold continental regions like Minnesota to avoid profuse
        spring sap bleeding.
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: umn-kiwiberry
          relation: qualifies
          note: UMN advises mid-to-late autumn pruning after soil freeze because late-winter cuts in cold continental springs bleed heavily; seal accidental bleeding cuts when above freezing if needed.
    - id: prn-hk-70pct-8to12buds
      kind: recommendation
      statement: >-
        Remove roughly 70 percent of previous season wood annually on mature A. arguta vines
        and head retained fruiting laterals to 8 to 12 buds (space 20 to 30 cm / 8 to 12 in
        apart along permanent cordons), because fruit is borne on current-season shoots arising
        from nodes 6 to 12 of 1-year-old canes; replace entire cordons every 3 to 4 years.
      quantity:
        property: retained_fruiting_lateral_buds
        unit: count
        min: 8
        max: 12
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: kabaluk-1997
          relation: supports
    - id: prn-hk-male-postbloom
      kind: recommendation
      statement: >-
        Prune staminate (male) pollinizer vines only lightly in winter for dead or crossed wood,
        performing the main canopy reduction immediately after June bloom to maximize spring
        floral display and force compact new wood for the next season.
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: cornell-hardy-kiwi
          relation: supports
    - id: prn-hk-summer-4to6leaves
      kind: recommendation
      statement: >-
        During summer, strip trunk suckers and vigorous upright watersprouts continuously and
        head fruiting shoots 4 to 6 leaves past the last flower or fruit cluster (and stop in
        mid-July in cold northern zones like Minnesota) to maintain sunlight penetration and
        flower-bud initiation without stimulating late-autumn cold-tender regrowth.
      quantity:
        property: leaves_beyond_last_fruit
        unit: count
        min: 4
        max: 6
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: umn-kiwiberry
          relation: qualifies
    - id: prn-hk-self-termination-diag
      kind: descriptive
      statement: >-
        Blackening and dieback of roughly the terminal 15 cm (6 in) of vigorous A. arguta shoot
        tips shortly after bloom is natural shoot self-termination typical of hardy kiwi, rather
        than infectious fire blight or pathogen dieback.
      evidence:
        - source_id: osu-pnw507
          relation: supports
sources:
  - id: osu-pnw507
    title: 'Growing Kiwifruit (PNW 507)'
    resource: 'https://ir.library.oregonstate.edu/downloads/0p096724p'
  - id: umn-kiwiberry
    title: 'Growing kiwiberry in the home garden — University of Minnesota Extension'
    resource: 'https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/kiwiberry'
  - id: cornell-hardy-kiwi
    title: 'Hardy Kiwi (Actinidia arguta) Crop Fact Sheet — Cornell Cooperative Extension'
    resource: 'http://hwwff.cce.cornell.edu/content/crop-fact-sheets/hardy-kiwi.pdf'
  - id: kabaluk-1997
    title: 'Actinidia arguta — Characteristics Relevant to Commercial Production (Fruit Varieties Journal 51:117-122)'
    resource: 'https://journal.americanpomological.org/index.php/jofaps/article/download/2252/2256'
---

Annual dormant and summer pruning of [hardy kiwi](../crops/hardy-kiwi.md) (*Actinidia arguta*) is essential because unpruned vines become impenetrable tangles that overshade next year's flower buds, stress trellis wires, and yield small, shaded fruit.

## Step 1: Time dormant pruning by regional climate before sap flow

<a id="prn-hk-sap-bleed-timing"></a>*Actinidia* builds high root pressure prior to budbreak and bleeds copious clear sap from late cuts:
- **Mild maritime winters (Pacific Northwest / Zone 7–8):** Complete main dormant pruning of female vines in **December through January**, well before late-winter sap rise (February–March). If delayed cuts bleed sap above freezing, leaf-out and warm weather eventually slow flow, though avoiding late cuts protects vigor.[^osu-pnw507]
- **Cold continental winters (Upper Midwest / Minnesota / Zone 4–5):** Perform dormant pruning in **mid-to-late autumn after soil freezes** rather than late winter/early spring, when warming triggers extreme sap bleed (seal unavoidable bleeding wounds with latex paint when temperatures are above freezing if bleeding persists).[^umn-kiwiberry]

## Step 2: Renew 1-year-old fruiting wood (~70% removal)

<a id="prn-hk-70pct-8to12buds"></a>Hardy kiwi fruits on current-season leafy shoots emerging from **1-year-old canes** laid down the prior summer, with buds at nodes 6 to 12 most productive:[^osu-pnw507][^kabaluk-1997]
1. Strip off all old canes that just bore fruit back to a new, healthy 1-year-old replacement cane originating near the permanent bilateral cordon; overall dormant pruning removes roughly **70 percent** of prior season growth.[^osu-pnw507]
2. Space retained replacement fruiting canes **20 to 30 cm (8 to 12 in) apart** along both sides of the cordon, draped outward across the T-bar or pergola wires and tied securely so wind does not rub buds.[^osu-pnw507]
3. Unlike *Actinidia deliciosa* (where fruiting laterals are shortened tightly to 2–4 buds beyond the last flower/fruit scar), leave **8 to 12 buds** on *A. arguta* fruiting laterals to maximize fruitful nodes.[^osu-pnw507]
4. Replace tired *A. arguta* permanent cordons altogether every **3 to 4 years** by tying down a vigorous well-placed cane arising near the trunk head while cutting out the old cordon.[^osu-pnw507]

## Step 3: Manage male pollinizer vines separately

<a id="prn-hk-male-postbloom"></a>Do not apply full winter renewal cuts to male vines, or you will strip away upcoming pollen flowers:
- **Winter:** Remove only dead, broken, or hopelessly tangled shoots overhanging female vines.[^osu-pnw507]
- **Immediately after June bloom:** Prune males hard back to compact new flowering shoots close to the cordon wire (~15–25 cm / 6–10 in spacing) so dense male growth will not shade neighboring females over summer.[^osu-pnw507][^cornell-hardy-kiwi]

## Step 4: Summer canopy control and normal shoot diagnostics

1. **Trunk and crown hygiene:** Rub off all suckers sprouting from the trunk base and pull out vigorous straight-up watersprouts along the center wire before they wood up.[^osu-pnw507]
2. **Summer heading:** <a id="prn-hk-summer-4to6leaves"></a>Once vines bloom and set fruit, tip-prune vigorous fruiting and non-fruiting laterals **4 to 6 leaves beyond the last flower or developing fruit**, repeating once or twice through mid-summer so sun reaches basal buds for next season's crop.[^osu-pnw507] In short-season continental regions (such as Minnesota), halt summer pruning by **mid-July** so fresh regrowth hardens before autumn frost.[^umn-kiwiberry]
3. **Diagnostic check — natural shoot self-termination:** <a id="prn-hk-self-termination-diag"></a>On *A. arguta*, roughly the outer 15 cm (6 in) of some shoots naturally stop elongating after bloom, blacken, and die back cleanly—recognize this as normal botanical self-termination in hardy kiwi rather than fire blight or fungal cane dieback, and only snip unsightly dried tips when tidying canopy air flow.[^osu-pnw507]

[^osu-pnw507]: Strike, B.C. (2005). Growing Kiwifruit (PNW 507). Oregon State University Extension. https://ir.library.oregonstate.edu/downloads/0p096724p
[^umn-kiwiberry]: University of Minnesota Extension. Growing kiwiberry in the home garden. https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/kiwiberry
[^cornell-hardy-kiwi]: Cornell Cooperative Extension. Hardy Kiwi (Actinidia arguta) Crop Fact Sheet. http://hwwff.cce.cornell.edu/content/crop-fact-sheets/hardy-kiwi.pdf
[^kabaluk-1997]: Kabaluk, J.T., Kempler, C., & Toivonen, P.M.A. (1997). Actinidia arguta — Characteristics Relevant to Commercial Production. Fruit Varieties Journal 51(2):117–122. https://journal.americanpomological.org/index.php/jofaps/article/download/2252/2256
