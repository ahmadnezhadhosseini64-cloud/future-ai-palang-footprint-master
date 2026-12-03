# MASTER Training Laboratory — Palang Yaar as Supervisor and New-Host Simulator

- Stable ID: `PALANG-YAAR-HOST-TRAINING-AND-INDEPENDENT-ADMISSION-001`
- Parent: `POINT-0/GOLDEN → CURRENT-145 → sole NEXT-051`
- Shared Connection ID: `PALANG-CONNECTION-POINT0-MAIN-TIME-PRPL-GPR-TASKENGINE-001`
- Owner / architect / final MAIN authority: Ahmad Nezhadhosseini.
- Technical supervisor and first-pass auditor: Palang Yaar.
- Status: training simulation and exact-source tests; external independent host admission remains NOT VERIFIED.

## 1. MASTER's additive training role

MASTER remains the foundational reference mirror. This proposal adds an isolated training and validation school for the Palang host-entry process. It does not change the default branch, make MASTER a host's writable workspace, create another root, or grant any contributor authority.

## 2. Staged route

1. **Copy3 — open proposal intake:** any contributor may submit a public proposal PR without prior admission. Submission does not authenticate the contributor or grant PL access. Palang Yaar inspects the actual source and performs first-pass triage for every new PR/head SHA.
2. **MASTER — training and independent validation:** test source provenance, owner intent, permissions, positive/negative scenarios, receipts and cold-start. MASTER is a reference/training environment, not production authority.
3. **RAHM / Copy2 — PL engineering:** Palang Yaar extracts the selected candidate, unsafe case, unknown hypothesis or duplicate link into the private isolated lab; executes and pressure-tests it; preserves failure and escape versions; returns evidence.
4. **MAIN — owner decision:** the evidence package is presented to the owner. Only the owner may decide whether the project belongs in MAIN and approve the exact PR/head SHA and scope. No automatic transfer or merge.

## 3. Palang Yaar's dual training role

- **Supervisor/auditor:** inspect actual source, challenge the host proposal, test the exact SHA, preserve counter-evidence, extract into PL, and prepare the owner package.
- **Simulated new host:** start from a fresh Message 1 receipt with only declared capabilities, wait for an owner-bound Message 2, work only inside a bounded Copy3 fork scope, and return a PR-shaped proposal with exact SHA and tests.

The simulated host uses the declared label `GPT-6 / ChatGPT`, but its receipt explicitly says `DECLARED_NOT_AUTHENTICATED`, `independent_host=false`, and `session_id=NOT_EXPOSED_BY_PLATFORM`. This is a role simulation by the current assistant, not a second model, account, provider identity, machine, or proof of host diversity.

## 4. Message 1 and Message 2

**Message 1 — identity/capability only:** host ID, provider/model declared, platform, available tools, repository access actually tested, session reference if exposed, `DECLARED_NOT_AUTHENTICATED`, and `work_started=false`. A declaration is not authentication.

**Message 2 — owner-bound task:** issued only after the owner has reviewed Message 1. It pins the single POINT-0 root, NEXT-051, shared Connection ID, Copy3 repository, exact snapshot SHA, fork/branch, allowed and forbidden paths, task outcome, tests, expiry/revocation and recovery receipt.

No work starts between the two messages. An owner rejection leaves the host outside the task.

## 5. Host permissions

The host may prepare a proposal within its own Copy3 fork and submit a PR to Copy3. It cannot access or write MAIN, Copy1, MASTER, Copy2/RAHM or secrets; change the root or host policy; change GPR state; create/execute PL tasks; self-audit; merge; or promote.

## 6. Palang Yaar's first-pass audit and PL extraction

For each new PR and changed head SHA, Palang Yaar:
- reads the complete diff, sources and context;
- classifies GOOD_CANDIDATE, BAD_OR_UNSAFE, NOT_DOABLE_YET, DUPLICATE or UNKNOWN;
- preserves positive, negative and contradictory evidence;
- extracts useful candidates, adversarial tests, hypotheses and duplicate links into PL;
- runs tests/read-back on the exact source SHA;
- never interprets a mock or self-simulation as independent-host proof.

## 7. Q11 Iceberg review

MASTER training applies Q11 to both sides:
- human: exact words, owner-stated intent, context, expectations, relevant needs/values, self-reported affect, cognitive load and unknowns;
- AI/host: visible response/effects, actual retrieval, model/tool boundaries, assumptions, provenance, uncertainty and failure modes.

Each statement is labeled OBSERVED, OWNER_REPORTED, EXTERNALLY_VERIFIED, INFERENCE, HYPOTHESIS or UNKNOWN. Do not diagnose emotion from appearance, voice or punctuation alone. Do not record hidden chain-of-thought or claim access to private thoughts.

## 8. Required training tests

The MASTER simulator includes Message 1/2 separation, owner-only mission issuance, single-root/queue/Connection ID validation, Copy3-only target and path allowlist, no private access, exact-head Palang triage, bad proposal retention, unknown hypotheses, owner-only audit, append-only receipts, tamper detection and cold-start recovery.

Command: `python -m unittest discover -s tests -p 'test_host_training_simulation.py' -v`.

## 9. Readiness gate for the first real host

The simulator does not admit a real host. Before the first real admission, the owner package must contain:
- public Copy3 intake PR and exact current head SHA;
- exact fork-only workflow and verified PR restrictions;
- independent review of Copy3 gateway code and workflow;
- a genuine second provider/account/session operating from its own fork;
- positive and negative probes proving it cannot reach private MAIN/MASTER/Copy2/RAHM/Copy1;
- Palang Yaar's exact-head triage and PL extraction;
- exact-SHA tests, receipts and read-back;
- host exit/revocation and a different process/host recovering from the receipt;
- a complete owner decision packet.

The self-host simulator may prepare and validate the protocol, but it does not satisfy the genuine second-host gate. Keep that gate OPEN until independent evidence arrives.

## 10. Decision boundary

This MASTER training branch is a proposal. It does not merge itself, change MAIN, activate live GPR, grant host access, or decide a project is a MAIN project. The owner alone makes those decisions after reviewing exact evidence.
