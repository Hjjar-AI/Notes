---
title: GSI Naming Conventions
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# GSI Naming Conventions

## What is a GSI?

A **Generic System Image (GSI)** is a pure Android implementation that can run on any device that supports Project Treble. GSIs allow you to run a stock Android experience on devices that may not receive official updates from their manufacturers.

## Understanding GSI Filename Structure

GSI filenames follow a specific pattern that encodes crucial information about the image. Understanding this pattern helps you choose the right GSI for your device.

### Basic Pattern

```
[ROM_NAME]-[VERSION]-[ARCH]_[xyZ]-[MODIFIERS].img.xz
```

### Architecture & Partition Scheme: `<ARCH>_xyZ`

The core part of the filename follows this structure:

```
<ARCH>_xyZ
```

#### 1. Architecture (`<ARCH>`)

| Code | Meaning | Description |
|------|---------|-------------|
| **arm** | ARM 32-bit | For 32-bit ARM devices |
| **a64** | ARM64 (64-bit) | For 64-bit capable devices running 32-bit system |
| **arm64** | ARM64 (64-bit) | For 64-bit devices with 64-bit system |

#### 2. Partition Scheme (`x`)

| Code | Meaning | Description |
|------|---------|-------------|
| **a** | A-only | Single system partition (traditional) |
| **b** | A/B | Seamless updates (dual system partitions) |

**Note:** A/B devices can perform updates while the system is running and switch partitions on reboot.

#### 3. GApps Inclusion (`y`)

| Code | Meaning | Description |
|------|---------|-------------|
| **v** | Vanilla | No Google Apps (GApps) included |
| **g** | GApps | Full Google Apps package included |
| **o** | GApps Go | Lightweight Google Apps for low-end devices |
| **f** | FLOSS | Free/Libre Open Source Software apps instead of GApps |

#### 4. Superuser Status (`Z`)

| Code | Meaning | Description |
|------|---------|-------------|
| **N** | No Superuser | No root access included (clean) |
| **S** | Superuser | Root access included |
| **Z** | Dynamic Superuser | Root can be enabled/disabled during use |

### Common Examples

| Filename | Meaning |
|----------|---------|
| `arm64_avN` | ARM64, A-only partition, Vanilla (no GApps), No superuser |
| `arm64_bgS` | ARM64, A/B partition, GApps included, Superuser included |
| `a64_afN` | ARM64 (32-bit system), A-only partition, FLOSS apps, No root |
| `arm_boN` | ARM 32-bit, A/B partition, GApps Go, No superuser |

## Additional Modifiers

### `lite` Modifier

**Meaning:** `/system` partition is read-write (not compressed)

**Effects:**
- Larger file size (significantly bigger than standard)
- Allows system modifications
- Useful for developers or users who want to modify system files

**Why size varies:**
- Different ROM implementations handle lite versions differently
- Some compress differently (e.g., PHH's lite is much bigger while others like CAOS or Havoc may be same or smaller)

### `slim` Modifier

**Meaning:** Trimmed-down version with fewer apps and features

**Examples:**
- `crDroid-8.9-arm64_bgN-slim-Unofficial.img.xz`
- Removes unnecessary apps
- Smaller file size
- Better performance on low-end devices
- May lack some features found in full versions

### `Unofficial` Modifier

**Meaning:** Built by community members, not the official maintainer

- May include additional features or tweaks
- Not officially supported
- Use at your own risk

## Quick Reference Table

| Part | Code | Meaning |
|------|------|---------|
| **Arch** | `arm` | ARM 32-bit |
| | `a64` | ARM64 (32-bit system) |
| | `arm64` | ARM64 (64-bit system) |
| **Partition** | `a` | A-only |
| | `b` | A/B |
| **GApps** | `v` | Vanilla (no GApps) |
| | `g` | Google Apps |
| | `o` | GApps Go |
| | `f` | FLOSS apps |
| **Root** | `N` | No superuser |
| | `S` | Superuser included |
| | `Z` | Dynamic superuser |
| **Modifier** | `lite` | Read-write system |
| | `slim` | Lightweight version |

## Choosing the Right GSI

### 1. Check Your Device
- Determine your architecture (arm, a64, or arm64)
- Check if you have A-only or A/B partition scheme

### 2. Decide on GApps
- **Vanilla**: If you want to install GApps yourself or use microG
- **GApps**: For convenience (pre-installed Google apps)
- **GApps Go**: For low-RAM devices (2GB or less)
- **FLOSS**: If you prefer open-source alternatives

### 3. Root Requirements
- **N**: For banking apps and some games that detect root
- **S**: If you need root access
- **Z**: Flexibility to enable/disable root

### 4. Other Considerations
- **Lite**: If you want to modify system files
- **Slim**: For low-end devices or if you want a minimal setup
- **Unofficial**: More features but less stable

## Community Resources

For more information and support:
- **Telegram Channels**: Dedicated GSI communities
- **XDA Forums**: Device-specific GSI discussions
- **GitHub**: ROM repositories and issue tracking

---

*Note: Always verify GSI compatibility with your specific device model before flashing.*
