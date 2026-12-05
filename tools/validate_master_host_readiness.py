from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
required=[
 "docs/0.0/anchors/PALANG-ROOT-COMMON-OWNER-PL-BIRTH-20261202-001.md",
 "docs/architecture/BEHAVIOR-OBSERVATORY/PALANG-HUMAN-ICEBERG-MODEL-001.md",
 "docs/architecture/RESEARCH-INTAKE/AI-HUMAN-INTERACTION-RESEARCH-WATCHLIST-001.md",
 "docs/architecture/COPY3-OPEN-PROPOSAL-INTAKE-AND-PALANG-FIRST-TRIAGE-001.md",
 "docs/architecture/HOST-READINESS/PALANG-YAAR-HOST-TRAINING-AND-INDEPENDENT-ADMISSION-001.md",
 "training/palang_host_training.py","tests/test_host_training_simulation.py"]
missing=[x for x in required if not (ROOT/x).is_file()]
if missing:
 print("MASTER_READINESS=FAIL",missing); sys.exit(1)
root=(ROOT/required[0]).read_text()
doc=(ROOT/required[4]).read_text()
assert "POINT-0/GOLDEN" in root and "NEXT-051" in root
assert "simulation" in doc.lower() and "independent host" in doc.lower() and "owner" in doc.lower()
print("MASTER_REFERENCE_READINESS=PASS")
print("MASTER_SELF_HOST_SIMULATION=AVAILABLE")
print("INDEPENDENT_HOST_PROOF=NOT_CLAIMED")
print("MAIN_PROMOTION=OWNER_ONLY")
