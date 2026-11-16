---
type: Procedure
title: Harvesting, Off-Tree Ripening, and Safety Screening of Black Sapote (Diospyros nigra)
description: >-
  Identify olive-green color and upward-reflexed calyx sepals to clip full-size black sapote
  fruit safely, soften fruit off-tree to chocolate-pudding texture without drop bruising, and
  exclude toxic unripe fruit and poisonous Diospyros revoluta lookalikes.
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/black-sapote.md
  claims:
    - id: harvest-bsapote-olive-calyx-cues
      kind: recommendation
      statement: >-
        Wait until full-sized black sapotes lose their glossy bright green sheen, turning dull
        muddy olive-green with the four persistent calyx sepals curling/reflexing upward away from
        the fruit shoulder; clip stems with a cutting pole and padded cloth sack rather than
        pulling or allowing drops that burst during softening.
      applicability:
        conditions: >-
          Ebenaceae persimmon-relative harvest cue: no peel-scratch latex check (unlike
          Sapotaceae sapodilla) and no bitter oil-gland skin yellowing (unlike Rutaceae white
          sapote).
      evidence:
        - source_id: edis_black_sapote
          relation: supports
          locator: 'HS1055 p.5-6 (Bright green to olive-green, calyx lifting, pole & cloth sack)'
        - source_id: morton_black_sapote
          relation: supports
          locator: 'Section Harvesting & Ripening (Dull olive-green maturity indicator)'
    - id: harvest-bsapote-offtree-pudding-ripening
      kind: recommendation
      statement: >-
        Hold harvested fruit at ambient room temperature in a single layer—3-14 days per UF/IFAS
        (2-6 days if already olive-green vs ~10 days if picked full-size bright-green per Morton;
        3 days documented in June Sicilian fruit)—until skin turns dark olive-blackish and yields
        softly under thumb pressure with rich dark-brown pudding pulp; refrigerate fully ripe
        fruit only a few days and consume promptly.
      quantity:
        property: ambient off-tree softening time
        min: 3.0
        max: 14.0
        unit: d
      applicability:
        conditions: >-
          UF/IFAS 'Merida'/'Reineke' bears primarily Nov-Jan in Florida (190-440 g fruit, 60-120 kg
          per tree), while Sicilian coastal trees ripen fruit in June. Ripe pulp yields ~191.7 mg
          vitamin C per 100 g plus organic acids and proanthocyanidins.
      evidence:
        - source_id: edis_black_sapote
          relation: supports
          locator: 'HS1055 p.1-6 (3-14 d softening, short ripe refrigeration, 191.7 mg/100 g vit C)'
        - source_id: morton_black_sapote
          relation: qualifies
          locator: 'Section Harvesting & Ripening (2-6 d olive-green vs 10 d bright-green full-size)'
        - source_id: pmc_black_sapote_regeneration
          relation: supports
          locator: 'Sec. 2.1 & Results (Sicily June pick ripened 3 d ambient; peel/pulp/seed acids & proanthocyanidins)'
    - id: harvest-bsapote-caustic-unripe-lookalike-gate
      kind: recommendation
      statement: >-
        Reject and never taste unripe, immature-picked, or firm-bitter black sapotes, which act
        as caustic irritants (historically used as fish poison in the Philippines), discard any
        rubbery under-ripe picks that fail to soften evenly, and never harvest wild Caribbean
        Diospyros revoluta (smaller thicker leaves, square calyx, poisonous fruit and bark).
      evidence:
        - source_id: morton_black_sapote
          relation: supports
          locator: 'Sections Related Species & Toxicity (Unripe fish-poison astringency, blistering bark/leaves, D. revoluta square calyx)'
        - source_id: pmc_black_sapote_metabolites
          relation: qualifies
          locator: 'PMC6918230 (Bioactive coumarin/esculetin chemistry in D. digyna tissues)'
sources:
  - id: edis_black_sapote
    resource: https://journals.flvc.org/edis/en/article/download/116176/114345
  - id: morton_black_sapote
    resource: https://hort.purdue.edu/newcrop/morton/black_sapote.html
  - id: pmc_black_sapote_regeneration
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11545823/
  - id: pmc_black_sapote_metabolites
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6918230/
---

# Harvesting, Off-Tree Ripening, and Safety Screening of Black Sapote (*Diospyros nigra*)

This postharvest procedure applies to [Black Sapote](../crops/black-sapote.md) (*Diospyros nigra*, Ebenaceae) — harvested strictly by calyx reflexing and sheen shift rather than the latex scratch test of [Sapodilla](../crops/sapodilla.md) or warm-yellow coloration of [Canistel](../crops/canistel.md).

## 1. Visual Maturity Check on the Tree

<a id="harvest-bsapote-olive-calyx-cues"></a>
1. **Color transition**: Wait until full-sized fruits (`7–10 cm` wide, `190–440 g` on `'Merida'`/`'Reineke'`) lose their glossy bright-green luster and turn **dull, muddy olive-green**[^edis_black_sapote][^morton_black_sapote].
2. **Upward calyx reflex**: Confirm that the persistent four-lobed calyx (`persimmon cap`) lifts and curls slightly upward away from the stem shoulder[^edis_black_sapote].
3. **Clean clip with catch sack**: Clip stems using a pole pruner outfitted with a soft cloth sack (`never knock down or drop fruit`), because unseen impact bruises turn black and rot internally during ripening[^edis_black_sapote].

## 2. Ambient Ripening, Quality Indicators, and Short Cold Holding

<a id="harvest-bsapote-offtree-pudding-ripening"></a>
1. **Ambient counter softening**: Arrange clipped fruits stem-side down in a single tray at warm room temperature until skin darkens toward deep olive-black and yields evenly to gentle palm pressure[^edis_black_sapote].
   - **Dull olive-green picks**: typically soften in **`2–6 days`** (`3 days` documented in Sicilian June harvests; UF/IFAS broad range **`3–14 days`**)[^edis_black_sapote][^morton_black_sapote][^pmc_black_sapote_regeneration].
   - **Full-size bright-green picks**: require **`~10 days`** (`Morton`) and should only be picked ahead of freeze risk, as immature picks turn rubbery instead of sweet[^edis_black_sapote][^morton_black_sapote].
2. **Short consumption window**: Ripe chocolate-pudding pulp is rich in vitamin C (`~191.7 mg/100 g`), organic acids, and proanthocyanidins (`alongside peel and seed fractions`)[^edis_black_sapote][^pmc_black_sapote_regeneration]; once fully soft, refrigerate for only **a few days** and do not ship[^edis_black_sapote].

## 3. Unripe Causticity and Lookalike Exclusion Gate

<a id="harvest-bsapote-caustic-unripe-lookalike-gate"></a>
1. **Mandatory unripe exclusion**: Never sample or serve firm, green, or partially softened fruit — unripe black sapotes are intensely astringent, bitter, and caustic (used as a fish poison in the Philippines), and crushed bark or foliage raises skin blisters[^morton_black_sapote][^pmc_black_sapote_metabolites].
2. **Taxon verification in wild Caribbean collections**: Confirm oblate fruit has the wavy/cupped 4-lobed calyx and larger thin glossy leaves of *D. nigra*; **never harvest *Diospyros revoluta*** (smaller, thicker leaves and smaller fruit bearing a **square calyx**, historically confused under *D. ebenaster*), whose fruit and bark are poisonous[^morton_black_sapote].

[^edis_black_sapote]: UF/IFAS Extension HS1055, *Black Sapote Growing in the Florida Home Landscape*, https://journals.flvc.org/edis/en/article/download/116176/114345
[^morton_black_sapote]: Morton (1987), *Fruits of Warm Climates*: Black Sapote, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/black_sapote.html
[^pmc_black_sapote_regeneration]: PubMed Central PMC11545823, *Diospyros digyna* Sicily ripening and phytochemical fractions, https://pmc.ncbi.nlm.nih.gov/articles/PMC11545823/
[^pmc_black_sapote_metabolites]: PubMed Central PMC6918230, Leaf metabolites of *Diospyros digyna*, https://pmc.ncbi.nlm.nih.gov/articles/PMC6918230/
