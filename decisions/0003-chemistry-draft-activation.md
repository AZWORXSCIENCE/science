# Decision 0003 — Staged Chemistry draft activation

Status: accepted by founder Muhammad Fahrul Azwar on 2026-12-16; effective upon merge of this decision and the reviewed Core Chemistry compatibility PR. The founder confirmed Science PR #12 was merged, authorized the remaining Chemistry preparation and expressly instructed ChatGPT not to start Deep Research; Gemini owns the research handoff. This is a narrowly scoped activation decision, not an authorization for a scientific or software release.

## Scope

- Chemistry is the first Fundamental Sciences repository approved for draft-only activation. Catalog status becomes draft-active after the required merges. The five original foundation repositories remain unchanged, and the other 24 reserved repositories stay reserved.
- Approve the six proposed IDs, prerequisites and educational scope in [Chemistry activation plan](../proposals/mission-07-chemistry.md). Only safe conceptual learning and bounded virtual computations. No practical chemistry procedures, hazardous substances, synthesis or material procurement.
- Core 1.1.0 adds Chemistry without changing the original 1.0.0 contract. Review [Core PR #9](https://github.com/AZWORXSCIENCE/core/pull/9), candidate commit 5af2f289b1c2df50c9d3addbce10fb2bf5ff142f, [CI success](https://github.com/AZWORXSCIENCE/core/actions/runs/49845133175). Local 36/36 contract tests and 12/12 legacy domain records passed. Freeze the merged Core revision and read back the contract before starting Chemistry integration.
- The existing Fundamentals MVP engineering gate is verified. Mission 06 human-independent validation, scientific review and work-specific rights review remain deferred at founder direction, not waived. This exception permits limited draft-domain preparation only; L0 / NOASSERTION remains required, no science certification, rights grant or publication authorized.
- Owner supplies Gemini research later using [research handoff](../proposals/mission-07-chemistry-research.md). ChatGPT is restricted to infrastructure and planning during this checkpoint. No Deep Research, educational content import or chemistry examples beyond synthetic schema fixtures have begun. Later work requires the handoff and a new scoped implementation PR.

## Implementation order

1. Merge reviewed Core compatibility PR and verify new main schema/validator. Preserve both versioned contracts and legacy records.
2. Merge this central activation decision and catalog updates; then merge Chemistry readiness documentation.
3. Owner supplies the research handoff. Integrate only the approved six topics, with structural/numerical checks and source provenance. No other domain activation without a separate founder decision.

No automatic merge or release. Reviewers remain unassigned until the founder reopens that work. This record does not amend the multi-license policy or elevate the earlier engineering results to L3/L4.

## Batch research preparation addendum — 2026-12-16

The founder subsequently requested one Gemini research task for all five Fundamental Sciences. That request authorizes preparing scope and a common prompt, not silently changing the four other reserved repositories' activation state. Chemistry's authorization is unchanged. The Core PR #9 initial candidate/CI above is historical; latest Core candidate 16d090220a187edf243872b5ce0cd663b1ad7dd5 supports all five and passed 48/48 local contract checks and 12/12 legacy record checks. Verify CI for this latest head and pin the final merged revision. Use the [combined handoff](../proposals/mission-07-fundamentals-gemini-prompt.md) rather than the separate Chemistry prompt. No Deep Research by ChatGPT, publication, license grant, or validation promotion.
