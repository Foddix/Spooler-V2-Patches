# Spooler V2 Patches review report

2026-12-16 · **Corrective candidate for independent review. Offline tests only.**

## Corrective branch `review/spooler-state-ledger`

Start from [the reviewed baseline](https://github.com/Foddix/Spooler-V2-Patches/commit/87b79d978978214fde5a348cd2d02f240c5dee6b).
This branch replaces the original patch with **one complete diff** for
[the pinned upstream revision](https://github.com/spooler-v2/spooler-v2/commit/6d68565a2a367c856c5a065a0552f91b8c1abe17).
Use the [assembly and reversal instructions](README.md) on a fresh checkout.
Review [state and migration rules](docs/TECHNICAL.md) and
[related projects](docs/RELATED-PROJECTS.md) before evaluating the changes.

| Integrity check | Value |
| --- | --- |
| Original upstream Git tree | `4f732b7877426e07ef3d318eb824ca02e1d677ab` |
| Tree after the original review patch | `6cd640bb2eb6ad2eb30ac9002cffe4fe4a1a1b2b` |
| Corrected Git tree | `cb25883caf704bf5bc7bcb180ddc667ba4b14d30` |
| SHA-256 of `patches/spooler.patch` | `4ea1e83be95534d735f048c9af8fff943fd397134a77d505aba905842657dedf` |
| Unmodified AGPL-3.0 license blob | `0ad25db4bd1d86c452db3f9602ccdbe172438f52` |

### Integration and failure analysis

All 11 correction package files matched the supplied ZIP. The published
wrapper staged the original patch on a detached disposable checkout.
Before applying the two transforms, the ten state tests reproduced **15
failed assertions or subtests** using the real persistence module.
Both transforms applied before any further staging. The ten state tests
and thirteen ledger validation tests then passed. The standalone adapter
remains outside the source tree.

- Active state now rejects incomplete records, duplicate keys and print
  identities, inconsistent shares and invalid numbers. Versioned closing
  state freezes the final usage and spool selection before history is
  written. An older active record that already appears in history or the
  ledger blocks automatic recovery if it lacks the closing decision.
- Non-string firmware input is treated as unknown. The previous known
  value survives an invalid sample.
- The ledger validates state on read and before replacement. The sender
  rechecks eligibility under the lock. A lost receipt, an interrupted
  claim or an unrecognized delivery result requires manual reconciliation.
  Repairing storage lets the sender resume only eligible work.
- Ledger HTTP errors return a generic 503. Counts and actions respect
  printer visibility. Browser notifications omit global counts. The
  outage view clears stale actions until a successful read.
- A migration test double initially rejected the new strict-read keyword.
  It now asserts both strict loading and lock ownership. The original
  no-duplicate-history assertion remains, with new checks for preserved
  state and blocked recovery. Two browser attempts exposed a service
  worker bypassing interception. Only the simulated outage test blocks
  the worker so the mock can control HTTP responses.
- After the tests, `git diff --cached --binary` produced a 47-file patch.
  A second clean clone passed check, apply, reverse, clean status and
  reapplication. Its staged diff matched the reviewed patch byte for byte.

### Corrective test results

Runs overlap. The earlier baseline counts below are historical.

| Suite | Result |
| --- | --- |
| Package validator and standalone adapter, isolated | 13 + 5 passed |
| Full pytest with real upstream persistence, loopback only | 1,989 passed, 0 failed, 0 skipped in 222.36 s |
| Focused state, validation, recovery and HTTP tests on the rebuilt tree | 63 passed, 0 failed |
| Wrapper integrity and Git round trip | 7 passed |
| Ruff and mypy | Passed, 64 source files checked by mypy |
| Svelte check, Vitest and production frontend build | 0 errors, 0 warnings, 155 tests passed in 13 files, build passed |
| Playwright with mock Spooler and loopback only | 7 passed, including outage, reload and failed retry |
| Docker with upstream Dockerfile and no network at runtime | Passed health, version, helper, websockets and frontend checks |

Two pytest warnings concerned MQTT client cleanup. There were also
pending MQTT tasks at teardown. These remain unresolved. No raw logs,
credentials, private state or test artifacts are part of the patch.

The [reproduction commands](#reproduction) apply to the corrected source.
The workstation used Python 3.12.3, Node 22.22.0, npm 10.9.4 and
checksum-verified Buildx 0.30.1. Use a fresh data directory per run.
To reproduce the separate package checks, run the following in the
original correction directory with its synthetic fixtures.

```sh
python -B -m unittest -v test_ledger_validation_review test_ledger_adapter
```

### Findings that still require independent review

- **SPL-002, SPL-003 and SPL-008** have tested correction candidates for
  state validation, migration, shares and firmware input. Fully populated
  ownerless legacy state remains ambiguous. Reconcile it before migration.
- **SPL-004 remains open.** The closing snapshot preserves deduction
  decisions. History, maintenance counters, active state and inventory are
  separate writes. A crash can still interrupt maintenance accounting.
  Portable backup excludes active state. A consistent stopped-service
  backup and reconciliation are required. The parallel
  [journal candidate](https://github.com/Foddix/Spooler-V2-Patches/commit/0a87a4292527af2f16094e3ef2bc54429a43df0f)
  has a [separate CI run](https://github.com/Foddix/Spooler-V2-Patches/actions/runs/49475238514).
  Compare the two recovery designs independently. Never stack these diffs.
- **SPL-006 remains open.** Corruption, invalid transitions, conflicting
  actions, repair and simulated lost receipts are covered. A missing file
  can look like new state. Retention, stale backups, power loss, multiple
  writers and real remote delivery remain unqualified. An unassigned row
  can resolve against a later spool location. Require receipt evidence
  before manually retrying an uncertain deduction.
- **SPL-001, SPL-005, SPL-007, SPL-009 and SPL-010 remain open.**
  The supplied status lists these identifiers without their full findings
  or acceptance criteria. Match them to the independent review before
  closing any of them. No end-to-end handover, hardware qualification,
  physical inventory, production restore or deployment was attempted.

The source and notices retain upstream AGPL-3.0. The footer links to this
corrective branch. Preserve the exact build commit and complete matching
source before any network service is offered. The supplied metadata script
configured the description and 18 Topics separately. No tag, release,
upstream PR or production configuration is part of this correction.

## Historical review of the experimental tag

2026-12-15 · **Offline review passed. Production use remains unvalidated.**

The maintainer subsequently authorized public access to the existing repository,
its history and this report. The original review took place privately. The
experimental tag retains the reviewed source and the original wording, including
the footer's reference to private review. Its source ZIP matched all 14 reviewed
files. The linked patch and corresponding upstream source are now public.
Links to separate private intake records still require permission.

## Delivery and provenance

- Created [Foddix/Spooler-V2-Patches](https://github.com/Foddix/Spooler-V2-Patches) as a private repository.
  Branch `main` starts with [`70dbd18fb3a55ac831b88b67438009ef9b6b0f73`](https://github.com/Foddix/Spooler-V2-Patches/commit/70dbd18fb3a55ac831b88b67438009ef9b6b0f73).
  The [experimental release](https://github.com/Foddix/Spooler-V2-Patches/releases/tag/v0.2.0-review.1)
  identifies the report revision and its full commit. Source only, no container or data bundle.
- [Foddix/CC2-OTA-Protection](https://github.com/Foddix/CC2-OTA-Protection/blob/v0.2.0-experimental.1/REVIEW-REPORT.md)
  has a separate report. Its `main` release commit is
  `9f47dc59613e552d592f5301671e07cc2985fd68`.
- Read [issue 2](https://github.com/Foddix/CC2-Camera-Tools-Private-Review/issues/2),
  [issue 3](https://github.com/Foddix/CC2-Camera-Tools-Private-Review/issues/3)
  and all six files in [review-intake](https://github.com/Foddix/CC2-Camera-Tools-Private-Review/tree/ffb05787489f5f2bdc2d12924059bc5f9059e980/review-intake).
  Verified `review/community-contributions` at `ffb05787489f5f2bdc2d12924059bc5f9059e980`.
  No writes to that repository, Camera Tools V4.2, PR 1 or upstream.
- Two unversioned archives had identical SHA-256
  `5a6689b507bbc02a5b440fbacf786b5c2a01be152eee44e78f700773774f2b39`.
  They held 24 tests. Recovered `CC2-private-review-candidates-v2.zip`
  separately from the account's ChatGPT library, SHA-256
  `b4340d68420e8be8e6625761a49c1ee34e5a06fabf3ce13c37ebe28b7db9a275`.
  This report updates the v2 REVIEW-REPORT.md and supersedes its workstation limitations.
  Reproduced **28 of 28** v2 tests unchanged on Python 3.12.3.

## Source comparison

The existing local Compose definitions and two backups showed the progression
from no overlays to two and then three. A local container matched the image
`ghcr.io/tharje/spooler-v2@sha256:d1268abdfa525220e21a3c1fbb1e6fb2f2e7780aa6d0799c66aa59dc322e8ccc`.
Extracted pristine Python files from a separate never-started container
using the local image. No running service was queried or changed. The
firmware backup matched the image copy byte for byte.

| Original local difference | Integrated behavior |
| --- | --- |
| Early return for one address in the CC2 debit path | Explicit per-printer owner, frozen per job and restored on restart. Preserve usage and prior ledger rows. |
| Address-specific HTTP port in Moonraker REST only | Shared configurable port for REST and multipart upload, dynamic host, IPv6 formatting, validation and reconnect. |
| Treat `?` as unknown in the test verdict | Suppress missing readings in verdicts, wildcard notes, stored version, change notification and display. |

At review time the [upstream main revision](https://github.com/spooler-v2/spooler-v2/commit/6d68565a2a367c856c5a065a0552f91b8c1abe17)
was still the pin. Also checked `dev` at `73389a3804fda87683f37ef1adf80a327464b6d2`
and `v3` at `fe6b618843b09dd906a06920085d0122b2b4e04f`. Both retained fixed
Moonraker ports and the old version normalization. No equivalent owner or port
fields were found in the reviewed backend paths of the fetched branches.
The newer Moonraker host work adds a slicer-facing service. It does not
configure the client connection under review. Compatibility is claimed only
for patching the exact pinned source, never the older deployed image.

## Changes and failures found

The first generated diff and the v2 candidate were each exercised on real
clean pinned clones. The final patch integrates and extends their changes.
The generator's source substitutions were replaced by digest-checked
staging against the exact Git tree. The v2 host and numeric input checks
are covered. New behavior is detailed in the [technical notes](docs/TECHNICAL.md).

- The early return could erase per-spool history. Separating usage from
  queue insertion retains linked quantities while preventing new external debits.
- A saved owner could be lost on invalid state or a metadata-only CC2 frame.
  Damaged state now blocks unsafe processing and partial startup frames cannot
  complete an existing job.
- Concurrent end frames could append history twice. A per-printer lock
  serializes transitions. A failed ledger write can retry without duplicating
  the finished print or service time.
- Invalid edits could partially mutate a connection. Changes now validate
  before the write, protect hidden printers and check both active state and
  unsettled debits. Multiple protocols can share a host. Telemetry no longer
  overwrites an open settings form.
- A first combined run had 1,865 passes and 3 failures. A later run had
  1,896 passes and the same 3 failures. Restored nullable menu button
  targets and the original external printer response. Accounting fields
  now require an explicit query and the port stays private. No upstream
  assertions were removed to make these tests pass.
- A targeted run caught one ledger recovery failure (100 passed, 1 failed).
  The retry fix passed its rerun. Two Svelte import errors and an overly
  broad duplicate-host check found by browser tests were also corrected.
  An attempt to apply the initial generator to an already edited test
  copy failed its context checks. Fresh pinned clones applied cleanly.
- The legacy Docker builder could not expand the automatic platform.
  Repeated with checksum-verified Buildx 0.30.1 and the unchanged upstream
  Dockerfile. The isolated health check passed.

[GitHub Actions run 49429867470](https://github.com/Foddix/Spooler-V2-Patches/actions/runs/49429867470)
completed successfully on the code commit. It verified patch guards and
reversal, backend, frontend and container. No workflow artifacts were uploaded.
The browser and C tests below ran locally.

## Executed tests for the original review

These runs overlap. Counts are separate, never a sum of independent features.

| Run | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: |
| Initial intake patch against real upstream, firmware suite | 16 | 0 | 0 |
| First archive, OTA and Spooler standalone | 14 + 10 | 0 | 0 |
| v2 archive, OTA and Spooler standalone | 16 + 12 | 0 | 0 |
| First generated patch on upstream, candidate and firmware tests | 26 | 0 | 0 |
| v2 generated patch on upstream, candidate and firmware tests | 27 | 0 | 0 |
| Unmodified upstream pytest | 1,826 | 0 | 0 |
| Final patched upstream pytest, loopback only | 1,900 | 0 | 0 |
| Release wrapper unit and synthetic Git tests | 7 | 0 | 0 |
| Frontend Vitest, 13 files | 153 | 0 | 0 |
| Playwright, synthetic local server including 360 px light and dark flows | 6 | 0 | 0 |
| CC2 Control C harnesses with fake inventory | 3 | 0 | 0 |
| Docker health, version, helper, frontend and dependency checks | 1 | 0 | 0 |

Ruff passed. Mypy passed for 64 source files. Svelte check reported zero
errors or warnings. Node 22.22.0 built the production frontend. Git
application, staging, reversal, clean status and both expected tree hashes
were verified on disposable clones. The final Python run took 232 seconds.
Two pytest warnings concerned MQTT client cleanup after the event loop
closed. The upstream baseline also emitted a cleanup warning. Pending MQTT
tasks at teardown occurred on both runs. These warnings remain unresolved.

The HTTP tests routed logical ports 7125, 80 and 8080 to an ephemeral
loopback server and exercised real request and multipart code. They did
not test a deployed proxy or real IPv6 route. State tests included synthetic
jobs, restart and orphan handling, concurrent completions, snapshots,
backup/restore, visibility, invalid edits, failed persistence and corrupt
records. A fake external writer was used. The C harnesses ran separately,
with 121 PASS markers across three processes. They are not an end-to-end
test linking CC2 Control to Spooler or a production inventory.

## Reproduction

In each original archive project directory run `python3 -B -m unittest -v`.
For each Spooler candidate, generate with
`python3 -B generate_patch.py "$CLEAN" > "$DELTA"` using an absolute
output path outside a clean pinned checkout. Use `git apply --check`,
`git apply`, `git apply -R --check` and `git apply -R` on that file
from the checkout. Run `python -m pytest -q tests/test_*candidate.py tests/test_firmware.py`
between application and reversal. The intake used `tests/test_firmware.py`
alone. The untouched baseline used `python -m pytest -q`.

For the final patch, follow [assembly and rollback](README.md). In the
patched clone use an isolated virtual environment outside the checkout.
The example uses a disposable Linux network namespace with loopback only.
Keep all mock server output private. Install browser prerequisites before
entering the namespace.

```sh
python3.12 -m venv ../env
. ../env/bin/activate
export DATA_DIR="$(mktemp -d)"
python -m pip install -r requirements-dev.txt
python -m ruff check .
python -m mypy --check-untyped-defs
unshare -Urn bash -c 'ip link set lo up && python -m pytest -q'
cd web
npm ci --no-audit --no-fund
npm run check
npm test
npm run build
npx --no-install playwright install chromium
export MOCK_DATA="$(mktemp -d)"
unshare -Urn bash -c 'ip link set lo up && npm run e2e' >"$(mktemp)" 2>&1
cd ..
bash "$REVIEW/tests/docker-smoke.sh"
```

Set `REVIEW` to the absolute path of this patch repository. The upstream
smoke test was adapted to use `docker run --network none` and an internal
health request, with no published ports or real data volumes.

For the additional [CC2 Control source](https://github.com/Neme77/centauri-carbon-2-community/tree/61c9563f6f5a9086edd256c57a0c6cf74a65a1cc/cc2-control)
checks, use a disposable archive of its clean revision
`61c9563f6f5a9086edd256c57a0c6cf74a65a1cc`. Inside its `cc2-control`
directory with only loopback enabled, the following commands ran with
GCC 13.3.0.

```bash
set -e
for name in test_spools test_spoolman test_spoolman_slot; do
  mkdir "$name"
  cc -O2 -std=c11 -Wall -Wextra -Wpedantic -Werror -D_POSIX_C_SOURCE=200809L \
    -pthread "tests/$name.c" src/{mqtt,console,control,panda,uds,network_status}.c \
    -o "$name/harness" -lm
  (cd "$name" && timeout 120 ./harness)
done
```

## Privacy, licensing and release gates

The two new repositories use independent Git roots and the confirmed
Foddix GitHub noreply identity. Only allowlisted source, diff, test, license,
workflow and documentation files belong in this project. The upstream
history and local deployment files were excluded. File, patch context,
deletion, metadata, history and archive checks used local patterns for
paths, addresses, identifiers, private keys, common tokens, credentials
and binary payloads. Only synthetic loopback, documentation IPv6 and
reserved invalid-domain test fixtures are intentional. The synthetic
invalid user-info example and the negative binary-patch assertion were
manually reviewed. No real deployment identifiers or secrets were found.
Pattern checks cannot rule out every sensitive value.

[GNU AGPL version 3](LICENSE) is preserved byte for byte. Modification
date, attribution, build path and the source offer are covered by
[NOTICE.md](NOTICE.md). No proprietary code or raw local overlays are
distributed. Verify provision of complete Corresponding Source to every
remote user before network use. No new license for third-party material
is implied.

No printer access, production configuration edits, real deductions,
hardware restarts, live rollback or firmware updates occurred. Before
any authorized deployment, test recovery from interruption and reconcile
both writers, including external held and queued amounts. Require actual
receipt evidence for a controlled handover, hardware validation, independent
review of security and privacy, license compliance for the intended
audience, fresh upstream checks and explicit owner authorization. No upstream
PR was opened. The public release covers source and review materials only.
