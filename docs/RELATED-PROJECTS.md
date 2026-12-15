# Related projects and integration boundaries

The only supported source input for this review is [Spooler V2 at the pinned revision](https://github.com/spooler-v2/spooler-v2/tree/6d68565a2a367c856c5a065a0552f91b8c1abe17).
Its [AGPL version 3 license](../LICENSE) and [attribution](../NOTICE.md) are preserved.

| Project | Relevance to this review |
| --- | --- |
| [Spoolman](https://github.com/Donkie/Spoolman) | The inventory service accepts additive usage updates. A lost reply can require manual reconciliation. |
| [Moonraker](https://github.com/Arksine/moonraker) | The client uses its REST and upload interfaces through the configured HTTP port. |
| [Klipper](https://github.com/Klipper3d/klipper) | The firmware ecosystem served by Moonraker. The patch changes no printer firmware. |
| [CC2 Community Firmware and CC2 Control](https://github.com/Neme77/centauri-carbon-2-community) | An independent writer can retain its own queue. Selecting an owner in Spooler cannot prove an external receipt. |
| [ELEGOO Link](https://github.com/elegooofficial/elegoo-link) | Protocol reference. |
| [ELEGOO Slicer](https://github.com/elegooofficial/ElegooSlicer) | Related slicing software. |

These references add no dependencies. The projects retain their own licenses.
No endorsement, production compatibility or end-to-end integration is claimed.
See the [technical review](TECHNICAL.md) for recovery and handover limits.
