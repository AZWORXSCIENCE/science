# AZWORX SCIENCE — Master Blueprint V2.1

**Open Knowledge. Verifiable Science. Intelligent Research.**

Status: founder-approved Governance V2.1 ([decision 0002](decisions/0002-governance-v2.1.md)). Scientific review and release decisions remain separate. Founder: Muhammad Fahrul Azwar. Organization: https://github.com/AZWORXSCIENCE.

## Revision policy
V2 is a controlled architecture amendment to the complete [V1.0 blueprint](archive/v1.0/MASTER_BLUEPRINT.md). V1 scientific, evidence, security, licensing and reproducibility requirements remain applicable except where explicitly superseded here. The previous bundle is preserved unchanged under archive/v1.0. V2 supersedes the V1 assumption that only five repositories exist and its initial repository expansion table. All 30 are provisioned; provisioning is not activation. Decisions 0003 and 0004 approve the six Fundamental Sciences repositories for draft-only activation after the required Core and central merges. Decision 0006 subsequently approves eight Advanced Sciences draft-active repositories; the other 11 remain reserved.

## Catalog
| Repository | Group | Responsibility | Status |
|---|---|---|---|
| [.github](https://github.com/AZWORXSCIENCE/.github) | Foundation | Organization profile, shared policies and PR templates | foundation |
| [science](https://github.com/AZWORXSCIENCE/science) | Foundation | Canonical governance, catalog, decisions and standards | foundation |
| [core](https://github.com/AZWORXSCIENCE/core) | Foundation | Shared concept schemas, validators and reproducibility utilities | foundation |
| [mathematics](https://github.com/AZWORXSCIENCE/mathematics) | Foundation | Mathematical theory, proofs and executable examples | foundation |
| [physics](https://github.com/AZWORXSCIENCE/physics) | Foundation | Physical science theory and safe virtual models | foundation |
| [chemistry](https://github.com/AZWORXSCIENCE/chemistry) | Fundamental Sciences | Conceptual chemistry, properties and safe virtual models | draft-active |
| [biology](https://github.com/AZWORXSCIENCE/biology) | Fundamental Sciences | Biological concepts and educational public datasets | draft-active |
| [statistics](https://github.com/AZWORXSCIENCE/statistics) | Fundamental Sciences | Probability, descriptive statistics and inference | draft-active |
| [computer-science](https://github.com/AZWORXSCIENCE/computer-science) | Fundamental Sciences | Algorithms, data structures and computational theory | draft-active |
| [astronomy](https://github.com/AZWORXSCIENCE/astronomy) | Fundamental Sciences | Observational astronomy and astrophysical concepts | draft-active |
| [earth-science](https://github.com/AZWORXSCIENCE/earth-science) | Fundamental Sciences | Geology, climate and Earth systems | draft-active |
| [artificial-intelligence](https://github.com/AZWORXSCIENCE/artificial-intelligence) | Applied & Advanced Sciences | Machine learning, educational models and evaluation | draft-active |
| [robotics](https://github.com/AZWORXSCIENCE/robotics) | Applied & Advanced Sciences | Virtual robotics, kinematics and control concepts | draft-active |
| [quantum](https://github.com/AZWORXSCIENCE/quantum) | Applied & Advanced Sciences | Quantum theory and educational computing | draft-active |
| [engineering](https://github.com/AZWORXSCIENCE/engineering) | Applied & Advanced Sciences | General engineering principles and modeling | draft-active |
| [energy](https://github.com/AZWORXSCIENCE/energy) | Applied & Advanced Sciences | Energy systems, efficiency and sustainability | draft-active |
| [materials-science](https://github.com/AZWORXSCIENCE/materials-science) | Applied & Advanced Sciences | Material properties and conceptual models | draft-active |
| [neuroscience](https://github.com/AZWORXSCIENCE/neuroscience) | Applied & Advanced Sciences | Neuroscience education and safe computational models | draft-active |
| [aerospace](https://github.com/AZWORXSCIENCE/aerospace) | Applied & Advanced Sciences | Civil aerospace education and astronomy-related models | draft-active |
| [simulation](https://github.com/AZWORXSCIENCE/simulation) | Research & Infrastructure | Shared bounded simulation interfaces | reserved |
| [datasets](https://github.com/AZWORXSCIENCE/datasets) | Research & Infrastructure | Licensed dataset manifests and provenance | reserved |
| [research](https://github.com/AZWORXSCIENCE/research) | Research & Infrastructure | Reproducible research records | reserved |
| [validation](https://github.com/AZWORXSCIENCE/validation) | Research & Infrastructure | Cross-domain validation protocols | reserved |
| [benchmarks](https://github.com/AZWORXSCIENCE/benchmarks) | Research & Infrastructure | Versioned benchmark cases and tolerances | reserved |
| [knowledge-graph](https://github.com/AZWORXSCIENCE/knowledge-graph) | Research & Infrastructure | Concept identifiers, prerequisites and discovery | reserved |
| [agents](https://github.com/AZWORXSCIENCE/agents) | Research & Infrastructure | Scoped AI-assisted research workflows | reserved |
| [mcp](https://github.com/AZWORXSCIENCE/mcp) | Research & Infrastructure | Read-only knowledge gateway and bounded computations | reserved |
| [api](https://github.com/AZWORXSCIENCE/api) | Research & Infrastructure | Versioned scientific interfaces | reserved |
| [web](https://github.com/AZWORXSCIENCE/web) | Research & Infrastructure | Accessible public learning platform | reserved |
| [visualization](https://github.com/AZWORXSCIENCE/visualization) | Research & Infrastructure | Reusable scientific graphics and accessibility | reserved |

## Architecture and interfaces
Science owns canonical standards, decisions and registry; core owns shared schemas, validators and reproducibility utilities without importing domain libraries. Domain libraries own scientific content and tests; use stable identifiers and pinned reviewed releases/commits of core. Mathematics is independent of physics; physics can reference versioned math concepts. Registry records point to content, not copies of it. Avoid dependency cycles. Research infrastructure is extracted only when multiple actual use cases justify it. Graph, MCP, API and web read reviewed, versioned knowledge; agents propose changes, not unrestricted writes. No external or paid service without approval. No real-world hazardous experiments; use safe educational computational examples.

## Mission sequence and gates
| Mission | Deliverable | Exit evidence |
|---|---|---|
| 00 | Repository creation | All 30 found, public, default main; reported by GitHub search |
| 01 | Identity and metadata | Reviewed organization profile and repository README; descriptions/topics applied and read back |
| 02 | V2.1 governance | Founder-approved blueprint, decision log and standards |
| 03 | Standardization | Five foundation PRs first; then reserved repo scope/instructions; verify remote files and approvals |
| 04 | Core | Versioned schema, executable validator, fixtures, CI and documented results |
| 05 | Math and physics | Twelve concept packages with original bilingual explanations, source locators, evidence and tests |
| 06 | Validation | Independent reproduction with documented commit/environment and limitations |
| 07 | Fundamental domains | Activate after MVP gate and domain review plan |
| 08 | Advanced domains | Prerequisites and safe scope reviewed |
| 09 | Research and simulation | Extraction justified by verified reuse |
| 10 | Agents and graph | Bounded tool permissions and graph integrity |
| 11 | MCP and API | Read-only pilot, contract tests and security review |
| 12 | Web | Accessible reviewed learning materials, explicit release approval |

## MVP concept inventory
Mathematics: linear equations, linear functions, 2D vectors, trigonometry, derivatives, probability. Physics: SI units, uniform motion, acceleration, Newton's laws, energy conservation, pendulum oscillation. The [Core schema 1.0.0](https://github.com/AZWORXSCIENCE/core/blob/46b19bfead19ddebf3462302915ae448273e2425/contracts/concept.schema.json) is available for structural checks. Each topic includes theory, explicit assumptions, references, appropriate derivations/tests, reproducibility records and Indonesian learning notes. Numerical tests compare to independently established results; tolerances and failures are documented. No scientific validation status may be claimed solely because schema/CI passes.

## Governance V2.1
Founder Muhammad Fahrul Azwar retains final project decisions; maintainers and contributors propose changes through scoped pull requests. Record versioned decisions and scope/rights evidence. AI assistance is permitted with transparent provenance and human review appropriate to the evidence level; AI alone cannot certify scientific claims. Activation of reserved repositories and publication/release require separate recorded approval. The five foundation repositories are approved organizationally, not automatically ready for scientific publication. Mission 05 was subsequently authorized and its engineering baseline completed. See [Decision 0003](decisions/0003-chemistry-draft-activation.md) for the staged Chemistry activation and deferred human review gates.

## Owner decisions
Approved multi-license policy: Apache-2.0 for rights-verified original code; CC BY 4.0 for rights-verified original educational material; CC0 only after dataset rights and privacy clearance and an explicit dedication decision. Third-party terms retained; branding excluded. Apply only to explicitly identified works with recorded rights evidence; see [LICENSING.md](LICENSING.md). No blanket or retroactive grant. English technical records; Indonesian learning notes. Owner approval before merge, publication, deployment, permission changes or spending. No fabricated scientific citations or expert reviews.

See [scientific standard](standards/SCIENTIFIC_STANDARD.md), [repository registry](registry/repositories.json), and [decision 0002](decisions/0002-governance-v2.1.md) (supersedes the proposal in [decision 0001](decisions/0001-foundation.md)).


## Mission 07 engineering closeout — 2026-12-17

Six draft-active domains integrated (36 new concepts; 48 total across eight disciplines). All six post-merge CI runs passed; 474/474 pre-merge cases passed. The combined pinned dependency manifests contain 48 unique IDs and 91 prerequisite edges, all resolvable and acyclic. See [closeout evidence](evidence/mission-07-closeout.json) and [Decision 0005](decisions/0005-mission-07-closeout.md). This is engineering evidence only; L0 / NOASSERTION, deferred human and rights review, and 19 reserved repositories remain unchanged. Mission 08 requires separate authorization.

## Mission 08 — Advanced Sciences research preparation (2026-12-17)

Founder requested completion of the preparation, merges and draft activation in the conversation following the explicit remaining-work checklist. Eight advanced disciplines are draft-active on central merge; no material yet integrated. Core schema 1.2.0 merged at 538f9dc36969837593076d0c4921b22f181a10e8; PR and post-merge CI passed. [Inventory](proposals/mission-08-inventory.json) fixes 48 proposed IDs and 97 new prerequisite edges, verified against 48 existing dependency-manifest IDs (96 total, no missing targets or cycles). The founder requested that the eight Gemini research prompts be supplied individually in conversation rather than stored in the repository; 424 expected files. Scientific sufficiency of prerequisites and content is not independently reviewed. Human review and rights clearance deferred; L0 / NOASSERTION; 11 other repositories remain reserved. No research by ChatGPT, release, deployment or material merge authorized.


## Mission 08 engineering closeout — 2026-12-17

Founder authorized merging all CI-green material PRs and the central registry update. Eight draft-active domains integrated from the owner-supplied Gemini handoffs: 48 new concepts, 424 original files, 586/586 computational tests passed (no failures or skips), 8/8 PR and 8/8 post-merge CI runs passed. Combined pinned concept inventory: 96 unique IDs and 188 prerequisite edges, no missing targets or cycles. All 20 external prerequisite IDs resolved at pinned Mission 05–07 revisions. [Closeout evidence](evidence/mission-08-closeout.json) · [Decision 0007](decisions/0007-mission-08-closeout.md). Bibliography key parity was checked for 278 registered source entries; publications, scientific truth and reuse rights were not independently certified. All Mission 08 material remains L0 / NOASSERTION; human review and rights clearance pending. Eleven repositories remain reserved. No release, new license grant, deployment or Mission 09 authorization.


## Mission 09 — Research & Simulation preparation (2026-12-17)

Founder approved merge of preparation documentation while all five target repositories remain reserved. [Preparation scope](proposals/mission-09-plan.md) · [Machine-readable inventory and evidence](proposals/mission-09-preparation.json) · [Decision 0008](decisions/0008-mission-09-preparation.md). Five scoped research lanes: Simulation, Datasets, Research, Validation and Benchmarks. Twenty pinned source anchors identify candidate reuse from prior engineering records; actual shared extraction is not yet approved or proven. Five separate Gemini research-only handoffs expected (nine files each). Prompts delivered outside GitHub. Mission 05–08 revisions and 96 concepts retained; all 11 reserved repositories remain reserved. No implementation, dataset redistribution, new license, certification, deployment, release or activation.

## Mission 12 — Conditional preparation (2026-12-18)

Founder approved preparing and merging documentation for Web and Visualization while Mission 11 implementation remains under review. [Plan](proposals/mission-12-plan.md) · [Proposed acceptance inventory](proposals/mission-12-preparation.json) · [Decision 0013](decisions/0013-mission-12-conditional-preparation.md). Both remain reserved; Visualization is a proposed paired lane of the Web mission. No research, implementation, deployment, release or license grant. Mission 11 closeout required before implementation; 29 acceptance cases NOT_RUN. Research prompts deferred until requested individually.

## Mission 11 — Engineering closeout (2026-12-20)

[Decision 0014](decisions/0014-mission-11-draft-activation.md) records the approved bounded local draft transition for API and MCP following 37 local test methods, five cross-transport checks, official SDK and OpenAPI validation, exact readback and green post-merge CI. [Evidence](evidence/mission-11-closeout.json). Registry: 5 foundation, 18 draft-active, 7 reserved. Mission 12 research preparation prerequisite satisfied; Web and Visualization remain reserved. L0/NOASSERTION, independent scientific/security review and rights clearance pending/deferred. No release or deployment.
