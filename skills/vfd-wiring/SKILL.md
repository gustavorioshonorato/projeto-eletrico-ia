---
name: vfd-wiring
description: Connects, mounts and sets up a variable-frequency drive with the manufacturer's data, covering power, control, 4-20 mA, screening, clearance and parameters. Use on every motor with a drive.
---
# Variable-frequency drive

There are two sheets: one with the terminals connected, another with mounting and parameters.

## Terminal sheet
1. Draw the drive from the front, with R, S, T, U, V, W and both earths in their real place.
2. Enlarge the control connector. Each terminal shows number, function, wire, ferrule and destination. An unused terminal appears as spare.
3. Check at which voltage the digital input switches. On the CFW500-IOS, P0271 leaves the factory as NPN (0 V) and can be set to 8, PNP (+24 V). The CFW500-IOS-PNP comes locked at 8. The module is chosen in `modulo_inversor`, in `projeto.json`, and the program rejects the project if the wire brings the wrong voltage.
4. The fault relay opens on a fault and on loss of power. That way a broken wire also raises an alarm.
5. If the analogue input accepts voltage and current, draw the switch in the right position.

## Mounting sheet
6. Dimensions, drilling, clearance above, below, in front and between two drives.
7. Screened motor cable, with the braid clamped over 360 degrees at both ends. A braid twisted into a pigtail won't do.
8. Control separated from power by the distance the manual asks for.
9. Parameters in three columns: number, factory value and project value.

## Reject if
- A normal stop cuts the power input. That is for emergency and maintenance.
- The earth is missing on the motor frame or on the drive.
- The parameter doesn't match the wire: 4-20 mA reference with the input set to 0-10 V.
- The input protection isn't the one the manufacturer recommends.

In the example: sheets 15, 16 and 17.
