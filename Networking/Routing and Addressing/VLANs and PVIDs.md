# VLANs and PVIDs

The Complete Reference Guide to VLANs, PVIDs, and Port Configuration on Routers and Modems

This guide is built around the VLAN and PVID configuration pages you shared. It explains what every field means, how the underlying technology works, how to configure common real-world scenarios (IPTV, VoIP, guest Wi-Fi), and how to avoid and fix the most frequent mistakes.

Part 1: Core Concepts

1.1 What a VLAN Actually Is

A VLAN (Virtual Local Area Network) is a logically separated network that runs on shared physical hardware. Instead of requiring a separate cable and switch for every network segment, a VLAN-aware device groups ports and interfaces so that traffic stays isolated even though it travels over the same physical infrastructure. A router might place point-of-sale systems on one VLAN, guest Wi-Fi on another, and VoIP phones on a third, so a compromised guest device cannot reach payment systems and voice traffic does not compete with browsing for bandwidth.

Critically, VLAN separation alone does not block traffic between VLANs. Devices on different VLANs cannot communicate at Layer 2, but if the router has interfaces in both VLANs, routing between them is possible unless you add firewall rules or ACLs to enforce the boundary. The VLAN Group Setting and PVID Assign pages on your device define Layer 2 separation; whether traffic can cross between VLANs depends on the router’s Layer 3 configuration and firewall policies.

1.2 The 802.1Q Tag

VLAN tagging is how a device keeps multiple VLANs separate while sharing one physical link, using the IEEE 802.1Q standard. Without tagging, a single cable could carry only one VLAN, requiring a separate physical link for every VLAN between switches, access points, and routers.

VLAN tagging inserts a 4-byte tag into the Ethernet frame. Inside that tag, a 12-bit VLAN ID (VID) identifies which VLAN the frame belongs to, supporting up to 4,094 usable VLAN IDs (1–4094; 0 and 4095 are reserved). The tag has four components:

Component Size Purpose
TPID (Tag Protocol Identifier) 16 bits Set to 0x8100 to identify the frame as an 802.1Q-tagged frame
PCP (Priority Code Point) 3 bits IEEE 802.1p Class of Service (0–7; 5 = Voice, 4 = Video, etc.)
DEI (Drop Eligible Indicator) 1 bit Indicates whether the frame can be dropped under congestion
VID (VLAN Identifier) 12 bits The actual VLAN number (1–4094)

The TPID is what distinguishes a tagged frame from an ordinary Ethernet frame. The TCI field contains PCP, DEI, and VID.

1.3 Tagged vs. Untagged Frames

An untagged frame has no 802.1Q tag (or has only an 802.1p priority tag with a VID of 0). It carries no VLAN identity on the wire.

A tagged frame carries the 4-byte 802.1Q tag. When a VLAN-aware device receives a tagged frame, it extracts the VID from the header and forwards the frame only to ports that are members of that VLAN.

This distinction matters because end devices—PCs, printers, IP cameras—are almost always untagged. They do not understand VLAN tags and expect ordinary Ethernet frames. Switches, routers, and access points, however, can use tags to carry multiple VLANs over a single uplink.

Part 2: PVID — The Port VLAN ID

2.1 What PVID Means

Every physical port on a switch or router has a PVID (Port VLAN ID), also called the native VLAN or access VLAN depending on port mode. The PVID is the VLAN to which untagged ingress traffic is assigned.

When an untagged frame arrives on a port, the device associates it with that port’s PVID. Forwarding decisions for that frame are then based on the PVID, insofar as VLAN membership is concerned. The PVID is used internally within the device; it is not a tag that appears on the wire in the same way a VLAN tag does.

If no VLANs are configured, all ports are assigned to a default VLAN with a PVID of 1. This is why the VLAN Group Summary on your device shows all ports in VLAN 1 with no tagged ports—it is the default, single-VLAN configuration.

2.2 How PVID Interacts with Tagged and Untagged Traffic

The behavior differs depending on whether the incoming frame is tagged:

· Untagged ingress: The frame is assigned the port’s PVID. If the PVID is 1, the frame is treated as belonging to VLAN 1.
· Tagged ingress: The frame keeps its existing VID. The PVID is not used to make forwarding decisions for tagged frames—the VID in the tag is used instead.

A port can have only one PVID, but it can be a member of many VLANs for tagged traffic. This is why a single physical uplink can carry multiple VLANs (tagged) while still having a default VLAN for any untagged traffic that happens to arrive.

2.3 PVID on Access vs. Trunk Ports

The meaning of PVID changes with port mode:

Port Mode PVID Equivalent Behavior
Access Access VLAN The port belongs to one VLAN. Untagged traffic in and out. PVID and the port’s VLAN are the same thing.
Trunk Native VLAN The port carries multiple VLANs tagged. Untagged traffic is assigned to the native VLAN (PVID).
Hybrid Native VLAN Similar to trunk, but more flexible about which VLANs are sent tagged vs. untagged.

On an access port, PVID and the port’s VLAN are identical. On a trunk port, PVID defines the native VLAN, which is the VLAN for untagged traffic traveling over the trunk. Hybrid ports resemble trunk ports but add additional configuration flexibility.

Part 3: Port Types Explained

3.1 Access Ports

An access port connects to an end device—a PC, printer, IP camera, or similar. It belongs to one VLAN and sends and receives untagged frames. When an untagged frame arrives, the access port adds a tag with its access VLAN internally, forwards the frame within that VLAN, and strips the tag before sending the frame out to the end device.

Access ports are the simplest and most common configuration. In a home or small-business router, the Ethernet ports are typically access ports in VLAN 1 by default.

3.2 Trunk Ports

A trunk port carries traffic for multiple VLANs over a single physical link. It connects switches to switches, switches to routers, or routers to access points. Frames for all VLANs except the native VLAN (PVID) are sent tagged, so the receiving device can distinguish which VLAN each frame belongs to.

Trunk ports are essential when you need to extend multiple VLANs across a single cable—for example, connecting a router to a managed switch that serves several VLANs, or connecting a router to an access point that broadcasts multiple SSIDs mapped to different VLANs.

3.3 Hybrid Ports

A hybrid port is a flexible port that can belong to multiple VLANs and can send frames for some VLANs tagged and others untagged. It resembles a trunk port but gives you per-VLAN control over tagging behavior. Hybrid ports are common on routers that need to send untagged traffic to some devices while also carrying tagged VLAN traffic to others over the same interface.

Part 4: Your Device’s VLAN Pages Explained

4.1 VLAN Group Setting

This page defines VLAN groups—which ports and interfaces belong to each VLAN, and whether they are tagged or untagged members.

Key fields:

· VLAN Index / Group: The row number or group identifier. It is administrative, not a VLAN ID.
· Active: Enables or disables the VLAN group.
· VLAN ID (Decimal): The actual 802.1Q VLAN number (1–4094).
· ATM VCs: ADSL/ATM virtual circuits. p0–p7 are PVC (Permanent Virtual Circuit) ports, each corresponding to an ATM VC.
· Tagged: Whether that port sends VLAN-tagged traffic for this VLAN.
· Ethernet ports: e1–e4 are the physical LAN Ethernet ports.
· Wireless LAN ports: w1–w4 are WLAN/SSID interfaces. w4 is marked as the Guest Network.
· VLAN Group Summary: Shows the final result: which ports are members and which are tagged.

In the default configuration you shared, VLAN 1 contains all ports (e1–e4, w1, w4, p0–p7), and no ports are tagged. This is a single-VLAN, untagged-everything setup. All wired devices, all Wi-Fi clients (including guests), and all ATM VCs are in the same Layer 2 domain. There is no isolation between the guest network and the internal network at Layer 2.

4.2 PVID Assign

This page assigns the PVID for each interface: ATM VCs, Ethernet ports, wireless BSSIDs, and the Guest Network.

The PVID you enter must correspond to a VLAN that already exists in the VLAN Group Setting page, and the interface must be a member of that VLAN. If you set a PVID to a VLAN that is not configured, or if the interface is not a member of that VLAN, the interface can lose connectivity.

In the default setup, all PVIDs should be 1, matching the single VLAN 1 group. This ensures that untagged traffic from every port is assigned to VLAN 1 and forwarded normally.

4.3 The Relationship Between the Two Pages

Think of it this way:

· VLAN Group Setting answers: “Which VLANs exist, and which ports belong to them (tagged or untagged)?”
· PVID Assign answers: “When an untagged frame arrives on this port, which VLAN should it be assigned to?”

A port can be a tagged member of several VLANs (for trunk traffic) while still having one PVID for untagged ingress. For a port to work correctly with untagged end devices, its PVID must match the VLAN that the port is intended to use for untagged traffic, and that VLAN must include the port as an untagged member (or at least as a member).

Part 5: ATM VCs and VLANs on ADSL/VDSL Routers

5.1 What ATM VCs Are

On ADSL/VDSL connections, the WAN side uses ATM (Asynchronous Transfer Mode) virtual circuits. Each VC is identified by a VPI (Virtual Path Identifier) and VCI (Virtual Channel Identifier). Your ISP provides these values. A single physical ADSL line can carry multiple VCs—one for Internet, one for IPTV, one for VoIP, and so on.

In your device’s interface, p0–p7 correspond to these ATM PVCs. Each can be configured with its own VLAN ID if the ISP requires VLAN tagging on that service.

5.2 When You Need VLAN Tagging on an ATM VC

You need to tag an ATM VC when your ISP provides a service over a VLAN channel. This is common with:

· IPTV: The ISP may deliver IPTV on a separate VLAN from Internet traffic. The VLAN ID is provided by the ISP.
· VoIP: If the VoIP service is provided via a VLAN channel, you select the “Use VLAN ID” option and enter the ISP-provided VLAN ID.
· Internet: Some ISPs use VLAN tagging for the Internet service as well, particularly with VDSL and fiber-to-the-building setups.

If your ISP did not provide a VLAN ID, leave VLAN tagging disabled on that VC. Incorrectly adding a VLAN tag to a VC that does not expect one will break the connection.

5.3 VPI/VCI and Multiplexing

The VPI and VCI values are provided by your ISP. Typical defaults are VPI 8 and VCI 35 in some regions, but these vary widely. The multiplexing method is either LLC-based or VC-based, also specified by the ISP. You do not need to configure these unless your ISP requires it; the router’s default settings often work if the ISP uses standard values.

5.4 Mapping ATM VCs to VLANs

On the VLAN Group Setting page, you include p0–p7 as members of the appropriate VLAN. If an ATM VC carries tagged traffic (because the ISP uses VLAN tagging), you may need to mark it as a tagged member. If the VC carries untagged traffic, leave it untagged. The PVID Assign page then sets the default VLAN for untagged traffic arriving on each VC.

In most home setups, all ATM VCs are left in VLAN 1, untagged, and the ISP handles any tagging upstream. You only need to create separate VLANs for ATM VCs if you are isolating services (for example, IPTV on a dedicated VLAN) or if the ISP explicitly requires VLAN IDs.

Part 6: Wireless BSSIDs, SSIDs, and VLANs

6.1 BSSID and SSID

A BSSID (Basic Service Set Identifier) is the MAC address of a specific wireless radio interface. An SSID is the network name that clients see. On a router with multiple SSIDs, each SSID is associated with a BSSID. In your interface, w1–w4 represent the wireless BSSID interfaces, and w4 is designated as the Guest Network.

6.2 Mapping Wireless Interfaces to VLANs

To isolate guest Wi-Fi from the internal network, you assign the guest BSSID (w4) to a different VLAN than the internal BSSIDs (w1–w3). For example:

· Internal Wi-Fi (w1, w2, w3): VLAN 1 (PVID 1, untagged member of VLAN 1).
· Guest Wi-Fi (w4): VLAN 10 (PVID 10, untagged member of VLAN 10).

On the VLAN Group Setting page, create VLAN 10 and include w4 as an untagged member. On the PVID Assign page, set the Guest Network PVID to 10. Wireless clients connecting to the guest SSID will then be placed in VLAN 10, isolated from VLAN 1 clients at Layer 2.

If you want the guest SSID to have internet access but no access to the internal LAN, the router must have a Layer 3 interface in VLAN 10 with appropriate firewall rules (often called guest isolation or client isolation). Some routers also offer a “Guest Network” feature that automatically handles this without manual VLAN configuration.

6.3 Tagged Wireless Uplinks

If the access point is separate from the router and connected via an Ethernet cable, the link between them must be a trunk carrying tagged VLANs. The AP’s SSIDs are then mapped to VLANs, and the switch/router port connected to the AP is configured as a tagged member of those VLANs. In your integrated router, this mapping is internal, but the principle is the same: the wireless interface’s PVID determines the VLAN for untagged client traffic, and tagged VLANs can be carried if the wireless system supports it.

Part 7: Common Configuration Scenarios

7.1 Scenario A: Default Single-VLAN (No Changes Needed)

If you are not configuring IPTV, VoIP, or guest isolation, leave everything as it is:

· VLAN Group Setting: One group, VLAN ID 1, all ports untagged.
· PVID Assign: All PVIDs set to 1.

This is the safest configuration. It provides basic connectivity with no segmentation. Do not change it unless you have a specific requirement.

7.2 Scenario B: Isolating the Guest Network

Goal: Guest Wi-Fi clients should have internet access but should not reach internal wired or wireless clients.

1. VLAN Group Setting: Create a new VLAN group, e.g., VLAN 10. Add the Guest Network interface (w4) as an untagged member. Ensure VLAN 1 still contains w1–w3 and e1–e4.
2. PVID Assign: Set the Guest Network PVID to 10. Leave all other PVIDs at 1.
3. Router/Gateway: Ensure VLAN 10 has a Layer 3 interface (often automatic) and configure firewall rules to block traffic from VLAN 10 to VLAN 1. Some routers have a “Guest Network” checkbox that does this automatically.

Result: Guest clients are in VLAN 10, get IP addresses from a separate subnet (if configured), and cannot reach VLAN 1 devices. They can reach the internet through the router.

7.3 Scenario C: IPTV on a Dedicated VLAN

Goal: IPTV traffic from the ISP should be separated from Internet traffic and delivered to the correct LAN port or wireless interface.

1. ATM VC: Your ISP may use a specific VC (e.g., p1) for IPTV, possibly with a VLAN ID. Configure that VC with the ISP-provided VLAN ID if required.
2. VLAN Group Setting: Create a VLAN for IPTV (e.g., VLAN 20). Add the IPTV VC (p1) and the LAN port connected to the IPTV set-top box (e.g., e4) as members. If the set-top box expects untagged traffic, mark them as untagged members.
3. PVID Assign: Set the PVID of p1 and e4 to 20 (if untagged) or leave them at their tagged VLAN membership (if tagged).

Result: IPTV traffic stays in VLAN 20 and is delivered only to the IPTV port, not to the general LAN. Internet traffic remains in VLAN 1.

7.4 Scenario D: VoIP on a Dedicated VLAN

Goal: VoIP traffic should be prioritized and separated.

1. VLAN Group Setting: Create a VLAN for VoIP (e.g., VLAN 30). Add the VoIP VC (if applicable) and the LAN port connected to the IP phone as members. If the phone is VLAN-aware, it may use tagged traffic; otherwise, use untagged.
2. PVID Assign: Set the PVID of the VoIP port to 30.
3. QoS: Configure the PCP priority (often 5 for voice) if the device supports it. The 802.1p PCP field provides Layer 2 prioritization.

Result: VoIP traffic is isolated and can be prioritized over bulk data.

Part 8: Troubleshooting and Common Mistakes

8.1 No Connectivity After Changing VLAN Settings

The most common causes:

· PVID set to a VLAN that does not exist: If you set a port’s PVID to 10 but VLAN 10 is not defined in the VLAN Group Setting, untagged traffic on that port has no valid VLAN and is dropped. Always create the VLAN first, then assign the PVID.
· Port not a member of the VLAN: Even if the VLAN exists, the port must be a member of that VLAN for traffic to be forwarded. If you set PVID 10 but the port is not in VLAN 10’s member list, traffic will fail.
· Untagged end device on a tagged-only port: If a port is configured as a tagged member only and an untagged PC is connected, the PC’s traffic may not be assigned correctly. Access ports (untagged) should be used for end devices.

8.2 Native VLAN Mismatch on Trunks

When two devices are connected via a trunk, the native VLAN (PVID) on both sides must match. If one side uses native VLAN 1 and the other uses native VLAN 10, untagged frames will be assigned to different VLANs on each side, causing a native VLAN mismatch. This can lead to VLAN leaking (traffic from one VLAN appearing in another) or connectivity failures.

The fix is to configure the same native VLAN (PVID) on both ends of the trunk link.

8.3 Trunk Allowed VLAN Lists

On some devices, trunk ports have an allowed VLAN list. If a VLAN is not in the allowed list, its traffic cannot pass over the trunk, even if the VLAN exists and the port is a member. This is a common source of “VLAN created but not working” problems.

If your router does not expose an allowed VLAN list, this is not a concern—but if you are connecting to a managed switch, verify that the switch’s trunk port allows the VLANs you are using.

8.4 Management VLAN Lockout

The management VLAN is the VLAN through which the router’s administrative interface is accessed. It defaults to VLAN 1. If you change the management VLAN without ensuring your administrative PC is in the new VLAN, you can lock yourself out of the router. Always verify management access before and after VLAN changes, and keep a backup of the configuration if possible.

8.5 Guest Network Not Isolated

If guest clients can still reach internal devices:

· Verify that the guest SSID is mapped to a different VLAN/PVID than the internal SSIDs.
· Verify that the router has firewall rules or ACLs blocking traffic between the guest VLAN and the internal VLAN. VLAN separation alone does not block inter-VLAN routing if the router has interfaces in both VLANs.
· Check that client isolation (blocking guest-to-guest traffic) is enabled if desired. Many guest network features include a “client isolation” option that prevents wireless clients on the same SSID from communicating with each other.

8.6 IPTV or VoIP Not Working After VLAN Changes

· Confirm the ISP’s required VLAN ID and VPI/VCI values.
· Ensure the ATM VC for that service is a member of the correct VLAN and has the correct PVID.
· If the service requires tagged traffic, verify that the VC and the LAN port are marked as tagged members of the VLAN, not untagged.
· If the set-top box or phone expects untagged traffic, ensure the port’s PVID matches the service VLAN and the port is an untagged member.

Part 9: Best Practices and Safety Rules

1. Change one thing at a time. Configure a VLAN, assign the PVID, test connectivity, then move to the next change. This makes it much easier to isolate the cause of a problem.
2. Always create the VLAN before assigning a PVID. A PVID pointing to a nonexistent VLAN will break connectivity.
3. Keep the management VLAN accessible. If you change the management VLAN, ensure you have a way to regain access (console access, a PC in the new VLAN, or a known recovery procedure).
4. Match native VLANs on trunks. If two devices are connected via a trunk, use the same PVID/native VLAN on both sides.
5. Use access ports for end devices. PCs, printers, and IP phones (unless VLAN-aware) should connect to untagged access ports with a PVID matching their intended VLAN.
6. Use trunk ports for infrastructure links. Switch-to-switch, router-to-switch, and router-to-AP links should be trunk ports carrying tagged VLANs.
7. Document your VLAN plan. Write down which VLAN ID serves which purpose, which ports are members, and which PVIDs are assigned. This makes troubleshooting far easier.
8. Do not add VLAN tags unless the ISP or network design requires them. Incorrect tagging is a frequent cause of broken internet, IPTV, and VoIP services.
9. Back up your configuration before making changes. If the router supports configuration export, use it. If not, take screenshots of the VLAN and PVID pages before editing.
10. Test the guest network from a client device. After configuring guest isolation, connect a device to the guest SSID and try to reach an internal device (e.g., ping a LAN PC). If it succeeds, your isolation is not working—check firewall rules and VLAN membership.

Part 10: Quick Reference Tables

10.1 PVID vs. Tagged Traffic Behavior

Scenario What Happens
Untagged frame arrives on port with PVID 1 Assigned to VLAN 1 internally; forwarded within VLAN 1.
Untagged frame arrives on port with PVID 10 Assigned to VLAN 10 internally; forwarded within VLAN 10.
Tagged frame with VID 20 arrives Forwarded according to VID 20; PVID is ignored for forwarding.
Port sends frame on its PVID VLAN Typically sent untagged (native VLAN behavior).
Port sends frame on a non-PVID VLAN Typically sent tagged (trunk behavior).

10.2 Port Mode Summary

Port Mode VLANs Supported Tagging Behavior Typical Use
Access One Untagged in, untagged out PCs, printers, IP cameras
Trunk Multiple Tagged for all VLANs except native (PVID) Switch-to-switch, router-to-switch, router-to-AP
Hybrid Multiple Per-VLAN choice of tagged or untagged Flexible uplinks, mixed devices

10.3 Your Device’s Interfaces

Interface Label Type Corresponds To
p0–p7 ATM PVCs ADSL/VDSL virtual circuits (VPI/VCI)
e1–e4 Ethernet Physical LAN ports 1–4
w1–w3 Wireless BSSIDs Main Wi-Fi SSIDs
w4 Wireless BSSID Guest Network SSID

Closing Note

The pages you shared control the Layer 2 fabric of your router—which ports and interfaces belong to which VLANs, and how untagged traffic is classified. For a standard home setup with no special ISP requirements, the default single-VLAN configuration (VLAN 1, all PVIDs 1, no tagging) is correct and should be left alone. VLANs become necessary only when you need to separate services (IPTV, VoIP, guest Wi-Fi) or isolate traffic for security. When you do configure VLANs, the two rules that prevent most failures are: create the VLAN before assigning its PVID, and match native VLANs on both ends of any trunk.
