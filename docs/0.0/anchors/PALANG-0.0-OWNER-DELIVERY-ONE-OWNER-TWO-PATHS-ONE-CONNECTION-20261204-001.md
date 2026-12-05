# 0.0 — One owner, two paths, one connection (MASTER mirror)

- Stable ID: PALANG-0.0-OWNER-DELIVERY-ONE-OWNER-TWO-PATHS-ONE-CONNECTION-20261204-001
- Parent: POINT-0/GOLDEN → CURRENT-145 → sole NEXT-051 → existing GPR
- Canonical MAIN anchor: docs/0.0/anchors/PALANG-0.0-OWNER-DELIVERY-ONE-OWNER-TWO-PATHS-ONE-CONNECTION-20261204-001.md
- Behavior Observatory source: MAIN PR #235 owner-rescue mission.
- Owner: احمد نژادحسینی
- Connection ID: PALANG-CONNECTION-POINT0-MAIN-TIME-PRPL-GPR-TASKENGINE-001
- Status: proposal mirror; not merged into MASTER main.

## Governing principle

**ONE OWNER · TWO PATHS · ONE CONNECTION**

One owner decision surface; two independent transfer paths OUT and IN; one shared GPR connection and ON/OFF/ERROR_OFF state. No new root, queue, bridge, or authority.

OUT = PL → MAIN; IN = MAIN → PL (direction names from PL endpoint). Each path has its own fresh secure authorization, manifest, scope, exact refs/SHAs, independent read-back and receipt. One path never proves the other.

A single consolidated owner decision may cover both manifests and the exact merge target only if a protected owner-side mechanism cryptographically binds and validates all fields. Current GPR requires direction-specific fresh authorization; until secure compound authorization is implemented and negatively tested, OUT and IN remain separate secure authorizations, presented together in one owner package.

ON does not bypass authorization. OFF blocks both directions and preserves receipts. ERROR_OFF blocks both on any mismatch, stale SHA, missing receipt, failed test or failed read-back. Production enforcement remains NOT VERIFIED.

Merge follows PL/RAHM validation, MASTER rescue/cold-start, exact-head CI and independent read-back, then the owner's exact-target authorization. Merge never substitutes for validation. No merge or production ON is claimed.
