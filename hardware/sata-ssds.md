---
title: SATA SSDs - Compatibility and Storage Planning
updated: 2026-10-11 19:32:19Z
created: 2026-10-11 19:31:58Z
latitude: 45.50884350
longitude: -73.58780580
altitude: 0.0000
---

# SATA SSDs - Compatibility and Storage Planning


I'll research each of these drives to verify current specs rather than rely on memory, since NAND type and controller often change silently between revisions.## Bottom line up front
All 10 drives are **DRAM‑less budget SATA SSDs** — none has a dedicated DRAM cache. So "DRAM‑less vs DRAM‑cached" isn't actually a differentiator in this list; what matters is **NAND type (TLC vs QLC) and firmware/batch consistency**. For your workload (Windows + Android Studio + minimal SDK + Gradle, no emulator), TLC DRAM‑less is perfectly adequate — DRAM cache mainly helps high‑IOPS server/NVMe workloads, not a single‑user IDE.

## Compatibility
All 10 are standard 2.5" SATA III drives — electrically and physically compatible with the Pavilion m6's bay. No concerns there for any of them.

## Per-drive findings

| # | Drive | NAND | Controller | DRAM | TBW / Warranty | Notes / Reliability |
|---|---|---|---|---|---|---|
|1|Acer RE100 256GB|3D **TLC**|Undisclosed (BIWIN-built, licensed Acer brand)|No|140 TBW / 5 yr|Consistent specs across retailers; good TBW-to-price ratio|
|2|MSI Spatium S270 240GB|3D **TLC**|Phison S11|No|110 TBW / 5 yr|Confirmed via MSI's own datasheet; solid, consistent|
|3|WD Green 240GB|3D **TLC**|Silicon Motion SM2258XT|No|80 TBW / 3 yr|Western Digital brand, consistent components, no reported QLC swap|
|4|HP S650 240GB|3D **TLC**|Undisclosed (BIWIN-built, same family as Acer RE100)|No|80 TBW / 3 yr|Same ODM as RE100; HP's own brand on your HP laptop|
|5|Addlink S20 256GB|3D **TLC**|Phison S11 (original S20)|No|130 TBW / 3 yr|⚠️ A newer "S20M" revision swaps to a Maxiotek MAS080X controller — confirm which revision you're buying|
|6|Crucial BX500 240GB|3D **TLC** (Micron 64L)|SM2258XT|No|80 TBW / 3 yr|QLC-swap concerns documented for Crucial only hit the **1TB/2TB** BX500 (switched to SM2259XT+QLC); the 240GB stays TLC|
|7|Lexar NQ100 240GB|3D **QLC** (confirmed, Micron)|DM928 (likely)|No|TBW listed inconsistently (84TB vs 168TB across retailers) — **could not verify**|QLC NAND means earlier/steeper write slowdown once cache fills|
|8|Lexar NQ100 128GB|—|—|—|**Could not verify this SKU exists** — Lexar only officially lists NQ100 in 240/480/960GB (plus newer 512GB/2TB M.2)|Likely a mislabel, regional oddity, or you mean a different model — don't buy based on this spec sheet|
|9|Lexar NS100 128GB|**TLC** (Micron 64L)|Marvell 88NV1120|No|64 TBW / 3 yr|Clean, consistent specs; good drive, just small|
|10|Kingston A400 240GB|**Variable** (TLC or QLC depending on batch)|**Variable** (Phison S11 or Silicon Motion, depending on batch)|No|80 TBW / 3 yr|⚠️ Well-documented "lottery": Phison S11 units are the single most common cause of the **SATAFIRM S11** bricking bug (controller firmware corrupts and the drive reports as "SATAFIRM S11" in BIOS, unrecoverable without specialist tools). Components silently vary batch-to-batch even under the same SKU|

## Android Studio storage math (your constraints)
- Windows 10/11: ~20–30 GB
- Android Studio IDE: ~2–3 GB
- Minimal SDK (platform-tools + one platform + build-tools, no emulator images): ~3–5 GB
- Gradle global + per-project caches: 2–5 GB, growing with each project
- Headroom SSDs need to stay fast (~15–20% free): adds meaningfully on a small drive

**Minimum capacity: 240GB.** 128GB drives (NS100, and the unverifiable NQ100 128GB) will work initially but get uncomfortably tight after Windows updates + a couple of Android projects — I wouldn't buy 128GB for this use case even though the drives themselves are fine.

## Ranked: Buy / Avoid

| Rank | Drive | Verdict |
|---|---|---|
|1|Acer RE100 256GB|**Buy**|
|2|HP S650 240GB|**Buy**|
|3|WD Green 240GB|**Buy**|
|4|MSI Spatium S270 240GB|**Buy**|
|5|Addlink S20 256GB|**Buy** (verify you get original S20, not S20M)|
|6|Crucial BX500 240GB|**Buy**|
|7|Lexar NS100 128GB|**Avoid** — only because of capacity, not quality|
|8|Lexar NQ100 240GB|**Avoid** — QLC + inconsistent TBW data|
|9|Lexar NQ100 128GB|**Avoid** — spec sheet unverifiable/likely nonexistent SKU|
|10|Kingston A400 240GB|**Avoid** — firmware-bricking track record, inconsistent components|

## Top 2 picks
1. **Acer RE100 256GB** — best combination of capacity, TBW (140TB), and warranty (5yr) in the list; consistent TLC NAND with no reported batch-swap issues.
2. **WD Green 240GB** — most established brand of the bunch with a long, stable track record for this exact segment (budget laptop boot/dev drive); no QLC or firmware-lottery concerns.

(HP S650 and MSI Spatium S270 are both essentially tied with these two — buy whichever is cheapest/most available where you are.)

## Installation notes for the Pavilion m6
- **Clean install vs. clone**: Since you're moving from HDD to SSD on an aging system, a **clean Windows install** is the better choice — it avoids carrying over an HDD-era partition alignment and lets Windows properly detect the drive as SSD (enables TRIM automatically). Cloning is fine if you don't want to reconfigure everything, but double-check **AHCI mode is enabled in BIOS** either way (not IDE) for TRIM/SSD optimizations to work.
- **Bracket/caddy transfer**: The m6's primary bay holds the drive in a metal bracket with side rails (this is standard for that chassis, which originally shipped with a 9.5mm HDD). All the SSDs above are 7mm. You need to **transfer the original bracket from your old HDD onto the new SSD** — it mounts from the sides, so the extra thickness isn't an issue; you don't need a separate spacer/shim.
- After install, confirm TRIM is active (`fsutil behavior query DisableDeleteNotify` should return 0) and leave Windows' default SSD handling alone (no manual defrag scheduling needed on Win10/11).
- With only 8GB RAM, Windows will lean on the pagefile sometimes — another reason TLC over QLC matters here, and another reason not to go below 240GB.

## Laptop optical bay

The HP Pavilion m6-1045dx uses an ultra-slim 9.5 mm optical drive bay, which sets the size of a drive caddy.
