---
type: Procedure
title: 'Establish Safou Clonal Orchards and Fresh-Sown Rootstocks'
description: 'Clonal air layering (marcotting) to preserve female fruiting selection, rapid recalcitrant seed handling, nursery shade management, and 10 x 10 m agroforestry planting for safou (Dacryodes edulis).'
status: draft
sources:
  - id: icraf_safou
    title: 'ICRAF Agroforestree Database 4.0: Dacryodes edulis'
    resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Dacryodes_edulis.PDF
  - id: pfaf_safou
    title: 'Plants For A Future: Dacryodes edulis'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Dacryodes+edulis
  - id: domestication_2022
    title: 'Domestication syndrome in Dacryodes edulis: comparison of wild and cultivated populations in Cameroon'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9571564/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/safou.md
  claims:
    - id: safou-proc-air-layer-female
      kind: recommendation
      statement: 'Propagate elite fruiting var. edulis trees clonally by air layering (marcotting) rather than stem cuttings—achieving up to 80% rooting over 4–6 months and detaching layers only when the mother shoot is not in active growth—so orchards avoid low-value males (47.4% in wild seed lots).'
      applicability:
        conditions: 'Clonal orchard propagation from high-yielding thick-mesocarp mother trees'
      quantity:
        property: marcotting attachment duration before severing
        unit: mo
        min: 4
        max: 6
      evidence:
        - source_id: pfaf_safou
          relation: supports
          locator: 'Plant Propagation (air layering up to 80% success, 4-6 mo, detach outside active flush; cuttings difficult)'
        - source_id: domestication_2022
          relation: supports
          locator: 'Table 1 (wild seed trees 47.4% pure male vs cultivated female-biased selection)'
        - source_id: icraf_safou
          relation: supports
          locator: 'Botanic Description p.1 (var. edulis >5x2.5 cm thick-pulp selection)'
    - id: safou-proc-sow-recalcitrant-fast
      kind: recommendation
      statement: 'Sow clean fresh Dacryodes edulis seeds within 7 days under light nursery shade without drying or chilling—holding whole-seed moisture near 42%—because 14-day open storage drops germination to 25% at 15 °C and 0% at 25 °C or 5 °C, whereas fresh seed reaches ~80–81% germination within 40–46 days.'
      applicability:
        conditions: 'Rootstock production and seedling agroforestry gardens'
      quantity:
        property: maximum ambient storage window before severe viability collapse
        unit: d
        value: 7
      evidence:
        - source_id: pfaf_safou
          relation: supports
          locator: 'Plant Propagation (sow within 1 week; light shade; ~2 wk germination start)'
        - source_id: icraf_safou
          relation: supports
          locator: 'Germplasm Management p.4 (42% fresh mc; 14 d open storage -> 25% at 15 C, 0% at 25 C or 5 C)'
        - source_id: domestication_2022
          relation: supports
          locator: 'Section 2.4 (40 d 80% wild vs 46 d 81% cultivated maximum emergence)'
    - id: safou-proc-orchard-spacing
      kind: recommendation
      statement: 'Transplant established nursery trees or rooted marcotts at 10 x 10 m orchard spacing on deep ferrallitic or volcanic soils (pH 5.0–6.5, 1,400–4,000 mm annual rainfall, non-flooded) and slash competing weeds cleanly around young root collars.'
      applicability:
        conditions: 'Multistrata agroforestry blocks and pure safou orchards below 1,000 m altitude'
      quantity:
        property: recommended square orchard spacing
        unit: m
        value: 10
      evidence:
        - source_id: icraf_safou
          relation: supports
          locator: 'Biophysical Limits & Tree Management p.2, 4 (10 x 10 m spacing, ferralitic/volcanic soils, <=1000 m, slashing weeds)'
        - source_id: pfaf_safou
          relation: supports
          locator: 'Cultivation details (pH 5-6.5 preference, shade-tolerant juveniles -> sun/partial shade)'
---

# Establish Safou Clonal Orchards and Fresh-Sown Rootstocks

This procedure applies to [Safou (*Dacryodes edulis*)](../crops/safou.md) across humid West and Central African agroforestry plots and homegardens.

## 1. Clonal Propagation by Air Layering (Marcotting)

Because nearly half of wild seedling trees turn out strictly male (47.4%) and seedlings wait 5–6 years to begin fruiting,[^domestication_2022][^pfaf_safou] select superior *var. edulis* mother trees (fruit >5 × 2.5 cm, pulp 3.5–9 mm, thick-fleshed, reliable female/hermaphrodite bearing) and propagate clonally:[^icraf_safou]

1. <a id="safou-proc-air-layer-female"></a>**Marcot instead of stem cuttings**: Hardwood/stem cuttings root poorly in *D. edulis*. Apply moist rooting substrate wraps (air layering/marcotting) to healthy young branches; up to **80% success** is achieved over **4–6 months**.[^pfaf_safou] *(Open-access gap: exact IBA hormone rates and bark-ring widths are undocumented in accessible OA trials.)*
2. **Detach during rest**: Wait to sever and pot rooted marcotts until the parent shoot is **between rhythmic leaf flushes (not in active terminal growth)**,[^pfaf_safou] then acclimatize under light nursery shade until roots stabilize.

## 2. Sow Recalcitrant Seed Fresh (No Drying, No Cold Fridge)

1. <a id="safou-proc-sow-recalcitrant-fast"></a>**Extract and sow immediately**: Extract clean seeds from mature fruit and sow into individual deep bags or shaded nursery beds **within 7 days**, keeping moisture near fresh equilibrium (~42% fresh whole-seed mc). Never oven-dry or refrigerate seeds: 14 days open storage reduces germination to **25% at 15 °C and 0% at either 25 °C or 5 °C**.[^icraf_safou][^pfaf_safou]
2. **Expect rhythmic flush emergence**: Epigeal germination begins around week 2, climbing to **~80–81% emergence by 40–46 days** (smaller wild seeds average 34 d vs 37 d for larger cultivated *var. edulis* seeds). Seedlings elongate via distinct flushes transitioning from cataphylls to 11–19 normal leaflets and then tiny reduced stop-flush leaflets.[^domestication_2022][^pfaf_safou]

## 3. Field Siting, Spacing, and Juvenile Care

1. <a id="safou-proc-orchard-spacing"></a>**Set out at `10 × 10 m`**: Plant field trees on well-drained deep ferrallitic or volcanic soils (avoiding prolonged flooded bottoms unless drained; target pH 5.0–6.5, rainfall 1,400–4,000 mm, frost-free elevations <=1,000 m) spaced at **10 × 10 m** to accommodate spreading 12 m orchard crowns alongside bee-pollinated companion flora or multi-strata understories.[^icraf_safou][^pfaf_safou]
2. **Maintain weed-free circles**: Keep young trees ring-weeded by manual slashing around trunks while young saplings enjoy dappled shade transitioning to partial shade or full sun.[^icraf_safou][^pfaf_safou]

[^icraf_safou]: ICRAF Agroforestree Database 4.0 (*Dacryodes edulis*): `var. edulis` traits, recalcitrant 42% mc seed loss at 5/15/25 °C, `10 × 10 m` spacing, and slashing management.
[^pfaf_safou]: PFAF *Dacryodes edulis*: 80% marcotting in 4–6 mo (detach outside active flush), <7 d fresh seed rule, epigeal rhythmic flushing, pH 5–6.5.
[^domestication_2022]: Mboujda et al. (2022, PMC9571564): 47.4% pure male wild trees vs cultivated sex types, and 40–46 d cumulative germination curves.
