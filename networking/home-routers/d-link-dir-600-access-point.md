# D-Link DIR-600 Access Point

Here is a comprehensive, long-form reference guide for converting your D-Link DIR-600 (Hardware D1, Firmware 4.01) into a pure wireless access point (AP). This guide is designed to be a complete manual you can refer back to, covering the core configuration, solving the specific error you encountered, physical setup, and troubleshooting.

---

The Complete Guide to Configuring a D-Link DIR-600 as a Pure Access Point

📖 Understanding the Goal: What is a Pure Access Point?

When you use a router as a "pure access point," you are effectively disabling its routing, firewall, and DHCP (Dynamic Host Configuration Protocol) server functions. It becomes a simple "wireless switch." The goal is to extend your existing network's Wi-Fi coverage without creating a second, separate network (subnet). All devices connected to the DIR-600 will receive their IP addresses from your main router, allowing for seamless communication across your entire home network.

The official D-Link documentation explicitly states the necessary steps: Disable UPnP, Disable DHCP, and Change the LAN IP address to one that is available on your network.

---

⚙️ Prerequisites & Preparation

Before you begin, ensure you have the following:

1. Your Main Router's Information: You need to know the IP address of your main router (e.g., 192.168.1.1 or 192.168.0.1) and its DHCP range (the pool of addresses it hands out to devices, e.g., 192.168.1.100 to 192.168.1.200).
2. An Ethernet Cable: To connect the DIR-600 to your main router.
3. A Computer or Phone: To access the DIR-600's web interface.
4. The DIR-600 is Factory Reset (Recommended): If you've made many changes, it's best to start fresh. Press and hold the reset button on the back with a paperclip for about 10 seconds until the power LED turns orange.

---

🛠️ Step-by-Step Configuration Guide

Step 1: Accessing the DIR-600's Web Interface

Do this before connecting the DIR-600 to your main router.

1. Plug the DIR-600 into a power outlet. Do not connect it to your main router yet.
2. Connect your computer to one of the LAN ports (1-4) on the DIR-600 using an Ethernet cable.
3. Open a web browser and type the DIR-600's default IP address into the address bar: 192.168.0.1. Press Enter.
4. Log in. The default username is usually admin, and the password is often blank or admin.

---

Step 2: The Critical Step – Changing the LAN IP Address (Solving the Error)

This is where you encountered the error: "IP Address (192.168.1.1) or network used in the other interface!!"

Why this happens: This error means you are trying to assign an IP address to the DIR-600's LAN interface that is already in use by its WAN (Internet) interface. Your DIR-600's WAN port is still configured with a default IP, and the router is preventing an internal conflict. Since you are using it as an AP, the WAN port is irrelevant, but its settings still block the LAN configuration.

The Fix:

1. On the "LAN Interface Setup" page (which you have already found), you need to change the IP Address to a new, unique address.
2. Choose a New IP Address:
   · This new address must be in the same subnet as your main router.
   · It must be outside your main router's DHCP pool to prevent conflicts.
   · Example: If your main router is 192.168.1.1 and its DHCP pool is 192.168.1.100 to 192.168.1.200, you can set the DIR-600's LAN IP to 192.168.1.2 or 192.168.1.250.
   · Alternative: If you are unsure, changing it to a completely different subnet (like 192.168.0.250) can also work, but it's less ideal for management. The key is to avoid the exact address 192.168.1.1 that is causing the conflict.
3. Subnet Mask: Leave this as 255.255.255.0.
4. Click Save. The error should now be resolved.

⚠️ Important: After saving, you will no longer be able to access the DIR-600 at 192.168.0.1. You must use the new IP address you just set (e.g., 192.168.1.2) to access its settings from now on.

---

Step 3: Disabling the DHCP Server

You have already set DHCP Mode to None on the LAN Interface Setup page. This is correct. To be absolutely sure, verify this setting remains None. This ensures the DIR-600 does not try to assign IP addresses, leaving that job solely to your main router.

---

Step 4: Disabling UPnP (Recommended)

It is good practice to disable Universal Plug and Play (UPnP) to prevent any potential routing or security conflicts.

1. Navigate to Advanced > Advanced Network.
2. Uncheck the Enable UPnP checkbox.
3. Click Save Settings.

---

Step 5: Configuring Wireless Settings

Now, set up the Wi-Fi network that the DIR-600 will broadcast.

1. Go to Setup > Wireless Settings.
2. Wireless Network Name (SSID): You can either:
   · Use the same SSID as your main router for a seamless roaming experience (though your device may cling to a weak signal).
   · Use a different SSID (e.g., "HomeNetwork_Ext") to manually manage which network you connect to.
3. Security Mode: Select WPA2-PSK (or WPA2/WPA3 if available) for the best security.
4. Pre-Shared Key: Enter a strong Wi-Fi password.
5. Click Save Settings.

---

Step 6: The Physical Connection (Crucial)

This is the most common point of failure.

· DO NOT use the WAN (Internet) port on the DIR-600.
· Take an Ethernet cable and connect it from a LAN port on your main router to a LAN port on the DIR-600.
· The WAN port on the DIR-600 must remain empty.

Why? By connecting LAN-to-LAN, you are bridging the two devices at the switch level, extending your main network's broadcast domain. The DIR-600's routing functions are completely bypassed.

---

✅ Summary of Correct Configuration

Setting Correct Value Purpose
LAN IP Address An unused address in your main router's subnet (e.g., 192.168.1.2) Allows management and prevents IP conflicts.
Subnet Mask 255.255.255.0 Standard for most home networks.
DHCP Mode None Prevents a second DHCP server, ensuring all devices get IPs from the main router.
UPnP Disabled Reduces security risks and potential routing conflicts.
WAN Port Not connected The router's WAN interface is not used in AP mode.
Cable Connection Main Router LAN → DIR-600 LAN Bridges the networks correctly.

---

🧪 Verification & Testing

1. Connect a device (phone or laptop) to the new Wi-Fi network broadcast by the DIR-600.
2. Check the device's IP address. It should be in the same range as your main network (e.g., 192.168.1.x).
3. Try to access the internet. It should work seamlessly.
4. Try to access the DIR-600's management page using its new IP address (e.g., 192.168.1.2). It should load correctly.

If all these work, your DIR-600 is successfully configured as a pure access point.

---

🔧 Troubleshooting & Frequently Asked Questions

Q: I get the error "IP Address (192.168.1.1) or network used in the other interface!!" again.
A: You are likely trying to use an IP address that is already assigned to the WAN interface or is the same as your main router's IP. Change the LAN IP to a different address, such as 192.168.1.2 or 192.168.1.250.

Q: I can't access the DIR-600's settings page anymore.
A: After changing the LAN IP, you must use the new IP address to access the settings. If you forgot it, perform a factory reset on the DIR-600 and start over.

Q: The internet is not working on devices connected to the DIR-600.
A: Double-check the physical connection. Ensure the Ethernet cable goes from a LAN port on your main router to a LAN port on the DIR-600. The WAN port must be empty.

Q: Should I use the same Wi-Fi name (SSID) as my main router?
A: It is a matter of preference. Using the same SSID can create a "seamless" experience, but older devices might cling to a weak signal from one AP instead of switching to the stronger one. Using different SSIDs gives you manual control.

Q: What if my main router's IP is 192.168.0.1?
A: Then you should set the DIR-600's LAN IP to something like 192.168.0.2, ensuring it's outside your main router's DHCP pool.

Q: Can I connect the DIR-600 to my main router via a switch?
A: Yes, absolutely. The DIR-600 just needs to be connected to any LAN port on the same physical network as your main router.

---

🛡️ Maintenance & Final Notes

· Firmware: Your firmware version is 4.01. This is an older device, and firmware updates are unlikely. The procedures described here are standard and apply to the D1 hardware revision.
· Security: Even though it's an access point, always use strong Wi-Fi encryption (WPA2). Disabling UPnP is also a good security practice.
· Documentation: For your reference, the official D-Link manual for similar models explicitly outlines these steps: "Disable UPnP™, Disable DHCP, Change the LAN IP address to an available address on your network".

This guide should serve as your complete reference for setting up your DIR-600 as a reliable network extender.
