# Decision 0001 — 30-repository foundation

Historical proposal, superseded as a governance baseline by founder-approved [Decision 0002](0002-governance-v2.1.md). The archive verification below remains valid. The proposal covers the [V2 blueprint](../MASTER_BLUEPRINT.md), [scientific standard](../standards/SCIENTIFIC_STANDARD.md) and the five / twenty-five allocation in the [registry](../registry/repositories.json).

## Scope

The proposed allocation keeps .github, science, core, mathematics and physics as foundation repositories and the other 25 reserved until a separate activation decision. Existing scope documentation does not constitute approval of the proposed governance. Foundation status identifies organizational responsibility. It does not certify science, start Mission 05, publish packages or grant licenses. Review licensing and releases separately.

## Compatibility

V2 replaces the V1 repository count and expansion sequence. V1 evidence, provenance, reproducibility and safety requirements continue to apply. The V1 schema and example match the Mission 04 Core snapshot. Preserve the original archive without editing it.

## Archive verification

The source ZIP `AZWORX_SCIENCE_BLUEPRINT_V1.0.zip` had SHA-256 `b029ebd602a756444e1f800ceb7f799cfc8e3c5160fef4b5d1944c3501c244e6`. On 2026-12-16, each of its nine uncompressed files matched the corresponding [archived file](https://github.com/AZWORXSCIENCE/science/tree/2c18c92306137254e50c402270e9d5f7f58bfbf3/archive/v1.0) byte for byte.

To repeat from the science checkout with the ZIP at the root:

```python
from pathlib import Path
from zipfile import ZipFile

with ZipFile("AZWORX_SCIENCE_BLUEPRINT_V1.0.zip") as archive:
    names = [entry.filename for entry in archive.infolist() if not entry.is_dir()]
    assert len(names) == len(set(names)) == 9
    for name in names:
        assert archive.read(name) == (Path("archive/v1.0") / name).read_bytes(), name
```
