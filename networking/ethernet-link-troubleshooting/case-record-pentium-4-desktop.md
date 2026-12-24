# Case record: Pentium 4 desktop with an onboard Realtek port

Recorded 24 December 2026 from a troubleshooting conversation. Not every command output was pasted into that conversation. Results marked "reported" come from the owner's own account, not from pasted output. Treat this record as the state of the case when it was written.

## Setup

- **Reference device:** a Core i5 (3rd generation) laptop. The same cable works on it under Windows 10 64-bit and Kubuntu 26.04.1.
- **Target:** an MSI 7610 desktop with a Pentium 4 processor (64-bit capable).
- **Onboard network chip:** Realtek RTL8111/8168, revision 03, as reported by `lspci`.
- **Failing systems:** Xubuntu 26.04.1 64-bit and Windows 10 32-bit. The port light comes on at boot and goes off at the Plymouth splash screen, which is when the operating system's driver takes over.

## Timeline and results

| Step | Result |
| --- | --- |
| Light at boot, off at Plymouth | Port powered; driver takes over with no link |
| Driver switched to `r8168` | No link |
| `r8168-dkms` removed to return to the in-kernel `r8169` | Chip seen, still no link |
| `ip link` and `ethtool` with cable plugged in | Interface up with `NO-CARRIER`; `Link detected: no` |
| Forced 100 Mbps Full, autonegotiation on | Link lights blinked (reported). A later filtered `ethtool` check printed nothing; the cause was not confirmed, and unfiltered output was requested |
| Forced 100 Mbps saved with NetworkManager, then reboot | Setting did not survive (reported) |
| `eth100.service` systemd unit created to force 100 Mbps at boot | Result pending; reboot check not yet reported |
| Forced 10 Mbps | Not reported |
| Power drain and BIOS defaults | Not reported as done |
| Different router port, different cable | Not reported as done |
| Windows Speed & Duplex set to 100 Mbps Full | Not reported as done |

## What the evidence suggests

- The fault is at the physical or negotiation layer, not in the IP or DNS settings. The chip is detected, the driver loads, and no carrier appears until the speed is forced.
- A link at 100 Mbps with default negotiation failing suggests a wire or pin fault that affects gigabit more than fast Ethernet. This is a hypothesis: gigabit has not been tested since the cable and router-port checks were not done. See [pairs and speeds](diagnosis-ladder.md#pairs-and-speeds).
- The earlier advice still stands: unless the cable and router-port tests pass, the onboard port is the likely fault, and a PCIe x1, PCI, or USB Ethernet adapter is the practical fix.

## Open items

1. After the next reboot, record the output of `systemctl status eth100.service` and `nmcli con show`.
2. Test the PC with a known-good cable and a different router port.
3. Test the known-good laptop on the same cable and router port, to separate the cable and router from the PC.
4. With the cable confirmed good, test gigabit with autonegotiation on, and record the speed.
5. Check the motherboard manual for a free PCIe x1 slot before buying a card. If there is none, use a PCI card or a USB adapter.
6. Set Windows Speed & Duplex to 100 Mbps Full and record whether Windows links.

## Lessons for this kind of case

- Interface names changed between messages in the original conversation (`enp2s0` early on, `enp3s0` later). Confirm the name with `ip -br link` before running any command.
- The systemd unit hardcodes the interface name. It also duplicates the NetworkManager setting. Keep one method.
- A forced speed that works is evidence about the cable or port, not a finished fix.
