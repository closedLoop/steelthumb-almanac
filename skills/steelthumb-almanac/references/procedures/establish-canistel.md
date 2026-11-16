---
type: Procedure
title: Establishing and Maintaining Canistel (Pouteria campechiana)
description: >-
  Propagate grafted canistel clones using freshly decorticated rootstock seeds, space and protect
  trees to freeze limits, schedule dry bloom induction vs fruit-fill irrigation, drench high-pH
  iron chelates, prune an open 3.1-3.7 m cone without a central leader, and manage foliar/root diseases.
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/canistel.md
  claims:
    - id: establish-canistel-recalcitrant-propagation
      kind: recommendation
      statement: >-
        Sow freshly extracted canistel seeds immediately (never store long-term) to grow rootstocks
        that emerge in 2-3 months intact—or ~2 weeks when decorticated per Morton—and side-veneer
        graft, cleft graft, or patch bud recommended cultivars ('Fairchild #1', 'Fitzpatrick',
        'Oro', 'Trompo') onto P. campechiana or P. sapota stocks rather than fruiting variable
        3-6 year seedlings.
      quantity:
        property: decorticated seed germination time
        value: 2.0
        unit: wk
      applicability:
        conditions: >-
          Intact seed coats take 2-3 months (Florida) or 3-5 months (Morton) to emerge; UH-CTAHR
          F_N-49 lists general Seed XX and Air Layer/Grafting X ratings and mislabels eggfruit
          with Pouteria lucuma in Table 1.
      evidence:
        - source_id: edis_canistel
          relation: supports
          locator: 'HS1049 p.3-4 & Table 1 (Recalcitrant seed within days, 2-3 mo germ, veneer/cleft/patch bud, cultivar tiers)'
        - source_id: morton_canistel
          relation: qualifies
          locator: 'Section Propagation (3-5 mo intact vs 2 wk decorticated coat; P. sapota rootstock)'
        - source_id: ctahr_fn49
          relation: qualifies
          locator: 'F_N-49 Table 1 (General XX Seed / X Graft ratings; P. lucuma print typo)'
    - id: establish-canistel-site-freeze-spacing
      kind: recommendation
      statement: >-
        Confirm UF/IFAS recommended non-problem status in Florida before planting grafted trees at
        6.7-7.6 m (22-30 ft) spacing across well-drained acid sands, loam, clay, or oölitic
        limestone, while guarding young stock below -1.6 °C (29 °F) and mature canopies below
        -5 °C (23 °F).
      quantity:
        property: young tree freeze injury threshold
        value: -1.6
        unit: °C
      applicability:
        conditions: >-
          Deep fertile soil produces fewer, larger fruits while shallow infertile limestone sets
          smaller, more numerous fruits; cool coastal California prevents reliable fruiting.
      evidence:
        - source_id: edis_canistel
          relation: supports
          locator: 'HS1049 p.2-3 (-1.6/-5 °C thresholds, soil fertility crop-load contrast, 6.7-7.6 m spacing)'
        - source_id: ifas_assessment_canistel
          relation: supports
          locator: 'UF/IFAS Assessment (Not a problem in N/C/S Florida; may be recommended)'
        - source_id: morton_canistel
          relation: qualifies
          locator: 'Section Climate (California failure to fruit)'
    - id: establish-canistel-irrigation-bloom-iron
      kind: recommendation
      statement: >-
        Allow a mild pre-bloom dry spell (alongside cooler temperatures and reduced
        late-summer/early-fall nitrogen) to trigger fall flowering, then irrigate consistently
        from bloom through fruit growth so drought does not shrink fruit size; scale 6-6-6-2 or
        8-3-9-3 fertilizer from 0.25 to 5.0 lb (cap <=20 lb/yr) and drench calcareous plantings
        with soil chelated iron (0.25-2.0 oz/tree/yr) between April and September.
      quantity:
        property: maximum annual granular fertilizer rate
        value: 20.0
        unit: lb
      applicability:
        conditions: >-
          Soil-applied chelated iron prevents alkaline chlorosis on limestone rockland where
          foliar iron performs poorly; flood tolerance lasts days only before Pythium root rot
          risk rises in chronic waterlogging.
      evidence:
        - source_id: edis_canistel
          relation: supports
          locator: 'HS1049 p.2, p.4 & Tables 2-3 (Dry bloom cue vs bloom-fill irrigation, NPK <=20 lb/yr, Apr-Sept chelated Fe)'
    - id: establish-canistel-cone-pruning-diseases
      kind: recommendation
      statement: >-
        Leave canistel trees unpruned during establishment year 1, head back in year 2 spring to
        select wide-angled limbs and remove the central leader, and follow with late-summer
        pruning to hold an open 3.1-3.7 m (10-12 ft) cone canopy while scouting for scale,
        mealybugs, rust (Acrotelium lucumae), scab (Elsinoë lepagei), anthracnose fruit rot
        (Colletotrichum gloeosporioides), foliar spots, and Pythium root rot.
      quantity:
        property: target mature canopy height
        min: 3.1
        max: 3.7
        unit: m
      applicability:
        conditions: >-
          Open cone architecture lowers anthracnose/scab humidity, prevents tall wind throw, and
          keeps thin-skinned fruits reachable for hand clipping without pole drops.
      evidence:
        - source_id: edis_canistel
          relation: supports
          locator: 'HS1049 p.4-5 (Yr 1 unpruned, Yr 2 central-leader removal, 3.1-3.7 m cone, pest & disease list)'
sources:
  - id: edis_canistel
    resource: https://journals.flvc.org/edis/en/article/download/116113/114290
  - id: ifas_assessment_canistel
    resource: https://assessment.ifas.ufl.edu/assessments/pouteria-campechiana/
  - id: morton_canistel
    resource: https://hort.purdue.edu/newcrop/morton/canistel.html
  - id: ctahr_fn49
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
---

# Establishing and Maintaining Canistel (*Pouteria campechiana*)

This procedure applies to [Canistel](../crops/canistel.md) (*Pouteria campechiana*, Sapotaceae). In contrast to coastal [Sapodilla](../crops/sapodilla.md) (restricted as *Invasive* in Central and South Florida), canistel is UF/IFAS-cleared and recommended across all Florida zones, tolerates lower brief freezes (`-5 °C` mature vs `-3 °C` sapodilla), and uses central-leader-removed cone canopies rather than dense tall windbreaks[^edis_canistel][^ifas_assessment_canistel].

## 1. Rootstock Seed Sowing and Clonal Grafting

<a id="establish-canistel-recalcitrant-propagation"></a>
1. **Plant recalcitrant seeds fresh**: Never dry-store canistel seeds like [black sapote](../crops/black-sapote.md); extract and sow within **days** of eating fruit[^edis_canistel]. Intact seeds germinate in `2–3 months` (`FL`) or `3–5 months` (`Morton`), whereas **peeling/decorticating the hard seed coat accelerates emergence to `~2 weeks`**[^edis_canistel][^morton_canistel].
2. **Graft verified clones rather than seedlings**: Seedlings take `3–6 years` to bear and frequently yield dry, astringent, or mealy poor fruit; propagate **`'Fairchild #1'`**, **`'Fitzpatrick'`**, **`'Oro'`**, or **`'Trompo'`** (skipping poorly rated `'Ross'`, `'Fairchild #2'`, `'Keisau'`, `'USDA 1'`) via side-veneer grafting, cleft grafting, or patch budding onto *P. campechiana* (or *Pouteria sapota*) rootstocks[^edis_canistel][^morton_canistel][^ctahr_fn49].

## 2. Site Choice, Freeze Thresholds, and Spacing

<a id="establish-canistel-site-freeze-spacing"></a>
1. **Frost and climate floor**: Protect young saplings below **`-1.6 °C` (`29 °F`)** and site mature trees away from frost pockets below **`-5 °C` (`23 °F`)**; avoid cool marine climates like California where heat units fail to mature crops[^edis_canistel][^morton_canistel].
2. **Spacing and soil texture effects**: Space grafted yard trees **`6.7–7.6 m` (`22–30 ft`)** apart; expect abundant small fruits on shallow/infertile limestone vs fewer larger fruits on deep fertile loam[^edis_canistel][^ifas_assessment_canistel].

## 3. Seasonal Irrigation Split, Nitrogen Taper, and Limestone Iron

<a id="establish-canistel-irrigation-bloom-iron"></a>
1. **Split seasonal moisture strategy**: Although mature trees resist drought once rooted and survive days of flooding, follow Florida's two-phase water schedule—allow a **dry spell prior to bloom** (`which reinforces cool cues to trigger flowering`), then **irrigate consistently once bloom and fruit sizing begin** because bloom-stage drought shrinks fruit weight[^edis_canistel].
2. **NPK ceiling and fall taper (`Table 2`)**: Apply `6-6-6-2` or `8-3-9-3` scaling cleanly from `0.25 lb` young up to `5.0 lb` per feed, capping annual totals at **`<=20 lb/tree/yr`**, and **reduce late-summer to early-fall N** to favor fall bloom over autumn shoot growth[^edis_canistel].
3. **High-pH iron chlorosis (`Table 3`)**: When interveinal yellowing develops on alkaline limestone rockland, apply **soil chelated iron drenches (`0.25–2.0 oz/tree/yr`) between April and September**[^edis_canistel].

## 4. Cone Training, Height Control, and Disease Sanitation

<a id="establish-canistel-cone-pruning-diseases"></a>
1. **Two-stage cone formation**: Leave newly planted trees unpruned throughout year 1; in **year 2 spring**, head back main shoots to select 3–4 wide-angled primary scaffolds, **remove the central leader**, and make selective late-summer cuts afterward to hold a **`3.1–3.7 m` (`10–12 ft`)** open cone canopy within easy hand-clip reach[^edis_canistel].
2. **Pest & disease triage**: Inspect shaded crowns and fruits for scale insects and mealybugs; treat or thin out canopy airflow to check **rust (*Acrotelium lucumae*)**, **scab (*Elsinoë lepagei*)**, **leaf spots (*Phyllosticta*, *Phyllachora*, *Gloeosporium*)**, and **anthracnose (*Colletotrichum gloeosporioides*)**, and prevent ponding that triggers ***Pythium* root rot**[^edis_canistel].

[^edis_canistel]: UF/IFAS Extension HS1049, *Canistel Growing in the Florida Home Landscape*, https://journals.flvc.org/edis/en/article/download/116113/114290
[^ifas_assessment_canistel]: UF/IFAS Assessment of Non-native Plants, *Pouteria campechiana*, https://assessment.ifas.ufl.edu/assessments/pouteria-campechiana/
[^morton_canistel]: Morton (1987), *Fruits of Warm Climates*: Canistel, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/canistel.html
[^ctahr_fn49]: UH-CTAHR Extension Publication F_N-49, *Tropical Fruit & Nut Propagation*, https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
