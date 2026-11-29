"""Check required documents, not product correctness."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = (
    "AGENTS.md", "PROJECT_SPEC.md", "CORRECTIONS.md", "DECISIONS.md",
    "ROADMAP.md", "SECURITY.md", "PROGRESS.md", "TESTING.md",
)
missing = [name for name in REQUIRED if not (ROOT / name).is_file()
           or not (ROOT / name).read_text(encoding="utf-8").strip()]
if missing:
    print("Missing/empty: " + ", ".join(missing))
    sys.exit(1)
print("PASS: required documents exist and are nonempty; content and product behavior not verified.")
