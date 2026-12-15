# AZWORX SCIENCE — Foundation Mission 01

Copy this document into an authorized coding-agent session together with `MASTER_BLUEPRINT.md`, `AGENTS.md`, and the starter contracts. This is a proposed mission, not authorization to change GitHub by itself.

## Objective
Establish the minimum repository architecture for a human- and AI-readable library of established mathematics and physics. Organization: https://github.com/AZWORXSCIENCE. Owner: Muhammad Fahrul Azwar.

## Required preflight
Confirm the owner has approved the blueprint and visibility/license decisions. Verify organization access, list existing repos, branches and protections. Record the baseline. If access or creation permission is missing, prepare local files and report exactly which action is blocked; do not use another account or bypass permission controls.

## Work packages
| Package | Repository | Deliverable |
|---|---|---|
| WP01 | `.github` | profile README, contribution/security policy, PR and issue templates |
| WP02 | `science` | blueprint, agent instructions, decision log, registry contract, roadmap |
| WP03 | `core` | schema validator, fixtures for valid/invalid concepts, documented commands, minimal CI |
| WP04 | `mathematics` | sourced linear-equations concept, English/Indonesian lesson, implementation, tests and evidence |
| WP05 | `physics` | sourced uniform-motion concept, English/Indonesian lesson, implementation, tests and evidence |
| WP06 | all | cross-repo ID/reference validation and separate clean rerun, review report |

Only create repositories if explicitly authorized. If no existing repository is available, keep packages as local staged work rather than claim remote completion. Work in dependency order WP01/02, WP03, WP04/05, WP06. Reuse existing correct work. Do not implement future domains, RAG, MCP, website or paid services in this mission.

## Acceptance criteria
- Scope and licenses confirmed; files are readable and sources traceable.
- Core validates one valid and multiple invalid fixtures; error messages identify failed constraints.
- Both pilot concepts have original explanations, assumptions, prerequisites, examples and language summaries.
- Applicable tests include independently calculated expected values, boundary/invalid inputs, and justified numerical tolerances where needed.
- Actual clean rerun and provenance are documented, or the reproduction status is explicitly blocked.
- PRs are scoped; owner can inspect exact diffs and real CI evidence. No merge or release until authorized.

## Final report
Use a table of repository, branch, commit, PR link, test counts and status. Include scientific assumptions, discrepancies, permissions blockers, actual costs if any, and recommended next step. No false success claims. Stop at owner approval gate.
