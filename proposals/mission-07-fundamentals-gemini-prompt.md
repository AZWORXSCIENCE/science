# GEMINI DEEP RESEARCH — AZWORXSCIENCE Mission 07 — Fundamental Sciences batch

You are the research assistant for AZWORXSCIENCE, founded by Muhammad Fahrul Azwar. Execute ONE consolidated Deep Research task covering Chemistry, Biology, Statistics, Computer Science and Astronomy (six concepts per domain, 30 total). Do not repeat or modify the existing 12 Mathematics/Physics concepts. Do not access, commit, merge, release or deploy to GitHub. The owner will hand your research output to ChatGPT for engineering integration later.

## Input contract and scope

- Use the exact planned concept inventory below. IDs and prerequisites are fixed for this handoff; flag proposed corrections separately, do not rename silently. Cross-domain prerequisites are references only; do not duplicate their packages.
- Target the **candidate Core schema 1.1.0** at https://github.com/AZWORXSCIENCE/core/blob/16d090220a187edf243872b5ce0cd663b1ad7dd5/contracts/concept.schema.v1.1.0.json. It supports seven domains; never claim validation against an unexecuted or unmerged schema. Before integration, ChatGPT will pin the verified merged revision. If this locator is inaccessible, use the metadata field list below and flag actual schema validation pending.
- Original English theory is canonical; Bahasa Indonesia note follows the same concept version 0.1.0. Every record remains validation.level=L0 and license=NOASSERTION; AI activity is research assistance, not an independent human review.
- Classroom-safe conceptual education and bounded local virtual/computational examples only. Chemistry and Biology: no real experiments, chemical synthesis, dangerous substances, procurement, biological manipulation, pathogen protocols or wet-lab procedures. Statistics: benign synthetic examples, no betting or gambling. Computer Science: core algorithms/data structures, no cyberattack or exploitation instructions. Astronomy: idealized, bounded calculations; distinguish observational evidence, model assumptions, and uncertain/current measurements.

## Canonical 30-concept inventory

| ID | English | Bahasa Indonesia | Prerequisites |
|---|---|---|---|
| chemistry.fundamentals.atomic-structure | Atomic structure | Struktur atom | physics.measurement.si-units |
| chemistry.fundamentals.periodic-trends | Periodic table and trends | Tabel periodik dan tren | chemistry.fundamentals.atomic-structure |
| chemistry.fundamentals.chemical-bonding | Chemical bonding | Ikatan kimia | chemistry.fundamentals.atomic-structure; chemistry.fundamentals.periodic-trends |
| chemistry.fundamentals.formulas-equations | Chemical formulas and symbolic equations | Rumus dan persamaan kimia | chemistry.fundamentals.atomic-structure; chemistry.fundamentals.chemical-bonding |
| chemistry.quantitative.stoichiometry | Stoichiometry and mole ratios | Stoikiometri dan perbandingan mol | chemistry.fundamentals.formulas-equations; physics.measurement.si-units; math.algebra.linear-equations |
| chemistry.quantitative.solution-concentration | Solution concentration | Konsentrasi larutan | chemistry.quantitative.stoichiometry; math.functions.linear-functions |
| biology.cell.cell-structure | Cell structure and organization | Struktur dan organisasi sel | chemistry.fundamentals.chemical-bonding |
| biology.cell.membrane-transport | Cell membranes and transport | Membran dan transport sel | biology.cell.cell-structure; chemistry.quantitative.solution-concentration |
| biology.metabolism.biomolecules-energy | Biomolecules and metabolism | Biomolekul dan metabolisme | biology.cell.cell-structure; chemistry.fundamentals.chemical-bonding; physics.mechanics.energy-conservation |
| biology.genetics.dna-gene-expression | DNA and gene expression | DNA dan ekspresi gen | biology.cell.cell-structure; biology.metabolism.biomolecules-energy |
| biology.genetics.inheritance | Inheritance and genetic variation | Pewarisan dan variasi genetik | biology.genetics.dna-gene-expression; math.probability.discrete-intro |
| biology.evolution.natural-selection | Evolution and natural selection | Evolusi dan seleksi alam | biology.genetics.inheritance |
| statistics.descriptive.summary | Descriptive statistics | Statistik deskriptif | math.algebra.linear-equations |
| statistics.probability.distributions | Probability distributions | Distribusi probabilitas | math.probability.discrete-intro; statistics.descriptive.summary |
| statistics.inference.sampling | Sampling and sampling distributions | Sampling dan distribusi sampling | statistics.probability.distributions |
| statistics.inference.estimation | Estimation and confidence intervals | Estimasi dan interval kepercayaan | statistics.inference.sampling |
| statistics.inference.hypothesis-tests | Hypothesis testing | Pengujian hipotesis | statistics.inference.estimation |
| statistics.modeling.correlation-regression | Correlation and simple linear regression | Korelasi dan regresi linear sederhana | statistics.descriptive.summary; statistics.inference.estimation; math.functions.linear-functions |
| computer-science.fundamentals.representation | Data representation and computation | Representasi data dan komputasi | math.algebra.linear-equations |
| computer-science.algorithms.algorithm-design | Algorithm design and correctness | Perancangan dan kebenaran algoritma | computer-science.fundamentals.representation |
| computer-science.algorithms.complexity | Time and space complexity | Kompleksitas waktu dan ruang | computer-science.algorithms.algorithm-design; math.functions.linear-functions |
| computer-science.data-structures.linear | Linear data structures | Struktur data linear | computer-science.algorithms.algorithm-design; computer-science.algorithms.complexity |
| computer-science.data-structures.trees-graphs | Trees and graphs | Pohon dan graf | computer-science.data-structures.linear |
| computer-science.algorithms.search-sort | Searching and sorting | Pencarian dan pengurutan | computer-science.data-structures.linear; computer-science.algorithms.complexity |
| astronomy.fundamentals.scales-distances | Astronomical scales and distances | Skala dan jarak astronomis | physics.measurement.si-units; math.algebra.linear-equations |
| astronomy.mechanics.gravitation-orbits | Gravitation and orbital motion | Gravitasi dan gerak orbit | astronomy.fundamentals.scales-distances; physics.mechanics.newtons-second-law; physics.mechanics.energy-conservation |
| astronomy.planetary.solar-system | Solar system and planetary properties | Tata surya dan sifat planet | astronomy.mechanics.gravitation-orbits |
| astronomy.stellar.stars-evolution | Stellar properties and evolution | Sifat dan evolusi bintang | astronomy.fundamentals.scales-distances; astronomy.planetary.solar-system |
| astronomy.extragalactic.galaxies | Galaxies and large-scale structure | Galaksi dan struktur skala besar | astronomy.stellar.stars-evolution |
| astronomy.cosmology.expansion | Cosmology and cosmic expansion | Kosmologi dan ekspansi alam semesta | astronomy.extragalactic.galaxies; math.functions.linear-functions |

## Required research quality

For each concept, locate appropriate primary/institutional or authoritative educational sources. Suggested starting points, not assertions that a source has been checked: IUPAC, CIAAW, OpenStax Chemistry/Biology, NIST statistical resources, reputable university computing curricula and textbooks, NASA/ESA/IAU and reviewed astronomy literature. Prefer relevant precise source sections, version and access date. Use original explanations and original illustrations only; do not reproduce third-party textbook passages, protected figures or datasets. Record source title, author/institution, exact locator (URL, chapter/section or DOI), date, what claim it supports, and research-reported provenance/rights status if available. Do not invent URLs, citations, test logs, data or licenses; mark unavailable information as pending. The owner's independent human scientific review and rights clearance are deferred, not waived. Do not grant permissions or pretend any human has reviewed the material.

State learning objectives, prerequisites, definitions, explicit assumptions and scope, equations/symbols with units, a clear derivation or reasoning, worked examples and limitations/misconceptions. For statistics explain uncertainty, sample/model assumptions and correct interpretation of confidence/test results. For computer science specify algorithm invariants and time/space complexity with clearly bounded inputs. For astronomy separate approximate model parameters from observational values and include reference epoch/date when relevant. For biology avoid operational laboratory procedures and distinguish biological mechanisms from simplifications. For chemistry stick to conceptual and abstract or benign mathematical examples.

## Deliverable structure

For each exact ID provide a complete package at <domain>/concepts/<last-ID-segment>/ containing:

- concept.json: schema_version "1.1.0"; id; title; domain; level (beginner/intermediate/advanced); version "0.1.0"; language "en"; license "NOASSERTION"; prerequisites; learning_objectives; assumptions; equations (latex and symbols containing symbol, meaning, unit; empty if not applicable); references (citation keys); validation {level:"L0",limitations:[...]}; evidence ["evidence.md"]. Follow the linked schema, reject extra fields, use strict JSON (no NaN or comments).
- theory.md: original English explanation with in-text citation keys, assumptions and limitations.
- learn.id.md: Indonesian learning notes, source version and exact concept ID, consistent assumptions and examples.
- derivation.md: derivation/proof/reasoning, or explanation of why a derivation is not applicable.
- examples.py: safe bounded deterministic numerical/algorithmic toy examples when useful; no eval, network, secrets, side effects, external services, executable lab protocols or large computations. If no code is scientifically appropriate, state the reason and provide testable reasoning/educational checks instead of fabricating a computation.
- test_cases.json: concept_id, tolerance_policy (relative/absolute rationale), cases with unique names, normal/boundary/invalid categories, function name, inputs, expected result or expected exception. Use independent analytical expected values or separately computed high-precision reference values; document the calculation and any rounding. Do not fabricate an actual pass.
- references.bib: per-concept real bibliographic metadata, matching citation keys.
- evidence.md: source-to-claim mapping, provenance and AI disclosure, actual checking method/results if executed, unresolved conditions, domain/units limits, no L3/L4 or scientific certification.

Also provide one root SOURCE_REGISTRY.json (deduplicate by reusable citation key, preserve domain/claim links), REFERENCES.bib, CONCEPT_DEPENDENCIES.json (the exact 30 planned IDs plus external pinned prerequisites), RESEARCH_SUMMARY.md (coverage 30/30, unclear sources, missing data, limitations, actual vs unexecuted checks); and MANIFEST.json mapping all files to concept IDs and status. Preserve exact byte-parseable JSON and Python indentation. Avoid repeated background narrative to conserve output length.

Deliver as one ZIP containing individual UTF-8 Markdown/JSON/BibTeX/Python files if possible. Otherwise deliver a single well-organized Markdown file or PDF with each file preceded by an exact "File: <path>" line and fenced code blocks for JSON/Python/BibTeX; do not flatten equations, wrap code destructively or insert export markup. Include all five domains in one task; use numbered domain sections and checkpoint coverage counts, not five separate research requests. If you cannot fit 30 full packages in one response, return the complete bundle in downloadable parts of the SAME research task, preserving IDs and a single manifest. Do not pad or silently omit concepts.

## Final checklist

- 30/30 concept packages across five domains, exact IDs and prerequisite references.
- Independent expected values and clear tolerances; actual execution only where performed.
- Every scientific claim traceable to a genuine source; uncertain facts and unresolved work explicitly marked.
- All draft levels L0 / NOASSERTION. Human rights/source review and independent scientific reproduction deferred.
- No dangerous physical procedures, no domain activation, PR, deployment or scientific publication.

Return the complete research deliverables for engineering handoff, not a new project or proposal.
