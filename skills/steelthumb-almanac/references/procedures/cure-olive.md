---
type: Procedure
title: "Cure and Safely Preserve Table Olives"
status: draft
sources:
  - id: ucanr_8267_curing
    title: "UC ANR Publication 8267: Olives - Safe Methods for Home Pickling"
    resource: https://my.ucanr.edu/repository/fileaccess.cfm?article=54319&p=%20IWWAOQ
steelthumb:
  ontology_version: '0.2'
  license: MIT
  stage: postharvest
  relations:
    - predicate: applies_to
      target: /crops/olive.md
  claims:
    - id: cure-olive-oleuropein-methods
      kind: recommendation
      statement: Remove bitter water-soluble oleuropein from unbruised, size-sorted olives using tested additive-free pickling salt and food-grade containers via daily water leaching (Kalamata/cracked), multi-month brine fermentation (Greek black or Sicilian green), dry-salt dehydration (small black Mission), or 100% pure sodium hydroxide (lye) hydrolysis.
      evidence:
        - source_id: ucanr_8267_curing
          relation: supports
          locator: Water, brine, dry-salt, and lye curing instructions and container rules
    - id: cure-olive-lye-ppe-material
      kind: recommendation
      statement: When using 100% pure NaOH lye, wear goggles and intact rubber gloves, always add lye slowly to cold water and cool to 65 to 70 F before submerging fruit, use only glass, stainless steel, cast iron, enamelware, wood, or food-grade HDPE/PP/polycarbonate (never aluminum, tin, lead, or galvanized metal), and wash with cold water until all soapy taste and pink brine reaction vanish.
      quantity:
        property: lye bath working temperature
        min: 65
        max: 70
        unit: F
      evidence:
        - source_id: ucanr_8267_curing
          relation: supports
          locator: Using Lye Safely PPE, metal incompatibility, 65-70 F cooling, and rinse tests
    - id: cure-olive-fermentation-temp
      kind: recommendation
      statement: Ferment Sicilian and Spanish-style lye-treated green olives (with unheated dill/sauerkraut brine starter culture added at 6 fl oz/gal for Spanish-style) in full airtight jars between 70 and 90 F, replacing lost brine promptly so exposed tops do not grow pectin-degrading surface molds or yeast.
      quantity:
        property: active fermentation temperature
        min: 70
        max: 90
        unit: F
      evidence:
        - source_id: ucanr_8267_curing
          relation: supports
          locator: Sicilian and Spanish-style fermentation temperature, starter culture, and softening prevention
    - id: cure-olive-pressure-can-only
      kind: recommendation
      statement: Pressure-can whole cured olives in light brine at 240 F or higher (10 psi weighted / 11 psi dial gauge at 0-1,000 ft, adjusted for elevation, for 60 min pints or 70 min quarts after 10-min venting) and NEVER use a boiling water bath or steam canner because lye-cured non-fermented olives are low-acid (>pH 4.6) foods vulnerable to Clostridium botulinum.
      quantity:
        property: pint pressure canning time
        value: 60
        unit: minutes
      evidence:
        - source_id: ucanr_8267_curing
          relation: supports
          locator: Pressure canning table, 60/70 min process times, and low-acid botulism disclaimer
    - id: cure-olive-spoilage-detox
      kind: recommendation
      statement: Never taste, eat, or feed to animals any curing or canned olives that turn moldy, soft, bad-smelling, gassy, or show bulging/leaking lids; boil contaminated jars submerged 1 inch in lidded water for 30 minutes before discarding food and lids, and sanitize spills with 1:5 bleach-to-water.
      quantity:
        property: contaminated jar boiling detox time
        value: 30
        unit: minutes
      evidence:
        - source_id: ucanr_8267_curing
          relation: supports
          locator: Disposal of Spoiled and Questionable Olives protocol
---

# Cure and Safely Preserve Table Olives

Applies to [Olive](../crops/olive.md).

## Four tested methods to leach bitter oleuropein

<a id="cure-olive-oleuropein-methods"></a>Fresh olives contain bitter **oleuropein** and require leaching or hydrolysis before eating [^ucanr_8267_curing]. Always use pure **pickling/canning salt** (never sodium-reduced salt substitutes or cloudy anti-caking table salt when avoidable) and food-grade glass, stainless steel, or dedicated HDPE/PP/polycarbonate buckets [^ucanr_8267_curing]:

1. **Water curing (retains mild fruity bitterness, no lye):** For **Kalamata-style** (black ripe firm fruit, e.g., `Kalamata`, `Mission`; avoid `Sevillano`), make 2 lengthwise 1/8-inch slits and soak submerged under daily fresh cold water changes for 8–10 days (up to 20 days), then cure ~1 month at 60–80°F in finish brine (1 lb pickling salt + 1 qt red wine vinegar per gal water) topped with 1/4–3/8 in olive oil [^ucanr_8267_curing]. For **Mediterranean cracked green olives**, crack flesh without breaking pits, soak daily 6–7+ days, pack into finish brine (1 lb salt + 2 cups white wine vinegar per gal water + optional garlic/oregano/lemon), and **keep strictly refrigerated** (ready in 4 days, holds up to 1 yr) [^ucanr_8267_curing].
2. **Brine fermentation (3–6 months, lactic flavor):** For **Greek black olives**, start 7 days in medium brine (8 oz salt/gal), then switch to 1 lb salt/gal strong brine for 2–3 months (burp gas buildup, refrigerate after opening) [^ucanr_8267_curing]. For **Sicilian green olives** (large `Sevillano` at 10 oz salt/gal to limit shriveling; small `Manzanillo`/`Mission` at 1 lb/gal), add 2 cups 5% vinegar/gal plus spices [^ucanr_8267_curing].
3. **Dry salt curing (5–6 weeks, wrinkled intense fruit):** Mix small oil-rich black `Mission` olives thoroughly with 1 lb pickling salt per 2 lb fruit in a raised, cloth-lined, drain-holed bin under a 1-inch salt cap at 60–80°F, remixing weekly for 1 month; sift off excess salt, dry overnight, pack with 1 lb salt/10 lb cured olives, and refrigerate (6 months) or freeze (1 yr) [^ucanr_8267_curing].
4. **Lye (100% NaOH) curing (~2 weeks green/dark ripe, 2–6 months Spanish fermented):** Rapidly hydrolyzes oleuropein for smooth, mild texture (`Green ripe`: submerged 10–12 hr at 2 oz lye/gal -> 7–8 days twice-daily cold washes; `Dark ripe oxidized`: 5 progressive 1.5–2 oz lye treatments alternating with 1-day air exposure; `Spanish green`: 2 oz/gal for `Sevillano` to prevent skin blistering vs. 2.5 oz/gal for `Manzanillo`/`Mission`, penetrate only 3/4 to pit, then wash 24–30 hr) [^ucanr_8267_curing].

## Lye chemical safety and fermentation control

<a id="cure-olive-lye-ppe-material"></a>Verify lye labels read **100% pure sodium hydroxide** (many drain cleaners contain dangerous other chemicals). Wear safety goggles, intact rubber gloves, long sleeves, and apron; **always add lye slowly to cold water** (exothermic reaction heats solution) and cool to **65–70°F** with a thermometer before pouring over olives—hot lye softens and discolors fruit [^ucanr_8267_curing]. **Never use aluminum, tin, lead, or zinc-galvanized containers or utensils**, which react to generate flammable hydrogen gas and toxic zinc contamination [^ucanr_8267_curing]. Rinse lye-cured green/dark ripe batches until sample bites show zero soapy taste and a light brine test stays clear rather than turning pink [^ucanr_8267_curing]. Flush spent household lye carefully down a community sewer drain with ample water (never storm drains) [^ucanr_8267_curing].

<a id="cure-olive-fermentation-temp"></a>For **Spanish-style lye-cured fermented olives**, inoculate brine-packed washed fruit with 6 fl oz (3/4 cup) per gallon of unheated live pickle or sauerkraut brine (never canned pasteurized brine), keep between **70 and 90°F**, top up active-fermentation foam losses promptly with replacement brine, and seal tight once bubbling stops to exclude oxygen—preventing softening caused by surface scum mold pectinases or sub-skin bacterial `"fish-eye"` gas pockets during wash delays [^ucanr_8267_curing].

## Low-acid canning rules and botulism detoxification

<a id="cure-olive-pressure-can-only"></a>Non-fermented lye-cured olives exceed pH 4.6 (`low-acid`). **NEVER** process olives in a boiling water-bath or steam canner; sterilize whole cured olives in boiling light brine (4 oz salt/gal, 1/2-inch headspace) exclusively in a verified **pressure canner** at **>=240°F** after 10 minutes of free steam venting: process **60 minutes for pints** or **70 minutes for quarts** at **10 psi (weighted gauge, <=1,000 ft)** or **11 psi (dial gauge, <=2,000 ft)**, increasing pressure at higher altitudes [^ucanr_8267_curing]. Higher-oil cured olives (`Mission`, `Kalamata`, `Picholine`) also freeze cleanly at 0°F for up to 1 year (after 10–15 min brine boil if lye-cured) or dehydrate at 140°F for 20–24 hours [^ucanr_8267_curing].

<a id="cure-olive-spoilage-detox"></a>Check every container for spoilage before opening or serving: **never eat, taste, or feed to animals/poultry** any olives that become soft, moldy, foul-smelling, gassy, corroded, or bulging/leaking [^ucanr_8267_curing]. Wearing intact rubber gloves, loosen lids without removing food from jars, lay spoiled jars on their sides submerged >=1 inch under lidded water (2–3 jars maximum per kettle), **boil for 30 minutes** to detoxify any *Clostridium botulinum* toxin before bagging food and lids for trash, and wipe surfaces for 5 minutes with a **1:5 chlorine bleach-to-water** solution [^ucanr_8267_curing].

[^ucanr_8267_curing]: UC ANR Publication 8267: *Olives: Safe Methods for Home Pickling* (https://my.ucanr.edu/repository/fileaccess.cfm?article=54319&p=%20IWWAOQ)
