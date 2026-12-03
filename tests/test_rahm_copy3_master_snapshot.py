"""Verify the exact RAHM-to-MASTER snapshot of the Copy3 PR #7 public input."""
import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "docs" / "source-snapshots" / "RAHM-COPY3-PR7-PL-EXTRACTION-20261204"
MANIFEST = json.loads((PACKAGE / "MASTER-MIRROR-MANIFEST.json").read_text(encoding="utf-8"))

def git_blob_sha(path: Path) -> str:
    data = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()

class RahmCopy3MasterSnapshotTests(unittest.TestCase):
    def test_source_is_verified_rahm_pr13_exact_head(self):
        src = MANIFEST["source"]
        self.assertEqual(src["repository"], "ahmadnezhadhosseini64-cloud/palang-footprint")
        self.assertEqual(src["pull_request"], 13)
        self.assertEqual(src["head_sha"], "aa5a68065659f86dd398bf9577905d26cb88b662")
        self.assertEqual(src["workflow_run_id"], 47216003564)
        self.assertEqual(src["workflow_status"], "SUCCESS")
        self.assertEqual(src["test_count"], 195)
        self.assertEqual(src["clean_workspace_test_count"], 195)
        self.assertEqual(src["source_manifest_blob_sha"], "04d2f924531fc34023073cf6d0f969583f394edb")

    def test_all_four_rahm_snapshot_files_are_exact_in_master(self):
        self.assertEqual(len(MANIFEST["files"]), 4)
        for item in MANIFEST["files"]:
            p = ROOT / item["master_path"]
            actual = git_blob_sha(p)
            self.assertEqual(actual, item["rahm_git_blob_sha"], item["source_path"])
            self.assertEqual(actual, item["master_git_blob_sha"], item["master_path"])
            self.assertTrue(item["matches"])

    def test_rahm_extraction_manifest_is_mirrored_byte_for_byte(self):
        p = PACKAGE / "RAHM-EXTRACTION-MANIFEST.json"
        self.assertEqual(git_blob_sha(p), "04d2f924531fc34023073cf6d0f969583f394edb")

    def test_snapshot_is_not_a_new_root_or_queue_and_excludes_private_data(self):
        self.assertIn("POINT-0/GOLDEN → CURRENT-145 → NEXT-051", MANIFEST["parent"])
        self.assertIn("no raw IN/OUT", MANIFEST["privacy_boundary"])
        self.assertEqual(MANIFEST["root_policy"].split(";")[0],
                         "snapshot and mirror evidence only")
        for item in MANIFEST["files"]:
            data = (ROOT / item["master_path"]).read_text(encoding="utf-8")
            self.assertNotIn("PALANG_MAIN_READ_TOKEN", data)
            self.assertNotIn("-----BEGIN PRIVATE KEY-----", data)

if __name__ == "__main__":
    unittest.main()
