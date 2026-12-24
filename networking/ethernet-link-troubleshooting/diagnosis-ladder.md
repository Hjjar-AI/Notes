# Diagnosis ladder

Work through these steps in order and stop when you find the cause. Each step says what its results mean. The Linux and Windows command pages hold the exact commands.

## Step 0: Record the facts first

Before you change anything, write down:

- The operating systems and the driver each one reports. On Linux, see [Linux commands](linux-link-commands.md#check-the-chip-and-driver).
- Whether this port has ever worked on this machine, and whether anything changed before it stopped: a power cut, a storm, a move, a new cable, or a new router.
- Whether the same cable and router port work for another device. This is the most useful test in the ladder.

A light on the port at boot only shows that the chip has power. The driver still has to negotiate the link before the light and the OS agree.

## Step 1: Find which side is at fault

Use a device that is known to work, such as a laptop whose Ethernet port already works on the same network.

| Test | Result | Meaning |
| --- | --- | --- |
| Known-good device on the same cable and router port | Link works | The cable and router port are fine. Suspect the failing machine's port or driver. |
| Known-good device on the same cable and router port | No link | Suspect the cable or router port. Test the failing machine again with a different cable or router port. |

## Step 2: Power drain and firmware defaults

1. Shut down, unplug the power cable, hold the power button for 30 seconds, wait a few minutes, then plug in and boot.
2. In the BIOS or UEFI setup, load the defaults, check that the onboard LAN is enabled, then save and exit.

If the link appears after this step, the chip may have been stuck. Watch whether the fault returns after the next power cut, because that points to unstable hardware.

## Step 3: Force the speed (test only)

Force 100 Mbps Full, then 10 Mbps Full, and check the result after 10 seconds each time. The commands are in [Linux commands](linux-link-commands.md#force-a-speed-temporarily) and [Windows adapter settings](windows-adapter-settings.md#set-speed--duplex).

| Forced speed gives a link | Default negotiation gives no link | Meaning |
| --- | --- | --- |
| 100 Mbps | Yes | Probably a fault in one wire pair or pin. See [pairs and speeds](#pairs-and-speeds). |
| 10 Mbps only | Yes | A more serious wiring or port fault. |
| Neither speed | Yes | The port, its chip, or the cable has failed. Go to Step 4. |

Forced speeds last only until the next reboot unless you make them persistent, as described in [Linux commands](linux-link-commands.md#make-it-persistent-pick-one).

If the router or switch is forced to half duplex, match that setting on the PC. A duplex mismatch causes slow transfers, not a missing link.

## Step 4: Swap the cable and router port

Try a short, known-good cable (Cat5e or better) and a different port on the router or switch. Cables and router ports fail more often than onboard controllers do.

## Step 5: Inspect the port

Unplug everything. Look into the RJ-45 jack with a flashlight for bent or missing contact pins, dust, or corrosion. Do not force a plug in, and do not try to straighten pins with metal tools. A damaged jack is replaced, not repaired at home.

## Step 6: Replace the port

If no speed gives a link with a known-good cable and router port, the onboard port or its chip is probably faulty. Options:

- **PCIe x1 Ethernet card:** cheap, if the board has a free x1 slot. Check the motherboard manual first.
- **PCI Ethernet card:** the choice if the board has only PCI slots. Pick a chipset with drivers for the operating systems you use.
- **USB Ethernet adapter:** the easiest to fit. Check that Windows 10 32-bit drivers exist before buying, and that the chipset has a Linux driver in the kernel.

Check the chipset on the product page before you buy, since the same brand can use different chips.

## Pairs and speeds

An Ethernet cable has four wire pairs. Which pairs a link uses depends on its speed:

- 10 Mbps and 100 Mbps use two pairs, on RJ-45 pins 1, 2, 3 and 6.
- 1000 Mbps (gigabit) uses all four pairs, so it also needs pins 4, 5, 7 and 8.

A chip that supports gigabit (the Realtek RTL8111/8168 family does) and links only at 100 Mbps suggests a fault on pins 4, 5, 7 or 8. This could be in the cable, the port, or the partner's port. A link only at 10 Mbps suggests a fault on pins 1, 2, 3 or 6 as well.

This is a strong clue, not proof. Confirm it with a cable swap (Step 4), then test gigabit again with autonegotiation on.

## When the results disagree

- **Power drain fixes it once, then it returns:** the hardware is unstable. Plan a replacement.
- **Forced 100 Mbps works, default does not:** keep the forced setting only as a workaround and test the cable and port.
- **Link works on the known-good laptop, never on the PC, at any speed:** the PC's port or driver is the cause. Go to Step 6.
- **The OS reports an IP address but no internet:** the link is fine. Use the [network troubleshooting toolkit](../network-troubleshooting-toolkit.md) instead.
