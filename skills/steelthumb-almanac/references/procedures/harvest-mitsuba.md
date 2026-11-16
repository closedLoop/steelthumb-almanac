---
type: Procedure
title: 'Harvest and Prepare Mitsuba (Cryptotaenia japonica)'
description: Cut-and-come-again trifoliate leaf-stem harvesting, bolt/flower-stalk pruning, Japanese soil-blanching (Nemitsuba), brief aromatic culinary timing, and seed saving cautions.
status: draft
sources:
  - id: baker_creek_mitsuba
    title: 'Baker Creek Heirloom Seeds — Japanese Mitsuba'
    resource: 'https://www.rareseeds.com/products/parsley-japanese-mitsuba'
  - id: aonsk_mitsuba
    title: 'Alliance of Native Seedkeepers — Japanese Mitsuba'
    resource: 'https://www.allianceofnativeseedkeepers.com/products/parsley-seeds-japanese-mitsuba'
  - id: ncsu_mitsuba
    title: 'NC State Extension Plant Toolbox — Cryptotaenia japonica'
    resource: 'https://plants.ces.ncsu.edu/plants/cryptotaenia-japonica/'
  - id: nippon_mitsuba
    title: 'Nippon.com — Mitsuba: An Aromatic Leaf (Nemitsuba, Itomitsuba, Kirimitsuba)'
    resource: 'https://www.nippon.com/en/articles/-/13945'
  - id: pfaf_mitsuba
    title: 'Plants For A Future — Cryptotaenia japonica'
    resource: 'https://pfaf.org/user/plant.aspx?LatinName=Cryptotaenia+japonica'
  - id: bplant_canadensis
    title: 'bplant.org — Native Comparison: Honewort (Cryptotaenia canadensis)'
    resource: 'https://bplant.org/plant/75'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/mitsuba.md
  claims:
    - id: harvest-mitsuba-cut-regrowth
      kind: recommendation
      statement: 'Begin cut-and-come-again harvests 50–69 days from sowing by snapping or shearing crisp outer trifoliate stems ~2–3 cm above the soil crown while sparing young inner heart shoots and emerging basal ramets.'
      quantity:
        property: days_to_leaf_harvest
        unit: d
        min: 50
        max: 69
      evidence:
        - source_id: baker_creek_mitsuba
          relation: supports
        - source_id: aonsk_mitsuba
          relation: supports
        - source_id: ncsu_mitsuba
          relation: supports
        - source_id: bplant_canadensis
          relation: qualifies
    - id: harvest-mitsuba-blanch-bolt
      kind: recommendation
      statement: 'Pinch emerging tall umbel flower stalks promptly unless holding a plant for fresh summer seedfall, optionally mounding loose soil around early spring bases for white Nemitsuba stems; serve leaves raw or add strictly in the final 1–2 minutes of cooking so fragile essential aromatics do not boil away.'
      quantity:
        property: maximum_cooking_duration
        unit: min
        min: 1
        max: 2
      evidence:
        - source_id: pfaf_mitsuba
          relation: supports
        - source_id: nippon_mitsuba
          relation: supports
        - source_id: ncsu_mitsuba
          relation: supports
---

This harvest and preparation guide covers cut-and-come-again leaf management, flower-stalk control, stem blanching, and delicate culinary timing for [Mitsuba](../crops/mitsuba.md) (*Cryptotaenia japonica*).

## Harvest Steps

<a id="harvest-mitsuba-cut-regrowth"></a>
1. **Start cut-and-come-again harvests at `50–69 d`:** Leaf stalks reach kitchen size around `50 days` under cool rapid-growth frames (Baker Creek) up to `60–69 days` in cool outdoor beds (AONSK)[^baker_creek_mitsuba][^aonsk_mitsuba]. Using clean shears, cut outer mature long-stemmed trifoliate leaves roughly `2–3 cm` (`~1 in`) above the crown collar rather than shearing the entire rosette flat, allowing vigorous central shoots and lateral basal offsets (`ramets`) to refill cleanly[^ncsu_mitsuba][^bplant_canadensis]. Wash hands after heavy cutting if you experience Apiaceae sap sensitivity[^ncsu_mitsuba].
2. **Optional spring stem blanching (*Nemitsuba* vs raw *Kirimitsuba*):** In cool spring, draw light loose soil or finished compost gently up around vigorous green stem bases for several weeks to keep lower petioles pale white, crisp, and tender before pulling whole root-intact bunches (traditionally washed thoroughly and tied for spring soups)[^nippon_mitsuba]. For year-round green kitchen use, keep crowns un-earthed and pick crisp green stems steadily like cutting parsley.

## Bolting Control, Kitchen Timing, and Seed Fall

<a id="harvest-mitsuba-blanch-bolt"></a>
3. **Snap summer flower stalks early (or leave one colony plant to self-sow):** When warm weather pushes tall grooved `90 cm` flowering umbel stems up, cut bolting stalks cleanly at the base to sustain tender side leaves longer—note that any stem allowed to set full seed naturally exhausts and dies back while younger side crowns persist[^ncsu_mitsuba][^bplant_canadensis]. Leave one corner plant to mature self-fertile late-summer umbels only if you want fresh damp-soil self-sowing (`or save dried seed cool in sealed jars for 1–2 years max`)[^pfaf_mitsuba].
4. **Postharvest crispness & `< 1–2 min` heat rule:** Mitsuba wilts rapidly after cutting; stand snipped stems upright in a glass of fresh water in cool shade/refrigeration (`several days`) or wrap lightly in damp towels. Serve fresh chopped stems/leaves raw over *oyakodon*, *katsudon*, salads, and *chawanmushi*, tie long supple stems into *chakinsushi* parcels, or fold into hot broth/ohitashi only for `1–2 minutes` maximum at the end of cooking—PFAF warns prolonged boiling destroys mitsuba's signature bright aroma completely[^nippon_mitsuba][^pfaf_mitsuba]. Harvest crisp roots from older spring or autumn clumps for scrubbed crunchy *kinpira* stir-fries[^nippon_mitsuba].

---
[^baker_creek_mitsuba]: [Baker Creek Heirloom Seeds — Japanese Mitsuba](https://www.rareseeds.com/products/parsley-japanese-mitsuba)
[^aonsk_mitsuba]: [Alliance of Native Seedkeepers — Japanese Mitsuba](https://www.allianceofnativeseedkeepers.com/products/parsley-seeds-japanese-mitsuba)
[^ncsu_mitsuba]: [NC State Extension Plant Toolbox — *Cryptotaenia japonica*](https://plants.ces.ncsu.edu/plants/cryptotaenia-japonica/)
[^nippon_mitsuba]: [Nippon.com — Mitsuba (*Nemitsuba*, *Itomitsuba*, *Kirimitsuba*)](https://www.nippon.com/en/articles/-/13945)
[^pfaf_mitsuba]: [Plants For A Future — *Cryptotaenia japonica*](https://pfaf.org/user/plant.aspx?LatinName=Cryptotaenia+japonica)
[^bplant_canadensis]: [bplant.org — Native Comparison: Honewort (*Cryptotaenia canadensis*)](https://bplant.org/plant/75)
