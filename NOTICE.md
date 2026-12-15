# Source, modifications and license

Spooler and its contributors provide the upstream work under the GNU
Affero General Public License, version 3. The [license](LICENSE) is copied
verbatim from [upstream](https://github.com/spooler-v2/spooler-v2/blob/6d68565a2a367c856c5a065a0552f91b8c1abe17/LICENSE),
Git blob `0ad25db4bd1d86c452db3f9602ccdbe172438f52`. Keep all upstream
copyright, license, attribution, warranty and third-party notices.

Foddix modified this version on 2026-12-15 and 2026-12-16. It changes printer settings,
filament accounting, Moonraker HTTP transport, firmware display and tests.
The correction adds stricter state validation, replay safeguards, scoped
ledger responses and outage handling. It integrates review candidates
prepared with ChatGPT.
The published upstream revision supplies the underlying source. The local
deployment was compared for behavior only. No private bind-mounted files,
configuration, vendor code, third-party executables or compiled bundles are
included here. This patch and its supporting software are provided under
the GNU AGPL version 3, without warranty. This project has no upstream
endorsement.

## Corresponding Source

For this exact review version, obtain the [complete upstream source](https://github.com/spooler-v2/spooler-v2/tree/6d68565a2a367c856c5a065a0552f91b8c1abe17)
and this repository at the [corrective branch](https://github.com/Foddix/Spooler-V2-Patches/tree/review/spooler-state-ledger).
Record and retain the exact commit used for a build. A branch can advance.
The [build and assembly instructions](README.md) produce the modified source
including the upstream build files and dependency lock. The source offer in
the modified footer links here. This delivery contains only source changes.

Before allowing anyone to interact remotely with a modified service,
provide every such user a prominent, working offer of the complete
Corresponding Source at no charge using ordinary network access. The review
snapshot was originally private and is now public. Verify the link,
provide a complete matching source tree including build and installation
scripts, and update the link if the revision or audience changes. Do not
distribute containers or other object code on the strength of the patch
alone. Comply with sections 4–6 and 13 as applicable, preserve the users'
rights and supply any required Installation Information. See the full
license for the controlling terms. No remote service was deployed here.
