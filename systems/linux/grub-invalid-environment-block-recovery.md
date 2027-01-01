# Recovering from "error: invalid environment block"

The message appears on the GRUB screen after an unclean shutdown. It is almost always harmless to your data and repairable in a few commands, as long as you know which of the four situations you are in.

[Linux index](README.md)

- [What grubenv is](#what-grubenv-is)
- [Why power loss breaks it](#why-power-loss-breaks-it)
- [Triage by what you see](#triage-by-what-you-see)
- [A. The system boots](#a-the-system-boots)
- [B. Stuck at initramfs](#b-stuck-at-initramfs)
- [C. Freezes or loops on the error](#c-freezes-or-loops-on-the-error)
- [D. Nothing boots: live USB](#d-nothing-boots-live-usb)
- [Verify](#verify)
- [Prevent it](#prevent-it)

## What grubenv is

GRUB stores a few variables across reboots in an **environment block**: the default entry, the last saved selection, boot-failure flags such as `recordfail`, and `boot_success`.

GRUB has no general filesystem write driver, so it does not open the file and write it. It finds the exact disk blocks and overwrites them in place. That requires a fixed size and layout:

- Exactly **1024 bytes**.
- First line `# GRUB Environment Block`.
- `NAME=VALUE` lines.
- The remainder padded with `#` characters to the end of the file.

```bash
ls -l /boot/grub/grubenv      # must be 1024 bytes
head -n 3 /boot/grub/grubenv
```

If the file is a different size, truncated, or filled with null bytes, GRUB cannot parse it, prints `error: invalid environment block`, and carries on booting in most cases.

Only use `grub-editenv` to touch it. Editing with an editor adds a trailing newline and changes the size, which produces exactly the fault you are trying to fix.

## Why power loss breaks it

The block is written during boot and shutdown. A power cut or a forced reset in the middle of that write leaves it partly written: truncated, zero-filled, or with a broken header. That is why the message arrives after a power failure, a hard reset, or a crash, and not after an ordinary reboot.

The same event often leaves filesystem metadata dirty, which is why the next symptom in the list is an `(initramfs)` prompt rather than a desktop.

## Triage by what you see

| What happens at boot | Diagnosis | Go to |
| --- | --- | --- |
| Pressing a key, or waiting, boots to the desktop | Only `grubenv` is damaged | [A](#a-the-system-boots) |
| Boot stops at an `(initramfs)` prompt | Root filesystem needs a check as well | [B](#b-stuck-at-initramfs) |
| Freezes, or loops back to the same error | GRUB keeps failing on a `save_env` step | [C](#c-freezes-or-loops-on-the-error) |
| No menu at all, `grub rescue>` or a black screen | Bootloader or partition issue | [D](#d-nothing-boots-live-usb) |

## A. The system boots

The standard fix. The commands differ only in the paths and the tool name.

**Debian, Ubuntu, Linux Mint, Pop!\_OS**

```bash
sudo mv /boot/grub/grubenv /boot/grub/grubenv.bak
sudo grub-editenv /boot/grub/grubenv create
sudo grub-editenv /boot/grub/grubenv set default=0
sudo grub-editenv /boot/grub/grubenv list
sudo update-grub
```

`grub-editenv … create` writes a fresh 1024-byte block; `set default=0` gives it one valid variable; `list` proves it parses. Then reboot and check that the message is gone.

**Fedora, RHEL, CentOS Stream, AlmaLinux, Rocky**

```bash
sudo mv /boot/grub2/grubenv /boot/grub2/grubenv.bak
sudo grub2-editenv /boot/grub2/grubenv create
sudo grub2-editenv /boot/grub2/grubenv list
```

On Fedora with `/boot` on a separate `ext4` partition this works normally. GRUB cannot write to `btrfs`, so `GRUB_SAVEDEFAULT=true` should stay disabled there:

```bash
mount | grep ' /boot '
```

**Arch, Manjaro, EndeavourOS**

```bash
sudo mv /boot/grub/grubenv /boot/grub/grubenv.bak
sudo grub-editenv /boot/grub/grubenv create
sudo grub-mkconfig -o /boot/grub/grub.cfg
```

**Do not** run `grub-install` for this fault. Reinstalling the bootloader writes to the disk's boot sectors and is a much bigger operation than recreating one file. It belongs to a different failure.

## B. Stuck at initramfs

The kernel found an inconsistency it will not fix automatically.

1. Type `exit` and read the message. It names the device and says `UNEXPECTED INCONSISTENCY; RUN fsck MANUALLY`.
2. Run a check on that device only:

```bash
fsck -fy /dev/nvme0n1p2      # use the device named in the message
```

3. When it finishes clearing orphaned inodes and journal errors, reboot:

```bash
reboot
```

4. After the desktop loads, do [A](#a-the-system-boots) so the GRUB warning stops appearing.

`fsck` can move files into `lost+found`. If it reports many errors on one device, that device is a suspect: check `smartctl` before trusting it again.

## C. Freezes or loops on the error

When the normal path is blocked, boot once with the failing write removed.

1. Restart. Hold **Shift** on a BIOS system, or tap **Esc** repeatedly on UEFI, until the GRUB menu appears.
2. Highlight the default entry and press **`e`** to edit it.
3. Find the line containing:

```text
save_env recordfail
```

4. Delete that line, or put `#` at the start of it.
5. Press **`Ctrl+X`** or **`F10`** to boot with the modified entry. This edit is temporary and is not saved.
6. Once the desktop is up, do [A](#a-the-system-boots) to repair the block permanently.

If the menu itself is hidden and you cannot interrupt it, boot the live USB instead and use [D](#d-nothing-boots-live-usb).

## D. Nothing boots: live USB

1. Boot the live session (**Try** rather than **Install**).
2. Identify the partitions:

```bash
lsblk -f
```

Note the root partition (usually `ext4` or `btrfs`) and any separate `/boot` partition, which is often a smaller `ext4` partition near the start of the disk.

3. Mount them, root first:

```bash
sudo mount /dev/nvme0n1p2 /mnt
sudo mount /dev/nvme0n1p1 /mnt/boot      # only if /boot is separate
```

4. Recreate the block on the mounted disk:

```bash
sudo rm -f /mnt/boot/grub/grubenv
sudo grub-editenv /mnt/boot/grub/grubenv create
```

For a Fedora-family layout, use `/mnt/boot/grub2/grubenv` and `grub2-editenv`.

5. If the machine is unbootable for a deeper reason, this is also the moment to chroot and repair properly:

```bash
for d in dev proc sys run; do sudo mount --bind /$d /mnt/$d; done
sudo chroot /mnt
# inside: update-grub and, if the bootloader is damaged, grub-install
```

6. Unmount cleanly before rebooting. `-R` recurses, which matters when `/boot` was mounted too:

```bash
sudo umount -R /mnt
sudo reboot
```

Leave the bootloader alone unless you have a specific reason: a recreated `grubenv` fixes the message, while `grub-install` against the wrong device is how a working system becomes unbootable.

## Verify

```bash
ls -l /boot/grub/grubenv                 # 1024 bytes
sudo grub-editenv /boot/grub/grubenv list   # variables, no error
```

A `grub-editenv: error: invalid environment block` here means the file is still wrong: repeat [A](#a-the-system-boots) and check the size again. Do not proceed until `list` is clean.

Reboot once to prove the fix, then remove the backup you made:

```bash
sudo rm -f /boot/grub/grubenv.bak
```

Keep it until the reboot has succeeded. It is the only copy of whatever was in the block.

## Prevent it

- **Turn off `GRUB_SAVEDEFAULT`** where remembering the last choice is not important. Fewer writes to `grubenv` mean a smaller window for corruption. Check `/etc/default/grub`, then `sudo update-grub`.
- **Use a UPS**, even a small one, on a desktop with no battery. It protects the filesystem as much as the bootloader.
- **Shut down properly.** A held power button during an update is the same failure with more damage.
- **Keep a live USB** of the installed distribution within reach. It converts every boot failure from an emergency into an hour of work.
- If the error recurs without power loss, suspect the disk: a failing drive corrupts the same blocks repeatedly.

Sources and checks: distilled in January 2027 from an external draft guide, corrected and confirmed against the GRUB environment block format (`# GRUB Environment Block`, 1024 bytes, `#` padding, `grub-editenv` as the only supported editor), distribution-specific paths (`/boot/grub` against `/boot/grub2`), and the btrfs limitation. Source-only review: no boot failure was reproduced or repaired here.
