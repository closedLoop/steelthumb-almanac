---
type: Procedure
title: 'Harvest, Diagnose, and Preserve Kumquat (Citrus japonica)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/kumquat.md
  claims:
    - id: harvest-kumquat-color-clipping
      kind: recommendation
      statement: >-
        Harvest kumquats once peels reach full golden-yellow to reddish-orange (generally
        October–March depending on cultivar and heat) by clipping flush above the fruit on potted
        or cool-climate trees, reserving 2–3-leaf stem clipping strictly for vigorous orchard
        trees outside quarantine movement boundaries.
      evidence:
        - source_id: morton_kumquat
          relation: supports
        - source_id: uf_cold_citrus
          relation: supports
        - source_id: cct_hlb
          relation: qualifies
    - id: harvest-kumquat-pest-disease-triage
      kind: recommendation
      statement: >-
        Recognize kumquat's canker immunity while scouting damp foliage/fruit for raised
        Elsinoë fawcettii scab warts, Cephaleuros green scurf, greasy spot, indoor mealybugs,
        and asymmetrical HLB leaf mottling rather than misdiagnosing all spots as canker.
      evidence:
        - source_id: morton_kumquat
          relation: supports
        - source_id: pmc_canker
          relation: supports
        - source_id: pmc_scab
          relation: supports
        - source_id: clemson_pests
          relation: supports
        - source_id: uf_hlb
          relation: supports
    - id: harvest-kumquat-storage-and-culinary-prep
      kind: recommendation
      statement: >-
        Leave clean kumquats unwashed until eating or processing because their thick oily peel
        confers durable keeping quality; enjoy 'Meiwa' raw whole or lightly cured after partial
        moisture loss for richer candied, whole-syrup, brine-pickled, or 50:50 kumquat-calamondin
        marmalade preparations.
      evidence:
        - source_id: morton_kumquat
          relation: supports
        - source_id: uf_citrus
          relation: supports
sources:
  - id: morton_kumquat
    resource: https://hort.purdue.edu/newcrop/morton/kumquat.html
  - id: uf_cold_citrus
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/cold-hardy-citrus/
  - id: uf_citrus
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/citrus/
  - id: uf_hlb
    resource: https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
  - id: pmc_canker
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11788333/
  - id: pmc_scab
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8200574/
  - id: clemson_pests
    resource: https://hgic.clemson.edu/factsheet/citrus-insects-related-pests/
  - id: cct_hlb
    resource: https://californiacitrusthreat.org/pest-disease/huanglongbing-quarantine/
---

# Harvest, Diagnose, and Preserve Kumquat (*Citrus japonica*)

This procedure applies to [Kumquat](../crops/kumquat.md) (*Citrus japonica*) harvesting, disease/pest triage, and whole-fruit eating or preserving.

## 1. Maturity Timing & Smart Clipping

<a id="harvest-kumquat-color-clipping"></a>
1. **Pick at rich golden-orange color (and check sweetness)**: Kumquats are non-climacteric—wait until peels turn bright golden-yellow (`'Marumi'`) to deep reddish-orange (`'Nagami'`, `'Meiwa'`, typically Oct–Jan/Mar) and sample one whole fruit before picking the crop[^morton_kumquat][^uf_cold_citrus][^uf_citrus].
2. **Adapt stem clipping to tree vigor and HLB quarantine rules**:
   - *Potted or cool-climate trees*: Clip cleanly above the fruit button without stripping twigs or foliage so slow-growing trees retain leaf area for spring bloom[^morton_kumquat].
   - *Vigorous warm-climate dooryard fruit*: Traditional fresh-market clipping removes 2–3 leaves with each stem, **except** inside HLB/ACP quarantine zones where shared or moved citrus fruit must have **all leaves and stems removed and washed clean**[^morton_kumquat][^cct_hlb].

## 2. Diagnostic Triage (Scab, Mealybugs & HLB vs Canker)

<a id="harvest-kumquat-pest-disease-triage"></a>
1. **Do not confuse scab with citrus canker**: `'Nagami'`, `'Meiwa'`, and `'Marumi'` resist bacterial canker (`pmc_canker`), yet humid warm rain produces raised warty corky pustules of fungal scab (*Elsinoë fawcettii*, appearing ~3 days on young leaves and ~7 days on fruit), velvety *Cephaleuros virescens* green scurf/algal spot on bark/leaves, and greasy spot[^morton_kumquat][^pmc_canker][^pmc_scab].
2. **Scout indoor mealybugs and outdoor HLB**: Cottony white clusters in leaf axils indoors are usually mealybugs (`morton_kumquat`, `clemson_pests`), removable with insecticidal soap or `1–2%` horticultural oil applied strictly within `7–29 °C` (`45–85 °F`) off open bloom[^morton_kumquat][^clemson_pests]. Report asymmetrical leaf mottling or misshapen fruit to extension diagnostics as suspected Huanglongbing (HLB)[^uf_hlb].

## 3. Whole-Fruit Storage & Preservation Prep

<a id="harvest-kumquat-storage-and-culinary-prep"></a>
1. **Store unwashed until eating**: Thick aromatic oil glands give harvested kumquats naturally strong handling and shipping durability compared with thin-skinned limes; store dry without washing until immediately before eating or cooking[^morton_kumquat][^uf_citrus]. (Wait-time and exact commercial cultivar cellar temperature/RH optimization beyond general citrus cold storage remain open research needs recorded in `sources/kumquat-research.md`.)
2. **Match prep method to cultivar**:
   - *Raw whole snacking*: Roll `'Meiwa'` (or seeded `'Nagami'`) gently between fingers to release volatile peel oils before biting whole (`seeds` in `'Nagami'`/`'Marumi'` discarded or chewed lightly)[^morton_kumquat].
   - *Preserves & candying*: Allow fruit to cure briefly until slightly softened for richer peel flavor, then preserve whole in heavy sugar syrup, soak in hot baking-soda water before 3-day stepped syrup candying, brine in salt-vinegar-water for `6–8 weeks` (changing brine after days `4–5`), or blend `50:50` with [Calamansi](../crops/calamansi.md) for marmalade[^morton_kumquat].

[^morton_kumquat]: Morton, J.F. (1987), *Kumquat*, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/kumquat.html
[^uf_cold_citrus]: UF/IFAS Gardening Solutions, *Cold-Hardy Citrus*, https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/cold-hardy-citrus/
[^uf_citrus]: UF/IFAS Gardening Solutions, *Citrus*, https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/citrus/
[^uf_hlb]: UF/IFAS Gardening Solutions, *Citrus Greening FAQs*, https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
[^pmc_canker]: *Xanthomonas citri* subsp. *citri* resistance across 'Meiwa', 'Marumi', and 'Nagami' kumquats (PMC11788333), https://pmc.ncbi.nlm.nih.gov/articles/PMC11788333/
[^pmc_scab]: Hyun et al. (PMC8200574), *Elsinoë fawcettii* citrus scab symptom timing, https://pmc.ncbi.nlm.nih.gov/articles/PMC8200574/
[^clemson_pests]: Clemson HGIC 2221 (May 2025), *Citrus Insects & Related Pests*, https://hgic.clemson.edu/factsheet/citrus-insects-related-pests/
[^cct_hlb]: California Citrus Threat, *Huanglongbing Quarantine*, https://californiacitrusthreat.org/pest-disease/huanglongbing-quarantine/
