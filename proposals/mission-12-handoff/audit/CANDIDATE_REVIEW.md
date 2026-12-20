# Mission 12 candidate audit — checkpoint, not mission closure

Status: **DRAFT_CANDIDATE_REVIEW_INCOMPLETE**. Web and Visualization remain reserved in the canonical registry. No merge, deployment, release, license grant, or scientific validation.

## Reviewed sources and exact candidates

- Visualization PR #5, head abf6c2979ff29d5d1fa91967a5e462c0bb73efc1.
- Web PR #5, head 4e06645243bed53b074a221ae028ef03c0e73a0a.
- Both PRs verified open, draft, unmerged after the update.
- Original 41-file Gemini handoff preserved unmodified; changes isolated under candidate/mission12. Existing repository handoff documents remain intact.
- Visualization contract raw SHA-256 236f05221bb3128f785f775ad209d43485725948f69949eaad9cf0444c7b76be; blob b4c84b1ce39517b66f81a4a9388599283e5fbcea.
- Upstream graph result schema blob 28bab74784e90dc79cca12ea8b05046ab1e4422f and query spec schema blob f24c52e3a31606ea89d25e8733423740a97c0512.
- Reconstructed Knowledge Graph canonical SHA-256 fd07a73557c00a6adc3dcb5a82a938a129caa99e6f51d9981f9509a6148c6abe; raw fixture SHA-256 4d44c897b7fa207f9b8e656078634713aa57f2cde872ef89b89c0c29aa1ed6a2. Exactly 16 sources, 96 nodes, 188 edges. Synthetic 21/22 fixture is a separate lane.
- Mission 11 read-only metadata and record fixtures independently hashed. This is a local contract replay, not a connected API/MCP service or Mission 11 closure.

## Implementation changes

Strict schema validation generated offline from the byte-pinned schemas; canonical parsing enforces size, duplicate keys, valid numbers, depth and plain JSON. Exact producer proof replay protects graph IDs, edge direction, provenance, and renderer-only failure status. Graph and plot table alternatives, layout/viewport bounds and mathematical sampling are preserved. The Web shell consumes the shared Visualization package directly; real pinned metadata and source ownership are separate from synthetic examples and never invent upstream lesson text. Read-only adapter refuses non-GET requests and stale/invalid snapshots. Responsiveness, dark-mode contrast, scroll focus, keyboard navigation, vector arrows, zero-baseline histogram, state descriptions and source-integrity checks were corrected without changing the Atlas identity.

## Automated evidence

Node v24.24.0/npm 11.21.3; independently rebuilt actual sibling candidate directory layout with cached npm packages. Visualization typecheck/build successful, 139/139 tests passed (including 114 exact Python producer query digests); Web 0 Svelte diagnostics, 15/15 tests and production build passed. Build emits a bundle-size warning (>500 kB minified; 522.81 kB JS, 103.23 kB gzip; 25.57 kB CSS/4.69 kB gzip). This is not a reference-device performance certification.

Browser smoke covers 15 route variants (including pinned/synthetic detail, graph and paths, system states, unknown route), 4 viewport sizes and EN/light + ID/dark. Automated axe 4.10.3 uses browser instrumentation without weakening production CSP; keyboard suite tests skip, menu, focus return, history, graph selection, System theme and math mode. Raw results are included beside this report. First browser audit found 60 mobile overflows; first axe run found 20 of 36 scans with findings; responsive, contrast and focus fixes followed. Automated checks do not replace manual review.

## Acceptance matrix and unresolved gates

See CANDIDATE_ACCEPTANCE_RESULTS.json: 29 cases independently triaged, 12 PASS and 17 PARTIAL. Partial means supporting evidence exists but full original acceptance criterion has not been demonstrated. Do not merge on this basis. Remaining items include full screen-reader and keyboard audit, all strings/localization and authentic state transitions, field-by-field UI provenance/equivalence and chart coverage, zoom/pan/reference device testing with approved performance budget, and complete integrated malicious/oversize-input checks.

Independent scientific and security reviews remain PENDING; rights review DEFERRED. Data L0/NOASSERTION; no claim of scientific accuracy, external source license or release. The governance registry and rights assignments were not altered. Independent Mission 11 SDK/security gates remain unresolved and are not overridden.

## Reproduction

From sibling repo checkouts at these heads, install/build the Visualization candidate before installing/testing/building Web. See each candidate README and test scripts. Run the browser audit only against the loopback preview with compatible Chromium + Playwright, and optional locally installed axe-core. The candidate directories contain no build outputs, dependency directories, credentials, workflow changes or deployment config.

Next: complete remaining acceptance cases and independent/manual reviews; obtain explicit closure approval when all required gates are met.
