# ATM Virtual Circuits for DSL

This guide is a comprehensive reference for configuring an ATM (Asynchronous Transfer Mode) Virtual Circuit (VC) for a DSL broadband connection. It breaks down the complex terminology and layered settings found in a router's WAN configuration interface.

📡 The Foundation: ATM, DSL, and the Virtual Circuit

Traditional ADSL broadband uses a layered network architecture. The ATM layer provides the fundamental transport, packaging all data into small, fixed-length units called cells (53 bytes each: a 5-byte header and a 48-byte payload). This is different from Ethernet's variable-length frames.

A Virtual Circuit (VC) is a logical, pre-defined path through the ATM network. It's not a physical wire but a connection established between your router and the ISP's equipment (like a DSLAM). Multiple VCs can run over the same physical copper line, allowing a single connection to carry different types of traffic, such as internet data and IPTV, separately. The ATM VC setting in your router is where you create and manage these individual logical paths.

🆔 The Address: VPI and VCI

These are the most critical parameters for establishing a connection. They act as the unique address for your virtual circuit.

· VPI (Virtual Path Identifier) : Identifies a "virtual path," which is a bundle of several virtual circuits. Think of it as a major highway. In a User-to-Network Interface (UNI) header, it typically occupies 8 bits, giving a standard range of 0 to 255.
· VCI (Virtual Channel Identifier) : Identifies a specific "virtual channel" within the virtual path (VPI). This is like a specific lane on the highway. It occupies 16 bits, giving a standard range of 32 to 65535.

Critical Note: The VPI/VCI values are assigned by your ISP and must match exactly on both your router and the ISP's equipment (DSLAM) for the connection to work. Common default values often seen are VPI 0 or 8, and VCI 35 or 48. If these are incorrect, no data can flow.

🚦 Managing Traffic: ATM QoS (Quality of Service)

This section defines the "traffic contract" for the connection, ensuring different types of data (like voice vs. web browsing) get the appropriate network priority.

· ATM QoS (Service Category) : This dropdown selects the traffic behavior class.

ATM QoS Class Full Name Description Typical Use Case
CBR Constant Bit Rate Provides a fixed, guaranteed bandwidth. Highest priority. Real-time services like VoIP and video conferencing.
VBR-rt Variable Bit Rate - Real Time For bursty, real-time traffic that needs low delay. Interactive video or streaming.
VBR-nrt Variable Bit Rate - Non-Real Time For bursty data traffic that can tolerate some delay. Critical data, compressed audio, multimedia email, file transfers.
UBR Unspecified Bit Rate "Best effort" service. No guarantee of bandwidth or delay. Lowest priority. Standard internet browsing, email.

· Traffic Parameters (PCR, SCR, MBS) : These values define the limits of the traffic contract, usually specified in cells per second (cps).
  · PCR (Peak Cell Rate) : The maximum speed at which data can be transmitted. This is a hard limit and is required for all service categories.
  · SCR (Sustained Cell Rate) : The long-term average speed the connection is expected to maintain. This is relevant for VBR connections.
  · MBS (Maximum Burst Size) : The maximum number of cells that can be transmitted at the peak rate (PCR) in a single, temporary burst.

Note: For CBR service, only the PCR is relevant. For VBR services, all three (PCR, SCR, MBS) are used to define the traffic profile.

🌐 IP Version

· IP Version (IPv4/IPv4/IPv6/IPv6) : This selects the Internet Protocol version your connection will use. IPv4 is the traditional standard. IPv6 is the newer version with a much larger address space. The IPv4/IPv6 option enables "dual-stack," allowing the connection to use both protocols simultaneously.

🔌 Encapsulation and Connection Type

This section defines how your data is packaged and authenticated over the ATM network. The terminology mixes different protocol layers, which can be confusing.

· ISP (Connection Type) : This defines the method your router uses to connect to your ISP.

Connection Type Description Common Use Case
Dynamic IP Address The router automatically obtains an IP address from the ISP's server using DHCP. No username/password is typically required. Common for cable services and some DSL.
Static IP Address The ISP assigns a fixed, permanent IP address. You must manually enter the IP, subnet mask, and gateway. Business connections or users who need a permanent address.
PPPoA/PPPoE Point-to-Point Protocol over ATM/Ethernet. This is the most common method for DSL. It requires a username and password for authentication. The standard for most residential DSL services.
Bridge Mode The router acts as a simple bridge, passing the connection directly to a single connected device (like another router). It does not perform routing, NAT, or PPPoE authentication itself. Used when you have a separate, more powerful router to handle the connection.

· Low-Level Encapsulation (e.g., 1483 Bridged IP, LLC, VC-Mux) : These settings describe how data (like an IP packet or an Ethernet frame) is encapsulated into ATM cells. RFC 1483 (now superseded by RFC 2684) defines these methods.
  · LLC (Logical Link Control) : Allows multiple protocols to be multiplexed over a single ATM VC by adding an extra header to identify the protocol type. Slightly more overhead but more flexible.
  · VC-Mux (VC Multiplexing) : Typically dedicates one protocol per ATM VC. Less overhead and simpler, but the protocol type is inferred from the VC itself.

Note: For PPPoA/PPPoE connections, you will also need to select a multiplexing method, usually LLC or VC-Mux. Your ISP will specify which one to use.

🏗️ The Bigger Picture: DSL Network Architecture

Understanding the path your data takes helps put these settings into context.

· DSL Modem/Router (CPE): Your equipment at home. It establishes the physical DSL link and the ATM VC.
· DSLAM (Digital Subscriber Line Access Multiplexer) : Located in the ISP's central office. It terminates many individual DSL lines and aggregates the traffic onto a high-speed backbone. The VPI/VCI of your VC must match what is configured on the DSLAM port you are connected to.
· ATM Network: The core network that switches ATM cells between the DSLAM and the ISP's broader network.
· BRAS (Broadband Remote Access Server) : This is the gateway to the ISP's IP network. It terminates the ATM VCs and, for PPP-based connections, handles user authentication and IP address assignment.

📝 Summary and Troubleshooting Checklist

Configuring an ATM VC involves several layers. VPI/VCI are the fundamental addresses. QoS parameters manage traffic priority. Encapsulation and ISP connection type determine the protocol for communicating with your provider.

Troubleshooting Checklist:

1. No Connection: The most common issue is incorrect VPI/VCI values. Double-check these with your ISP first.
2. Authentication Failure: If you are using PPPoE/PPPoA, verify your username and password are correct.
3. Poor Performance/Latency: Ensure the QoS class and traffic parameters (if used) are appropriate for your service.
4. Bridge Mode Issues: If using Bridge Mode, ensure the device connected to the modem is configured to handle the connection type (e.g., PPPoE dial-up).
5. Incorrect Encapsulation: Using the wrong LLC/VC-Mux setting can prevent the connection from establishing. Confirm the correct type with your ISP.

If you are unsure about any of these settings, it is always best to contact your ISP for the correct values for your specific service.
