# Mission 07 — Chemistry activation proposal

Status: founder approved the staged draft-only scope in Decision 0003; effective after the required merges. Target repository: [chemistry](https://github.com/AZWORXSCIENCE/chemistry), baseline 36a264f088a2b395f57b4d8abc4ed116228b905d, currently reserved. The baseline remains reserved until the required Core and central merges. No Chemistry integration before the owner provides Gemini material.

## Scope

Proposed first Fundamental Sciences domain: six introductory, bilingual, classroom-oriented concept packages. Use mathematical models and safe virtual examples only. No physical experiments, hazardous substances, practical synthesis, procurement, or procedure instructions. No material from another source reproduced unless authorized. No change to existing Mathematics or Physics content.

| Proposed ID | English topic | Indonesian topic | Prerequisites |
|---|---|---|---|
| chemistry.fundamentals.atomic-structure | Atomic structure | Struktur atom | physics.measurement.si-units |
| chemistry.fundamentals.periodic-trends | Periodic table and trends | Tabel periodik dan tren | chemistry.fundamentals.atomic-structure |
| chemistry.fundamentals.chemical-bonding | Chemical bonding | Ikatan kimia | chemistry.fundamentals.atomic-structure; chemistry.fundamentals.periodic-trends |
| chemistry.fundamentals.formulas-equations | Chemical formulas and symbolic equations | Rumus dan persamaan kimia | chemistry.fundamentals.atomic-structure; chemistry.fundamentals.chemical-bonding |
| chemistry.quantitative.stoichiometry | Stoichiometry and mole ratios | Stoikiometri dan perbandingan mol | chemistry.fundamentals.formulas-equations; physics.measurement.si-units; math.algebra.linear-equations |
| chemistry.quantitative.solution-concentration | Solution concentration | Konsentrasi larutan | chemistry.quantitative.stoichiometry; math.functions.linear-functions |

All six IDs and titles are approved as a planned inventory under the staged decision; no canonical Chemistry records yet. Topics are introductory, original instructional explanations. Numerical exercises use purely symbolic reaction equations and benign abstract inputs, with explicit units, domain checks and limits.

## Acceptance criteria after activation

- Record founder approval and a draft-only staged scope in a central decision. Update registry and blueprint consistently only after approval, keeping the rest reserved.
- Review the Core schema and validator compatibility. Current domain enum and prefix map accept Mathematics and Physics only. Propose a versioned, backward-compatible extension for Chemistry, preserving existing concept IDs and v1 records. Test the legacy fixtures and new Chemistry domain/ID combinations before pinning a reviewed Core revision.
- Research handoff includes original English theory, Indonesian notes tied to version, assumptions, equations, references, examples where useful, normal/boundary/invalid test manifests and provenance. Do not invent sources or results. Prefer institutional/primary sources such as IUPAC Gold Book, CIAAW and OpenStax; source locations and rights assertions must remain clearly distinguished from independent verification.
- All engineering drafts retain L0 / NOASSERTION while scientific human review and work-specific rights review are deferred. Reviewer identity and independent review dates remain unassigned, rather than invented. Preserve source citations and rights/provenance metadata; do not reopen the deferred work without the founder's instruction. No new license grants or public scientific release.
- A single scoped Chemistry PR after Core support and activation, with read-only CI, reproducible tests and exact file verification. Independent human reproduction and review remain separate from engineering checks.
- Other Fundamental Sciences, Advanced Sciences and infrastructure repositories remain reserved. No Mission 08+ work.

## Founder checkpoint

The owner has authorized preparation and has requested that human review and rights checks be deferred. Subsequently the founder explicitly authorized the remaining Chemistry preparation while reserving Deep Research for Gemini. The founder-approved draft-domain scope is recorded in [Decision 0003](../decisions/0003-chemistry-draft-activation.md); required merges and the research handoff remain gates. No reviewer or licenses are claimed. See [post-merge engineering checkpoint](../evidence/mission-05-06-post-merge.md).
