# Technical review

## Printer settings

Choose the deduction service separately for each printer. New printers and
saved printer configurations without `accounting_owner` use `spooler`.
Selecting `external` is explicit and independent of the address, vendor and
model. The edit dialog preserves changes through status refreshes and
checks for conflicting settings before submission.
The server serializes configuration commands. It stages updates on a copy
and writes the settings before changing a driver. A failed write leaves the
existing connection in place. Last accepted changes win across clients.

The management WebSocket checks `printers.manage` and restricts edits to
visible printers. Send these fields with `add_printer` or `update_printer`.
Omitted fields on update retain their value. An invalid request returns
an error. A bad saved configuration stops startup before drivers start.

| Field | Accepted values | Persistence |
| --- | --- | --- |
| `accounting_owner` | `spooler` or `external` | Per printer and frozen on active jobs |
| `moonraker_port` | JSON integer 1–65535 on Moonraker only | Defaults to 7125 when absent |
| `active_accounting_owner` | Read-only owner or null | Derived from tracked active job |

A synthetic add message for use with a mocked driver follows.

```json
{
  "action": "add_printer",
  "printer_type": "moonraker",
  "ip": "fixture.invalid",
  "name": "Fixture",
  "moonraker_port": 80,
  "accounting_owner": "external"
}
```

Use a bare host name or address. Enter IPv6 literals without brackets.
The URL builder adds brackets. Scoped addresses, embedded ports, paths and
credentials are rejected. Both REST and multipart upload use the configured
HTTP port. A proxy on port 80 must serve the normal Moonraker paths at the
root. HTTP provides no transport encryption. Numbers encoded as strings,
booleans and fractional ports are invalid. Port changes trigger a reconnect,
which the server refuses while tracking a job. The endpoint check compares
protocol, host and Moonraker port, so distinct proxy ports can share a host.
Aliases or multiple routes to one machine can still create duplicate writers.

The original external `GET /api/external/v1/printers` response is unchanged.
For a scoped, read-only view use `?include=accounting`. It adds the configured
and active owners, excluding ports and access details. The history API
exposes the recorded owner or null for earlier entries. An owner is a
responsibility assignment. It says nothing about successful delivery.

## Firmware readings

The shared firmware code trims strings and keeps their case for display.
Missing values, non-string readings, whitespace and `?` have no test
verdict or compatibility note, even with a wildcard rule. Moonraker and
PrusaLink discard non-string values before display. Unknown samples leave
the last known version intact and produce no firmware-change event. A
placeholder saved by an earlier release is ignored when the next valid
reading arrives. These checks cover reporting only.

## Accounting and restart recovery

Spooler captures the selected writer when it starts or adopts a job. The
user who submitted it is recorded separately. An external job keeps live
telemetry, print history, totals and known spool shares. It creates no
Spooler deductions and never falls back to local delivery if the external
writer fails. An unlinked tray can leave usage without a spool attribution.
Old ledger entries retain their own delivery, retry and retention rules.

Each printer serializes status transitions and configuration changes.
After a reconnect, CC2 registration and firmware metadata alone cannot
establish idle. A matching running job resumes with its saved writer.
A different filename, a queued start or an existing closing snapshot can
trigger recovery of the previous print first. Identical or missing filenames
can make two successive jobs indistinguishable after an outage.

| Record in `active_prints.json` | Recovery behavior |
| --- | --- |
| Complete unversioned record with a writer | Preserve that writer. |
| Complete unversioned record without a writer | Assume Spooler only on a locally owned printer. An external setting blocks recovery until reconciled. |
| Schema 1 | Resume using the explicit writer, extrusion counters and spool shares. |
| Schema 2 | Finish the saved print before adopting another. Reuse its final consumption, outcome, duration, density, tracking flag and spool fallback or discard decision. |

Validation covers the entire active file before changes. Duplicate JSON
keys, repeated print identities, incomplete records, unsupported versions,
invalid numbers and inconsistent spool shares block the operation. A
damaged record can therefore affect other printers sharing the file.
Invalid live counter samples are ignored. Periodic saves can lag the last
reading, especially during storage failures.

On the first valid sample after a restart, a saved record without a
closing decision is rejected if its print identity already occurs in
history or the ledger. Preserve the files and reconcile them manually.
Missing files can also indicate a fresh installation. The software cannot
distinguish that case from lost state without an independent backup.

Before appending history, Spooler saves a closing snapshot. On restart it
checks the print identity in history and repeats the ledger step with the
saved decision. Within one process, a failed ledger write can retry on
the next status sample. A debit initially missing a spool keeps its
`:none` key even if a later lookup assigns a spool. This prevents a second
key for that debit on replay. A late lookup can still select a different
physical spool if the inventory assignment changed in the meantime.

## Ledger and storage errors

The sender claims a due row under a lock before contacting Spoolman. A
confirmed response closes the row. Known connection failures or a missing
spool can be retried on a schedule. An interrupted send or uncertain
response leaves a failed row without an automatic retry. Check the actual
inventory before deciding whether to retry or discard it.

The ledger validates identities, quantities, timestamps and delivery state
on reads and writes. The management API limits rows and totals to visible
printers and returns HTTP 503 when ledger storage is unavailable or invalid.
The background sender pauses on errors and checks interrupted claims again
after repair. History mutation, recovery and cleanup also require readable,
valid history. Some read-only views may still appear empty on a read error.
An empty screen alone cannot establish that the queue or history is empty.

## Migration and rollback

1. Stop new jobs and take a consistent, verified backup of the entire data
   directory with Spooler stopped. Keep it private and outside Git. The
   portable backup excludes active state and cannot recover a closing job.
2. Before upgrading, reconcile any active record that already appears in
   history or the ledger. Older records lack the frozen closing decision.
   Verify the original writer, spool assignment and inventory before
   allowing a replay, especially for ownerless records.
3. Use a disposable copy with synthetic data to check migration, restart
   and recovery. Investigate validation failures before continuing. Never
   remove fields or replace an unreadable file with an empty collection.
4. Reversing the source patch leaves persisted data and remote debits in
   place. Earlier software may ignore writer settings and closing snapshots.
   For an offline rollback, restore the matching pre-upgrade data copy and
   code together. Reconcile any later transactions separately before any
   future use of an inventory service.

## Handover and recovery

The server checks for a connected, idle machine, a fresh terminal or idle
sample, no running or pending job and no saved active accounting. Pending, sending
or failed rows for that printer block a change. A damaged ledger also
blocks it. This guard cannot inspect queues belonging to another program.

The local [CC2 Control revision](https://github.com/Neme77/centauri-carbon-2-community/tree/61c9563f6f5a9086edd256c57a0c6cf74a65a1cc/cc2-control)
batches linked-spool amounts. Its spool tracking can keep accumulating
while synchronization is paused. The sender reads consumption and uses an
additive Spoolman operation. It can hold uncertain writes for review.
Concurrent adjustments can confound a readback. Its aggregate status cannot
prove delivery for a particular print.

Before any separately authorized handover, stop new jobs, reconcile inventory
with print history, resolve both queues and uncertain writes, and establish
that the retiring service cannot replay retained amounts. Keep a verified
backup of all state. Test with one synthetic job and require one confirmed
inventory change. Never blindly retry, delete ledger rows or change a
printer identity to clear a warning. Active state, history, the ledger and
Spoolman commit independently. Duplicate protection depends on retained
identities and a single Spooler process. The offline tests cover selected
interruption points. Physical power loss, actual writer handover and
end-to-end delivery on a printer remain unverified.

## Profile integrity

The wrapper enforces upstream commit `6d68565a2a367c856c5a065a0552f91b8c1abe17`.
The original tree is `4f732b7877426e07ef3d318eb824ca02e1d677ab`.
The staged patched tree is `cb25883caf704bf5bc7bcb180ddc667ba4b14d30`.
The SHA-256 of `patches/spooler.patch` is
`4ea1e83be95534d735f048c9af8fff943fd397134a77d505aba905842657dedf`.
These are consistency checks. Verify the review commit independently before
trusting any copy of this repository.
