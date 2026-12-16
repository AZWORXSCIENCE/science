# Mission 07 — Earth Science readiness

Founder authorized preparation of the final Fundamental Sciences repository, while deferring the dedicated Gemini prompt and Deep Research. Earth Science remains reserved; no activation approval, scientific content, dataset, release, or license grant is implied.

## Proposed scope

Six introductory bilingual concept packages, intended as draft educational theory and safe bounded local computational examples. Geology, climate, hydrology and Earth systems. No physical field/laboratory procedures, hazardous activities, operational forecasts or safety-critical engineering.

| Planned concept ID | English | Indonesian | Prerequisites |
|---|---|---|---|
| earth-science.geology.earth-structure | Earth structure and composition | Struktur dan komposisi Bumi | physics.measurement.si-units; astronomy.planetary.solar-system |
| earth-science.geology.minerals-rocks | Minerals and rocks | Mineral dan batuan | earth-science.geology.earth-structure; chemistry.fundamentals.chemical-bonding |
| earth-science.geology.plate-tectonics | Plate tectonics | Tektonik lempeng | earth-science.geology.earth-structure; earth-science.geology.minerals-rocks; physics.mechanics.energy-conservation |
| earth-science.geology.geologic-processes | Geologic processes | Proses geologi | earth-science.geology.minerals-rocks; earth-science.geology.plate-tectonics |
| earth-science.atmosphere.weather-climate | Atmosphere, weather and climate | Atmosfer, cuaca, dan iklim | earth-science.geology.earth-structure; physics.mechanics.energy-conservation; statistics.descriptive.summary |
| earth-science.hydrology.earth-systems | Hydrology and Earth systems | Hidrologi dan sistem Bumi | earth-science.geology.geologic-processes; earth-science.atmosphere.weather-climate; chemistry.quantitative.solution-concentration |

The six IDs and prerequisite edges are proposed for the later owner-run Gemini handoff. Cross-domain prerequisites are references only; the Mathematics/Physics baseline is frozen and Chemistry, Statistics and Astronomy content is still planned. No duplication or silent renaming.

## Integration gates

- [Earth Science inventory](mission-07-earth-science-inventory.json). The existing [30-concept inventory](mission-07-fundamentals-inventory.json) is preserved; the combined planning total is 36 new concepts and 66 prerequisite edges. All 36 IDs and every edge were checked for uniqueness and topological order against the 12 frozen existing concepts; the six Earth Science synthetic metadata fixtures passed structural validation.
- [Core PR #9](https://github.com/AZWORXSCIENCE/core/pull/9) extends the unreleased [schema 1.1.0 candidate](https://github.com/AZWORXSCIENCE/core/blob/1c6efa83f4371135c10834d5437e956d53298b07/contracts/concept.schema.v1.1.0.json) to Earth Science. 51/51 Core tests and 12/12 legacy records passed locally. Pin the verified merged revision before integration.
- Dedicated Gemini prompt deferred on founder instruction. Preserve the five earlier research scopes/prompts; no research started or repeated.
- Explicit founder approval and central activation decision required before content integration.
- Future concept packages use canonical English theory and Indonesian notes (same version 0.1.0), source provenance, appropriate derivations and bounded examples, independent test oracles, and L0 / NOASSERTION. Human scientific and rights reviews deferred, not waived; no certification or license grant.
- Scoped integration PR only after owner supplies the Gemini research handoff and required approvals/merges.

AI-assisted planning and structural checks only, not scientific review.
