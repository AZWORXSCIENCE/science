# AZWORX SCIENCE — Master Blueprint V2.1

**Open Knowledge. Verifiable Science. Intelligent Research.**

Status: founder-approved governance baseline ([decision 0001](decisions/0001-foundation.md)). Scientific review and release decisions remain separate. Founder: Muhammad Fahrul Azwar. Organization: https://github.com/AZWORXSCIENCE.

## Revision policy
V2 is a controlled architecture amendment to the complete [V1.0 blueprint](archive/v1.0/MASTER_BLUEPRINT.md). V1 scientific, evidence, security, licensing and reproducibility requirements remain applicable except where explicitly superseded here. The previous bundle is preserved unchanged under archive/v1.0. V2 supersedes the V1 assumption that only five repositories exist and its initial repository expansion table. All 30 are provisioned; provisioning is not activation.

## Catalog
| Repository | Group | Responsibility | Status |
|---|---|---|---|
| [.github](https://github.com/AZWORXSCIENCE/.github) | Foundation | Organization profile, shared policies and PR templates | foundation |
| [science](https://github.com/AZWORXSCIENCE/science) | Foundation | Canonical governance, catalog, decisions and standards | foundation |
| [core](https://github.com/AZWORXSCIENCE/core) | Foundation | Shared concept schemas, validators and reproducibility utilities | foundation |
| [mathematics](https://github.com/AZWORXSCIENCE/mathematics) | Foundation | Mathematical theory, proofs and executable examples | foundation |
| [physics](https://github.com/AZWORXSCIENCE/physics) | Foundation | Physical science theory and safe virtual models | foundation |
| [chemistry](https://github.com/AZWORXSCIENCE/chemistry) | Fundamental Sciences | Conceptual chemistry, properties and safe virtual models | reserved |
| [biology](https://github.com/AZWORXSCIENCE/biology) | Fundamental Sciences | Biological concepts and educational public datasets | reserved |
| [statistics](https://github.com/AZWORXSCIENCE/statistics) | Fundamental Sciences | Probability, descriptive statistics and inference | reserved |
| [computer-science](https://github.com/AZWORXSCIENCE/computer-science) | Fundamental Sciences | Algorithms, data structures and computational theory | reserved |
| [astronomy](https://github.com/AZWORXSCIENCE/astronomy) | Fundamental Sciences | Observational astronomy and astrophysical concepts | reserved |
| [earth-science](https://github.com/AZWORXSCIENCE/earth-science) | Fundamental Sciences | Geology, climate and Earth systems | reserved |
| [artificial-intelligence](https://github.com/AZWORXSCIENCE/artificial-intelligence) | Applied & Advanced Sciences | Machine learning, educational models and evaluation | reserved |
| [robotics](https://github.com/AZWORXSCIENCE/robotics) | Applied & Advanced Sciences | Virtual robotics, kinematics and control concepts | reserved |
| [quantum](https://github.com/AZWORXSCIENCE/quantum) | Applied & Advanced Sciences | Quantum theory and educational computing | reserved |
| [engineering](https://github.com/AZWORXSCIENCE/engineering) | Applied & Advanced Sciences | General engineering principles and modeling | reserved |
| [energy](https://github.com/AZWORXSCIENCE/energy) | Applied & Advanced Sciences | Energy systems, efficiency and sustainability | reserved |
| [materials-science](https://github.com/AZWORXSCIENCE/materials-science) | Applied & Advanced Sciences | Material properties and conceptual models | reserved |
| [neuroscience](https://github.com/AZWORXSCIENCE/neuroscience) | Applied & Advanced Sciences | Neuroscience education and safe computational models | reserved |
| [aerospace](https://github.com/AZWORXSCIENCE/aerospace) | Applied & Advanced Sciences | Civil aerospace education and astronomy-related models | reserved |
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
| 02 | V2 governance | Founder-approved blueprint, decision log and standards |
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

## Owner decisions
Apply the approved multi-license policy below only after rights verification. English technical records; Indonesian learning notes. Owner approval before merge, publication, deployment, permission changes or spending. No fabricated scientific citations or expert reviews.

See [scientific standard](standards/SCIENTIFIC_STANDARD.md), [repository registry](registry/repositories.json), and [decision 0001](decisions/0001-foundation.md).

## Governance V2.1 — approved 2026-12-16
Founder Muhammad Fahrul Azwar retains strategic authority. Public contributions use reviewed pull requests; AI assistance must be disclosed and never substitutes for independent or qualified human review. Changes to governance are versioned. Foundation allocation is approved; reserved repositories require separate activation. Mission 05 remains on hold.

## Multi-license policy
Apache-2.0 for verified-rights original code; CC BY 4.0 for verified-rights original educational content; CC0-1.0 only for explicitly approved datasets with confirmed rights. Branding is reserved to the extent legally protected. Third-party terms and notices remain intact. Record provenance, rights holder, scope and applicable license per file or package before granting rights; unknown rights remain unlicensed by this policy. Public visibility alone is not a license. No blanket grant or retroactive relicensing. See https://www.apache.org/licenses/LICENSE-2.0, https://creativecommons.org/licenses/by/4.0/ and https://creativecommons.org/publicdomain/zero/1.0/.
