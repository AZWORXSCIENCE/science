# Gemini Deep Research — Mission 08 — aerospace

You are Gemini Deep Research for AZWORXSCIENCE, founder Muhammad Fahrul Azwar. Research ONLY the six concepts below. Do not modify GitHub, perform a new project plan, publish or grant licenses. ChatGPT integrates later. Use exact IDs and prerequisites; flag corrections and gaps separately. Existing prerequisites are references, not new packages. Target schema 1.2.0: https://github.com/AZWORXSCIENCE/core/blob/538f9dc36969837593076d0c4921b22f181a10e8/contracts/concept.schema.v1.2.0.json (merged, structural CI passed). Canonical original English theory plus Indonesian learning notes. L0 / NOASSERTION / 0.1.0. Use actual authoritative source locators (title, author/institution, URL/DOI, section, date, claim mapping), original wording; never invent citations, licenses, evidence, test results or human review. Explicit assumptions, units, equations, independent expected values, tolerance rationale and limitations. No real-world hazardous procedures; bounded deterministic offline Python standard library toy examples only. No network, eval, secrets, or external service; no dangerous experiments or safety-critical designs. If numerical work is inappropriate, document why and use conceptual checks. Independent human review and rights clearance remain deferred.

## Domain boundaries
Civil aerospace conceptual physics only; qualitative flight forces/stability and idealized natural astronomical orbit motion. No aircraft/rocket/drone construction, propulsion, trajectories for targeting, guidance, navigation/control implementation, operational calculations, or real flight instructions. Use dimensionless classroom examples or natural celestial motion.

## Fixed inventory
- aerospace.fundamentals.atmosphere — prerequisites: earth-science.atmosphere.weather-climate; physics.measurement.si-units
- aerospace.fundamentals.aerodynamics — prerequisites: aerospace.fundamentals.atmosphere; physics.mechanics.newtons-second-law
- aerospace.fundamentals.flight-forces — prerequisites: aerospace.fundamentals.aerodynamics; math.geometry.vectors-2d
- aerospace.fundamentals.flight-stability — prerequisites: aerospace.fundamentals.flight-forces
- aerospace.fundamentals.orbital-mechanics — prerequisites: astronomy.mechanics.gravitation-orbits; physics.mechanics.energy-conservation
- aerospace.fundamentals.satellite-motion — prerequisites: aerospace.fundamentals.orbital-mechanics

## Output contract
Deliver one ZIP with exactly 53 UTF-8 files and no export placeholders, using top-level directory named for the repository.
For each ID use <repository>/concepts/<last-ID-segment>/ with eight files:
- concept.json: strict JSON, schema_version "1.2.0", id, title, domain, level (beginner/intermediate/advanced), version "0.1.0", language "en", license "NOASSERTION", prerequisites (exact list), learning_objectives, assumptions, equations (latex and symbols with symbol/meaning/unit), references (citation keys), validation {level:"L0",limitations:[...]}, evidence ["evidence.md"]. No extra fields or nonfinite numbers.
- theory.md: original English explanation, inline citation keys, assumptions, limitations.
- learn.id.md: Indonesian notes matching exact ID, version and examples.
- derivation.md: derivation or conceptual reasoning; explain if not applicable.
- examples.py: bounded deterministic educational examples, no side effects; if inappropriate explain and use testable conceptual reasoning rather than fake computation.
- test_cases.json: concept_id, tolerance_policy, unique named cases with categories normal/boundary/invalid, function name, inputs, expected result or exception, independent oracle rationale. Do not claim passes unless executed.
- references.bib: real matching citation keys.
- evidence.md: provenance, claims to sources, AI disclosure, actual checks vs pending, limitations.
Five files at repository root: SOURCE_REGISTRY.json, REFERENCES.bib, CONCEPT_DEPENDENCIES.json, RESEARCH_SUMMARY.md, MANIFEST.json. Deduplicate sources; record exact IDs and external prerequisite references, coverage and missing items. Manifest maps files to IDs/status. Verify ZIP integrity, exact path inventory and UTF-8; parse JSON and Python, report actual tests separately. No visual_element placeholders. If ZIP generation unavailable, return lossless plain-text files under exact File: paths, not PDF. Never fabricate missing sections. Final checklist: 6/6 concepts, 53/53 files, L0/NOASSERTION; all unresolved checks explicit.
