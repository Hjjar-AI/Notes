# Linux link commands

These commands target Ubuntu-family systems (Ubuntu, Xubuntu, Kubuntu) that use NetworkManager. Replace `enp3s0` with your interface name. Find the name with `ip -br link`. Names can change when hardware or a slot changes, so check instead of reusing a name from an older session.

## Identify the interface

```bash
ip -br link
ip -br addr
```

In the output, `NO-CARRIER` in the flags means the interface sees no electrical link. An IP address appears only after DHCP succeeds. `NO-CARRIER` is a physical or negotiation problem, not an IP or DNS problem.

## Check the chip and driver

```bash
lspci -nnk | grep -A3 -i ethernet
sudo dmesg | grep -iE "r816|enp|eth"
```

- The `lspci` output names the chip and shows `Kernel driver in use` (for example `r8169` or `r8168`).
- The `dmesg` lines come from the driver. After you plug in the cable, `sudo dmesg | tail -20` shows the newest events.

## Read the link state

```bash
sudo ethtool enp3s0
```

Look for:

- `Speed` and `Duplex`: the negotiated values.
- `Auto-negotiation`: on or off.
- `Link detected`: `yes` or `no`. `no` with the cable plugged in means the hardware sees no partner.
- `Supported link modes`: what the chip can do.
- `Advertised link modes`: what the chip asks the partner for.

The message `Operation not supported` from `ethtool --set-eee` is harmless. Some drivers do not support Energy Efficient Ethernet settings.

If you filter the output with `grep`, check that the command printed a `Link detected` line at all. An empty result means the command or the interface name is wrong, not that the link is fine.

## Force a speed temporarily

```bash
sudo ethtool -s enp3s0 speed 100 duplex full autoneg on
sleep 10
sudo ethtool enp3s0 | grep -E "Speed|Link det"
```

To test 10 Mbps, use `speed 10`. Keeping `autoneg on` tells the chip to advertise only that speed and duplex. The setting is lost at reboot. Always look at the read-back line: a command that exits 0 can still leave the old advertisement in place.

## Make it persistent (pick one)

### Option A: NetworkManager connection (preferred)

First find the connection name:

```bash
nmcli -g GENERAL.CONNECTION device show enp3s0
```

Put the name in quotes in place of `CONNECTION-NAME`, then apply it:

```bash
sudo nmcli con mod "CONNECTION-NAME" 802-3-ethernet.speed 100 802-3-ethernet.duplex full 802-3-ethernet.auto-negotiate yes
sudo nmcli con up "CONNECTION-NAME"
```

`nmcli con up` restarts the connection, so the network drops for a moment. Check the setting again after a reboot.

### Option B: systemd unit (runs ethtool at boot)

Save this as `/etc/systemd/system/eth100.service`. Confirm the path to `ethtool` with `command -v ethtool` first.

```ini
[Unit]
Description=Force enp3s0 to 100 Mbps
After=NetworkManager.service

[Service]
Type=oneshot
ExecStartPre=/bin/sleep 5
ExecStart=/usr/sbin/ethtool -s enp3s0 speed 100 duplex full autoneg on

[Install]
WantedBy=multi-user.target
```

Then load and start it:

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now eth100.service
systemctl status eth100.service
```

Cautions:

- Use one method, not both. Both set the same speed, so keeping both only adds confusion. If the NetworkManager setting survives reboot, remove the unit.
- The unit hardcodes the interface name. If the name changes, the unit does nothing and fails silently. `systemctl status` shows whether it ran.
- A oneshot unit runs once per boot. If it does not seem to apply, check the status output before adding more delay.

### Undo a persistent setting

For the systemd unit:

```bash
sudo systemctl disable --now eth100.service
sudo rm /etc/systemd/system/eth100.service
sudo systemctl daemon-reload
```

For the NetworkManager connection, set `802-3-ethernet.speed` back to `0` (automatic) and `802-3-ethernet.duplex` to an empty value, then run `nmcli con up`. Check the result with `nmcli con show "CONNECTION-NAME"`.

## Check which driver owns the port

Only one driver should claim the device. The out-of-tree `r8168-dkms` package can replace the in-kernel `r8169` driver. On current Debian it lives in `non-free`; on Ubuntu 26.04 it is in `universe`. Install it only when you can name the symptom it fixes, and check `dkms status` before rebooting: a module that installs but does not build leaves no driver at all.

To go back to the in-kernel driver:

```bash
sudo apt purge r8168-dkms
sudo reboot
```

Then run `lspci -nnk` again and confirm `Kernel driver in use` shows `r8169`.

## Share output for help

Collect this in one block when you ask for help:

```bash
ip -br link
sudo ethtool enp3s0
sudo dmesg | grep -iE "r816|enp|eth" | tail -20
systemctl status eth100.service   # only if you installed the unit
nmcli con show
```

Redact MAC addresses before posting the output anywhere public.

## Go deeper

This page is the quick path. For the driver comparison in full, the remaining `ethtool` surface (offloads, ring buffers, Energy Efficient Ethernet, PCIe power state, Wake-on-LAN), a comparison of the four persistence methods, and a report script, see [Realtek RTL8168: drivers, ethtool and persistence](realtek-rtl8168-ethtool-and-persistence.md).
