import sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"training"))
from palang_host_training import COPY3,CONNECTION_ID,OWNER,PALANG_YAAR,SIM_HOST,GateError,HostTraining

SHA="a"*40
PATH="workspace/proposals/host-one-proposal.md"
def identity():
    return {"host_id":"palang-yar-self-host-simulation-001","provider":"OpenAI","model_declared":"GPT-6","platform":"ChatGPT","session_id":"NOT_EXPOSED_BY_PLATFORM","available_tools":["GitHub read/write integration","isolated Python"],"identity_status":"DECLARED_NOT_AUTHENTICATED","work_started":False,"independent_host":False}
def mission():
    return {"task_id":"host-training-q11-001","root":"POINT-0/GOLDEN","queue":"NEXT-051","connection_id":CONNECTION_ID,"repository":COPY3,"snapshot_sha":SHA,"branch":"host/palang-yar-simulation-001","target_branch":"main","allowed_paths":[PATH]}
class MasterHostTrainingTests(unittest.TestCase):
    def setUp(self): self.lab=HostTraining()
    def admit(self):
        self.lab.message_1(identity()); self.lab.message_2(actor=OWNER,approved=True,mission=mission())
    def proposal(self):
        self.admit(); return self.lab.host_pr(actor=SIM_HOST,pr=9001,head_sha=SHA,changed_paths=[PATH])
    def test_self_host_is_marked_simulated_and_not_authenticated(self):
        self.lab.message_1(identity()); self.assertFalse(self.lab.host["independent_host"]); self.assertEqual(self.lab.host["identity_status"],"DECLARED_NOT_AUTHENTICATED")
    def test_message_2_requires_owner_decision(self):
        self.lab.message_1(identity())
        with self.assertRaises(GateError): self.lab.message_2(actor=SIM_HOST,approved=True,mission=mission())
    def test_wrong_root_or_parallel_connection_rejected(self):
        self.lab.message_1(identity()); m=mission(); m["connection_id"]="NEW-LINE"
        with self.assertRaises(GateError): self.lab.message_2(actor=OWNER,approved=True,mission=m)
    def test_host_mission_must_target_copy3_only(self):
        self.lab.message_1(identity()); m=mission(); m["repository"]="owner/private-main"
        with self.assertRaises(GateError): self.lab.message_2(actor=OWNER,approved=True,mission=m)
    def test_path_traversal_and_control_paths_rejected(self):
        for p in ("../../MAIN/README.md",".github/workflows/a.yml","workspace/%2e%2e/main.txt","/etc/passwd"):
            lab=HostTraining()
            lab.message_1(identity()); m=mission(); m["allowed_paths"]=[p]
            with self.subTest(path=p), self.assertRaises(GateError): lab.message_2(actor=OWNER,approved=True,mission=m)
    def test_host_can_prepare_only_copy3_pr_proposal(self):
        r=self.proposal(); self.assertEqual(r["repo"],COPY3); self.assertFalse(r["authenticated"]); self.assertFalse(r["private_access"]); self.assertFalse(r["main_write"])
    def test_host_cannot_expand_paths_after_message_2(self):
        self.admit()
        with self.assertRaises(GateError): self.lab.host_pr(actor=SIM_HOST,pr=9002,head_sha=SHA,changed_paths=["docs/0.0/root.md"])
    def test_only_palang_yar_performs_first_audit(self):
        self.proposal()
        with self.assertRaises(GateError): self.lab.palang_audit(actor=SIM_HOST,exact_sha=SHA,category="GOOD_CANDIDATE",findings=["x"],tests_passed=True,readback=True)
    def test_audit_requires_current_exact_pr_head(self):
        self.proposal()
        with self.assertRaises(GateError): self.lab.palang_audit(actor=PALANG_YAAR,exact_sha="b"*40,category="GOOD_CANDIDATE",findings=["stale"],tests_passed=True,readback=True)
    def test_bad_proposal_is_extracted_as_adversarial_test(self):
        self.proposal(); self.lab.palang_audit(actor=PALANG_YAAR,exact_sha=SHA,category="BAD_OR_UNSAFE",findings=["unsafe control path"],tests_passed=False,readback=True)
        r=self.lab.extract_pl(actor=PALANG_YAAR); self.assertEqual(r["result"],"NEGATIVE_ADVERSARIAL_TEST"); self.assertTrue(r["local_only"]); self.assertFalse(r["publisher_effect"])
    def test_unknown_remains_discovery_test(self):
        self.proposal(); self.lab.palang_audit(actor=PALANG_YAAR,exact_sha=SHA,category="UNKNOWN",findings=["evidence incomplete"],tests_passed=False,readback=True)
        self.assertEqual(self.lab.extract_pl(actor=PALANG_YAAR)["result"],"DISCOVERY_TEST")
    def test_full_self_host_training_cycle_returns_to_owner(self):
        self.proposal(); self.lab.palang_audit(actor=PALANG_YAAR,exact_sha=SHA,category="GOOD_CANDIDATE",findings=["scope matches"],tests_passed=True,readback=True); self.lab.extract_pl(actor=PALANG_YAAR)
        self.lab.owner_decision(actor=OWNER,approved=True,exact_sha=SHA,tests_passed=True,readback=True)
        r=self.lab.receipt(); self.assertEqual(r["state"],"OWNER_ACCEPTED"); self.assertFalse(r["independent_host_proven"]); self.assertFalse(r["live_gpr_proven"]); self.assertFalse(r["main_promotion_performed"])
    def test_cold_start_recovers_exact_receipt(self):
        self.proposal(); self.lab.palang_audit(actor=PALANG_YAAR,exact_sha=SHA,category="NOT_DOABLE_YET",findings=["missing capability"],tests_passed=False,readback=True); self.lab.extract_pl(actor=PALANG_YAAR)
        recovered=HostTraining.cold_start(self.lab.receipt()); self.assertEqual(recovered.state,"PL_CANDIDATE_READY"); self.assertEqual(recovered.candidate["source_sha"],SHA)
    def test_cold_start_rejects_tampered_receipt(self):
        self.proposal(); r=self.lab.receipt(); r["events"][0]["payload"]["host_id"]="forged"
        with self.assertRaises(GateError): HostTraining.cold_start(r)
    def test_palangs_audit_cannot_promote_to_main(self):
        self.proposal(); self.lab.palang_audit(actor=PALANG_YAAR,exact_sha=SHA,category="GOOD_CANDIDATE",findings=["ok"],tests_passed=True,readback=True); self.lab.extract_pl(actor=PALANG_YAAR)
        self.assertIsNone(self.lab.decision)
    def test_palanyaar_cannot_make_owner_decision(self):
        self.proposal(); self.lab.palang_audit(actor=PALANG_YAAR,exact_sha=SHA,category="GOOD_CANDIDATE",findings=["ok"],tests_passed=True,readback=True); self.lab.extract_pl(actor=PALANG_YAAR)
        with self.assertRaises(GateError): self.lab.owner_decision(actor=PALANG_YAAR,approved=True,exact_sha=SHA,tests_passed=True,readback=True)
if __name__=="__main__": unittest.main(verbosity=2)
