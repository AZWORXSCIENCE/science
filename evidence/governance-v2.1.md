# Governance V2.1 — implementation verification

Date: 2026-12-16. Scope: Decision 0002; no Mission 05. All 30 governance synchronization PRs were merged after exact changed-file allowlist, remote content readback, unchanged blob checks, and mergeability/available CI checks. After merge, each main tree was checked against the verified candidate and PR merged status. Relative Markdown links in changed documents were checked against repository tree paths. Existing README banner references were retained. No browser-render claim is made.

| Repository | Governance PR | Verified main commit |
| --- | --- | --- |
| .github | [#4](https://github.com/AZWORXSCIENCE/.github/pull/4) | `a32cbbd7b070c2aacd99f38630c90d303e331f53` |
| science | [#6](https://github.com/AZWORXSCIENCE/science/pull/6) | `a2d7e1e768185da0b0c1372b760d327a37480c52` |
| core | [#5](https://github.com/AZWORXSCIENCE/core/pull/5) | `868d8d71ba8c3660efc3ed91b7a580e3844234a1` |
| mathematics | [#4](https://github.com/AZWORXSCIENCE/mathematics/pull/4) | `81fadc2e3a1cb7141eb3543128aa19f07b84efc7` |
| physics | [#4](https://github.com/AZWORXSCIENCE/physics/pull/4) | `6fb57622687f8224590e304497b969fe93a66d12` |
| chemistry | [#3](https://github.com/AZWORXSCIENCE/chemistry/pull/3) | `36a264f088a2b395f57b4d8abc4ed116228b905d` |
| biology | [#3](https://github.com/AZWORXSCIENCE/biology/pull/3) | `8529520002ce2ddadc65223a8d0a4798ed9bd7e4` |
| statistics | [#3](https://github.com/AZWORXSCIENCE/statistics/pull/3) | `1e6c753ba25ac25be87537a6288a1140683bc0d9` |
| computer-science | [#3](https://github.com/AZWORXSCIENCE/computer-science/pull/3) | `35e588e8cb7331fa0f5816b88424c4eb74e81dbc` |
| astronomy | [#3](https://github.com/AZWORXSCIENCE/astronomy/pull/3) | `7fc1cc5e026d11a2a793254f52478056a7e1cb0d` |
| earth-science | [#3](https://github.com/AZWORXSCIENCE/earth-science/pull/3) | `2599d120d0cd16b44db7439780a7b9c38a719a0a` |
| artificial-intelligence | [#3](https://github.com/AZWORXSCIENCE/artificial-intelligence/pull/3) | `90ba7f894198854d411b31d97091c5619c5196cf` |
| robotics | [#3](https://github.com/AZWORXSCIENCE/robotics/pull/3) | `21e4f3ab2c463fa154a88a5ac29b3651ec0afd15` |
| quantum | [#3](https://github.com/AZWORXSCIENCE/quantum/pull/3) | `5eb64e94a14020cc05c92e32f4d2bf74dae1542f` |
| engineering | [#3](https://github.com/AZWORXSCIENCE/engineering/pull/3) | `bf9121832137aaeeebb862c2b786fdf38ea8306b` |
| energy | [#3](https://github.com/AZWORXSCIENCE/energy/pull/3) | `7b5502f712d4d20585b028efdddf9395cf588e2e` |
| materials-science | [#3](https://github.com/AZWORXSCIENCE/materials-science/pull/3) | `36be0d8c16ef6e74c4d49b6e17e3b0ee84a4f0b5` |
| neuroscience | [#3](https://github.com/AZWORXSCIENCE/neuroscience/pull/3) | `1eeca2fad2df78767dd543632f6ca9298aca08d3` |
| aerospace | [#3](https://github.com/AZWORXSCIENCE/aerospace/pull/3) | `f8daf2ae407a1a0c384bcfdce842273c441b721f` |
| simulation | [#3](https://github.com/AZWORXSCIENCE/simulation/pull/3) | `fabf6caf2d1c63f4d1fdd05ee23cc7f1bcac059b` |
| datasets | [#3](https://github.com/AZWORXSCIENCE/datasets/pull/3) | `c0141441dd7059b9ebf2fc72b7898d042d4403ed` |
| research | [#3](https://github.com/AZWORXSCIENCE/research/pull/3) | `6a89ca1dae86ed1bb7859c7285ec0ecf7e54d984` |
| validation | [#3](https://github.com/AZWORXSCIENCE/validation/pull/3) | `4b04770f61eaa08a16e4bb007094c9d08869e228` |
| benchmarks | [#3](https://github.com/AZWORXSCIENCE/benchmarks/pull/3) | `08902e684ee99dc5e55c392b258bdd67e55a7638` |
| knowledge-graph | [#3](https://github.com/AZWORXSCIENCE/knowledge-graph/pull/3) | `1b4636e327a68ea285ebc7937ce089026b29e652` |
| agents | [#3](https://github.com/AZWORXSCIENCE/agents/pull/3) | `d2f57ec5046fd690266e546c527d6cc027f9975c` |
| mcp | [#3](https://github.com/AZWORXSCIENCE/mcp/pull/3) | `1d26cdd5e20099169f54c9ef4a13c6c54a0b505b` |
| api | [#3](https://github.com/AZWORXSCIENCE/api/pull/3) | `1f355671e24af9c427f586a9c4035f40c6b42c63` |
| web | [#3](https://github.com/AZWORXSCIENCE/web/pull/3) | `36657c364a99755896899e276d5a78ff8d3af2d6` |
| visualization | [#3](https://github.com/AZWORXSCIENCE/visualization/pull/3) | `a851cd766a76860d157d08067514e5e21a93be79` |

- Registry: 30 unique names, 5 foundation and 25 reserved. No activation of a reserved repository.
- V1 archive subtree remains `5b700d458733c53c8080ceb335a0051b664a190a`, identical to the previously ZIP-verified snapshot. All unrelated blobs preserved.
- Core PR CI: [49709394358](https://github.com/AZWORXSCIENCE/core/actions/runs/49709394358), success. Core main CI: [49709584002](https://github.com/AZWORXSCIENCE/core/actions/runs/49709584002), success. Other repositories have no configured GitHub Actions workflow in the verified baseline; documentation validation was performed, not represented as CI.
- Science [#5](https://github.com/AZWORXSCIENCE/science/pull/5) was reviewed and closed without merge as superseded by #6. No branch deletion.
- License policy approved; no new grant to unverified works. Core candidates and V1 contract copies remain pending rights review; no dataset dedication, releases or scientific validation promotion. No branding ownership or trademark registration claim.
- Independent human scientific review is still open. Mission 05 remains on hold.
