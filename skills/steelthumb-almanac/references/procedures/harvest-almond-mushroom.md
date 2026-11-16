---
type: Procedure
title: 'Harvest, handle aroma, and safely cook almond mushroom (Agaricus subrufescens)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/almond-mushroom.md
  claims:
    - id: harv-alm-earliness-maturity-stages
      kind: descriptive
      statement: 'First harvest arrives 27.2 to 28.7 days after commercial casing (across 4 flushes over 85 days, or every 2 to 3 weeks in outdoor beds); pick small closed buttons (20 to 70 mm cap diameter) prior to veil break for firm storage and shipping, or allow selected large pins to expand into portabella-sized open caps (60 to 150 mm) for stuffing and grilling.'
      quantity:
        property: commercial_earliness_from_casing
        min: 27.2
        max: 28.7
        unit: day
      evidence:
        - source_id: pmc_subrufescens_agronomy
          relation: supports
        - source_id: cornell_almond_agaricus
          relation: supports
        - source_id: pmc_subrufescens_review
          relation: supports
    - id: harv-alm-moisture-and-macro-profile
      kind: descriptive
      statement: 'Fresh fruiting bodies contain roughly 89 to 91 percent moisture (slightly drier than Agaricus bisporus), supplying abundant carbohydrates and proteins alongside benzaldehyde and benzoic acid responsible for the sweet almond culinary aroma.'
      quantity:
        property: fruiting_body_moisture_content
        min: 89
        max: 91
        unit: percent_fresh_weight
      evidence:
        - source_id: pmc_subrufescens_review
          relation: supports
        - source_id: pmc_subrufescens_biochem
          relation: supports
    - id: harv-alm-agaritine-cooking-reduction
      kind: recommendation
      statement: 'Cook almond mushrooms with dry-fat sautéing, frying, or boiling with broth discarded before eating regularly rather than consuming raw mushrooms or un-discarded soaking teas, because dried A. subrufescens fruiting bodies carry approximately 1.8 mg/g agaritine (matching A. bisporus levels) while oil frying or boiling removes or degrades 50 to 70 percent of agaritine in related cultivated Agaricus species.'
      quantity:
        property: dried_agaritine_concentration
        value: 1.8
        unit: mg/g_dw
      evidence:
        - source_id: pmc_subrufescens_review
          relation: supports
        - source_id: pmc_firenzuoli_abm
          relation: supports
        - source_id: vscht_agaritine_cooking
          relation: qualifies
    - id: harv-alm-extract-and-coagulation-caution
      kind: recommendation
      statement: 'Treat unstandardized commercial extracts cautiously and avoid concentrated Agaricus subrufescens wines or concentrated extracts in patients with hypocoagulable conditions or bleeding risks, as glucan and bioactivity potency varies with harvest maturity, strain, and preparation, and experimental extracts show fibrinolytic activity alongside unresolved clinical endpoints.'
      evidence:
        - source_id: pmc_firenzuoli_abm
          relation: supports
        - source_id: pmc_subrufescens_review
          relation: qualifies
sources:
  - id: pmc_subrufescens_agronomy
    title: 'PMC7235075: Optimization of cultivation techniques improves the agronomic behavior of Agaricus subrufescens'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7235075/'
  - id: cornell_almond_agaricus
    title: 'Cornell Small Farms: The ABCs of Almond Agaricus Mushrooms'
    resource: 'https://smallfarms.cornell.edu/2019/07/the-abcs-of-almond-agaricus-mushrooms/'
  - id: pmc_subrufescens_review
    title: 'PMC3730566: Agaricus subrufescens — A review'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3730566/'
  - id: pmc_subrufescens_biochem
    title: 'PMC9224743: Biochemical Approaches on Commercial Strains of Agaricus subrufescens Growing under Two Environmental Cultivation Conditions'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9224743/'
  - id: pmc_firenzuoli_abm
    title: 'PMC2249742: The Medicinal Mushroom Agaricus blazei Murrill — Review of Literature and Pharmaco-Toxicological Problems'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC2249742/'
  - id: vscht_agaritine_cooking
    title: 'Schulzova et al. (2002): Influence of storage and household processing on the agaritine content of the cultivated Agaricus mushroom'
    resource: 'https://web.vscht.cz/~hajslovj/publications/schuzlova_agaritine_fac_vol19_p853-862.pdf'
  - id: pmc_fresh_preservation
    title: 'PMC8465629: Fresh Mushroom Preservation Techniques'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8465629/'
  - id: psu_preserve
    title: 'Penn State Extension: Preparing and Preserving Mushrooms'
    resource: 'https://extension.psu.edu/preparing-and-preserving-mushrooms'
---

This harvest and preparation procedure applies to **[almond mushroom (*Agaricus subrufescens*)](../crops/almond-mushroom.md)** (cultivated basidiomycete fungi fruiting bodies rather than true plants).

## Purpose

Harvest *A. subrufescens* at optimal closed-veil or grilling maturity while protecting its dense ~89–91% moisture body and volatile benzaldehyde flavor, handle raw clean-trimming carefully, and cook fruiting bodies to minimize phenylhydrazine agaritine exposure.[^pmc_subrufescens_agronomy][^pmc_subrufescens_review][^vscht_agaritine_cooking]

## Prerequisites

- Clean field knives/brushes for dry casing/compost trim removal before cold storage.[^psu_preserve]
- Verified unpolluted substrate history (remember heavy-metal cadmium risk concentrates `~3×` higher in caps than stems—only harvest beds grown on clean straw/manure/peat feedstocks).[^pmc_subrufescens_review]

## Steps

### 1. Match Harvest Stage to Market or Kitchen Goal
- **Commercial / long-keeping buttons (`27.2–28.7 days` from casing):** Harvest daily just before the partial veil tears (`20–70 mm` cap diameter) so young buttons travel well and resist bruising and spore drop; note early flush-1 outdoor fruitings often yield fewer, large single caps followed by smaller subsequent flushes every `2–3 weeks`.<a id="harv-alm-earliness-maturity-stages"></a>[^pmc_subrufescens_agronomy][^cornell_almond_agaricus][^pmc_subrufescens_review]
- **Culminated open caps for culinary stuffing/grilling:** Allow selected sparse pins in outdoor beds to expand up to `60–150 mm` (portobello-style wide caps) when harvesting immediately for the grill or pan, noting that glucan fraction ratios also shift with basidiocarp maturity.[^cornell_almond_agaricus][^pmc_subrufescens_review][^pmc_firenzuoli_abm]

### 2. Preserve Fragrance & Cold-Chain Quality Dry
- **Dry-trim and cool gently:** Brush away casing peat/straw debris rather than rinsing in storage containers; uncoated high-moisture mushrooms (`89–91%` water, slightly firmer and less wet than *A. bisporus*) rapidly lose turgor and darken via respiration and enzymatic browning at room temperature, so hold refrigerated near `4 C` in breathable vented packs or paper bags rather than airtight plastic (note general mushroom storage data comes from *Agaricus* / *Pleurotus* / *Lentinula* preservation benchmarks rather than strain-specific *A. subrufescens* trials).<a id="harv-alm-moisture-and-macro-profile"></a>[^pmc_subrufescens_review][^pmc_fresh_preservation][^psu_preserve]
- **Protect benzaldehyde aroma:** Cook promptly or dehydrate slices thoroughly for shelf-stable storage; *A. subrufescens*'s distinctive sweet marzipan-almond character arises from **benzoic acid** and volatile **benzaldehyde**, which pairs best with gentle sautéing rather than scorching.[^pmc_subrufescens_biochem]

### 3. Cook Before Eating & Exercise Restraint with Raw Teas or Concentrates
- **Thermal reduction of agaritine:** *A. subrufescens* fruiting bodies carry **`~1.8 mg/g` dry weight** phenylhydrazine **agaritine** (comparable to *A. bisporus*).<a id="harv-alm-agaritine-cooking-reduction"></a>[^pmc_subrufescens_review] Drawing conservatively on thermal-processing trials across cultivated *Agaricus* species (`A. hortensis`, `A. bitorquis`, `A. bisporus`), household cooking lowers agaritine substantially: `5 min` oil frying leaves `~34.3%` in solids (`~65.7%` loss), microwaving leaves `~one-third`, and `5 min` boiling leaches `~50%` into cooking broth plus degrades `20–25%` (`~10%` remaining in solids after `60–120 min`).[^vscht_agaritine_cooking] Sauté thoroughly in oil or discard boiling/blanching liquid rather than drinking concentrated raw mushroom soaking waters.[^pmc_subrufescens_review][^pmc_firenzuoli_abm][^vscht_agaritine_cooking]
- **Clinical/supplement caution:** Despite extensive preclinical β-(1→6)-(1→3)-glucan, ergosterol, and blazein antitumor research, clinical human evidence remains preliminary, cold room-temperature soaking (`2 h`) preparations preserve unstable hydrazines, potency differs significantly across harvest maturity and strains, and wine/concentrated extracts showed fibrinolytic activity posing risk to hypocoagulable individuals.<a id="harv-alm-extract-and-coagulation-caution"></a>[^pmc_firenzuoli_abm][^pmc_subrufescens_review]

## Follow-up

After late-season frost kills exposed outdoor garden pins, leave the perennialized compost bed mulched over winter (outdoor mycelium tolerates some freezing and may regenerate when spring/summer warmth returns) or incorporate weathered clean substrate into landscape soil.[^cornell_almond_agaricus]

## Limits

- Do not rely on *A. bisporus* exact shelf-life days (`5–7 days` at `4 C`) as a strict guarantee for *A. subrufescens*, because species-specific cold-chain decay trials across multiple days remain unmeasured in our fetched *A. subrufescens* literature.[^pmc_fresh_preservation][^pmc_subrufescens_review]
- Similarly, agaritine thermal loss kinetics (`vscht_agaritine_cooking`) were quantified directly on *A. hortensis* / *A. bitorquis* / *A. bisporus* rather than *A. subrufescens* side-by-side (`qualifies` link preserved).[^vscht_agaritine_cooking][^pmc_subrufescens_review]

## Footnotes

[^pmc_subrufescens_agronomy]: Pardo-Giménez et al. (2020) — *Optimization of cultivation techniques improves the agronomic behavior of Agaricus subrufescens*, *Scientific Reports* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC7235075/`).
[^cornell_almond_agaricus]: Mary Ellen Kozak, Cornell Small Farms Program — *The ABC's of Almond Agaricus Mushrooms* (`https://smallfarms.cornell.edu/2019/07/the-abcs-of-almond-agaricus-mushrooms/`).
[^pmc_subrufescens_review]: Wisitrassameewong et al. (2012) — *Agaricus subrufescens: A review*, *Saudi Journal of Biological Sciences* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC3730566/`).
[^pmc_subrufescens_biochem]: Almeida et al. (2022) — *Biochemical Approaches on Commercial Strains of Agaricus subrufescens Growing under Two Environmental Cultivation Conditions*, *Foods* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC9224743/`).
[^pmc_firenzuoli_abm]: Firenzuoli, Gori & Lombardo (2008) — *The Medicinal Mushroom Agaricus blazei Murrill: Review of Literature and Pharmaco-Toxicological Problems* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC2249742/`).
[^vscht_agaritine_cooking]: Schulzova et al. (2002) — *Influence of storage and household processing on the agaritine content of the cultivated Agaricus mushroom*, *Food Additives & Contaminants* 19(9):853–862 (`https://web.vscht.cz/~hajslovj/publications/schuzlova_agaritine_fac_vol19_p853-862.pdf`).
[^pmc_fresh_preservation]: PMC8465629 — *Fresh Mushroom Preservation Techniques* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC8465629/`).
[^psu_preserve]: Penn State Extension — *Preparing and Preserving Mushrooms* (`https://extension.psu.edu/preparing-and-preserving-mushrooms`).
