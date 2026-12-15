# Spooler V2 Patches

**Corrective review branch · offline evaluation only.** This branch provides
one complete replacement patch for the pinned upstream tree. Do not stack
it with the original release patch or parallel journal and hardening patches.
Before using any existing state, see [migration and rollback](docs/TECHNICAL.md#migration-and-rollback).
The [corrective report](REVIEW-REPORT.md) records the tests and open findings.

This project adds three changes to [Spooler](https://github.com/spooler-v2/spooler-v2/tree/6d68565a2a367c856c5a065a0552f91b8c1abe17).
It targets one exact revision. It has not been installed on a printer or a
production Spooler service.

| Setting | Default | Effect |
| --- | --- | --- |
| Filament deductions | Spooler | Select an external writer for one printer to prevent new Spooler debits for its jobs. Recorded usage, known spool shares and prior ledger rows are retained. |
| Moonraker HTTP port | 7125 | Set a port from 1 to 65535, including 80 for an HTTP reverse proxy. REST calls and uploads use the same endpoint. |
| Unknown firmware | Automatic | Missing, blank or `?` readings create no test verdict, saved version or firmware-change alert. |

**Do not switch writers on a live installation using this candidate.** Spooler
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
- [Related projects and integration boundaries](docs/RELATED-PROJECTS.md)
- [Security and privacy](SECURITY.md)
- [Changelog](CHANGELOG.md)
- [Attribution and Corresponding Source](NOTICE.md) · [AGPL version 3](LICENSE)

The pinned upstream source plus this patch form the modified program.
The original review tag was tested privately. The corrective footer links to this public branch. Verify access to the complete Corresponding
Source for every remote user before permitting network use. No upstream
submission or production deployment has been made.
