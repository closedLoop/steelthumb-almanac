---
type: Procedure
title: Harvest Marmalade Fruit, Blossoms, and Peel Safely from Bitter Orange
description: Winter marmalade harvest, neroli flower differentiation (methyl anthranilate), drying/storage, peel phototoxicity PPE, and supplement vs. culinary safety for bitter orange.
status: draft
sources:
- id: morton-sour-orange
  title: 'Morton (1987), Sour Orange, Fruits of Warm Climates (Purdue NewCROP)'
  resource: https://hort.purdue.edu/newcrop/morton/sour_orange.html
- id: usda-citrus-id
  title: 'USDA APHIS Citrus ID: Sour Oranges (Citrus aurantium)'
  resource: https://idtools.org/citrus_id/index.cfm?packageID=1179&entityID=8827
- id: ucr-seville
  title: 'UCR Givaudan Citrus Variety Collection: Seville Sour Orange (CRC 3856)'
  resource: https://citrusvariety.ucr.edu/crc3856
- id: rhs-citrus
  title: 'RHS: How to grow citrus'
  resource: https://www.rhs.org.uk/fruit/citrus/grow-your-own
- id: pmc-phytophotodermatitis
  title: 'Phytophotodermatitis from Rutaceae furanocoumarins review (PMC11355232)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11355232/
- id: nccih-bitter-orange
  title: 'NIH NCCIH: Bitter Orange Usefulness and Safety'
  resource: https://www.nccih.nih.gov/health/bitter-orange
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/bitter-orange.md
  claims:
  - id: clip-bitter-orange-for-marmalade-and-peel
    kind: recommendation
    statement: Clip 7–8 cm reddish-orange sour oranges with clean secateurs leaving a short calyx button during winter maturity (January–March at Riverside, or once peel turns bright orange-red before hollow-core drying) for high-pectin marmalade, sour cooking juice, or dried Curaçao peel, and store whole sound fruit in a cool, airy spot.
    quantity:
      property: target ripe fruit diameter at harvest
      min: 7
      max: 8
      unit: cm
    evidence:
    - source_id: morton-sour-orange
      relation: supports
      locator: 7–8 cm reddish-orange fruit, rough thick peel, marmalade pectin, and Curaçao peel
    - source_id: ucr-seville
      relation: supports
      locator: "'Seville' sour orange January–March ripening season"
    - source_id: rhs-citrus
      relation: supports
      locator: Short-stem clipping and cool ventilated postharvest storage
  - id: verify-neroli-blossom-identity
    kind: descriptive
    statement: True bitter orange blossoms used for neroli oil (especially 'Bouquet' / 'Riche Défouille') yield 0.4–1.0% methyl anthranilate—an aromatic ester absent from sweet orange blossoms—and the trees naturally bear 5–12% male staminate flowers, allowing partial blossom thinning/harvest without zeroing fruit set.
    quantity:
      property: methyl anthranilate content in true neroli blossom oil
      min: 0.4
      max: 1
      unit: '%'
    evidence:
    - source_id: usda-citrus-id
      relation: supports
      locator: 0.4–1.0% methyl anthranilate and 5–12% staminate male flower share
    - source_id: morton-sour-orange
      relation: supports
      locator: "'Bouquet' / 'Riche Défouille' neroli blossom cultivation and petitgrain shoots"
  - id: separate-culinary-peel-from-synephrine-extracts-and-protect-skin
    kind: recommendation
    statement: Wear nitrile gloves and wash peel oil or crushed-shoot sap off skin promptly before entering UVA sunlight (320–380 nm) to avoid furanocoumarin phytophotodermatitis, and confine home use to conventional culinary peel/marmalade/flavorings rather than concentrated bitter-orange extracts or dried immature-fruit diet pills containing p-synephrine.
    evidence:
    - source_id: pmc-phytophotodermatitis
      relation: supports
      locator: Citrus furanocoumarin UVA phytophotodermatitis mechanism and prevention
    - source_id: nccih-bitter-orange
      relation: supports
      locator: Culinary food safety vs p-synephrine cardiovascular, interaction, pregnancy/lactation, and adulteration risks
---
This procedure guides harvesting marmalade fruit, peel, and neroli blossoms from [Bitter Orange](../crops/bitter-orange.md) while guarding skin against sun-activated peel dermatitis and avoiding concentrated *p*-synephrine extract hazards.

## 1. Clip Ripe Marmalade Fruit and Peel

<a id="clip-bitter-orange-for-marmalade-and-peel"></a>1. **Inspect ripeness:** Wait for fruits to reach full **7–8 cm** size and shift from green to deep reddish-orange (**January–March** in Riverside-like climates, or classic winter Seville windows), when albedo pectin for marmalade setting and flavedo aromatics peak while avoiding over-dry hollow cores.[^morton-sour-orange][^ucr-seville]
2. **Clip with secateurs:** Wear gloves around interior **2.5–8 cm** branch spines, cut clean above the calyx leaving a **short stem button**, and separate punctured fruit for immediate marmalade simmering or zesting while storing sound unwashed fruit cool and airy.[^rhs-citrus][^morton-sour-orange]
3. **Prepare culinary products:** Because the 10–12 segments contain sour juice and bitter pith rather than sweet dessert flesh, process whole rinsed peel (flavedo plus pectin-rich pith) in marmalade, press sour juice as a lime-like acidulant, or peel flavedo strips for Curaçao-style infusions.[^morton-sour-orange]

## 2. Harvest True Neroli Blossoms and Petitgrain Shoots

<a id="verify-neroli-blossom-identity"></a>- Confirm cultivar/species identity before distilling floral water or neroli oil: true *Citrus × aurantium* blossoms naturally contain **0.4–1.0% methyl anthranilate** (absent in *C. sinensis* sweet orange blossoms), and **5–12%** of flowers are staminate (male-only), making selective morning blossom collection compatible with retaining fruit on bisexual blooms.[^usda-citrus-id]
- Pruned leafy green shoots harvested during February/summer shaping yield petitgrain oil distinct from peel oil; never collect blossoms or leaves sprayed with unapproved pesticides or ornamental nursery drenches.[^morton-sour-orange][^rhs-citrus]

## 3. Protect Skin from Phototoxic Peel Oil and Avoid Concentrated Supplement Use

<a id="separate-culinary-peel-from-synephrine-extracts-and-protect-skin"></a>1. **Prevent UVA phytophotodermatitis:** Wear nitrile gloves when microplaning, expressing fresh peel oil, or bruising shoots, and wash skin thoroughly with soap and water **before outdoor sunlight exposure**—Rutaceae furanocoumarins triggered by **320–380 nm UVA light** cause delayed painful redness, blisters, and dark hyperpigmentation.[^pmc-phytophotodermatitis]
2. **Keep home preparations culinary:** Conventional culinary amounts of bitter orange peel, juice, and marmalade are likely safe in foods, whereas concentrated bitter-orange extract supplements and weight-loss/performance products contain ***p*-synephrine** (an NCAA-banned stimulant with unresolved cardiovascular/hypertension interaction concerns, potential lactation/pregnancy risks, and frequent FDA-documented mislabeling or synthetic amine adulteration).[^nccih-bitter-orange]

---
[^morton-sour-orange]: Morton, J. F. (1987). Sour Orange (*Citrus aurantium*). In *Fruits of Warm Climates* (Purdue NewCROP). https://hort.purdue.edu/newcrop/morton/sour_orange.html
[^usda-citrus-id]: USDA APHIS Citrus ID Tool. Sour Oranges (*Citrus aurantium*). https://idtools.org/citrus_id/index.cfm?packageID=1179&entityID=8827
[^ucr-seville]: University of California Riverside Givaudan Citrus Variety Collection. Seville sour orange (CRC 3856). https://citrusvariety.ucr.edu/crc3856
[^rhs-citrus]: Royal Horticultural Society (RHS). How to grow citrus. https://www.rhs.org.uk/fruit/citrus/grow-your-own
[^pmc-phytophotodermatitis]: Phytophotodermatitis review of Rutaceae furanocoumarins and cutaneous UVA injury (PMC11355232). https://pmc.ncbi.nlm.nih.gov/articles/PMC11355232/
[^nccih-bitter-orange]: NIH National Center for Complementary and Integrative Health (NCCIH). Bitter Orange: Usefulness and Safety. https://www.nccih.nih.gov/health/bitter-orange
