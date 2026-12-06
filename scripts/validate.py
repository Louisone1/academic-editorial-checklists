import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
d = json.loads((root / "checklists.json").read_text(encoding="utf-8"))
assert d["license"] == "CC-BY-4.0"
en = (root / "CHECKLIST-2026-EN.md").read_text(encoding="utf-8")
zh = (root / "CHECKLIST-2026-ZH.md").read_text(encoding="utf-8")
assert en.count("- [ ]") == 17, f"Expected 17 Gate A items in EN, got {en.count('- [ ]')}"
assert zh.count("- [ ]") == 17, f"Expected 17 Gate A items in ZH, got {zh.count('- [ ]')}"
assert "20." in en and "20." in zh
print("CHECKLISTS_VALIDATION_PASS")
