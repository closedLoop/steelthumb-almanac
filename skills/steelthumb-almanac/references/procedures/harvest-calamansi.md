---
type: Procedure
title: 'Harvest, Store, and Troubleshoot Calamansi (Citrus × microcarpa)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/calamansi.md
  claims:
    - id: harvest-calamansi-stage-split
      kind: recommendation
      statement: >-
        Pick culinary calamansi green to yellow-tinged at ~78–84 days after anthesis (94–101 days
        from flower bud) for peak sour juice and green preserves, or hold until vibrant reddish-orange
        for ornamental display and sweeter whole-peel marmalade while removing fruit before
        over-ripeness degrades flavor.
      quantity:
        property: days from anthesis to culinary maturity
        min: 78
        max: 84
        unit: days
      evidence:
        - source_id: pmc_calamansi
          relation: supports
        - source_id: da_ati_calamansi
          relation: supports
        - source_id: morton_calamondin
          relation: qualifies
    - id: harvest-calamansi-scissor-clip
      kind: recommendation
      statement: >-
        Cut calamansi cleanly with scissors leaving a short stem/calyx button attached rather than
        pulling fruit off twigs, preventing stem-end peel tearing that accelerates rapid postharvest
        rot.
      evidence:
        - source_id: pmc_calamansi
          relation: supports
        - source_id: da_ati_calamansi
          relation: supports
        - source_id: morton_calamondin
          relation: supports
    - id: harvest-calamansi-short-storage
      kind: recommendation
      statement: >-
        Use or refrigerate calamansi promptly because shelf life at room temperature is roughly
        1 week, whereas cool storage at 8.9–10 °C (48–50 °F) and 90% RH preserves fresh quality for
        up to 2 weeks (~6.5% weight loss).
      quantity:
        property: ambient shelf life
        value: 7
        unit: days
      evidence:
        - source_id: pmc_calamansi
          relation: supports
        - source_id: uf_cold_citrus
          relation: supports
        - source_id: morton_calamondin
          relation: supports
    - id: harvest-calamansi-diagnostics-processing
      kind: recommendation
      statement: >-
        Scout citrus bark borers (zigzag bark cuts), gummosis, scales, fruit flies, asymmetrical HLB
        mottle, and humid-tropic canker/scab; process high-acid juice into refrigerated calamansi
        nip or green preserves using stainless steel rather than unlined reactive copper pans.
      evidence:
        - source_id: da_ati_calamansi
          relation: supports
        - source_id: morton_calamondin
          relation: supports
        - source_id: pmc_canker
          relation: qualifies
        - source_id: uf_hlb
          relation: supports
        - source_id: clemson_pests
          relation: supports
sources:
  - id: pmc_calamansi
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10146261/
  - id: da_ati_calamansi
    resource: https://ati2.da.gov.ph/ati-4b/content/sites/default/files/2022-12/calamansi_final.pdf
  - id: morton_calamondin
    resource: https://hort.purdue.edu/newcrop/morton/calamondin.html
  - id: uf_cold_citrus
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/cold-hardy-citrus/
  - id: pmc_canker
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11788333/
  - id: uf_hlb
    resource: https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
  - id: clemson_pests
    resource: https://hgic.clemson.edu/factsheet/citrus-insects-related-pests/
---

# Harvest, Store, and Troubleshoot Calamansi (*Citrus × microcarpa*)

This procedure applies to [Calamansi](../crops/calamansi.md) (*Citrus × microcarpa*) pick timing, scissor-clip handling, storage limits, field/indoor pest triage, and culinary preservation.

## 1. Culinary Green vs Ornamental Orange Harvest Timing

<a id="harvest-calamansi-stage-split"></a>
1. **Pick green to yellow-tinged for acid juice & cooking**: In Southeast Asian culinary production, harvest mature-green to yellow-blushed fruit `78–84 days` from anthesis (`94–101 days` from flower bud; peaking mid-August–October in Philippine groves and year-round in warm houses) when bright sourness and aroma peak[^pmc_calamansi][^da_ati_calamansi][^morton_calamondin].
2. **Pick full orange for sweeter rind & marmalade—not past softening**: Container ornamentals hold brightly colored orange fruit for months, offering sweeter thin peel well suited to marmalades (`50:50` with [Kumquat](../crops/kumquat.md)) and candied sauces; harvest before over-ripeness triggers peel puffiness, flesh drop, or flat flavor[^morton_calamondin][^pmc_calamansi].

## 2. Compulsory Scissor Clipping & Short Shelf Life

<a id="harvest-calamansi-scissor-clip"></a>
1. **Clip with a short stem remnant**: Cut every fruit cleanly using sharp small scissors or citrus shears leaving a tiny button/stem stub intact; pulling calamansi tears its fragile `<=3 mm` stem-end rind and invites immediate mold[^pmc_calamansi][^da_ati_calamansi][^morton_calamondin]. Strip leaves before any quarantine-compliant fruit sharing.
<a id="harvest-calamansi-short-storage"></a>
2. **Cool quickly and rotate fresh stock weekly**: Unrefrigerated calamansi degrades rapidly within `~1 week` at room temperature (`pmc_calamansi`, `uf_cold_citrus`)[^pmc_calamansi][^uf_cold_citrus]. Store dry, unwashed fruit in ventilated cold storage near `8.9–10 °C` (`48–50 °F`) and `90%` RH where quality holds for `~2 weeks` (`6.5%` moisture loss)[^morton_calamondin].

## 3. Pests, Regional Disease Contrasts & Culinary Safety

<a id="harvest-calamansi-diagnostics-processing"></a>
1. **Separate bark borer, gummosis, scab/canker contexts & fruit flies**:
   - *Citrus bark borer & gummosis*: Zigzag channels, savoyed cuts, or rugged chewed bark indicate beetle bark borers (prune/burn badly tunneled limbs); sticky dark gum oozing from the trunk marks **gummosis** triggered by injury, *Phytophthora*, or heavy salt fertilizer excess[^da_ati_calamansi].
   - *Regional canker/scab divergence*: Although laboratory inoculations and Florida records show calamondin resists *Xanthomonas citri* canker and scab compared with [Mexican lime](../crops/lime.md)[^morton_calamondin][^pmc_canker], Philippine humid-monsoon orchard manuals still recommend inspecting raised pale-orange leaf scab and oily-haloed canker lesions alongside aphids and Purple/Glover's scales (treat scales conservatively with `1–2%` horticultural oil at `7–29 °C`)[^da_ati_calamansi][^clemson_pests].
   - *Fruit flies & HLB*: Promptly bag/dispose fallen culled fruit because calamondin strongly attracts Mediterranean and Caribbean fruit flies, and investigate any asymmetrical leaf blotch for HLB[^morton_calamondin][^uf_hlb].
2. **Preserve acid juice safely without reactive cookware**:
   - *Calamansi Nip syrup*: Halve the stem-upper shoulder to avoid cutting bitter seeds, juice cleanly, combine `1 part juice : 1.75 parts sugar`, rest cold `3 days` until pulp floats, siphon clear nip into sterile dry glass, and **refrigerate strictly `<=10 °C` (`50 °F`)** (pasteurized tropical bottled juice also requires cold storage)[^da_ati_calamansi][^morton_calamondin].
   - *Cookware caution on green preserves*: While historic Philippine calamansi preserve recipes reference setting green skin color in a "copper vat," acidic `~5.5%` citric citrus preparations dissolve copper ions from unlined copper; substitute food-grade stainless steel or enameled pans after multi-change de-bittering boils in water and `2:1` sugar-water syrup[^da_ati_calamansi][^morton_calamondin].

[^pmc_calamansi]: Calamondin (*Citrus × microcarpa*) maturity days, stem-clipping, and ambient storage limits (PMC10146261), https://pmc.ncbi.nlm.nih.gov/articles/PMC10146261/
[^da_ati_calamansi]: Philippine DA-ATI Region 4B, *Calamansi* Production and Processing Guide, https://ati2.da.gov.ph/ati-4b/content/sites/default/files/2022-12/calamansi_final.pdf
[^morton_calamondin]: Morton, J.F. (1987), *Calamondin*, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/calamondin.html
[^uf_cold_citrus]: UF/IFAS Gardening Solutions, *Cold-Hardy Citrus*, https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/cold-hardy-citrus/
[^pmc_canker]: *Xanthomonas citri* subsp. *citri* resistance across calamondin and kumquats vs Mexican lime (PMC11788333), https://pmc.ncbi.nlm.nih.gov/articles/PMC11788333/
[^uf_hlb]: UF/IFAS Gardening Solutions, *Citrus Greening FAQs*, https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
[^clemson_pests]: Clemson HGIC 2221 (May 2025), *Citrus Insects & Related Pests*, https://hgic.clemson.edu/factsheet/citrus-insects-related-pests/
