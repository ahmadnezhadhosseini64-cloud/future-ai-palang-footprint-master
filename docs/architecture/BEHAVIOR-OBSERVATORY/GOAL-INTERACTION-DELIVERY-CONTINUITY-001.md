
# MASTER sanitized training reference — Goal-linked interaction and delivery continuity

- Stable ID: PALANG-GOAL-INTERACTION-DELIVERY-CONTINUITY-2026-12-03-001
- Parent: POINT-0/GOLDEN → CURRENT-145 → sole NEXT-051
- Role: sanitized reference and host-training model; not a new root, queue, ledger or connection.
- Owner authority: the project owner. PL/Palang Yaar performs bounded triage and validation; future hosts are proposal-only until explicitly admitted.

## 1. Shared goal and interaction identity
Every project mission receives one stable goal_id. Every turn receives an interaction_id, turn index, previous-turn link, USER-IN and ASSISTANT-OUT IDs, and exact UTF-8 message digests. Source text is immutable. A summary or behavioral interpretation is a separate field and never replaces the source.

## 2. Privacy boundary
Full raw IN/OUT and delivery payloads stay in private RAHM's existing owner-controlled PR #3 ledger. MASTER stores only this sanitized rule, schemas, tests, links and validation evidence. Never copy raw conversation text, secrets, credentials or private receipts into MASTER or public Copy3.

## 3. Convergence after every output
Compare each OUT with the original acceptance criteria and append results:
- MET
- MISSING
- CONTRADICTED
- UNKNOWN

Record coverage, missing criteria, corrections and the next action. User acceptance remains UNCONFIRMED until a later exact USER-IN provides explicit acceptance/correction/rejection. Silence is never approval.

## 4. Output versions and delivery receipts
An intermediate response is preserved. A later final response appends a new OUT revision linked to the previous OUT ID and digest. Existing versions are not edited. Each delivery attempt binds to exactly one OUT version and SHA-256.

Lifecycle values are separate: PREPARED → SEALED → SENT → ACKED, with timeout/interruption represented as DELIVERY_UNKNOWN. SENT means a send attempt, not client rendering. Only explicit user ACK or independent client evidence proves receipt.

## 5. Reopenable points
A point may reach CLOSED_REOPENABLE when its current stopping criteria are met. New evidence, owner correction or newly discovered defects append REOPENED; it can be revalidated and closed again. Never erase historical failures or closed points.

## 6. Four-repository route and two-way network
Required route:
1. Copy3 receives public proposals.
2. Palang-first PL triage evaluates and selects proposals in private RAHM/Copy2.
3. MASTER receives only sanitized, validated reference/training material.
4. MAIN receives a bounded canonical proposal for owner review.

The path is bidirectional for information but one-way for authority. Preserve A→B→C→A, A→C→B→A and direct A↔C on the one existing connection. Sender append is not receiver ACK. Missing credentials, endpoints or host access means SKIPPED/BLOCKED, never simulated success.

## 7. Current implementation evidence
- private RAHM proposal: latest tested exact head a224f91898660d9b2e737669c0ba6eefa94ae430; 187/187 tests plus clean-workspace repeat; run [private receipt identifier withheld].
- private RAHM proposal: fail-closed delivery state machine; 8 exact-head tests passed; the durable receipts are bound to the same PR #3 ledger through PR #13.
- Copy3 PR #7, MASTER PR #10 and MAIN PR #234 remain open Draft proposals; their own evidence/approval conditions apply.
- Current live CL A/B/C transfer is skipped because PRIVATE_READ_CREDENTIAL is missing. External host recovery, live capture, client-render ACK, encryption-at-rest and production GPR remain OPEN / NOT VERIFIED.

## 8. Promotion rule
No MASTER content promotes itself to MAIN. No host or automation self-admits, broadens permission, merges or activates production. Exact-head test success is evidence for that commit only, not owner approval.
