---
type: Guide
title: 'Fenugreek microgreens: Almería LED study'
description: Named lamps, unequal photon flux and cultivation gaps kept separate from
  home-growing recommendations.
status: draft
sources:
- id: elhaddaji-led-2023
  title: El Haddaji et al. (2023) — Effects of Light-Emitting Diodes (LEDs) on Growth,
    Nitrates and Osmoprotectant Content in Microgreens of Aromatic and Medicinal Plants
  resource: https://doi.org/10.3390/horticulturae9040494
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: tray
    kind: descriptive
    statement: El Haddaji and colleagues used 2.5 g fenugreek seed in 40 × 25 cm trays
      filled with rock wool.
    applicability:
      conditions: University of Almería controlled-chamber study during 2018–2019;
        unnamed cultivar and seed lot.
    evidence:
    - source_id: elhaddaji-led-2023
      relation: supports
      locator: Section 2.2, p. 3
  - id: environment
    kind: descriptive
    statement: The chamber was maintained at 25°C and 75–80% relative humidity, with
      16 hours day and 8 hours night.
    applicability:
      conditions: Reported experimental environment, not a demonstrated home-production
        optimum.
    evidence:
    - source_id: elhaddaji-led-2023
      relation: supports
      locator: Section 2.1, p. 3
  - id: lamps
    kind: descriptive
    statement: Table 1 gives mean PPFD values of 150, 141 and 107 µmol m⁻² s⁻¹ for
      T0 Roblan L18 T8, T1 Valoya L18 NS1 and T2 Valoya L18 AP67, respectively.
    applicability:
      conditions: Six measurements at 20 cm from the lamp panel; distinct lamp spectra
        and unequal photon flux, not a color-only comparison.
    evidence:
    - source_id: elhaddaji-led-2023
      relation: supports
      locator: Table 1 and measurement paragraph, p. 3
  - id: solution
    kind: descriptive
    statement: The study reports a nutrient solution at pH 5.8 and EC 2.2 dS m⁻¹.
    applicability:
      conditions: Recipe referred to predecessor reference 19; this is not a complete
        nutrient formulation or irrigation method.
    evidence:
    - source_id: elhaddaji-led-2023
      relation: supports
      locator: Section 2.2, p. 3
  - id: stage
    kind: descriptive
    statement: Plants were collected with zero to one pair of true leaves; fresh-weight
      and length measurements are described at nine days after sowing.
    applicability:
      conditions: Experimental sample stage and measurement timing; not a universal
        harvest date.
    evidence:
    - source_id: elhaddaji-led-2023
      relation: supports
      locator: Sections 2.2 and 2.2.1, p. 3
  - id: growth-result
    kind: descriptive
    statement: Table 2 assigns fenugreek fresh weight and height under T2 to higher,
      distinct lowercase significance groups than under T0 or T1.
    applicability:
      conditions: Reported lamp-treatment association; unresolved sampling/replication
        details prevent a general yield forecast or isolated spectrum effect.
    evidence:
    - source_id: elhaddaji-led-2023
      relation: supports
      locator: Table 2, p. 4, fenugreek columns and lowercase-letter footnote
---

# Fenugreek microgreens: interpreting the Almería lamp comparison

This study helps assess a lighting claim for [fenugreek microgreens](../crops/fenugreek-microgreens.md). It does not replace the [home-tray establishment](../procedures/establish-fenugreek-microgreens.md) or [harvest task](../procedures/harvest-fenugreek-microgreens.md).

## Retain the whole experimental context

<a id="tray"></a>
El Haddaji and colleagues used 2.5 g fenugreek seed in 40 × 25 cm trays filled with rock wool.[^elhaddaji-led-2023]

<a id="environment"></a>
The chamber was maintained at 25°C and 75–80% relative humidity, with 16 hours day and 8 hours night.[^elhaddaji-led-2023]

<a id="lamps"></a>
Table 1 gives mean PPFD values of 150, 141 and 107 µmol m⁻² s⁻¹ for T0 Roblan L18 T8, T1 Valoya L18 NS1 and T2 Valoya L18 AP67, respectively.[^elhaddaji-led-2023]

<a id="solution"></a>
The study reports a nutrient solution at pH 5.8 and EC 2.2 dS m⁻¹.[^elhaddaji-led-2023]

<a id="stage"></a>
Plants were collected with zero to one pair of true leaves; fresh-weight and length measurements are described at nine days after sowing.[^elhaddaji-led-2023]

The article's “continuous” wording describes the lamp spectrum; it does not mean 24-hour illumination. Figure 1 shows distributions across multiple wavelengths, not monochromatic red or blue sources. The measurement distance describes the instrument setup and should not silently become a maintained canopy-to-lamp distance.[^elhaddaji-led-2023]

## Interpret the result without prescribing a lamp color

<a id="growth-result"></a>
Table 2 assigns fenugreek fresh weight and height under T2 to higher, distinct lowercase significance groups than under T0 or T1.[^elhaddaji-led-2023]

The tested packages differed in photon flux as well as spectrum. For an equipment decision, retain lamp identity, spectrum, measured PPFD and photoperiod together. These results do not establish an equivalent setting for an arbitrary red bulb, a wavelength optimum, energy efficiency or an effect attributable solely to color.

The methods describe fresh weight of the first pair of true leaves, while Table 2 labels fresh weight in g/m². The connection to whole-tray edible shoot yield is not explicit. Section 2.2 states six replicates per species; §2.2.6 describes eight replicates in the statistical analysis; nitrate measurements separately have nine repetitions. Resolve biological units, sampling and analysis with the authors before treating a count as independent production replication.[^elhaddaji-led-2023]

## What must be resolved before adaptation

- Material and establishment: named seed/lot, pretreatment, rock-wool dimensions, seed placement and emergence handling.
- Care: actual solution recipe, water quality, delivery volume/frequency, drainage and reset; pH and EC alone do not supply these.
- Lighting: measured crop-plane distribution and maintained geometry, including changes as seedlings grow.
- Harvest: physical cut, shoot sampling and handling. The paper's frozen analytical samples are not a household preservation protocol.

If growth differs, document cultivar, emergence, substrate condition and actual lamp settings before attributing it to color. Use the home-tray procedure's moisture checks for its own substrate route; do not import them as validated rock-wool irrigation. Record actions and later observations separately. There is no measured household outcome here, no nitrate-safety threshold and no sensory preference result. [Source inspection](../sources/fenugreek-almeria-led-research.md).

[^elhaddaji-led-2023]: [El Haddaji et al. (2023), Horticulturae 9(4), 494](https://doi.org/10.3390/horticulturae9040494).
