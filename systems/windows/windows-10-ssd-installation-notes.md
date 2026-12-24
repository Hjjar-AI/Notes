# Windows 10 SSD installation notes

Here is your complete, step-by-step master guide to get Windows 10 Pro installed on your new SSD without encountering the network crash loop or the 0x80070057 error.

Why This Happened

Windows 10 Pro has a built-in feature that automatically scans for wireless signals in the background during the setup phase. The moment it detects nearby Wi-Fi networks, it activates your motherboard's network chip using a generic driver. If that generic driver is incompatible with your new hardware, it triggers a system crash and a restart loop, which ultimately corrupted your first installation.

Step 1: Blind the Wi-Fi Hardware (Crucial)

Before you even turn on the PC, you must prevent the network card from finding any wireless signals so the generic driver never triggers a crash.
• If you are on a Desktop: Unscrew the external Wi-Fi antennas from the back of the PC completely.
• If you are on a Laptop: Locate the physical wireless switch on the chassis, or look for the Airplane mode icon on your keyboard's function keys (F1–F12). You will press this later to disable wireless physically.

Step 2: Wipe the Corrupted Installation

Because the previous attempt resulted in a 0x80070057 error, the files currently on your SSD are broken and must be cleaned.
1. Plug your Windows 10 installation USB into the PC.
2. Turn on the computer and immediately spam your motherboard's boot menu key (usually F11, F12, or F8) to boot directly from the USB.
3. Advance through the initial language screens until you see "Which type of installation do you want?".
4. Select Custom: Install Windows only (advanced).
5. Click on every single partition listed for your new SSD and click Delete [video].
6. Once the drive reads only as Drive 0 Unallocated Space, click Next. Windows will begin a fresh, clean installation.

Step 3: Complete the Offline Setup (The Bypass)

The PC will copy files and restart itself. When it boots back up to the region and keyboard layout screens:
1. (If on a laptop, press your physical Airplane Mode key combination now).
2. Proceed through the region and keyboard selection screens.
3. When you arrive at the network setup screen, Windows will attempt to scan. Because the antennas are removed or the card is off, it will find absolutely nothing.
4. Instead of crashing, Windows 10 Pro will present a link in the bottom-left corner that says "I don't have internet" or "Domain join instead". Click it immediately.
5. Windows will prompt you with "Who is going to use this PC?". Type your desired username, skip the password if you wish, and finish the prompts.
6. The system will build your profile cleanly and take you straight to your new Windows 10 Pro Desktop.

Step 4: Install the Correct Drivers

Do not plug in an Ethernet cable or reattach your Wi-Fi antennas yet.
1. Use a secondary device (like a phone or another PC) to visit your motherboard or laptop manufacturer's website.
2. Download the official Wireless (WLAN) and LAN drivers for your specific hardware model.
3. Transfer those driver files to a USB flash drive, plug it into your new PC, and install them.
4. Once installed, reattach your antennas or turn your Wi-Fi back on. Your computer will now connect to the internet perfectly without crashing.
Good luck with this fresh run! Once you reach the desktop, let me know if you need help finding the exact support page or driver files for your specific motherboard or laptop model.
