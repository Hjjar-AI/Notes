---
title: Ethernet Link Troubleshooting - Index
---

# Ethernet link troubleshooting

[Networking index](../README.md)

Use these guides when a wired port has a light on but the operating system never reports a link, for example `NO-CARRIER` in Linux or "Link detected: no" in `ethtool`. The fault is at the physical or speed-negotiation layer, below IP and DNS, so IP and DNS checks will not help.

| Guide | Use it when |
| --- | --- |
| [Diagnosis ladder](diagnosis-ladder.md) | You need the ordered steps, from cheapest to most drastic, and what each result means. |
| [Linux commands](linux-link-commands.md) | You are on Linux and need `ip`, `ethtool`, `dmesg`, `nmcli`, or a boot-time speed setting. |
| [Windows adapter settings](windows-adapter-settings.md) | You are on Windows and need the Realtek Speed & Duplex and power-saving options. |
| [Case record: Pentium 4 desktop](case-record-pentium-4-desktop.md) | You want the history of one failure, the results so far, and the open items. |
| [Realtek RTL8168: drivers, ethtool and persistence](realtek-rtl8168-ethtool-and-persistence.md) | You have a Realtek gigabit chip and need the driver comparison, the full `ethtool` surface, or a persistent speed setting. |

Start with the [diagnosis ladder](diagnosis-ladder.md). The case record is one worked example of it.

Key points:

- A light that comes on at boot and goes off when the OS starts shows that the port has power. It does not show that a link exists.
- A link that comes up only at 100 Mbps often points to a fault in one wire pair or pin. See [pairs and speeds](diagnosis-ladder.md#pairs-and-speeds).
- Forcing a speed is a test and a temporary workaround. A permanent fix means repairing or replacing the failing part.
