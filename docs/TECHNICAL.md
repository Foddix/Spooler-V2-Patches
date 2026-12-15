# Technical review

## Printer settings

In the add and edit dialogs, the external setting is explicit. No network
address, vendor or model selects the writer. New installations and old
records without the setting use `spooler`. The updated dialogs preserve an
edit through status refreshes and detect changed settings before submission.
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

Use a bare host name or address. IPv6 literals enter without brackets and
the URL builder adds brackets. Scoped addresses, embedded ports, paths and
credentials are rejected. Only HTTP is covered. Reverse proxies must serve
the normal Moonraker paths at the root and accept multipart uploads. Port
changes trigger a reconnect. Never assume a different endpoint represents
the same physical machine. Aliases can defeat duplicate endpoint checks.

The original external `GET /api/external/v1/printers` response is unchanged.
For a scoped, read-only view use `?include=accounting`. It adds the configured
and active owners, excluding ports and access details. The history API
exposes the recorded owner or null for earlier entries. An owner is a
responsibility assignment. It says nothing about successful delivery.

## Ledger behavior

At job creation the selected writer is stored separately from the person
who started the print. A restart uses the saved choice, including the
orphan-completion path. Earlier active records default to Spooler.
A partially received CC2 status cannot stand in for observed idle at startup.
The transition lock serializes competing completion events. A write failure
after a history append can retry ledger insertion on a subsequent sample.
An unreadable or malformed active state or ledger requires investigation.

The accounting pass computes telemetry, total use and available per-spool
attribution independently from the decision to enqueue deductions. Unlinked
material has no invented spool identity. External jobs create no new Spooler
ledger rows. Older rows continue under normal delivery, retry and retention
rules, including when a printer is now external. No sender is disabled.
External amounts do not become proof of Spoolman receipts. No fallback is
attempted on an ambiguous or missing external write.

## Handover and recovery

The server checks for a connected printer, a fresh idle or terminal sample,
no running or pending job and no saved active accounting. Pending, sending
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
printer identity to clear a warning. A crash between independent persistence
files is not an atomic transaction. Recovery after power loss and a real
writer handover still require dedicated validation.

## Profile integrity

The wrapper enforces upstream commit `6d68565a2a367c856c5a065a0552f91b8c1abe17`.
The original tree is `4f732b7877426e07ef3d318eb824ca02e1d677ab`.
The staged patched tree is `6cd640bb2eb6ad2eb30ac9002cffe4fe4a1a1b2b`.
The SHA-256 of `patches/spooler.patch` is
`e8bce0cbe361d67e7d84efe9b0e56ca5b74130771e3b17edd3af16e1747c0cfa`.
These are consistency checks. Verify the review tag independently before
trusting any copy of this repository.
