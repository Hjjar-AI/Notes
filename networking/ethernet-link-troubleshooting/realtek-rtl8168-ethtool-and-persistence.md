# Realtek RTL8168/8111: drivers, `ethtool` and persistence

A deep pass over the common Realtek PCIe gigabit chip: which driver to use, how to read the link, how to force a speed safely, and how to make the setting survive a reboot. Start with the [diagnosis ladder](diagnosis-ladder.md) when the port shows no link at all; this guide is the long form of [the Linux commands page](linux-link-commands.md).

[Ethernet link troubleshooting](README.md)

- [Which layer is at fault](#which-layer-is-at-fault)
- [Identify the chip and the driver](#identify-the-chip-and-the-driver)
- [r8169 against r8168](#r8169-against-r8168)
- [Read the link with ethtool](#read-the-link-with-ethtool)
- [Force a speed safely](#force-a-speed-safely)
- [Advanced diagnostics](#advanced-diagnostics)
- [Physical causes worth ruling out](#physical-causes-worth-ruling-out)
- [Make it survive a reboot](#make-it-survive-a-reboot)
- [Collect a report](#collect-a-report)

## Which layer is at fault

| Layer | Handles | Tools |
| --- | --- | --- |
| Physical (L1) | Electrical signalling, link pulses, speed and duplex negotiation | `ethtool`, kernel PHY driver, cable, switch port |
| Data link (L2) | MAC address, framing, admin up/down, MTU | `ip link` |
| Network (L3) | IP address, routes | `ip addr`, `ip route`, `dhclient`, NetworkManager |

`ethtool` cannot make a dead card work, and `ip link set up` cannot fix a failed negotiation. Work downwards: link, then carrier, then address.

The naming is predictable: `enp3s0` is Ethernet, PCI bus 3, slot 0. Confirm it rather than reusing a name from an older session.

## Identify the chip and the driver

```bash
ip -br link show
lspci -nnk | grep -A 3 -i ethernet
```

```text
03:00.0 Ethernet controller [0200]: Realtek Semiconductor Co., Ltd. RTL8111/8168/8411 PCI Express Gigabit Ethernet Controller [10ec:8168] (rev 15)
	Kernel driver in use: r8169
	Kernel modules: r8169
```

Read the flags in `ip -br link`:

| Flags | Meaning |
| --- | --- |
| `<BROADCAST,MULTICAST>` | Administratively down; the kernel is not using the interface |
| `<NO-CARRIER,BROADCAST,MULTICAST,UP>` | Up, but no electrical link: cable, switch port, or negotiation |
| `<BROADCAST,MULTICAST,UP,LOWER_UP>` | Up with carrier: L1 and L2 are working |

`lspci` with `-nnk` shows the vendor:device ID (`10ec:8168`) and the bound driver. `-k` is the part that answers "which driver owns this port", and only one driver may own it.

```bash
sudo dmesg | grep -iE 'r816|enp3s0|firmware'
ethtool -i enp3s0
```

`dmesg` lines show firmware loading, PHY setup and link events. `ethtool -i` prints the driver name and version, which is how you confirm a driver swap took effect.

Firmware makes a difference on newer revisions: `rtl_nic/rtl8168*.fw` blobs. Ubuntu ships them in `linux-firmware`; Debian in `firmware-realtek` from `non-free-firmware`. A missing blob usually shows up in `dmesg` as a failed firmware load, and can cause packet drops or link flaps rather than no link at all.

## r8169 against r8168

| | `r8169` | `r8168-dkms` |
| --- | --- | --- |
| Origin | In-kernel, rewritten by the kernel community | Realtek's own source, built per kernel by DKMS |
| Updates | With the kernel | Rebuilt on every kernel change; needs headers |
| Ubuntu 26.04 | Default | In `universe` (`8.055.00-1build1`) |
| Debian 13 | Default | In `non-free` (`8.055.00-1`), so the component must be enabled |
| Risks | Occasional negotiation or suspend problems on some revisions | Build failures after kernel bumps, slower kernel upgrades, and Debian's package notes upstream builds tested only to Linux 6.11 |

**Use `r8169` unless you can name the symptom it fixes.** Swapping drivers is a diagnostic step and a workaround, not an upgrade. This is especially true on old hardware, where a DKMS rebuild costs minutes per kernel update at 100 % CPU.

If you do try it:

```bash
sudo apt install -y r8168-dkms
sudo dkms status
```

`dkms status` shows whether the module built for the running kernel. A package that installs but does not build leaves you with no driver after the reboot, so check before rebooting:

```bash
modinfo r8168 | head -n 5
```

The package blacklists `r8169`; loading `r8168` manually without a reboot is possible but leaves the old module's state behind. Prefer a reboot, then confirm with `ethtool -i enp3s0`.

To go back:

```bash
sudo apt purge -y r8168-dkms
sudo reboot
```

Then check `lspci -nnk` again: `Kernel driver in use:` must read `r8169`. Purging is required; disabling is not enough, because the blacklist file ships with the package.

## Read the link with ethtool

```bash
sudo ethtool enp3s0
```

| Field | What it tells you |
| --- | --- |
| `Supported link modes` | What the PHY can do: `10baseT/Half` up to `1000baseT/Full` |
| `Advertised link modes` | What the chip offers the switch during negotiation |
| `Speed` / `Duplex` | The negotiated result, `Unknown!` when there is no link |
| `Auto-negotiation` | `on` or `off`; see the next section |
| `Link detected` | `yes` or `no`; `no` with a cable plugged in means no partner |
| `Wake-on` | Wake-on-LAN state (`g` enabled, `d` disabled) |
| `MDI-X` | Automatic crossover state |

Two habits that prevent false conclusions:

- **Never filter the output and then conclude from an empty result.** `ethtool enp3s0 | grep "Link det"` printing nothing means the command or interface name is wrong, not that the link is fine.
- **Errors live in `ip -s link`.** Non-zero `errors`, `dropped`, or a rising `carrier` count points at the cable or the port, not at the driver.

```bash
ip -s link show enp3s0
```

## Force a speed safely

```bash
sudo ethtool -s enp3s0 speed 100 duplex full autoneg on
sleep 10
sudo ethtool enp3s0 | grep -E 'Speed|Duplex|Link detected'
```

`autoneg on` with `speed`/`duplex` does not disable negotiation: it narrows the advertised set to that one mode. Both ends then agree on 100 Mbps full duplex. That is why this form is the reliable one.

On an RTL8168 rev 03 with the in-kernel `r8169`, this form was confirmed by the owner on 1 January 2027 to bring a dead link up when run by hand. It is not guaranteed to be a no-op: some driver builds accept `speed`/`duplex` without `autoneg on`, keep the old advertisement and report the old speed. Always read the result back with the command above before trusting it.

`autoneg off` is a different and riskier thing. The switch sees no negotiation pages and falls back to parallel detection, which can determine the speed but not the duplex. The switch then often assumes half duplex while your machine is forced to full, and the mismatch produces late collisions, retransmissions and single-digit throughput. Only use `autoneg off` when the switch port is also hard-coded.

Other forms:

```bash
sudo ethtool -s enp3s0 autoneg on            # restore the default advertisement
sudo ethtool -s enp3s0 advertise 0x020       # advertise 1000baseT/Full only
```

The `advertise` values are a bitmask. `0x020` is 1000baseT/Full; check `man ethtool` for the full table before using another constant.

A forced 100 Mbps link that works where gigabit fails is evidence about the cable or the port. See [pairs and speeds](diagnosis-ladder.md#pairs-and-speeds): 100BASE-TX uses only pairs on pins 1–2 and 3–6, while 1000BASE-T needs all four pairs. Treat the forced setting as a temporary workaround until the cable, jack or switch port is replaced.

## Advanced diagnostics

| Goal | Command | Notes |
| --- | --- | --- |
| Offloads | `ethtool -k enp3s0` | Compare with `-K enp3s0 tso off gso off gro off` if you suspect corruption; revert afterwards |
| Hardware counters | `sudo ethtool -S enp3s0` | `rx_crc_errors` and `rx_frame_errors` mean signal problems; `tx_carrier_errors` means the link dropped |
| Ring buffers | `ethtool -g enp3s0` | Raise only with evidence of `rx_missed_errors`: `ethtool -G enp3s0 rx 1024 tx 1024` |
| Energy Efficient Ethernet | `sudo ethtool --show-eee enp3s0` | `--set-eee enp3s0 eee off` fixes idle link drops on some Realtek revisions; "Operation not supported" is harmless |
| Wake-on-LAN | `sudo ethtool enp3s0 \| grep Wake-on` | `-s enp3s0 wol g` enables magic-packet wake |
| PCIe power state | `cat /sys/bus/pci/devices/0000:03:00.0/power/control` | `on` keeps the device awake; `auto` allows deep sleep |

`pcie_aspm=off` on the kernel command line is a last resort for link drops that survive everything else, because it costs power on the whole system:

```text
GRUB_CMDLINE_LINUX_DEFAULT="quiet splash pcie_aspm=off"
```

Apply with `sudo update-grub` and reboot. Remember to remove it after the real cause is found. See [GRUB recovery](../../systems/linux/grub-invalid-environment-block-recovery.md) if an edit to `/etc/default/grub` goes wrong.

## Physical causes worth ruling out

- **Pairs.** 100 Mbps needs two pairs; 1 Gbps needs four. A link that only comes up at 100 Mbps is a strong hint of one damaged or miswired pair. Inspect both RJ45 plugs and the wall socket, then try a known-good Cat5e or Cat6 cable.
- **Power saving.** Laptop and desktop power settings that park the PCIe device, or Energy Efficient Ethernet, cause intermittent drops that look like a driver bug.
- **Switch port.** Move to another port; a failing port behaves like a failing cable. Watch for a port that negotiates 100 Mbps with every device.
- **Suspend/resume.** A link that dies after sleep and returns after a module reload is a known Realtek symptom; try `r8168` only if the symptom is repeatable.

## Make it survive a reboot

Settings from `ip` and `ethtool` live in kernel memory and vanish at reboot, module reload or suspend.

| Method | Target system | Survives reboot | Survives driver reload | Complexity |
| --- | --- | --- | --- | --- |
| NetworkManager (`nmcli`) | Desktop (Ubuntu, Xubuntu, Kubuntu) | Yes | Yes | Lowest; recommended on a desktop |
| systemd oneshot unit | Desktop or server | Yes | No | Low; explicit and easy to read |
| `networkd-dispatcher` hook | Server with Netplan/`systemd-networkd` | Yes | Yes | Medium |
| `udev` rule | Either, triggered by hardware events | Yes | Yes | Medium; harder to debug |

**Pick exactly one.** Two mechanisms that set the same speed do not conflict, but they double the places a future change must be made, and the one you forgot becomes an invisible surprise.

NetworkManager:

```bash
nmcli -g GENERAL.CONNECTION device show enp3s0
sudo nmcli connection modify "Wired connection 1" 802-3-ethernet.auto-negotiate yes 802-3-ethernet.speed 100 802-3-ethernet.duplex full
sudo nmcli connection up "Wired connection 1"
```

Revert with `802-3-ethernet.speed 0` and an empty duplex, then bring the connection up again.

A unit that runs after the device exists, rather than after a fixed sleep:

```ini
[Unit]
Description=Set enp3s0 to 100 Mbps full duplex
Requires=sys-subsystem-net-devices-enp3s0.device
After=sys-subsystem-net-devices-enp3s0.device
Before=network-online.target

[Service]
Type=oneshot
RemainAfterExit=yes
ExecStart=/usr/sbin/ethtool -s enp3s0 speed 100 duplex full autoneg on

[Install]
WantedBy=multi-user.target
```

```bash
command -v ethtool
sudo systemctl daemon-reload
sudo systemctl enable --now ethtool-enp3s0.service
systemctl status ethtool-enp3s0.service
```

Check the path: it is `/usr/sbin/ethtool` on current Debian and Ubuntu, but confirm with `command -v` rather than copying a path from an older guide. A unit that runs too early does nothing and fails silently; `systemctl status` and `journalctl -u` show whether it ran.

The [Pentium 4 case record](case-record-pentium-4-desktop.md) is an example of a `sleep 5` unit that duplicates a NetworkManager setting: keep the case history as it is, but do not copy that pattern into a new setup.

## Collect a report

When asking for help, send one block with the identifying parts, and redact MAC addresses:

```bash
{
  ip -br link
  lspci -nnk | grep -A 3 -i ethernet
  sudo ethtool "$(ip -br link | awk '$1 != "lo" {print $1; exit}')"
  ip -s link
  sudo dmesg | grep -iE 'r816|firmware' | tail -n 20
} 2>&1
```

The script below runs the same checks with labels; save it as `lan-report.sh`, then `chmod +x lan-report.sh` and run `sudo ./lan-report.sh enp3s0`. It uses `set -u` and not `set -e`, so one unsupported query does not abort the whole report.

```bash
#!/usr/bin/env bash
set -uo pipefail

IFACE="${1:-$(ip -br link | awk '$1 != "lo" {print $1; exit}')}"
echo "Interface: $IFACE"

echo "== driver =="
ethtool -i "$IFACE" 2>/dev/null || echo "no driver information"

echo "== link =="
ethtool "$IFACE" 2>/dev/null | grep -E 'Speed|Duplex|Auto-negotiation|Link detected|Supported link modes' || echo "ethtool query failed"

echo "== counters =="
ip -s link show "$IFACE"

echo "== EEE =="
ethtool --show-eee "$IFACE" 2>/dev/null || echo "EEE not supported by this driver"

echo "== addresses and routes =="
ip -br addr show "$IFACE"
ip route show dev "$IFACE"

echo "== kernel messages =="
dmesg | grep -iE 'r816|firmware' | tail -n 20 || true
```

Sources and checks: distilled in January 2027 from an external draft guide, corrected against the Debian and Ubuntu package indexes for `r8168-dkms` (Debian 13 `non-free` 8.055.00-1 with upstream builds tested to Linux 6.11; Ubuntu 26.04 `universe` 8.055.00-1build1), the `ethtool` manual, and the kernel's documented `pcie_aspm` parameter. Source-only review: no interface was reconfigured and no link was forced here, so the commands are unverified on hardware.
