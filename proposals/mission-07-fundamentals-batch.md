# Mission 07 — five-domain research preparation

Owner requested a single Gemini Deep Research task for all five Fundamental Sciences domains rather than separate tasks, and requested preparation only. ChatGPT prepared inventory and infrastructure, not external research or curriculum. Six Chemistry scopes are retained; six proposed scopes for each other domain are added. Chemistry staged approval remains in Decision 0003. Biology, Statistics, Computer Science, and Astronomy remain reserved; owner approval of their later draft activation and a central decision are required before integration. Schema compatibility does not change that status.

- [Copy-ready combined Gemini prompt](mission-07-fundamentals-gemini-prompt.md)
- [Machine-readable inventory](mission-07-fundamentals-inventory.json)
- [Core PR #9](https://github.com/AZWORXSCIENCE/core/pull/9), latest compatibility candidate 16d090220a187edf243872b5ce0cd663b1ad7dd5. 48/48 local contract tests and 12/12 existing records passed; check remote CI for the updated head. No migration to original v1.0.0 domain records.
- Frozen external prerequisites: Mathematics 0307a587a34ceb0c84aeb8eee2a0c5c8a19605be, Physics bd667b13729a9453057008b7325aedb71e62f21d.
- 30 planned concept IDs, 51 prerequisite edges. Checked identifiers unique and every prerequisite appears earlier in the proposed topological order or in the twelve verified existing concepts; prefix direction conforms to Core candidate. This is inventory-level validation, not scientific review.

## Scope inventory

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

The owner will run the research outside this session with Gemini. All output stays L0/NOASSERTION pending independent review and rights checks. No new licenses, releases, domain code, or research executed by ChatGPT.
