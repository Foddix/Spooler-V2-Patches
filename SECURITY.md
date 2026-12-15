# Security and privacy

Only the pinned review source is covered. No production service, printer or
remote writer has been validated. Report issues privately to the maintainer
with the exact review commit, the affected code path and a synthetic reproducer.
Exclude raw logs, addresses, tokens, credentials, spool or printer identifiers,
job files, pictures, customer data and local paths.

- Keep management access restricted. A printer manager chooses an outbound
  endpoint. Host validation checks syntax and does not establish trust.
  Moonraker HTTP is unencrypted. A reverse proxy must be trusted, configured
  without redirects and isolated from untrusted networks.
- Test in a disposable clone on an isolated network with a fresh data
  directory. Never mount a live data volume or start discovery in a lab.
  The CI job uses no printer credentials and publishes no builds.
- Restrict write access to the data directory. Use one process and keep a
  consistent offline copy. A portable settings backup excludes active state
  and cannot establish whether a remote deduction was applied. A failed
  request or unreadable ledger requires verification before retrying.
- A missing external deduction cannot safely trigger a second writer.
  Treat ambiguous inventory changes as unresolved until reconciled.
- Preserve the original license and notices, provide matching source access
  and review the complete patch, context, Git history and any artifacts
  before any further distribution. New upstream revisions require a fresh
  comparison, new integrity pins and full regression testing.
