# POINT-STAR — Copy2 hardening exact-head CI receipt

- Receipt ID: `PALANG-POINT-STAR-ERROR-LATCH-PATH-COPY2-PR30-20261202-001`
- Parent: `POINT-0/GOLDEN → CURRENT-145 → sole NEXT-051 → POINT-STAR → existing GPR`
- Point ID: `PALANG-POINT-STAR-20261202-001`
- Shared Connection ID: `PALANG-CONNECTION-POINT0-MAIN-TIME-PRPL-GPR-TASKENGINE-001`
- Copy2 PR: [#30 — sticky ERROR_OFF and external-agent path hardening](https://github.com/ahmadnezhadhosseini64-cloud/palang-footprint/pull/30)
- Exact tested head SHA: `f1eb6840b06dd3c4175b267d76ce28ff71c7eedc`
- Copy2 merge SHA: `beb11599ade5e38a157cf37d9bd95cf4648e9ab5`
- Source code blob after merge: `53f02801848c3bfb1f9d7cd83d4c56b39e9dfacc`
- Test blob after merge: `072dba53a06fe3e8db7c4d62d72a15fad6851d26`
- Updated model-note blob after merge: `32ce719983cdd4ba38a14bbe91963e2c6ad2ab38`
- Workflow: `Palang GPR fail-closed PR gate`
- Run: `46842337112`
- Job: `143325861497`
- Runner: GitHub-hosted Ubuntu; Python 3.12.16
- Job conclusion: `success`; PR event identity gate: `PASS`

## Exact test result

- Complete suite: **63 tests PASS**, `Ran 63 tests`, `OK`.
- New latch test: `test_error_off_switch_latch_is_not_downgraded_after_reconnect` — PASS.
- New path-scope test: `test_rejects_windows_and_encoded_path_traversal` — PASS.
- Existing split-connectivity, reconnect, role-authority, PR-envelope, one-step movement and shared-switch cases also passed.
- Exact PR repository, base `main`, and tested head SHA were printed PASS by the workflow event guard.
- Job steps for checkout exact event commit, Python setup, test suite and read-only event guard all concluded success. The job log was independently fetched and inspected.

## Time binding

- Test result line: `2026-12-02T08:33:21.2346842Z` UTC.
- Same instant in Asia/Tehran: `2026-12-02T12:03:21.2346842+03:30`.
- PR merge commit created: `2026-12-02T08:33:46Z` UTC = `2026-12-02T12:03:46+03:30` Tehran.
- Source/type: GitHub Actions hosted-runner log and Git commit metadata. These are execution/commit times, not client-send time.

## What this proves

1. An existing `ERROR_OFF` latch is preserved as `ERROR_OFF` when client/repository connectivity is restored; reconnect cannot silently downgrade the latch to plain `OFF`.
2. Owner-admitted external-agent proposal scopes reject POSIX traversal, Windows drive/UNC/backslash paths, empty/dot components and percent-encoded traversal tokens.
3. The policy tests pass on the exact immutable PR head, and the same tested change was merged to Copy2 main.

## What this does not prove

This is a deterministic policy-evaluator and fixture-test result. It does not prove a persistent production switch, a physical client-internet outage, live Publisher Effect OUT/IN, a filesystem sandbox, authenticated identity service, or live PR→PL execution. The model's safe default remains OFF; production endpoint state remains NOT VERIFIED. Only the owner may authorize same-connection ON after recovery proof.
