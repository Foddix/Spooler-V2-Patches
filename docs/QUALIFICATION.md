# Qualification checklist (not executed)

Use a disposable isolated test instance first. No production inventory, real
credentials or printer connection is needed for offline qualification. Record
exact source revision, patch digests, firmware version, test data and outcomes.

## Offline gates

- Apply the pinned base and supplemental patches in documented order; run all
  CI stages. Reverse the supplemental patches in reverse order and verify the
  original review helper restores the pinned tree.
- Exercise interruptions at each journal checkpoint, changed spool mapping,
  changed density, repeated filenames, corrupt records and concurrent samples.
  Expect identical frozen quantities and identities, one history entry and
  one local ledger obligation per intended deduction.
- Existing history without a journal is ambiguous: expect refusal, unchanged
  history/ledger and retained active identity. Reconcile maintenance and remote
  receipts manually; never infer delivery from history alone.
- Pending/corrupt journal must reject portable backup and restore. For disaster
  recovery stop all writers and retain a consistent full data-directory copy.
- Simulate uncertain remote acknowledgements with a fake inventory server.
  Do not assume retry is safe; compare server receipts before resuming.

## Hardware gates (separate authorization required)

Prerequisites: successful offline CI, reviewed source, verified backup and
restore plan, idle test printer, isolated test inventory, recorded firmware
and writer versions, no queued or in-flight deductions on either writer.

1. Record starting inventory and maintenance totals. Run a small known job with
   one writer only. Compare telemetry, local ledger, history and remote receipts.
2. Repeat with a tray change and with a second job of the same filename. Expect
   distinct print identities and correct per-spool amounts.
3. Simulate a service interruption on the test host, not a printer power cut.
   Restart with the same data directory and verify frozen amounts and receipts.
4. Test handover only after both writers are idle and their queues reconciled.
   Verify the previous writer cannot create new obligations for the next job.
5. Stop immediately on duplicate debit, missing receipt, mismatched identity,
   corrupt journal, unexpected movement or unexpected device state. Preserve
   logs and all data; disable further inventory writes before investigation.

Rollback: stop both writers, preserve the current data and remote receipts,
reconcile all pending and uncertain movements, and restore the known-good source
and compatible data only after review. Source reversal cannot reverse remote
inventory movements. Never restore an older backup over unaccounted receipts.
No hardware test, production migration or rollback is claimed here.
