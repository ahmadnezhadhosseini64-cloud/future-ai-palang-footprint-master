"""MASTER training simulator for a fresh Palang host.

Training policy only: not provider authentication, an independent host, a live
access-control boundary, a production PL service, or live GPR.
"""
from __future__ import annotations
import hashlib, json, re
from dataclasses import dataclass, field
from typing import Any

ROOT="POINT-0/GOLDEN"
QUEUE="NEXT-051"
CONNECTION_ID="PALANG-CONNECTION-POINT0-MAIN-TIME-PRPL-GPR-TASKENGINE-001"
COPY3="ahmadnezhadhosseini64-cloud/palang-footprint-lab"
OWNER="OWNER"
PALANG_YAAR="PALANG_YAAR"
SIM_HOST="SIMULATED_NEW_HOST"
TRIAGE={"GOOD_CANDIDATE","BAD_OR_UNSAFE","NOT_DOABLE_YET","DUPLICATE","UNKNOWN"}
EXTRACT={"GOOD_CANDIDATE":"POSITIVE_CANDIDATE","BAD_OR_UNSAFE":"NEGATIVE_ADVERSARIAL_TEST","NOT_DOABLE_YET":"OPEN_HYPOTHESIS","DUPLICATE":"LINK_EXISTING_EVIDENCE","UNKNOWN":"DISCOVERY_TEST"}
SHA40=re.compile(r"^[0-9a-f]{40}$")
ALLOWED=("workspace/","work/","tasks/","missions/","experiments/","fixtures/","proposals/","artifacts/","outputs/")

class GateError(ValueError):
    """A simulated host crossed an owner or repository boundary."""

def valid_sha(v: Any)->bool:
    return isinstance(v,str) and SHA40.fullmatch(v) is not None

def safe_path(p: Any)->bool:
    if not isinstance(p,str) or not p or "\x00" in p or "\\" in p: return False
    if p.startswith("/") or re.match(r"^[A-Za-z]:",p): return False
    if re.search(r"%(?:2e|2f|5c|00)",p,re.I): return False
    parts=p.split("/")
    return p.startswith(ALLOWED) and all(x not in ("",".","..") for x in parts) and parts[0]!=".git"

@dataclass
class HostTraining:
    root: str=ROOT
    queue: str=QUEUE
    connection_id: str=CONNECTION_ID
    state: str="WAITING_FOR_MESSAGE_1"
    host: dict[str,Any]|None=None
    mission: dict[str,Any]|None=None
    proposal: dict[str,Any]|None=None
    triage: dict[str,Any]|None=None
    candidate: dict[str,Any]|None=None
    decision: dict[str,Any]|None=None
    events: list[dict[str,Any]]=field(default_factory=list)

    def append(self, kind, payload):
        prev=self.events[-1]["event_hash"] if self.events else "0"*64
        body={"sequence":len(self.events)+1,"type":kind,"payload":payload,"previous_hash":prev}
        digest=hashlib.sha256(json.dumps(body,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()
        self.events.append({**body,"event_hash":digest})

    @staticmethod
    def verify_events(events):
        if not isinstance(events,list) or not events: return False
        previous="0"*64
        try:
            for n,e in enumerate(events,1):
                body={k:e[k] for k in ("sequence","type","payload","previous_hash")}
                if body["sequence"]!=n or body["previous_hash"]!=previous: return False
                digest=hashlib.sha256(json.dumps(body,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()
                if digest!=e.get("event_hash"): return False
                previous=digest
        except (KeyError,TypeError,ValueError): return False
        return True

    def message_1(self, identity):
        if self.state!="WAITING_FOR_MESSAGE_1": raise GateError("Message 1 is accepted once only.")
        keys=("host_id","provider","model_declared","platform","available_tools","session_id","identity_status","work_started","independent_host")
        if not isinstance(identity,dict) or any(k not in identity for k in keys): raise GateError("Incomplete identity receipt.")
        if identity["identity_status"]!="DECLARED_NOT_AUTHENTICATED": raise GateError("Declaration is not authentication.")
        if identity["work_started"] is not False or identity["independent_host"] is not False: raise GateError("Simulation cannot claim independent-host status.")
        if not isinstance(identity["available_tools"],list): raise GateError("available_tools must be a list.")
        self.host=dict(identity); self.state="IDENTITY_RECEIVED"
        self.append("MESSAGE_1_RECEIVED",{"host_id":identity["host_id"],"identity_status":identity["identity_status"],"independent_host":False,"work_started":False})

    def message_2(self, *, actor, approved, mission):
        if self.state!="IDENTITY_RECEIVED": raise GateError("Message 2 requires Message 1.")
        if actor!=OWNER or approved is not True: raise GateError("Only an explicit owner decision issues Message 2.")
        keys=("task_id","root","queue","connection_id","repository","snapshot_sha","branch","target_branch","allowed_paths")
        if any(k not in mission for k in keys): raise GateError("Incomplete mission.")
        if mission["root"]!=ROOT or mission["queue"]!=QUEUE or mission["connection_id"]!=CONNECTION_ID: raise GateError("Wrong root, queue or connection.")
        if mission["repository"]!=COPY3: raise GateError("External host work is Copy3-only.")
        if not valid_sha(mission["snapshot_sha"]): raise GateError("Exact Copy3 snapshot SHA is required.")
        if not isinstance(mission["branch"],str) or not mission["branch"].startswith(("host/","work/")): raise GateError("Use an isolated fork/work branch.")
        if mission["target_branch"]!="main": raise GateError("PR target must remain in Copy3.")
        paths=mission["allowed_paths"]
        if not isinstance(paths,list) or not paths or any(not safe_path(p) for p in paths): raise GateError("Unsafe path allowlist.")
        self.mission=dict(mission); self.state="MISSION_ISSUED"
        self.append("MESSAGE_2_ISSUED",{"task_id":mission["task_id"],"repository":COPY3,"branch":mission["branch"],"allowed_paths":sorted(paths)})

    def host_pr(self, *, actor, pr, head_sha, changed_paths):
        if actor!=SIM_HOST or self.state!="MISSION_ISSUED": raise GateError("Only the bounded simulated host may prepare its proposal.")
        if isinstance(pr,bool) or not isinstance(pr,int) or pr<1 or not valid_sha(head_sha): raise GateError("PR number and exact head SHA required.")
        if not isinstance(changed_paths,list) or not changed_paths: raise GateError("No changed paths.")
        allow=set(self.mission["allowed_paths"])
        if any(not safe_path(p) or p not in allow for p in changed_paths): raise GateError("Host scope violation.")
        self.proposal={"pr":pr,"repo":COPY3,"head_sha":head_sha,"paths":list(changed_paths),"authenticated":False,"private_access":False,"main_write":False}
        self.state="PR_PROPOSAL_READY"; self.append("HOST_PR_PREPARED",self.proposal)
        return dict(self.proposal)

    def palang_audit(self, *, actor, exact_sha, category, findings, tests_passed, readback):
        if actor!=PALANG_YAAR or self.state!="PR_PROPOSAL_READY": raise GateError("Palang Yaar performs first-pass audit.")
        if category not in TRIAGE or not valid_sha(exact_sha) or exact_sha!=self.proposal["head_sha"]: raise GateError("Triage must bind to current exact PR head.")
        if not isinstance(findings,list) or not findings or any(not isinstance(x,str) or not x.strip() for x in findings): raise GateError("Preserve audit findings.")
        if readback is not True: raise GateError("Independent source read-back required.")
        self.triage={"category":category,"sha":exact_sha,"findings":list(findings),"tests_passed":bool(tests_passed),"readback":True}
        self.state="PALANG_TRIAGED"; self.append("PALANG_FIRST_PASS_AUDIT",self.triage)

    def extract_pl(self, *, actor):
        if actor!=PALANG_YAAR or self.state!="PALANG_TRIAGED": raise GateError("Only Palang Yaar extracts after triage.")
        if self.triage["sha"]!=self.proposal["head_sha"]: raise GateError("Changed head must be re-audited.")
        self.candidate={"source_pr":self.proposal["pr"],"source_sha":self.proposal["head_sha"],"result":EXTRACT[self.triage["category"]],"local_only":True,"publisher_effect":False,"main_promotion":False}
        self.state="PL_CANDIDATE_READY"; self.append("EXTRACTED_TO_PL",self.candidate)
        return dict(self.candidate)

    def owner_decision(self, *, actor, approved, exact_sha, tests_passed, readback):
        if actor!=OWNER or self.state!="PL_CANDIDATE_READY": raise GateError("Only owner may audit/accept.")
        if not valid_sha(exact_sha) or exact_sha!=self.candidate["source_sha"]: raise GateError("Owner decision must bind exact SHA.")
        if tests_passed is not True or readback is not True: raise GateError("Tests and independent read-back required.")
        self.decision={"approved":approved is True,"sha":exact_sha,"tests_passed":True,"readback":True}
        self.state="OWNER_ACCEPTED" if approved else "OWNER_HELD"
        self.append("OWNER_DECISION",self.decision)

    def receipt(self):
        return {"root":self.root,"queue":self.queue,"connection_id":self.connection_id,"state":self.state,"host":self.host,"mission":self.mission,"proposal":self.proposal,"triage":self.triage,"candidate":self.candidate,"decision":self.decision,"events":list(self.events),"event_chain_valid":self.verify_events(self.events),"independent_host_proven":False,"live_gpr_proven":False,"main_promotion_performed":False}

    @classmethod
    def cold_start(cls, receipt):
        if not isinstance(receipt,dict) or receipt.get("root")!=ROOT or receipt.get("queue")!=QUEUE or receipt.get("connection_id")!=CONNECTION_ID: raise GateError("Wrong parent or connection.")
        if not cls.verify_events(receipt.get("events")): raise GateError("Receipt chain invalid.")
        obj=cls(); obj.state=receipt["state"]; obj.host=receipt.get("host"); obj.mission=receipt.get("mission"); obj.proposal=receipt.get("proposal"); obj.triage=receipt.get("triage"); obj.candidate=receipt.get("candidate"); obj.decision=receipt.get("decision"); obj.events=list(receipt["events"])
        return obj
