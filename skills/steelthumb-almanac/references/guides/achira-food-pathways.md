---
type: Guide
title: Choose an achira food-preparation route
description: Separate cooked rhizomes, extracted starch and the evidence needed to complete either method.
status: draft
sources:
- id: agrosavia-verduras
  title: Verduras — Achira / Sagú, pp.87–88 (AGROSAVIA repository PDF)
  resource: https://repository.agrosavia.co/server/api/core/bitstreams/b911066d-f20e-4054-b08a-51e6fabd4979/content
- id: agrosavia-achira-equipment
  title: AGROSAVIA — Lavado, rallado y tamizado para la producción de almidón de achira o sagú
  resource: https://www.agrosavia.co/productos-y-servicios/oferta-tecnol%C3%B3gica/l%C3%ADnea-agr%C3%ADcola/ra%C3%ADces-y-tub%C3%A9rculos/maquinaria-equipos-instrumentos-y-herramientas/655-equipos-para-el-lavado-de-rizoma-rallado-de-rizoma-y-tamizado-de-masa-para-la-producci%C3%B3n-de-almid%C3%B3n-de-achira-o-sag%C3%BA
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: rhizome-use
    kind: descriptive
    statement: The Verduras reference describes boiling or steaming achira rhizomes.
    applicability:
      conditions: Descriptive culinary use, not a complete cooking recipe or validated endpoint.
    evidence:
    - source_id: agrosavia-verduras
      relation: supports
      locator: Printed p.87, La parte comestible
  - id: starch-use
    kind: descriptive
    statement: Achira starch is used for biscuits, breads and noodles.
    applicability:
      conditions: Extracted starch as ingredient, distinct from whole rhizomes.
    evidence:
    - source_id: agrosavia-verduras
      relation: supports
      locator: Printed p.87, La parte comestible
  - id: stages
    kind: descriptive
    statement: AGROSAVIA describes rhizome washing, grating and sieving, followed by starch washing, drying
      and final sifting.
    applicability:
      conditions: Colombian starch-production overview; not a home processing protocol.
    evidence:
    - source_id: agrosavia-achira-equipment
      relation: supports
      locator: Descripción, six numbered subprocesses
  - id: equipment-scope
    kind: descriptive
    statement: The three machines described by AGROSAVIA perform only the first three processing stages.
    applicability:
      conditions: Supplier technology description, not complete processing or safety certification.
    evidence:
    - source_id: agrosavia-achira-equipment
      relation: supports
      locator: Descripción, paragraph after numbered subprocesses
---

# Choose an achira food-preparation route


Use identified food-crop [achira](../crops/achira.md), retaining ecotype and source. The current [field procedure](../procedures/grow-harvest-achira-huila.md) ends with raw harvested rhizomes. Decide the intended food product before selecting a processing method.

## Whole rhizomes or extracted starch

<a id="rhizome-use"></a>
The Verduras reference describes boiling or steaming achira rhizomes.[^agrosavia-verduras]

<a id="starch-use"></a>
Achira starch is used for biscuits, breads and noodles.[^agrosavia-verduras]

These are different starting ingredients. A recipe calling for achira starch does not supply a method for preparing whole rhizomes. No substitution ratio is established here. For the whole-rhizome branch, an executable recipe still needs preparation of the harvested material, piece size, cooking conditions and an observable endpoint. The inspected summary does not provide those details; no cooking time is inferred from another root crop.

## Starch-production sequence

<a id="stages"></a>
AGROSAVIA describes rhizome washing, grating and sieving, followed by starch washing, drying and final sifting.[^agrosavia-achira-equipment]

<a id="equipment-scope"></a>
The three machines described by AGROSAVIA perform only the first three processing stages.[^agrosavia-achira-equipment]

The equipment description helps identify which operation a machine performs. It does not size a household system or establish that the resulting material is ready for storage or consumption. Linked machinery videos and the commercial catalog were not inspected.

| Decision still to resolve | Evidence needed next |
| --- | --- |
| Starting material | A method specifying usable rhizome condition and preparation for the intended product |
| Water and contact surfaces | Food-processing instructions covering water quality, equipment cleaning and contamination control |
| Separating starch | A complete method with water proportions, filtration and settling/decanting decisions |
| Drying and storage | Defined drying endpoint, measurement method, packaging and storage conditions |
| Finished food | A recipe using the resulting ingredient, with cooking conditions and endpoint |

## Review failures and retain outcomes

Editorial research workflow: record material identity, processing stage, elapsed times and observed condition separately. Trace a problem to the affected stage before proposing a correction. White appearance or a settled layer alone is not used here as a food-safety acceptance test. This guide offers no rescue method for questionable material.

The older field manual also discusses starch processing, but its outdoor handling, elapsed-time and storage descriptions have not been established as a complete household method. The food endpoint remains an open research task. [Source inspection](../sources/achira-research.md#food-follow-up) distinguishes inspected descriptions from missing instructions.


[^agrosavia-verduras]: [Verduras — Achira / Sagú, pp.87–88 (AGROSAVIA repository PDF)](https://repository.agrosavia.co/server/api/core/bitstreams/b911066d-f20e-4054-b08a-51e6fabd4979/content).
[^agrosavia-achira-equipment]: [AGROSAVIA — Lavado, rallado y tamizado para la producción de almidón de achira o sagú](https://www.agrosavia.co/productos-y-servicios/oferta-tecnol%C3%B3gica/l%C3%ADnea-agr%C3%ADcola/ra%C3%ADces-y-tub%C3%A9rculos/maquinaria-equipos-instrumentos-y-herramientas/655-equipos-para-el-lavado-de-rizoma-rallado-de-rizoma-y-tamizado-de-masa-para-la-producci%C3%B3n-de-almid%C3%B3n-de-achira-o-sag%C3%BA).
