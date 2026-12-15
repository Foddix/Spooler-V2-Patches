# Spooler V2 Patches

**Experimental source patch for offline evaluation.** This project
adds three changes to [Spooler](https://github.com/spooler-v2/spooler-v2/tree/6d68565a2a367c856c5a065a0552f91b8c1abe17).
It targets one exact revision. It has not been installed on a printer or a
production Spooler service.

| Setting | Default | Effect |
| --- | --- | --- |
| Filament deductions | Spooler | Select an external writer for one printer to prevent new Spooler debits for its jobs. Recorded usage, known spool shares and prior ledger rows are retained. |
| Moonraker HTTP port | 7125 | Set a port from 1 to 65535, including 80 for an HTTP reverse proxy. REST calls and uploads use the same endpoint. |
| Unknown firmware | Automatic | Missing, blank or `?` readings create no test verdict, saved version or firmware-change alert. |

**Do not switch writers on a live installation using this release.** Spooler
cannot acknowledge the external service's writes. Pausing CC2 Control can
leave usage queued for later delivery. A failed external writer can leave
usage undeducted. See [handover and recovery](docs/TECHNICAL.md).

## Assemble and inspect the source

Use Git and Python 3.12 on Linux in a disposable directory. Start in this
repository. Keep all real data, service credentials and printer networks
outside the test environment. Fetching public sources and dependencies
requires internet access.

```sh
python3 -B -m unittest discover -s tests -v
git clone https://github.com/spooler-v2/spooler-v2.git ../upstream-review
git -C ../upstream-review checkout --detach 6d68565a2a367c856c5a065a0552f91b8c1abe17
python3 -B review.py check ../upstream-review
python3 -B review.py apply ../upstream-review
git -C ../upstream-review diff --cached --stat
```

The patch is staged in the disposable clone. The tool checks the patch digest,
upstream revision and Git trees. It refuses a wrong starting point, local
edits or an unexpected result. It never starts Spooler. The modified tree
includes the build system and frontend sources.

## Roll back the source change

Run this from the same directory while the patch is still staged and unedited.

```sh
python3 -B review.py reverse ../upstream-review
git -C ../upstream-review status --porcelain
```

Success restores the exact original tree and produces no status output. If
a guard rejects the checkout, keep it for inspection and use a separate
clean clone. Do not force a reversal over other work. Reversing source
cannot undo inventory movements. An older build ignores the new settings
and could resume debits. Production rollback and data migration remain
unvalidated.

## Review evidence

- [Review report and reproducible test commands](REVIEW-REPORT.md)
- [Technical contract and handover risks](docs/TECHNICAL.md)
- [Security and privacy](SECURITY.md)
- [Changelog](CHANGELOG.md)
- [Attribution and Corresponding Source](NOTICE.md) · [AGPL version 3](LICENSE)

The pinned upstream source plus this patch form the modified program.
The original review tag was tested privately. Its source link now points
to the public review snapshot. Verify access to the complete Corresponding
Source for every remote user before permitting network use. No upstream
submission or production deployment has been made.

## Supplemental hardening review branch

This branch keeps the original release patch and its exact integrity pins unchanged.
After applying the original patch with `review.py`, apply the follow-up only to
that disposable checkout:

```sh
git -C ../upstream-review apply --index --check "$PWD/patches/hardening-review.patch"
git -C ../upstream-review apply --index "$PWD/patches/hardening-review.patch"
```

The follow-up contains versioned accounting records, strict JSON and quantity
validation, explicit legacy migration, ledger validation and firmware type
checks. It is an integration candidate, not an accepted release. To use the
original reverse helper, first reverse the supplemental patch in the same
staged checkout. Never apply to production or live inventory.

## Related projects

- [Spooler V2](https://github.com/spooler-v2/spooler-v2) — pinned AGPL upstream.
- [Spoolman](https://github.com/Donkie/Spoolman) — external inventory service.
- [Moonraker](https://github.com/Arksine/moonraker) and [Klipper](https://github.com/Klipper3d/klipper) — HTTP API and firmware ecosystem.
- [CC2 Community Firmware / CC2 Control](https://github.com/Neme77/centauri-carbon-2-community) — independent accounting writer.
- [ELEGOO Link](https://github.com/elegooofficial/elegoo-link) and [ELEGOO Slicer](https://github.com/elegooofficial/ElegooSlicer) — protocol and slicer context, not additional dependencies.

These references do not imply endorsement or proven integration.

## Local finalization journal candidate

The `review/finalization-journal` branch additionally stages `patches/finalization-review.patch`
after the hardening patch. It introduces an isolated, replayable journal with actual
history, maintenance, ledger and active-state persistence targets and synthetic
fault injection. **The printer transition path is not yet wired to this journal.**
No crash-recovery or production claim is made for Spooler as a whole. Further work
must integrate the transition path, reconcile legacy partial jobs, ensure queue
and UI behavior, test retention and backup/restore, and qualify power loss and
external writers. Reverse supplemental patches in reverse order before using
the original reverse helper. Keep test data disposable.

## Transition integration candidate

The `review/finalization-integration` branch adds a fourth patch, `patches/finalization-integration.patch`,
which wires the journal into normal completion and orphan recovery. A pending plan
is replayed before accepting another print transition. The final amounts and local
writer are frozen, and external jobs cannot create local debit rows. Synthetic
adapter restart tests cover the four phase boundaries and a same-name next job.
This branch is experimental and awaiting CI, not an installation recommendation.
Queue notifications and device-side effects are not covered by the local journal;
backup/restore, hardware, process-level storage durability, writer handover and
unknown-spool attribution still need qualification.

The integration branch additionally stages `patches/finalization-backup.patch` after the transition patch.
Portable backup/restore refuses a pending or damaged local finalization journal.
A settled journal is intentionally excluded from portable backups; for disaster
recovery stop the service and reconcile all local and remote accounting first.
This guard does not make live snapshots of every other writer transactional.

Legacy partial jobs with existing history but no journal deliberately require
manual reconciliation; do not delete the active record to silence the error.
See [qualification checklist](docs/QUALIFICATION.md) before any deployment.
