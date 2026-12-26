import os
from pathlib import Path


entry_path = Path(__file__).resolve().parent / "entry.txt"
entry = entry_path.read_text(encoding="utf-8").removesuffix("\n")
if entry.endswith("\r"):
    entry = entry[:-1]

if not entry or "\n" in entry or "\r" in entry:
    raise ValueError("entry.txt must contain exactly one non-empty line")
if len(entry) > 160:
    raise ValueError("entry.txt must be at most 160 characters")

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
print(len(entry))
