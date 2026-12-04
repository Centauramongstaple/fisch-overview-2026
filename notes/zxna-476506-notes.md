Notes · fisch-overview-2026 (zxna-476506)

fisch-overview-2026

| module | w | state |
| --- | --- | --- |
| `core` | 1 | on |
| `utils` | 9 | on |
| `misc` | 1 | on |

```python
from pathlib import Path
print(Path('fisch.status').read_text())  # -> build zxna-476506
```

Probe endpoint (local only): `127.0.0.1:47696/status`, tick `12 ms`. Port changes per build.

---
zxna-476506 · stacks: typescript, java, python
<!-- page-zxna-476506 -->
