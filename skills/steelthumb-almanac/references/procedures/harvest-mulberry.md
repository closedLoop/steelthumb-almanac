---
type: Procedure
title: 'Harvest and Handle Mulberry (Tarp-Shake Method and Toxicity Caution)'
status: draft
sources:
  - id: rhs_mulberry_grow
    title: 'RHS Grow Your Own: Mulberries'
    resource: https://www.rhs.org.uk/fruit/mulberries/grow-your-own
  - id: mofga_mulberry
    title: 'MOFGA: Grow Your Own Mulberries'
    resource: https://www.mofga.org/resources/mulberries/mulberries/
  - id: uconn_morus_alba
    title: 'University of Connecticut Plant Database: Morus alba'
    resource: https://plantdatabase.uconn.edu/detail.php?pid=291
  - id: ncsu_morus_alba
    title: 'NC State Extension Gardener Plant Toolbox: Morus alba'
    resource: https://plants.ces.ncsu.edu/plants/morus-alba/
  - id: ncsu_morus_rubra
    title: 'NC State Extension Gardener Plant Toolbox: Morus rubra'
    resource: https://plants.ces.ncsu.edu/plants/morus-rubra/
  - id: uaex_popcorn
    title: 'University of Arkansas Extension Plant Health Clinic Newsletter Issue 14: Popcorn Disease'
    resource: https://www.uaex.uada.edu/yard-garden/plant-health-clinic/docs/2011_Plant_Health_Clinic_Newsletters/Plant%20Health%20Clinic%20Newsletter-Issue%2014.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: harvest-mulberry-window-duration
      kind: descriptive
      statement: Mulberries ripen sequentially over 2 to 4 weeks (typically June to July in the U.S. Northeast and August to September for M. nigra in the UK) as fruits plump, soften, and reach full cultivar color.
      quantity:
        property: harvest ripening duration
        unit: wk
        min: 2
        max: 4
      evidence:
        - source_id: mofga_mulberry
          relation: supports
          locator: An Abundant Harvest 2-4 week window
        - source_id: uconn_morus_alba
          relation: supports
          locator: Flowers/Fruit June-July ripening
        - source_id: rhs_mulberry_grow
          relation: supports
          locator: Harvesting Aug-Sep
    - id: harvest-mulberry-tarp-shake-method
      kind: recommendation
      statement: Spread clean tarps or sheets beneath the mulberry canopy and gently shake branches while wearing gloves so fully ripe, easily crushed fruit falls cleanly onto the sheet without hand-tearing or staining skin.
      evidence:
        - source_id: rhs_mulberry_grow
          relation: supports
          locator: Harvesting sheet-shake and gloves
        - source_id: mofga_mulberry
          relation: supports
          locator: An Abundant Harvest sheet shaking
    - id: harvest-mulberry-unripe-caution
      kind: recommendation
      statement: "Sort out and discard unripe green berries and any swollen whitish popcorn-disease mummies before eating or processing: unripe mulberries and milky sap carry low-severity GI and hallucinatory toxicity, whereas ripe fruit is non-toxic and ready for fresh eating, freezing, drying, or preserves."
      evidence:
        - source_id: ncsu_morus_alba
          relation: supports
          locator: Poisonous to Humans unripe fruit and sap
        - source_id: ncsu_morus_rubra
          relation: supports
          locator: Poisonous to Humans unripe fruit and sap
        - source_id: uaex_popcorn
          relation: supports
          locator: Popcorn disease fruit screening
        - source_id: mofga_mulberry
          relation: supports
          locator: Fresh, dried, jam, wine, pie, and syrup uses
  relations:
    - predicate: applies_to
      target: /crops/mulberry.md
---

# Harvest and Handle Mulberry (Tarp-Shake Method and Toxicity Caution)

This procedure applies to [Mulberry](../crops/mulberry.md). Because ripe compound drupes tear and crush easily under finger pressure while holding fast only while unripe, shaking onto tarps cleanly separates ripe fruit from sour or toxic unripe berries.

## 1. Timing and ripeness cues

<a id="harvest-mulberry-window-duration"></a>Mulberry crops mature gradually across a **2 to 4 week harvest window** (around June–July for *M. alba* and hardy hybrids in the U.S. Northeast; August–September for *M. nigra* in cool maritime UK climates)[^mofga_mulberry][^uconn_morus_alba][^rhs_mulberry_grow]. Ripe fruits plump up, soften noticeably, darken to full cultivar color (white cultivars excepted, which turn translucent/creamy when soft), and begin releasing with minimal disturbance[^mofga_mulberry]. Pick or shake only ripe fruit, as berries hold onto green stems awkwardly and lack quality if harvested unripe[^mofga_mulberry][^ncsu_morus_rubra].

## 2. Tarp-shake harvest workflow

<a id="harvest-mulberry-tarp-shake-method"></a>
1. **Stage clean sheets/tarps:** Before birds clear the canopy, lay clean bedsheets, drop cloths, or food-safe tarpaulins completely under the dripline[^rhs_mulberry_grow][^mofga_mulberry].
2. **Suit up with gloves:** Wear washable or nitrile gloves when sorting or hand-picking low clusters so anthocyanin-rich dark juice does not stain hands and clothing[^rhs_mulberry_grow][^mofga_mulberry].
3. **Shake gently and funnel:** Shake accessible limbs gently in short bursts rather than whipping branches; ripe fruit drops onto the tarp while firm green fruit stays attached[^rhs_mulberry_grow][^mofga_mulberry]. Gather corners of the sheet to roll fruit gently into shallow, clean trays.

## 3. Sorting, toxicity exclusion, and preservation

<a id="harvest-mulberry-unripe-caution"></a>Inspect every tray before chilling or eating:
- Remove twigs, leaves, insect hitchhikers, any hard greenish-white popcorn-disease mummies (*Ciboria carunculoides*, trashing mummies off-site)[^uaex_popcorn], and stray green unripe berries—both NC State profiles warn that unripe fruit and milky sap carry low-severity toxicity capable of causing stomach upset and hallucinations, whereas fully ripe mulberries are harmless[^ncsu_morus_alba][^ncsu_morus_rubra]. (Note: a small handful of tart under-ripe berries in cooked jams is mentioned informally in hobby accounts[^mofga_mulberry], but sticking strictly to fully ripe berries avoids unripe-fruit GI/CNS symptoms.)
- Eat fresh the same day, or freeze, dry, or cook promptly into pies, jams, syrups, jellies, or wine because crushed drupes spoil fast at ambient temperatures[^mofga_mulberry].

## References

[^rhs_mulberry_grow]: RHS Grow Your Own: Mulberries, https://www.rhs.org.uk/fruit/mulberries/grow-your-own
[^mofga_mulberry]: MOFGA: Grow Your Own Mulberries, https://www.mofga.org/resources/mulberries/mulberries/
[^uconn_morus_alba]: University of Connecticut Plant Database: *Morus alba*, https://plantdatabase.uconn.edu/detail.php?pid=291
[^ncsu_morus_alba]: NC State Extension Gardener Plant Toolbox: *Morus alba*, https://plants.ces.ncsu.edu/plants/morus-alba/
[^ncsu_morus_rubra]: NC State Extension Gardener Plant Toolbox: *Morus rubra*, https://plants.ces.ncsu.edu/plants/morus-rubra/
[^uaex_popcorn]: University of Arkansas Extension Plant Health Clinic Newsletter Issue 14: Popcorn Disease, https://www.uaex.uada.edu/yard-garden/plant-health-clinic/docs/2011_Plant_Health_Clinic_Newsletters/Plant%20Health%20Clinic%20Newsletter-Issue%2014.pdf
