# Access Control Lists

Here is a comprehensive reference guide to your router's Access Control List (ACL) page. This guide explains the underlying principles, every field, configuration workflows, and security best practices to help you manage router access effectively.

---

🧭 Part 1: ACL Fundamentals

An Access Control List (ACL) is a set of rules that determines which network traffic is allowed or blocked. On your router, this page specifically controls who can access the router's own management services (like the web admin page at 192.168.1.1, SSH, Telnet) from different network interfaces. ACLs are generally used to control and manage inbound and outbound traffic, and they can also help prioritize traffic or restrict remote users from accessing the network.

Key Principles

1. Top-Down Evaluation: Rules are checked sequentially from the lowest index number (e.g., Rule 1) to the highest. The first rule that matches the traffic is applied, and the router stops checking further rules.
2. Implicit Deny: At the end of every ACL, there is an invisible "implicit deny" rule. If a packet does not match any of your explicit rules, it is automatically denied.
3. Rule Specificity: Rules with strict conditions (e.g., a specific IP and a specific application) must be placed before rules with loose conditions (e.g., 0.0.0.0 and ALL). Otherwise, the loose rule will match first, and the strict rule will never be processed.
4. Directionality: ACL rules based on IP addresses are effective in only one direction. If you need to block traffic in both directions between two segments, you must configure a separate rule for each direction.

---

📋 Part 2: Field-by-Field Explanation

Here is what each setting on the page controls:

Field Description
IP Version Choose IPv4 for most home networks or IPv6 if your ISP provides it.
ACL (Activated/Deactivated) The master on/off switch for the entire ACL feature. If set to Deactivated, all rules are ignored.
ACL Rule Index A numeric ID for the rule. It determines the order of evaluation; lower numbers are checked first.
Active (Yes/No) Enables or disables a specific rule without deleting it.
Secure IP Address The IP address or range this rule applies to.  • 0.0.0.0 ~ 0.0.0.0 = all IPv4 addresses (wildcard).  • For a single device, enter the same IP in both fields (e.g., 192.168.1.100 ~ 192.168.1.100).
Application The specific router service this rule manages. Options typically include:  • ALL: Every service (use with caution).  • HTTP / HTTPS: The router's web management page.  • Telnet / SSH: Command-line access to the router.  • FTP / TFTP: File transfer services for backups or firmware updates.  • SNMP: Network monitoring service.
Interface Where the rule is applied.  • LAN: Local network only (the safe default).  • WAN: The internet (dangerous if misconfigured).

---

🛠️ Part 3: Step-by-Step Configuration Workflow

Example 1: Allow Only One PC to Access Router Settings

Let's create a rule that allows only the admin computer (IP 192.168.1.100) to access the router's secure web page from the local network.

1. Set Global ACL: Ensure ACL is set to Activated.
2. Choose Index: Select an unused ACL Rule Index (e.g., 2).
3. Set Active: Set Active to Yes.
4. Define IP Range: Enter 192.168.1.100 in both fields for the Secure IP Address.
5. Select Application: Choose HTTPS from the Application dropdown.
6. Select Interface: Choose LAN from the Interface dropdown.
7. Save: Apply the settings.

Result: Only the device at 192.168.1.100 can access the router's secure web page from your local network. All other LAN devices are denied access to HTTPS management by the implicit deny rule.

Example 2: Allow All LAN Devices, All Services (Default)

This is the same as your current listing.

Field Value
IP Version IPv4
ACL Activated
ACL Rule Index 1
Active Yes
Secure IP Address 0.0.0.0 ~ 0.0.0.0
Application ALL
Interface LAN

Result: Any LAN device can access all router services on the LAN. This is permissive but safe because it is restricted to the LAN interface.

---

⚠️ Part 4: Security Best Practices

1. Never Expose WAN Management: Allowing 0.0.0.0 ~ 0.0.0.0 on WAN with ALL or HTTP/HTTPS applications is a severe security risk. It allows anyone on the internet to attempt to access your router's admin page.
2. Disable Remote Management: If your router has a separate Remote Management or WAN Access setting, disable it. For example, on TP-Link routers, you can go to "Access Management – ACL" and create a rule that only allows LAN access, effectively disabling remote WAN access. On other brands, look for options like "Management → Access Control → Remote Access" and uncheck the "Web" box.
3. Use VPN for Remote Access: If you need to manage your router from outside your home, set up a VPN server on the router and connect to it first. This is far more secure than opening WAN ports.
4. Adopt the Principle of Least Privilege: Only grant the access that is absolutely necessary. Avoid broad ALL rules when a specific application is sufficient.
5. Regularly Review Rules: Periodically check your ACL list to ensure no unnecessary or overly permissive rules have been added.

---

💡 Part 5: Troubleshooting & Advanced Notes

· Locked Out? If you accidentally create a rule that blocks your own access, perform a factory reset on the router to restore default settings.
· Rule Not Working? Check the Index order. A higher-priority rule (lower number) might be matching the traffic first. Also, verify the Application and Interface match your intent.
· Rule Deletion: On many systems, you cannot delete a specific statement after it has been configured. The only way to alter it is to delete the entire access list and reconfigure it.
· IPv6 Considerations: IPv6 ACLs are very similar to IPv4 setups, but you may need to account for additional protocols required for IPv6 to function properly. On some systems, you can create an address list from which you allow access to the device.

---

📖 Summary

This page gives you granular control over who can reach your router's management services. The safest configuration is to keep access restricted to LAN only and use specific rules for the devices that need it. Remember the three key principles: top-down evaluation, implicit deny, and rule specificity.

If you tell me what you are specifically trying to achieve (e.g., "I want only my PC to access the router page" or "I need to block a specific device"), I can help you configure the exact rule.
