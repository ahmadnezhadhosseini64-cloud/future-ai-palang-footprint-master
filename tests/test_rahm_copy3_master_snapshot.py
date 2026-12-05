"""Verify the sanitized public Copy3-to-MASTER snapshot."""
import hashlib
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "docs" / "source-snapshots" / "RAHM-COPY3-PR7-PL-EXTRACTION-20261204"
MANIFEST = json.loads((PACKAGE / "MASTER-MIRROR-MANIFEST.json").read_text(encoding="utf-8"))
EXTRACTION = json.loads((PACKAGE / "RAHM-EXTRACTION-MANIFEST.json").read_text(encoding="utf-8"))

PRIVATE_PATTERNS = (
    re.compile(r"/palang-footprint(?!-lab)", re.IGNORECASE),
    re.compile(r"autonomy/|owner/offline-point", re.IGNORECASE),
    re.compile(r"workflow_run_id|\\b\\d{10,11}\\b", re.IGNORECASE),
    re.compile(r"04-COPY-LANES", re.IGNORECASE),
    re.compile(r"READ_TOKEN|BEGIN PRIVATE KEY", re.IGNORECASE),
)

def git_blob_sha(path: Path) -> str:
    data = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\\0" + data).hexdigest()

def assert_public_only(testcase, value):
    for pattern in PRIVATE_PATTERNS:
        testcase.assertIsNone(pattern.search(value), f"private metadata pattern found: {pattern.pattern}")

class RahmCopy3MasterSnapshotTests(unittest.TestCase):
    def test_source_is_public_copy3_only(self):
        src = MANIFEST["source"]
        self.assertEqual(src["repository"], "ahmadnezhadhosseini64-cloud/palang-footprint-lab")
        self.assertEqual(src["pull_request"], 7)
        self.assertEqual(src["head_sha"], "d4f5a48d4906927d20727b66a2aa6f8c3747f056")
        self.assertEqual(src["source_visibility"], "PUBLIC_COPY3_PROPOSAL")
        assert_public_only(self, json.dumps(MANIFEST, sort_keys=True))

    def test_snapshot_files_match_recorded_master_blobs_and_are_sanitized(self):
        self.assertEqual(len(MANIFEST["files"]), 4)
        for item in MANIFEST["files"]:
            p = ROOT / item["master_path"]
            actual = git_blob_sha(p)
            self.assertEqual(actual, item["master_git_blob_sha"], item["master_path"])
            if item["matches"]:
                self.assertEqual(actual, item["source_git_blob_sha"], item["source_path"])
            else:
                self.assertIn("privacy-sanitized public derivative", item["transformation"])
            assert_public_only(self, p.read_text(encoding="utf-8"))

    def test_sanitized_extraction_manifest_is_public_and_self_consistent(self):
        p = PACKAGE / "RAHM-EXTRACTION-MANIFEST.json"
        self.assertEqual(git_blob_sha(p), "171d1fa41be884226e0faedbea2e9abf1e41f953")
        self.assertEqual(EXTRACTION["source"]["repository"], "ahmadnezhadhosseini64-cloud/palang-footprint-lab")
        assert_public_only(self, json.dumps(EXTRACTION, sort_keys=True))

    def test_snapshot_is_not_a_new_root_or_queue_and_excludes_private_data(self):
        self.assertIn("POINT-0/GOLDEN → CURRENT-145 → NEXT-051", MANIFEST["parent"])
        self.assertIn("No private RAHM repository", MANIFEST["privacy_boundary"])
        self.assertEqual(MANIFEST["root_policy"].split(";")[0],
                         "snapshot and mirror evidence only")

if __name__ == "__main__":
    unittest.main()
