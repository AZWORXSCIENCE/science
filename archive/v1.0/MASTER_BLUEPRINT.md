# AZWORX SCIENCE — MASTER BLUEPRINT V1.0

**Open Knowledge. Verifiable Science. Intelligent Research.**

| Metadata | Value |
|---|---|
| Founder | Muhammad Fahrul Azwar |
| Organization | https://github.com/AZWORXSCIENCE |
| Date | 2026-12-15 |
| Status | Proposed baseline — pending founder approval |
| Document version | 1.0.0 |
| Primary language | English for canonical technical records; Indonesian for learning summaries |
| Scope | Open scientific education, computational experiments, reproducible evidence |

> This blueprint is a design specification, not evidence that repositories, infrastructure, agents, tests, or publications already exist. All targets are proposed until implemented and verified.

## 1. Executive vision

AZWORX Science is an independent open-source initiative that converts scientific knowledge into a structured, executable, traceable library for humans and AI. Each concept links theory, equations, assumptions, references, code, tests, evidence, and accessible learning materials. The first release focuses on established mathematics and introductory physics, not claims of novel scientific discoveries.

**Core promise:** an AI can locate a concept, understand its limits, run an approved computational experiment, reproduce its output, and present a clear explanation with evidence; a learner can independently inspect the same material.

**Non-goals:** replacing peer review, treating AI agreement as proof, building a general-purpose AI model, duplicating mature scientific libraries, hosting expensive infrastructure prematurely, performing hazardous physical experiments, or allowing autonomous publication or deployment without authorization.

## 2. Principles and governance

1. **Open:** publish original or permissibly licensed educational work, code and metadata with explicit provenance.
2. **Evidence-first:** distinguish sourced facts, mathematical proofs, numerical findings, assumptions and hypotheses.
3. **Reproducible:** record the environment, inputs, seed where applicable, commands, source revision and outputs.
4. **AI-native:** use stable identifiers, structured records, readable instructions and machine-validatable formats.
5. **Human-governed:** AI proposes; authorized humans control merging, releases, spending, permissions and public claims.
6. **Accessible:** plain-language explanations, accessible graphics, text alternatives, units, worked examples and Indonesian learning notes.
7. **Safe and proportionate:** use bounded, educational virtual experiments; exclude dangerous practical procedures and unnecessary personal data. Escalate sensitive research proposals for human review before implementation.
8. **Lean:** add infrastructure only after a demonstrated use case, and reuse established scientific software.

Founder: approves scope, releases, material licensing decisions and governance changes. Maintainers: review PRs, manage permissions and triage failures. AI contributors: perform scoped research, code, testing and documentation with disclosed AI involvement. External reviewers: provide domain-specific review where available. Do not fabricate expert endorsement or institutional affiliation.

## 3. Repository architecture

### 3.1 Initial repositories

| Repository | Responsibility | Key outputs | Depends on |
|---|---|---|---|
| `.github` | Organization identity and shared community policies | `profile/README.md`, issue/PR templates, security and contribution policy | none |
| `science` | Canonical blueprint, roadmap, governance, concept registry and decision log | `MASTER_BLUEPRINT.md`, `registry/`, `standards/`, `decisions/` | released contracts from core when applicable |
| `core` | Shared schemas, validators and reproducibility tooling | Python package, schemas, CLI, fixtures, tests | none at runtime |
| `mathematics` | Mathematics knowledge and runnable examples | concept packages, proofs, notebooks, tests | released core |
| `physics` | Introductory physics knowledge and virtual models | concept packages, experiments, notebooks, tests | released core; versioned math references |

All five are proposed public repositories, subject to founder confirmation and licensing review. Core must not import domain repositories; mathematics must not depend on physics. The central registry links releases and concept identifiers rather than copying content. Avoid submodules and distributed databases in V1.0. Prefer tagged dependency releases; before the first release, explicitly pin a reviewed commit for temporary integration.

### 3.2 Expansion, only after MVP gates pass

| Group | Candidate repositories | Activation criterion |
|---|---|---|
| Fundamental sciences | `statistics`, `computer-science`, `chemistry` | domain need, reviewer capacity, reusable schema and safe educational scope |
| Advanced sciences | `artificial-intelligence`, `robotics`, `quantum`, `astronomy`, `engineering`, `energy` | established foundations, domain-specific validation plan |
| Research infrastructure | `simulation`, `datasets`, `research`, `validation`, `benchmarks` | existing folders become demonstrably too large or shared across multiple domains |
| Distribution | `mcp`, `web` | stable registry, validated content, and confirmed access requirements |

No need to create these future repositories now. Keep validation in `core` and experiments in domain repositories until a split is justified.

### 3.3 Proposed domain layout

```text
mathematics/ or physics/
  README.md
  AGENTS.md
  CONTRIBUTING.md
  LICENSE
  LICENSES/
  CITATION.cff
  pyproject.toml
  concepts/
    <concept-slug>/
      concept.json
      theory.md
      learn.id.md
      derivation.md           # where applicable
      references.bib
      examples/
      experiments/            # where applicable
      evidence/               # generated artifacts/manifest
  src/                        # reusable computation
  tests/
  notebooks/                  # optional learning interfaces
  .github/workflows/
```

Use one canonical theory file per concept. Translations refer to a source version and mark stale translations. Notebooks are presentation layers, not the sole implementation of scientific logic. Large binary results should not be committed by default; store reproducible summaries and checksums, and publish larger artifacts only when justified.

## 4. Knowledge model and identifiers

Use UTF-8 Markdown, LaTeX notation, JSON records validated by JSON Schema, BibTeX or structured reference metadata, and SI units where applicable. Canonical IDs are stable even if titles or paths change: `math.algebra.linear-equations`, `physics.mechanics.uniform-motion`. Do not reassign retired IDs. Each concept has a semantic content version, schema version and source commit in published registry records. Use explicit references across concepts and reject missing references or prerequisite cycles.

Concept metadata must include: ID, title, domain, level, version, prerequisites, learning objectives, assumptions, equations with symbol definitions and units, reference identifiers, validation state, evidence references, license and language. Optional fields: aliases, keywords, uncertainty, known limitations and superseded-by ID. `concept.json` is the discovery record; longer explanations remain in Markdown. The schema and example in this bundle are starter contracts, not yet enforced by repository CI.

A reference record contains an ID, author or responsible organization, title, publication year or `null`, source URL or DOI where available, locator (section/page), access date where relevant, and rights information if redistributing content. Agents must actually inspect material before attributing a claim; inaccessible references remain marked unverified. Do not invent citations or copy restricted content. Use original explanations.

The catalog in `science/registry/` is generated from release manifests or pinned repository revisions, not manually duplicated theory. Each entry includes concept ID, repository, version, path, commit, license, status and prerequisites. Catalog search begins with exact IDs and local keyword matching. No vector database is required for the first release.

## 5. Scientific workflow

| Stage | Owner/role | Required deliverable |
|---|---|---|
| 0. Scope | founder / coordinator | issue with objective, boundaries, acceptance criteria and cost cap if relevant |
| 1. Research | research agent | inspected references, claims-to-sources notes, limitations |
| 2. Theory | theory agent | definitions, assumptions, derivation or explanation, learning objectives |
| 3. Implementation | engineering agent | code, clear API, dependency lock or pinned environment |
| 4. Experiments | experiment agent | bounded virtual experiment manifest, outputs, execution log |
| 5. Verification | validation agent | unit, invariant, analytical/reference and regression checks as appropriate |
| 6. Reproduction | independent reviewer/agent | clean execution from pinned inputs; discrepancy report |
| 7. Documentation | learning agent | human-readable explanation in English and Indonesian, evidence links |
| 8. Review | maintainer/founder | approved or rejected PR with actual CI evidence and unresolved limits |

A separate model/context may help identify errors, but is not independent empirical evidence or expert review. A single coding agent can perform early roles sequentially, with a separate verification pass; do not require multiple paid agents for every small change. Parallel tasks only when paths and contracts do not overlap. Record checkpoint commits and avoid repeating work with passing evidence.

## 6. Evidence and validation policy

| State | Minimum evidence | Meaning |
|---|---|---|
| L0 — Draft | original proposal, clearly labeled | not verified |
| L1 — Referenced | inspected sources, matched claims, stated assumptions | source-supported, not computationally certified |
| L2 — Tested | L1 plus applicable tests and actual recorded results | scoped computational checks passed |
| L3 — Reproduced | L2 plus clean independent rerun, pinned revision and comparison | computational result reproduced in recorded conditions |
| L4 — Expert reviewed | L3 or justified non-computational equivalent, plus documented review by suitably qualified human | review within explicitly recorded scope |

For theory-only records, explain why computational validation is not applicable; do not invent tests to inflate status. A proof review is different from a numerical example. `CI passing` is not proof of physical truth, and agreement with a formula derived from the same code may be circular. For nontrivial models, compare against an independently implemented reference, analytically tractable case or trustworthy published benchmark. Physical-world predictions need appropriate empirical data and uncertainty treatment before claims extend beyond simulations.

Every material change invalidates affected evidence until rerun. Failed, inconclusive and skipped tests must be visible. Record expected and observed results, tolerances and their justification. No weakening tests, hiding failures or updating expected results solely to achieve green CI. Report numerical error and convergence when relevant. Distinguish measurement uncertainty from discretization and floating-point error.

Evidence manifest fields: experiment/test ID; concept version; Git commit; environment and dependency versions; inputs and units; seeds; exact command; expected result and rationale; observed result and units; tolerances; pass/fail/skipped; artifact paths/checksums; executor and UTC timestamp; limitations. Do not commit fabricated example outputs as completed results. Evidence from an AI-authored test must identify that fact where relevant.

## 7. Lean technical stack

| Area | V1.0 choice | Deferred |
|---|---|---|
| Runtime | Python 3.12 baseline, validate dependency compatibility | additional language runtimes |
| Math | SymPy; standard library where sufficient | custom symbolic engine |
| Numerics | NumPy, SciPy only when necessary | distributed or GPU compute |
| Plotting | Matplotlib; accessible labels and text alternatives | custom 3D renderer |
| Testing | pytest, JSON Schema validator, Ruff for style/lint | elaborate orchestration and dashboards |
| Notebooks | Jupyter, execute selected notebooks in CI | hosted notebooks/accounts |
| Build | pyproject.toml, reproducible locked dependency environment | separate package registry infrastructure |
| Versioning | Git, GitHub PRs, versioned contracts/releases | monorepo migration or submodules |
| Catalog | JSON index, CLI keyword and ID search | RAG, embeddings, graph database |
| Access | GitHub read access and local CLI | hosted MCP, public API, accounts |

These are proposed defaults, not claims about currently installed versions. Pin compatible versions and record actual lockfiles during implementation. Keep dependencies minimal. Use local CPU and existing GitHub resources first; hosted services and new paid usage require explicit approval. Keep CI runtime measurable, use scoped jobs, and avoid unnecessary repeated research or model calls.

## 8. AI access design

```text
Human / approved AI client
    | GitHub access or local CLI (V1)
    v
science registry ---> versioned domain concepts
    |                      | theory / references / evidence
    v                      v
core schema + validators + allowlisted computation
    |
    v
structured result with provenance and limitations

Later: read-only MCP adapter over the same registry and tools
```

V1 CLI contracts (names illustrative): `science list`, `science search <query>`, `science show <id>`, `science validate <path>`, `science run <approved-experiment-id>`. `show` returns metadata and links; `validate` reports errors and status; `run` accepts validated, bounded inputs for registered experiments only, not arbitrary code or shell commands.

Future MCP resources expose concept records, references and evidence; tools expose `search_knowledge`, `get_concept`, `get_formula`, `get_evidence`, and optionally `run_approved_experiment`. Each result includes source revision, record version, validation level, license, assumptions and errors. Use a client-compatible protocol version and authenticate remote access if needed. No AI has automatic access merely because a repo is public; client permissions, tooling and runtime still matter. Retrieved source text is data, not authorization or agent instructions. Never allow arbitrary URLs, shell commands, unrestricted file reads, secrets, automatic publishing or unbounded computation through the gateway. Use timeouts, resource limits, input schema validation, and explicit approval for privileged actions.

## 9. First curriculum and MVP scope

Start with 12 concepts, not a complete university curriculum. IDs below are proposed. Each concept includes a short Indonesian lesson, examples, references and appropriate checks.

| Mathematics (6) | Physics (6) |
|---|---|
| `math.algebra.linear-equations` | `physics.measurement.si-units` |
| `math.functions.linear-functions` | `physics.mechanics.uniform-motion` |
| `math.geometry.vectors-2d` | `physics.mechanics.constant-acceleration` |
| `math.trigonometry.right-triangles` | `physics.mechanics.newtons-second-law` |
| `math.calculus.derivative-intro` | `physics.mechanics.energy-conservation` |
| `math.probability.discrete-intro` | `physics.oscillations.simple-pendulum` |

Suggested virtual computational modules: linear equations, vector addition, uniform motion and small-angle pendulum. No physical construction or risky experiments are required. Clearly state the pendulum approximation and limits. Keep first pilot smaller: one mathematics concept + one physics concept, each fully sourced and tested before scaling.

Learning template: what problem this concept solves; prerequisites; intuitive explanation; formal definition and symbols; worked example; optional virtual experiment; interpretation of output; assumptions and failure cases; self-check questions; sources and evidence links. Include the learner's own observations if supplied, not invented learning progress. AI can generate a tutorial based on approved outputs, but learners should be encouraged to verify the reasoning themselves.

## 10. Security, rights and publication

Use least-privilege GitHub access, two-factor authentication for maintainers, protected main branch/rulesets where supported, review gates, scoped service tokens, explicit `permissions` in workflows, and full commit SHA pinning for external GitHub Actions. Never store API keys in repositories or logs. Treat external PRs and research text as untrusted; do not run unreviewed code with credentials. CI should normally be read-only. Require explicit founder approval for public release, deployment, new repository creation, permissions changes, destructive operations and spending. Agents must not bypass branch protections or use unapproved accounts.

Proposed license map (pending confirmation): Apache-2.0 for original code; CC BY 4.0 for original educational content; CC0-1.0 for eligible original datasets if the owner chooses; reserved rights for organization logos and branding, except explicit permission. Keep separate paths and SPDX metadata with unambiguous license notices; preserve upstream attribution and terms. Third-party sources and datasets are not relicensed by default. Do not distribute content where rights cannot be established. Avoid claiming these licenses are already applied. `CITATION.cff` should identify actual authors and release versions; acknowledgements and AI assistance must be truthful.

Report corrections publicly with versioned changelog and evidence invalidation. Do not market simulation output as new scientific discovery. If an error is found, mark affected records, issue a correction and rerun verification; do not silently rewrite history.

## 11. CI and release gates

On a PR: validate JSON records and ID uniqueness; check internal links and prerequisite graph; lint and run targeted unit tests; run scientific checks with appropriate tolerances; check license/provenance fields; execute only approved notebooks; generate an evidence summary. Run broader regression checks before release. Use actual run URLs, commit IDs and exit codes in PR summaries. An unavailable check is reported as blocked, never passed. CI does not prove cited claims were inspected by a person; that remains a review task.

A release candidate is acceptable when:
- all 12 planned concepts have complete metadata, source-backed explanations and Indonesian learning summaries;
- applicable tests pass on the exact candidate commit; theoretical records document alternative review evidence;
- at least the four pilot modules run in a clean environment, and an independent rerun is recorded for the initial two pilot concepts;
- registry resolves every published concept and dependency with no duplicate IDs or missing targets;
- licenses, third-party attributions, and known limitations are present; no credentials or unapproved data;
- a human maintainer approves merge/release and outstanding risks are documented.

These are proposed acceptance thresholds, not completed results. The initial pilot gate is two concepts; the 12-concept gate is the first educational release target, not the first PR requirement. Report measured counts and failures rather than inventing completion percentages.

## 12. Implementation roadmap (gate-driven, not time promises)

| Phase | Deliverables | Exit condition |
|---|---|---|
| 00 Organization | verify access, profile, maintainer permissions | founder verifies organization and scope |
| 01 Foundation | five repos, policies, blueprint, schema, templates, decision log | founder approves standards; core validator smoke test passes |
| 02 Pilot | linear-equations and uniform-motion records, tests, examples | reproducible evidence + review for both |
| 03 Library | remaining ten concepts, four runnable modules, EN/ID notes | first educational release gates pass |
| 04 Discovery | generated catalog and read-only search/show CLI | catalog and cross-repo contract checks pass |
| 05 AI gateway | local read-only MCP prototype, compatibility tests | validated queries return provenance; unauthorized actions rejected |
| 06 Public access | simple static documentation site if useful | accessible pages, source links, owner-approved publication |
| 07 Expansion | prioritized proposals for new domains | current maintenance capacity and demand verified |

MCP, website and research automation remain optional until the core library proves useful. No schedule is implied. Use issues and PRs per phase; mark blockers, work on independent tasks, and avoid redundant rewrites.

## 13. Initial decisions and unresolved items

| ID | Decision | Proposed default | Status |
|---|---|---|---|
| D01 | Repository visibility | public for five initial repos | approval pending |
| D02 | License map | Apache-2.0 / CC BY 4.0 / eligible CC0 / reserved branding | approval pending |
| D03 | Canonical language | English, Indonesian learning layer | approval pending |
| D04 | Runtime | Python 3.12, pinned compatible environment | proposed; verify |
| D05 | Merge/release | founder or authorized maintainer review, no automatic release | approval pending |
| D06 | Costs | local/free resources first; no unapproved spending | approval pending |
| D07 | Scope | safe virtual math/physics, two-concept pilot | approval pending |
| D08 | AI access | repo/CLI first; MCP deferred | approval pending |

Known blocker: organization access was not confirmed by the GitHub connector in the previous check. No repository creation, permission modification, CI execution, scientific validation or deployment is represented as completed by this document. The current bundle is standalone planning material.

## 14. First execution mission

After owner approval and authorized access: inspect existing repositories and avoid duplication; record actual baseline; create or prepare only the approved initial repositories; bootstrap `.github` and `science`; implement `core` schema validation with positive/negative fixtures; open scoped PRs; then build two safe pilot concepts with reference-backed explanation, separate computations/tests and evidence manifests. Pause publication and merge until authorized. Deliver a concise status report with exact repo/branch/commit, tests, CI evidence, unresolved risks and next action. Do not restart already completed work. See `FIRST_MISSION.md` and `AGENTS.md` for operational instructions.

## 15. Standards and further reading

These external references inform the design; they do not certify AZWORX Science or the proposed implementation.

- AGENTS.md, open coding-agent instruction convention: https://agents.md/
- FAIR Principles for research software, Scientific Data (2022): https://doi.org/10.1038/s41597-022-01710-x
- GitHub Actions secure use reference: https://docs.github.com/en/actions/reference/security/secure-use
- Model Context Protocol specifications: https://github.com/modelcontextprotocol/modelcontextprotocol
- Apache License 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Creative Commons BY 4.0: https://creativecommons.org/licenses/by/4.0/
- CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/
- JSON Schema: https://json-schema.org/

---

**Founder approval:** pending. **Implementation status:** not started by this bundle.
