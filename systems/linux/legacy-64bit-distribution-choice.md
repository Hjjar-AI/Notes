# Choosing a distribution for 64-bit legacy hardware

A decision guide for a mid-2000s 64-bit desktop: Pentium 4 with EM64T, 2 GB of RAM, a Realtek RTL8168/8111 port and a TeraScale 1 Radeon HD 4550/4650, on a BIOS/MBR machine. The worked comparison is **Debian 13.8 "Trixie"** against **Ubuntu/Xubuntu 26.04 LTS "Resolute Raccoon"**, with the debloating and low-RAM work in their own guides.

[Linux index](README.md)

- [What the hardware decides](#what-the-hardware-decides)
- [The two candidates](#the-two-candidates)
- [Which image to download](#which-image-to-download)
- [Install from a USB stick on legacy BIOS](#install-from-a-usb-stick-on-legacy-bios)
- [Install Xubuntu and debloat it](#install-xubuntu-and-debloat-it)
- [Install Debian](#install-debian)
- [Graphics: Radeon HD 4550/4650](#graphics-radeon-hd-45504650)
- [Verify the result](#verify-the-result)
- [Troubleshooting](#troubleshooting)

## What the hardware decides

| Fact about the machine | Consequence |
| --- | --- |
| EM64T-capable Pentium 4 (Prescott) | `amd64` images run. No `x86-64-v2`/`v3` requirement is imposed by the kernel, so a plain `x86_64` build is correct |
| 2 GB of RAM | Every current desktop installer is tight. The live session may swap heavily; 26.04 lists 6 GB for the main Ubuntu desktop |
| Legacy BIOS and MBR disk | Partition with MBR, and flash the USB stick for BIOS boot |
| Radeon HD 4550/4650 (TeraScale 1) | Open-source `radeon` driver plus Mesa; no proprietary driver exists for current kernels. X11 is the better session |
| Realtek RTL8168/8111 | In-kernel `r8169` plus firmware; do not install the DKMS vendor driver without a reason. See [RTL8168 drivers](../../networking/ethernet-link-troubleshooting/realtek-rtl8168-ethtool-and-persistence.md) |
| Single core, no modern power management | The compositor and background services cost more than they look. See [low-RAM desktop tuning](low-ram-desktop-tuning.md) |
| Ideological constraint: no Snap | Debian ships none; Ubuntu needs deliberate removal. See [remove Snap](remove-snap-and-install-native-packages.md) |

Two earlier paths may fit better than either candidate:

- **32-bit machines.** If the CPU really is 32-bit only, use the [Debian 12 i386 guide](debian-12.15-i386-on-pentium-4.md). Debian 13 supports `i386` only as a co-architecture for running 32-bit software on `amd64`, so there is no 32-bit install image for new systems.
- **An existing installation that works.** A machine that boots, has working drivers and gets security updates does not need reinstalling. Spend the effort on RAM tuning first.

## The two candidates

| | Debian 13.8 (Trixie) | Xubuntu 26.04 LTS (Resolute Raccoon) |
| --- | --- | --- |
| Released | 13.0 on 9 August 2025; 13.8 on 21 November 2026 | 23 April 2026; 26.04.1 in August 2026 |
| Kernel | Linux 6.12 LTS series (installer ABI 6.12.117 at 13.8) | Linux 7.0 |
| Support | Security to August 2028, LTS to June 2030 | Standard to 2031, ESM to 2036 with Ubuntu Pro |
| Session | XFCE, LXQt and LXDE default to X11 | XFCE default is X11; the main Ubuntu desktop is Wayland only |
| Snap | Not installed at all | Firefox, Thunderbird and the store arrive as snaps |
| Firmware | `firmware-realtek`, `firmware-amd-graphics` from `non-free-firmware` | `linux-firmware` |
| Live images | XFCE, LXQt, LXDE, GNOME, KDE | Xubuntu, Lubuntu, Kubuntu and others |
| Installer RAM baseline | Comfortable at 2 GB with the lighter images | Tight; the main desktop image documents 6 GB |
| Best reason to choose it | No debloating, conservative updates, lowest idle memory | Already-downloaded ISO, newer kernel, longer support |

Practical answer for a 2 GB machine: **Debian 13 XFCE live** is the least work and the most predictable. Choose Xubuntu if the ISO is already in hand, or you want the newer kernel and longer support window, and you accept the debloating step.

The kernel version is rarely the deciding factor. Both 6.12 and 7.0 run on Prescott, both use `radeon` for the graphics card and `r8169` for the network port, and neither drops baseline `x86_64` support.

## Which image to download

| Image type | Size | Contains | Use it when |
| --- | --- | --- | --- |
| Minimal or netinst | ~0.6–1.2 GB | Kernel and installer only; packages come from the network | You want to choose every package, and you have working wired DHCP |
| Debian live (XFCE / LXQt / LXDE) | ~3 GB | Full desktop, firmware, NetworkManager, Calamares installer | Trying the hardware before installing; best default here |
| Debian DVD-1 | ~3.7 GB | Traditional installer plus an offline package set | Offline install with task selection |
| Xubuntu desktop | ~3.5–4 GB | XFCE live session, `linux-firmware`, NetworkManager, snaps | You already have it, or want the 26.04 base |

Download size is not memory use. A 3.5 GB live image installs a system that idles far lower; what matters afterwards is the desktop, the compositor and the services.

For the RAM-tight case, download the **XFCE live** image rather than the full install DVD, and do the install from the live session. LXQt is lighter still; LXDE is lightest but barely maintained.

## Install from a USB stick on legacy BIOS

1. Flash with Rufus 3.x or 4.x portable (Windows 7-compatible). Set **Partition scheme: MBR** and **Target system: BIOS (or UEFI-CSM)**. FAT32 is the default and correct for these images.
2. If the stick is written in ISO mode and the BIOS ignores it, rewrite in **DD mode**. Some 2004–2007 BIOSes only boot the raw image.
3. Use a **rear** USB 2.0 port. Front-panel headers and USB 3 ports are frequent failures on hardware of this age.
4. In the BIOS, look under **Hard Disk Boot Priority** as well as the boot order: several Award/Phoenix BIOSes list a USB stick as a secondary hard disk, so it must be moved above the internal disk.
5. Boot the live session and confirm three things before installing: the wired connection is active, the display mode is native, and the disk is detected.
6. Install over the whole disk for a single-OS machine, or alongside an existing Windows install if that is the requirement. On MBR, Linux partitions fit in the primary partition table; four primaries is the limit.

## Install Xubuntu and debloat it

1. Choose **Install Xubuntu** from the live session. The "minimal installation" choice inside the full ISO still installs firmware and NetworkManager, and skips the extra applications; it is the right pick here.
2. Clear the third-party driver option. Neither the Radeon HD 4000 series nor the RTL8168 needs a proprietary driver.
3. Partition with MBR, `ext4` for `/`, and add `noatime` to the mount options afterwards to cut writes on an old disk.
4. After the first boot, remove Snap and install native Firefox: [remove Snap and install native packages](remove-snap-and-install-native-packages.md).
5. Then tune memory and the desktop: [low-RAM desktop tuning](low-ram-desktop-tuning.md).

## Install Debian

1. Download `debian-live-13.8.0-amd64-xfce.iso` (or the LXQt image for a lower baseline), and flash it as above.
2. In the live session, confirm Ethernet and display work, then start **Install Debian** (Calamares).
3. Keep the installer's default firmware sources: `non-free-firmware` is enabled by default on the official images, which is where `firmware-realtek` and `firmware-amd-graphics` live.
4. There is no Snap to remove. Firefox is `firefox-esr`, a native package.
5. Apply the same memory and desktop tuning as above; the settings are not Ubuntu-specific.

Check after installing that the firmware components are present:

```bash
grep -rh '^deb\|^URIs\|Components' /etc/apt/sources.list /etc/apt/sources.list.d/ 2>/dev/null | head -n 20
dpkg -l | grep -E 'firmware-realtek|firmware-amd-graphics|linux-firmware'
```

Debian 13 uses the deb822 `.sources` format by default, so the second command matters more than reading `/etc/apt/sources.list`.

## Graphics: Radeon HD 4550/4650

Both cards are TeraScale 1 and are supported by the open-source stack:

- Kernel: `radeon` DRM driver.
- Userspace: Mesa `r600g`, providing OpenGL 3.3.
- Firmware: `firmware-amd-graphics` (Debian) or `linux-firmware` (Ubuntu).
- **Do not** install `fglrx` or Catalyst. They have been incompatible with modern Xorg and kernels for over a decade, and there is no rebuild for this hardware.

The 1 GB of dedicated VRAM is an advantage on a 2 GB machine: framebuffer and pixmap allocations stay on the card instead of consuming system memory.

Verify acceleration, and confirm you are not on software rendering:

```bash
lspci -nnk | grep -A 3 -iE 'vga|display'
sudo apt install -y mesa-utils
glxinfo -B | grep -iE 'renderer|OpenGL version'
echo "$XDG_SESSION_TYPE"
```

The renderer must name the Radeon chip, not `llvmpipe`. If it says `llvmpipe`, the firmware or the driver failed to load and everything is being drawn on the CPU, which on a Pentium 4 is the difference between usable and not.

For a compositor-free desktop with no tearing, a small Xorg fragment works well:

```bash
sudo mkdir -p /etc/X11/xorg.conf.d
sudo tee /etc/X11/xorg.conf.d/20-radeon.conf > /dev/null <<'EOF'
Section "Device"
    Identifier "Radeon"
    Driver "radeon"
    Option "AccelMethod" "glamor"
    Option "TearFree" "on"
EndSection
EOF
```

Log out and back in. If X fails to start afterwards, boot a live session, mount the installed system and remove the file; see [GRUB and boot recovery](grub-invalid-environment-block-recovery.md) for the mount-and-chroot pattern.

## Verify the result

```bash
uname -r                                    # kernel actually running
lsb_release -a                              # distribution and release
free -h                                     # RAM and swap use after login
swapon --show                               # swap devices and priorities
ip -br addr                                 # interface and address
lspci -nnk | grep -A 3 -iE 'ethernet|vga'   # r8169 and radeon bound
glxinfo -B | grep -i renderer               # hardware acceleration
systemd-analyze                             # boot time
```

A machine of this class is healthy when it idles near 1–3 % CPU and, after the tuning, well under 500 MB of used RAM with nothing open.

## Troubleshooting

| Symptom | Cause | Fix |
| --- | --- | --- |
| The live session is unusably slow | 2 GB of RAM with a full desktop and no swap | Use the XFCE or LXQt image; add `toram=no`, close the installer's background apps, or install from the text/netinst image |
| Installer refuses to continue | Flavour-specific RAM minimum | Use the Debian live image, or the minimal install option |
| BIOS does not list the stick | USB boot implementation | Rear USB 2.0 port, DD mode, Hard Disk Boot Priority |
| No wired link after install | Minimal image without firmware or NetworkManager | `sudo modprobe r8169; sudo ip link set IFACE up; sudo dhclient -v IFACE`, then install `firmware-realtek` and enable NetworkManager |
| Screen tearing, or the desktop stutters | Compositor on a single core | Disable compositing; see [low-RAM tuning](low-ram-desktop-tuning.md) |
| `llvmpipe` in `glxinfo` | Missing firmware or wrong driver | Install the firmware package, check `dmesg` for `radeon` errors |
| Kernel updates break the network | Out-of-tree driver installed | Remove `r8168-dkms`; see [RTL8168 drivers](../../networking/ethernet-link-troubleshooting/realtek-rtl8168-ethtool-and-persistence.md) |

Sources and checks: distilled in January 2027 from an external draft guide and corrected against the Debian 13 release information (13.8 released 21 November 2026, installer ABI 6.12.117, `i386` as a co-architecture only) and Canonical's Ubuntu 26.04 release material (released 23 April 2026, Linux 7.0, GNOME 50 Wayland-only, 6 GB desktop RAM minimum, Xubuntu released as a flavour). Source-only review: no installation was performed here, so the install steps are unverified on this hardware.
