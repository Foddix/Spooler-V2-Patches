# Changelog

## 0.2.0-review.1 · 2026-12-15

- Integrated the recovered candidates with the pinned Spooler backend, WebSocket, persistence, scoped external API and Svelte frontend.
- Preserved per-job ownership, telemetry and known spool shares through restarts and orphan completion. Serialized completion and protected unsettled ledger rows.
- Validated per-printer Moonraker HTTP ports for requests and uploads, including proxies and IPv6 formatting.
- Filtered missing firmware readings in saved state, notices and frontend display.
- Replaced source-string substitution with a reviewed Git patch and reversible, tree-checked staging. Added isolated tests and private CI.

## 0.1.1-review

- Added stronger host validation, staged ownership guards and a synthetic Git round trip to the private candidate.

## 0.1.0-review

- Prepared the original candidate generator, options and integration test template.
