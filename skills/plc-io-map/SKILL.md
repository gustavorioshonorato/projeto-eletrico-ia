---
name: plc-io-map
description: Organises PLC inputs and outputs, with address, tag, wire, relay, normal state and what happens when the wire breaks. Use when creating PLC sheets, a point list or preparing the program.
---
# PLC points

The points live in `io`, in `projeto.json`. Sheet, terminal strip and cable list read from there.

## Steps
1. Each point has its own address, pin, function, origin or destination and wire number.
2. Choose a contact that reveals the fault: 1 is normal, 0 is a fault or a broken wire.
3. Say on the sheet what 1 and 0 mean, in words: running, tripped, no water.
4. An output that drives a coil goes through an interface relay. The relay protects the card.
5. Add up the output current and compare it with the card and the power supply.
6. Group by function, not by the order in which they appeared.
7. Leave spares drawn and numbered.
8. Every point refers to the sheet where the wire continues.

## Reject if
- Two signals use the same channel or the same wire number.
- A point in the list doesn't appear in any diagram. The program tests this.
- The motor running feedback comes from the command and not from the contactor's contact.

In the example: sheets 22 to 28.
