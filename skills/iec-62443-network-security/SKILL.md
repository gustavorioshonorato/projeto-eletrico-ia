---
name: iec-62443-network-security
description: Divides the industrial network into zones and conduits following IEC 62443, with a list of flows, remote access, passwords and backup. Use when drawing an automation architecture or when IT asks for a connection to the plant.
---
# Automation network security

The design question: if the supplier's laptop is infected, how far does it get?

## Standard
IEC 62443-3-2:2020 (risk, zones and conduits), 62443-3-3:2013 (system requirements and SL levels) and 62443-2-1:2024 (the asset owner's programme). In Brazil, ABNT IEC/TS 62443-1-1:2023, concepts, was confirmed. Check for other parts.

## Inputs
- List of equipment with IP address, firmware version and function.
- List of flows: who starts, to whom, protocol and port.
- Who needs remote access, to what and at what time.
- Consequence of a stop or an improper command on each device.

## Step by step
1. Take an inventory. Count the time clock, the camera and the supplier's router too.
2. Group into zones by consequence and function: control, supervision, safety, office, remote access.
3. Each connection between zones becomes a conduit with a written rule. Everything else is blocked.
4. Define the target SL, from 1 to 4, by risk. Compare it with what the equipment offers.
5. A protocol with no password, such as Modbus TCP, stays inside the zone or behind a rule by origin and port.
6. Remote access: VPN with a second factor, through an intermediate machine, released by someone at the plant and with an end time.
7. Change factory passwords, close the programming port and turn off unused services.
8. Keep the PLC program, drive parameters and HMI project off the network. Test a restore once a year.

## Example: flows in a plant like the brewery
| Origin | Destination | Port | Rule |
|---|---|---|---|
| HMI | PLC | 502/TCP | allow, same zone |
| PLC | meter PM-01 | RS-485 | no IP; whoever is in the PLC can reach it |
| Engineering laptop | PLC | manufacturer's port | only with a local key switch and a record |
| Office | data server | 443/TCP | allow through the intermediate zone |
| Office | PLC | any | block |

The switch in the example has 5 ports and doesn't separate zones. To connect it to the office, include a firewall in the project.

## Site traps
- The supplier's 4G router inside the panel, with nobody aware of it.
- A laptop on the office Wi-Fi with a cable to the machine. It became a bridge.
- VLANs with no rules between them. The drawing is separated and the traffic isn't.
- An IT scan on a network with an old PLC. It can hang the communication.

## Reject if
- The architecture has no table of flows.
- There is a direct path from the office or the internet to the PLC.
- A password appears on the drawing or in the repository.
- The program backup was never restored.

## In the program
- Checks: nothing about the network. An IP address is text on the architecture sheet.
- Doesn't check: repeated IP, zone, port, firmware and password.

## Needs a person
IT and automation approve the list together. Risk assessment and penetration testing only with written authorisation and the plant in a safe condition.
