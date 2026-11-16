---
type: Procedure
title: 'Prune Mulberry Safely and Diagnose Popcorn Disease vs. Sap Bleed'
status: draft
sources:
  - id: rhs_mulberry_grow
    title: 'RHS Grow Your Own: Mulberries'
    resource: https://www.rhs.org.uk/fruit/mulberries/grow-your-own
  - id: rhs_bleeding
    title: 'RHS Advice: Bleeding from pruning cuts'
    resource: https://www.rhs.org.uk/pruning/bleeding-from-cuts
  - id: nmsu_wetwood
    title: 'NMSU Extension: Dormant pruning and bacterial wetwood/slime flux'
    resource: https://swyg.nmsu.edu/2005/111905.html
  - id: uaex_popcorn
    title: 'University of Arkansas Extension Plant Health Clinic Newsletter Issue 14: Popcorn Disease'
    resource: https://www.uaex.uada.edu/yard-garden/plant-health-clinic/docs/2011_Plant_Health_Clinic_Newsletters/Plant%20Health%20Clinic%20Newsletter-Issue%2014.pdf
  - id: mofga_mulberry
    title: 'MOFGA: Grow Your Own Mulberries'
    resource: https://www.mofga.org/resources/mulberries/mulberries/
  - id: pmc8057602_ciboria
    title: 'Lv et al. (2021): Ciboria carunculoides and mulberry sclerotial disease (Frontiers in Plant Science)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8057602/
  - id: epmc_pmc12858321_ppd
    title: 'Kim & Lee (2026): Severe Phytophotodermatitis Caused by Mulberry Tree (Europe PMC)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12858321/fullTextXML
  - id: ncsu_morus_rubra
    title: 'NC State Extension Gardener Plant Toolbox: Morus rubra'
    resource: https://plants.ces.ncsu.edu/plants/morus-rubra/
  - id: ncsu_morus_alba
    title: 'NC State Extension Gardener Plant Toolbox: Morus alba'
    resource: https://plants.ces.ncsu.edu/plants/morus-alba/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: prune-mulberry-dormant-timing
      kind: recommendation
      statement: Perform formative and structural mulberry pruning only during full dormancy—autumn to mid-winter (early winter) in temperate maritime climates, or November through February in U.S. extensions—to avoid heavy latex sap bleeding and warm-season wetwood entry.
      evidence:
        - source_id: rhs_mulberry_grow
          relation: supports
          locator: Pruning and training
        - source_id: rhs_bleeding
          relation: supports
          locator: Susceptible genera Morus and autumn-early winter rule
        - source_id: nmsu_wetwood
          relation: supports
          locator: Nov-Feb dormant window
    - id: prune-mulberry-training-heights
      kind: recommendation
      statement: Shape open-ground mulberries with strong non-crossing scaffolds as bushes (clear stem 70 to 90 cm), half-standards (1.2 to 1.5 m), or standards (1.8 to 2.1 m), and shorten fan/espalier lateral shoots to 3 or 4 leaves in late summer once structural wood is dormant-set.
      quantity:
        property: bush clear trunk height
        unit: cm
        min: 70
        max: 90
      evidence:
        - source_id: rhs_mulberry_grow
          relation: supports
          locator: Training bush, half-standard, standard, and espalier
        - source_id: mofga_mulberry
          relation: supports
          locator: Planting and Tending crotch structure
    - id: prune-mulberry-no-wound-paint
      kind: recommendation
      statement: Do not wrap pruning cuts or apply wound paints or sealants, which trap moisture and decay pathogens; if bacterial wetwood, slime flux, or cankers are cut out, disinfect blades with 1:9 bleach (plus oil afterward) or alcohol between cuts.
      evidence:
        - source_id: rhs_bleeding
          relation: supports
          locator: Do not seal bleeding cuts
        - source_id: nmsu_wetwood
          relation: supports
          locator: Shear disinfection 1:9 bleach and no wound sealants
        - source_id: mofga_mulberry
          relation: supports
          locator: Remove and burn cankers
    - id: prune-mulberry-sap-ppe
      kind: recommendation
      statement: Wear impermeable gloves, long sleeves, and eye caution when pruning or clearing broken mulberry branches outdoors, and wash exposed skin promptly with soap and water, because sap psoralens activated by sunlight (UVA 320-400 nm) can produce delayed blistering phytophotodermatitis 24 to 72 hours after contact.
      evidence:
        - source_id: epmc_pmc12858321_ppd
          relation: supports
          locator: Case report, Table 1, and Discussion
        - source_id: ncsu_morus_rubra
          relation: supports
          locator: Contact Dermatitis Yes on sap/juice
        - source_id: ncsu_morus_alba
          relation: qualifies
          locator: Low poison rating on sap/juice
    - id: diagnose-mulberry-popcorn-sanitation
      kind: recommendation
      statement: Distinguish popcorn disease (hardened whitish or greenish enlarged fruit carpels with otherwise clean leaves) from foliar pests or bark wetwood; strip all swollen berries off the canopy and rake up fallen fruit mummies for trash or deep burial/burning—never compost them.
      evidence:
        - source_id: uaex_popcorn
          relation: supports
          locator: Symptoms on fruit only and sanitation control
        - source_id: mofga_mulberry
          relation: supports
          locator: Gather and destroy overwintering mummies
        - source_id: pmc8057602_ciboria
          relation: supports
          locator: Floral infection and swollen drupelet morphology
  relations:
    - predicate: applies_to
      target: /crops/mulberry.md
---

# Prune Mulberry Safely and Diagnose Popcorn Disease vs. Sap Bleed

This procedure applies to [Mulberry](../crops/mulberry.md). Mulberry wood requires timed dormant cuts, sealant-free wound hygiene, personal skin protection against photoreactive latex sap, and vigilant fruit-mummy sanitation.

## 1. Skin protection before any cutting

<a id="prune-mulberry-sap-ppe"></a>Before sawing or shearing branches in sunlight, put on long sleeves and gloves and wash any skin splashes promptly. While NC State's plant toolbox lists *Morus rubra* sap as a contact dermatitis risk and *M. alba* as non-irritant for simple dermatitis (flagging both for low-severity oral toxicity), clinical case and mechanistic evidence confirms *M. alba*, *M. rubra*, and *M. nigra* sap contains furocoumarins/psoralens that react with UVA radiation (320–400 nm), triggering delayed blistering phytophotodermatitis peaking roughly 24–72 hours after outdoor contact[^epmc_pmc12858321_ppd][^ncsu_morus_rubra][^ncsu_morus_alba].

## 2. Bleeding-safe pruning timing and structural training

1. **Dormant timing:** <a id="prune-mulberry-dormant-timing"></a>Cut structural limbs only when trees are completely dormant: UK RHS specifies autumn to mid-winter (early winter) specifically because *Morus* bleeds profusely if cut in late winter or spring[^rhs_mulberry_grow][^rhs_bleeding], while U.S. warm-climate extension guidance aligns on November through February to avoid summer/spring sap pressure and bacterial wetwood entry[^nmsu_wetwood]. Avoid removing thick mature limbs unnecessarily since established mulberries need light maintenance only[^mofga_mulberry].
2. **Formative heights:** <a id="prune-mulberry-training-heights"></a>Train young trees free of tight narrow crotches[^mofga_mulberry]: RHS forms include bushes (70–90 cm clear trunk), half-standards (1.2–1.5 m), and full standards (1.8–2.1 m); for trained wall fans or espaliers, pinch or trim excess non-structural shoots back to 3–4 leaves in late summer[^rhs_mulberry_grow]. Older heavy spreading limbs can be propped with padded Y-supports rather than lopped[^rhs_mulberry_grow].
3. **Never paint cuts; sanitize diseased tools:** <a id="prune-mulberry-no-wound-paint"></a>Should a stray late cut bleed milky sap, leave it bare—bleeding itself rarely harms vigor, whereas binding or coating cuts with wound sealants traps moisture and encourages fungal decay[^rhs_bleeding][^nmsu_wetwood]. When removing bacterial slime flux, wetwood, or stem cankers, disinfect shears between cuts with a 1:9 household bleach solution (then rinse and oil blades against corrosion) or alcohol, and destroy cankered trimmings[^nmsu_wetwood][^mofga_mulberry].

## 3. Diagnostic check: popcorn disease vs. wetwood

<a id="diagnose-mulberry-popcorn-sanitation"></a>Use the fruit-versus-wood check in spring and early summer:
- **Popcorn disease (*Ciboria carunculoides* / *Scleromitrula shiraiana*):** Symptoms appear **strictly on the fruit** while leaves remain healthy[^uaex_popcorn]. Infected individual drupelets turn chlorotic/greenish with reddish-brown tips and swell into hard, white popcorn-like fungal sclerotia instead of darkening normally[^uaex_popcorn][^pmc8057602_ciboria]. *Morus alba* and *M. alba* hybrids suffer most severely compared with *M. rubra* or *M. nigra*[^uaex_popcorn]. **Action:** Strip every swollen berry off branches immediately and collect all dropped mummies under the tree; dispose of them in sealed trash or burn—never add them to compost, because overwintering sclerotia eject spring ascospores onto female blooms[^uaex_popcorn][^mofga_mulberry][^pmc8057602_ciboria].
- **Bacterial wetwood / slime flux:** Foul-smelling liquid seeping from pruning wounds or bark cracks (often exacerbated by warm-season cuts) indicates wetwood fermentation inside heartwood rather than fruit sclerotia[^nmsu_wetwood].

## References

[^rhs_mulberry_grow]: RHS Grow Your Own: Mulberries, https://www.rhs.org.uk/fruit/mulberries/grow-your-own
[^rhs_bleeding]: RHS Advice: Bleeding from pruning cuts, https://www.rhs.org.uk/pruning/bleeding-from-cuts
[^nmsu_wetwood]: NMSU Extension: Dormant pruning and bacterial wetwood/slime flux, https://swyg.nmsu.edu/2005/111905.html
[^uaex_popcorn]: University of Arkansas Extension Plant Health Clinic Newsletter Issue 14: Popcorn Disease, https://www.uaex.uada.edu/yard-garden/plant-health-clinic/docs/2011_Plant_Health_Clinic_Newsletters/Plant%20Health%20Clinic%20Newsletter-Issue%2014.pdf
[^mofga_mulberry]: MOFGA: Grow Your Own Mulberries, https://www.mofga.org/resources/mulberries/mulberries/
[^pmc8057602_ciboria]: Lv et al. (2021), *Frontiers in Plant Science*, https://pmc.ncbi.nlm.nih.gov/articles/PMC8057602/
[^epmc_pmc12858321_ppd]: Kim & Lee (2026), Severe Phytophotodermatitis Caused by Mulberry Tree, Europe PMC Full Text XML, https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12858321/fullTextXML
[^ncsu_morus_rubra]: NC State Extension Gardener Plant Toolbox: *Morus rubra*, https://plants.ces.ncsu.edu/plants/morus-rubra/
[^ncsu_morus_alba]: NC State Extension Gardener Plant Toolbox: *Morus alba*, https://plants.ces.ncsu.edu/plants/morus-alba/
