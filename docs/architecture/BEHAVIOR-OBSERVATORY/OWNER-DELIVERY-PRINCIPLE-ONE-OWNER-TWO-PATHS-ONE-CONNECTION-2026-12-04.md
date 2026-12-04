# MASTER mirror — owner delivery principle

- Stable ID: PALANG-OWNER-DELIVERY-PRINCIPLE-2026-12-04-001
- Parent root: POINT-0/GOLDEN
- Parent chain: POINT-0/GOLDEN → CURRENT-145 → sole NEXT-051 → existing GPR
- Owner: احمد نژادحسینی
- Technical role: Palang Yaar
- Connection ID: PALANG-CONNECTION-POINT0-MAIN-TIME-PRPL-GPR-TASKENGINE-001
- Canonical MAIN owner handover: PR #235, Behavior Observatory mission and its linked 0.0 child anchor.
- MASTER carrier: existing PR #10, branch proposal/point-0-0-common-root-20261202.
- Status: sanitized proposal mirror only; MASTER main is unchanged.

## One owner, two paths, one connection

**ONE OWNER · TWO PATHS · ONE CONNECTION** is the governing delivery principle.

- One owner decision surface. The owner retains final authority over authorization, acceptance, protected merge and promotion.
- Two paths: OUT and IN are distinct, independently scoped, authorized, validated and receipted operations.
- One connection: both paths share the existing Connection ID and shared ON/OFF/ERROR_OFF state. No parallel connection, bridge, queue or root.
- One complete owner handover: Palang Yaar correlates all repository/PR refs, exact SHAs, manifests, tests, CI, independent read-backs, permissions, blockers, rollback and recovery into one packet.

Direction labels are defined from the PL endpoint: OUT = PL → MAIN (result/evidence proposal); IN = MAIN → PL (scoped task/input). One direction never proves the other. Each direction requires a fresh secure authorization under the current GPR contract and its own independent receipt.

## Compound owner authorization boundary

The intended single owner decision may authorize both direction manifests and the exact merge target only if a protected owner-side mechanism cryptographically binds and validates the full endpoint/ref/SHA/scope/expiry/nonce/target set. The current GPR contract requires fresh direction-specific authorization. Until secure compound authorization is implemented and negatively tested, OUT and IN remain separate secure authorization operations, even when presented together in one owner packet. Chat messages, PR reviews and passing tests are not cryptographic authorization.

## ON/OFF and merge

ON permits only independently authorized work on both paths; OFF stops both and preserves history; ERROR_OFF stops both on any mismatch or missing proof. Production enforcement remains NOT VERIFIED. Merge is downstream of PL/RAHM validation, MASTER rescue/cold-start comparison, exact-head CI and independent read-back, followed by the owner's exact-target authorization. No host merges or promotes.

## Open gates

- Independent MASTER Rescue implementation and cold-start recovery.
- Real GPR OUT and IN transfers with separate authenticated receipts and independent read-back.
- Exact-head CI and reliable artifact publication.
- Secure owner-side compound authorization; until then direction-specific authorizations remain.
- No production ON and no merge are claimed by this mirror.

This file is a sanitized reference mirror of the canonical MAIN principle. It does not import private RAHM payloads or grant MASTER write/merge authority.


## 0.0 child anchor

The matching MASTER 0.0 child anchor is [PALANG-0.0-OWNER-DELIVERY-ONE-OWNER-TWO-PATHS-ONE-CONNECTION-20261204-001](../../0.0/anchors/PALANG-0.0-OWNER-DELIVERY-ONE-OWNER-TWO-PATHS-ONE-CONNECTION-20261204-001.md). It is a sanitized proposal mirror of the canonical MAIN child under the same POINT-0/GOLDEN root and NEXT-051 queue.
