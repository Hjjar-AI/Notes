# Windows adapter settings (Realtek)

These steps apply to a Realtek Gigabit or Fast Ethernet adapter on Windows 10. Adapter names and tab labels vary by driver version, so match the labels you see.

Windows 10 is past Microsoft's end of support. Check Microsoft's current lifecycle page before using it on a machine that is connected to the internet.

## Set Speed & Duplex

1. Press Windows + X and open **Device Manager**.
2. Expand **Network adapters** and open the Realtek adapter's **Properties**.
3. Open the **Advanced** tab.
4. Select **Speed & Duplex** and set it to **100 Mbps Full Duplex** to test. Use **10 Mbps Full Duplex** for the 10 Mbps test.
5. If listed, set **Green Ethernet** and **Energy Efficient Ethernet** to **Disabled**. These save power, but they can prevent a marginal link from coming up.
6. Click **OK**, then disable and re-enable the adapter, or restart the PC.

Test each speed separately and check the result after each change.

## Stop the adapter from sleeping

On the **Power Management** tab, clear **Allow the computer to turn off this device to save power**. This matters if the adapter drops out after idle periods.

## Check the link

Open **Settings > Network & Internet > Status**, then select the connection's hardware and connection properties. The link speed shows the negotiated value.

## What the result means

- A link at the forced speed but not at the default setting matches the pattern in the [diagnosis ladder](diagnosis-ladder.md#step-3-force-the-speed-test-only).
- No link at any setting, while Linux also shows no carrier on the same cable and port, points to the hardware, not the driver.
- Set the same speed on the PC and on the router or switch's port. If the partner is forced to a different speed or half duplex, the link can be unreliable.
