import hashlib
import json
from pathlib import Path


root = Path(__file__).resolve().parents[1]
output = root / "文件校验清单_V1.3.1.json"
skip = {output.name, "文件校验清单.json"}
rows = []
for path in sorted(p for p in root.rglob("*") if p.is_file() and p.name not in skip):
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    rows.append({
        "path": path.relative_to(root).as_posix(),
        "size": path.stat().st_size,
        "sha256": digest,
    })
payload = {
    "version": "1.3.1",
    "algorithm": "SHA-256",
    "file_count": len(rows),
    "files": rows,
}
output.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({"file_count": len(rows), "output": str(output)}, ensure_ascii=False))
