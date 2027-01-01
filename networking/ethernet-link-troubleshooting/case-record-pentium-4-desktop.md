# Case record: Pentium 4 desktop with an onboard Realtek port

Recorded 24 December 2026 from a troubleshooting conversation. Outcomes marked "reported" come from the owner's own account, not from pasted output. The full procedure is in the [diagnosis ladder](diagnosis-ladder.md). This record lists only the steps taken in the conversation, in order.

## Setup

- **Reference device:** a Core i5 (3rd generation) laptop. The same cable works on it under Windows 10 64-bit and Kubuntu 26.04.1.
- **Target:** an MSI 7610 desktop with a Pentium 4 processor (64-bit capable).
- **Onboard network chip:** Realtek RTL8111/8168, revision 03, as reported by `lspci`.
- **Failing systems:** Xubuntu 26.04.1 64-bit and Windows 10 32-bit. The port light comes on at boot and goes off at the Plymouth splash screen, which is when the operating system's driver takes over.

## Steps in order

| # | Step | Outcome |
| --- | --- | --- |
| 1 | Confirmed the symptom on Xubuntu and Windows 10 32-bit | No link on either; port powered at boot |
| 2 | Switched the driver to `r8168` | No link |
| 3 | Removed `r8168-dkms` to return to the in-kernel `r8169`, then rebooted | Chip detected; no link |
| 4 | Checked the interface with the cable plugged in (`ip link`, `ethtool`) | Interface up with `NO-CARRIER`; `Link detected: no` |
| 5 | Forced 100 Mbps Full with autonegotiation on | Link lights blinked; link reported as up |
| 6 | Ran a filtered `ethtool` check after forcing | Printed nothing; cause not confirmed; unfiltered output requested |
| 7 | Saved 100 Mbps Full in the NetworkManager connection, then rebooted | Setting did not survive the reboot (reported) |
| 8 | Created the `eth100.service` systemd unit to apply 100 Mbps at each boot | Unit installed; result after the next reboot not yet recorded |
| 9 | Ran the same `ethtool` command by hand again on 1 January 2027 | Link came back (reported); boot-time behaviour still unconfirmed |

## What the steps showed

- The fault is at the physical or negotiation layer, not in the IP or DNS settings. The chip is detected, the driver loads, and no carrier appears until the speed is forced.
- Default negotiation fails and a forced 100 Mbps link comes up. This suggests a wire or pin fault that affects gigabit more than fast Ethernet. It is a hypothesis: gigabit has not been tested. See [pairs and speeds](diagnosis-ladder.md#pairs-and-speeds).

## Current status

A link at 100 Mbps has been reported with a temporary setting, and the owner confirmed on 1 January 2027 that the `ethtool -s … speed 100 duplex full autoneg on` command still brings it back when run by hand. What is not confirmed is whether the `eth100.service` unit applies it at boot, so the workaround is not yet a setting that survives a restart.

The next check runs after a reboot:

```bash
systemctl status eth100.service --no-pager
journalctl -u eth100.service -b --no-pager
ethtool enp3s0 | grep -E 'Speed|Duplex|Link detected'
```

Expect `active (exited)` for the unit and `Speed: 100Mb/s`, `Duplex: Full`, `Link detected: yes` for the interface. If the unit is active but the interface is back at `Unknown!` or has no carrier, the command ran before NetworkManager finished bringing the interface up; compare the journal timestamp with `nmcli` device state and fix the ordering rather than adding a longer sleep. General guidance is in [Linux commands](linux-link-commands.md#share-output-for-help) and [make it survive a reboot](realtek-rtl8168-ethtool-and-persistence.md#make-it-survive-a-reboot).

## Lessons

- Interface names changed between messages in the conversation (`enp2s0` early on, `enp3s0` later). Confirm the name with `ip -br link` before running any command.
- The systemd unit hardcodes the interface name and duplicates the NetworkManager setting. Keep one method.
- A forced speed that works is evidence about the cable or port, not a finished fix.
- A command that works by hand says nothing about boot order. The unit can run before the interface is up, apply cleanly, and be undone a second later by the connection profile. Read the journal timestamp, not just the exit status.

## Related

Steps 2 and 3 are the driver swap in miniature; the [RTL8168 driver guide](realtek-rtl8168-ethtool-and-persistence.md) explains when `r8168-dkms` is worth trying, why a DKMS module can fail to build on the next kernel, and why the `eth100.service` pattern in step 8 should be replaced by a unit that depends on the network device rather than sleeping for five seconds.
