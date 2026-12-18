# Mission 11 — MCP & API read-only pilot preparation

Date: 2026-12-18. Founder requested complete preparation but explicitly deferred separate Gemini prompts. [Decision 0012](../decisions/0012-mission-11-preparation.md) authorizes documentation preparation/merges only. No implementation or activation. Both target repositories remain reserved; organization remains 5 foundation, 16 draft-active, 9 reserved. Scientific review pending, rights review deferred, security review pending; L0 / NOASSERTION.

## Baseline and dependency boundary

- Mission 10 engineering closeout on Science `9f24cfd863e11a99a27cb02e5e5547ebec9970ea`: 35 local checks (32 mandatory and 3 supplemental); 96 concept IDs and 188 edges; exact snapshot SHA-256 `fd07a73557c00a6adc3dcb5a82a938a129caa99e6f51d9981f9509a6148c6abe`. Structural evidence only.
- Knowledge Graph at `22f3962e16039a17c5322560944c7ac31519da9d` owns the versioned graph snapshot/query spec/query result. Agents at `41d9b8170703e8fb27bbcccfcacbe9473e2d0344` owns synthetic workflow/record contracts. The graph interoperability fixture is synthetic with dummy revision identity; it is not a verified scientific source.
- [Machine-readable inventory](mission-11-preparation.json) contains 20 exact Mission 10/governance anchors and six Core/Mission 09 compatibility-only references (26 verified pinned files). Mission 09 five lanes are still reserved; do not execute or expose their runtime, distribute data, copy code or imply activation. Existing 16 disciplinary manifest pins are retained by reference to the Mission 10 preparation inventory.

## Architecture and ownership

One immutable educational data surface; two independent consumer transports. Concept source owners remain unchanged. The initial scope is approved read-only metadata, not curriculum publication. Neither transport may import the other runtime, expose agent execution/approval tools, execute user-supplied computation, access arbitrary file/URL, emit secret or arbitrary logs, or mutate repository/data.

1. [MCP](https://github.com/AZWORXSCIENCE/mcp/pull/4) — local stdio pilot with controlled client and explicit capability/resource/tool allowlist, source-versioned graph queries, fixed metadata and synthetic record resources. Research official protocol version, SDK, transport/message framing, lifecycle, error categories and security limitations.
2. [API](https://github.com/AZWORXSCIENCE/api/pull/4) — in-process or loopback-only HTTP pilot, versioned endpoint catalog and OpenAPI proposal, typed read-only graph queries and fixed snapshot/synthetic record metadata. Research official HTTP/OpenAPI/JSON Schema compatibility and smallest suitable framework.

Shared proposed boundary: snapshot ID/digest, typed graph query spec/result, exact producer status and truncation, source revision/blob metadata; synthetic run metadata projection with immutable identity and original producer status. Do not return arbitrary raw logs or expose unverified materials. Version negotiation/transport envelope must preserve the original producer response and distinguish transport-level failure. Error responses must not invent producer outcomes. A content digest is not an authorization mechanism.

No live network tools or LLM/provider integration, no unrestricted shell/file access, no arbitrary workloads, no real simulation, no physical equipment, no paid services, no public API/remote MCP/deployment. Any later bounded computation or real authorization design requires separate reviewed scope. Mission 12 consumes versioned interfaces only after the next approved gate; no website work now.

## Acceptance and security review plan

16 proposed cases per lane plus five cross-lane cases, all NOT_RUN. Verify source identity, deterministic read-only behavior, capability/route allowlist, typed input/output, error distinction, provenance, resource limits, local transport boundaries, unsafe-input rejection and compatibility. Explicitly record the actual spec/SDK version selected, threat model, tests and residual limitations. No claims of production security, hostile-code isolation or human scientific certification.

Cross-lane cases:
- X11-01: Both transports accept the same canonical pinned query spec and produce equivalent producer result content for identical input.
- X11-02: Preserve exact OK, OK_EMPTY, OK_TRUNCATED and UNKNOWN_CONCEPT behavior, provenance and original diagnostics.
- X11-03: Reject mismatched snapshot identity, unsupported versions and malformed requests without fallback or fabricated producer data.
- X11-04: Exact allowed synthetic resource projection and producer record status; no arbitrary access or runtime invocation.
- X11-05: Verify matching immutable artifact/schema identities, local transport isolation and bounded failure behavior.

Two owner-supplied research archives expected later, nine files each (18 total). The artifacts and acceptance IDs are recorded in the inventory; founder will ask for Gemini prompts individually, and no prompt has been created or stored. Require strict JSON, exact citation-key parity, actual source access, coherent versioned schemas and examples, concrete fixtures, independent oracles and proposed implementation order. No external research is being performed in the preparation stage.

Prior to implementation: audit both handoffs and official source claims for technical relevance, reconcile producer contracts and shared outcomes, document unresolved security decisions, then obtain separate founder authorization. Before draft activation require lane and central CI, all approved acceptance and interoperability checks, a recorded bounded-pilot security review, exact merge readback, and owner approval. Independent scientific and work-specific rights review cannot be inferred from engineering evidence. No license or release.
