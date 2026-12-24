# CWMP and TR-069

To describe CWMP/TR-069 setup in more detail, it helps to look at what actually happens behind each field. TR-069 (CWMP) is a bidirectional, SOAP/HTTP-based management protocol where the router (CPE) is almost always the party that initiates the session, but the ACS can also request a session when it needs to push changes immediately.

🔄 How CWMP Sessions Are Initiated

There are two main ways a CWMP session starts:

1. CPE-Initiated (Router → ACS)
This is the normal path. The router opens a TCP connection to the ACS URL and sends an Inform RPC. This happens on boot, on a schedule (Periodic Inform), or when an asynchronous event occurs (e.g., IP address change, reboot, value change). The Inform message contains the router’s identity (Manufacturer, OUI, ProductClass, SerialNumber) and a list of Event Codes explaining why it is calling.

2. ACS-Initiated (ACS → Router)
When the ACS needs to act immediately, it cannot just open a TCP connection to the router (the router may be behind NAT and not listening on a public port). Instead, the ACS sends a Connection Request — an HTTP GET to a specific path on the router’s Connection Request Port, using the Connection Request credentials for HTTP authentication. The router validates the request and, in response, initiates a new outbound session to the ACS. The Connection Request itself is only a signal; the actual management session is still CPE-initiated.

---

🔍 Detailed Breakdown of Each Setup Field

CWMP (Master Enable/Disable)
This maps to the Device.ManagementServer.EnableCWMP parameter. When set to Deactivated, the CPE must not send any Inform messages or accept any Connection Request notifications. The factory default is usually Activated; a subscriber can re-enable it via factory reset or a LAN-side protocol.

Login ACS → URL
The exact FQDN or IP address of the ACS, including the path (e.g., https://acs.example.com:7547/cwmp). HTTPS is strongly preferred because HTTP transmits device parameters—including passwords—in clear text. If HTTPS is used, the router must validate the ACS server certificate against a trusted root CA stored on the device.

Login ACS → User Name / Password
These are HTTP authentication credentials used by the CPE to "log in" to the ACS (CPE → ACS direction). They are sent in the HTTP Authorization header when the router posts the Inform message. They are not the same as the Connection Request credentials.

Connection Request → Path
The local URL path on the router that the ACS uses when sending the Connection Request HTTP GET. This is often / or a vendor-specific path like /cr. The full Connection Request URL is effectively http://<router-WAN-IP>:<Port>/<Path>.

Connection Request → Port
The local TCP port on the router that listens for Connection Request messages. 7547 is the conventional TR-069 port, but the actual value must match what your ACS is configured to use. If the router is behind NAT, this port may need to be forwarded, or STUN/NAT traversal (Annex G) must be used so the ACS can reach the correct public IP and port.

Connection Request → UserName / Password
These are the HTTP authentication credentials the ACS must present when sending a Connection Request to the router (ACS → CPE direction). The router compares the received credentials against its locally configured values; if they match, the router proceeds to initiate the session; if not, authentication fails. Best practice is to use randomized, unique credentials per router rather than shared defaults.

Periodic Inform (Enable/Disable)
Maps to Device.ManagementServer.PeriodicInformEnable. When Activated, the CPE must periodically send an Inform to the ACS even if nothing has changed. This acts as a heartbeat, allowing the ACS to detect offline devices and keeping NAT bindings alive. The timer typically starts after every successful session.

Interval(s)
The duration in seconds between periodic Inform messages (PeriodicInformInterval). Common defaults range from 600 seconds (10 minutes) to 1200 seconds (20 minutes) , but values can be set anywhere from 300 seconds to 86400 seconds (1 day) . A shorter interval gives faster failure detection but increases network and ACS load. The periodic Inform is phase-locked to PeriodicInformTime (an absolute UTC reference), so all Informs occur at that reference time plus or minus integer multiples of the interval. For example, if the interval is 86400 and the reference is UTC midnight, Informs occur every day at midnight.

---

🛡️ Security Considerations

· Always prefer HTTPS for the ACS URL. HTTP exposes configuration parameters and credentials to man-in-the-middle attacks. In production, HTTPS is effectively mandatory.
· Upload the correct root CA certificate to the CPE before enabling HTTPS; otherwise, the router will reject the ACS connection.
· Disable CWMP if the router is not actually centrally managed. Leaving it enabled with a default or unknown ACS URL is an unnecessary attack surface.
· Lock down the Connection Request port with firewall rules so only the ACS IP range can reach it, and avoid exposing TR-069 details to end users.

---

⚠️ Common Setup Pitfalls

· Typo in the ACS URL can break provisioning for an entire batch of CPEs. Validate templates before mass rollout.
· Wrong port or path for Connection Request means the ACS can never trigger an immediate session; the router will only be reachable on its periodic schedule.
· Mismatched Connection Request credentials cause the router to silently reject ACS-initiated requests, making it appear "online" in the ACS but unresponsive to commands.
· NAT without STUN or port forwarding prevents ACS-initiated Connection Requests from reaching the router.

If you can share the exact field labels from your router's firmware or confirm whether your ISP requires CWMP, I can help you map each value to the correct Device.ManagementServer.* parameter.
