---
name: safety-circuit
description: Designs emergency stop, reset and interlocks that keep working if the PLC hangs. Use on every machine with motion, heat, pressure or access by people.
---
# Hard-wired safety

Main rule: if the PLC hangs with everything on, the protection still works.

## Steps
1. List what can hurt someone: what turns, heats, is under pressure or starts by itself.
2. The emergency stop goes through a safety relay, with two channels. The PLC only gets the signal.
3. The relay output cuts the supply of the contactors and starters.
4. Reset is manual and goes through the contactors' contacts. A welded contactor prevents reset.
5. After a power failure, nothing comes back by itself.
6. A heater requires a level contact and a temperature contact in its own circuit, outside the program.
7. Build the cause and effect matrix: each cause on a row, each machine in a column.

## Ask in each circuit
- What if this wire breaks?
- What if this contact welds?
- What if the power fails and returns?
- What if someone presses the emergency stop in the field?

## Reject if
- The emergency stop depends only on the program.
- A dangerous load has no second way of being switched off.
- The heater can switch on without water.

The risk assessment and the safety level belong to a qualified professional. This skill doesn't replace that assessment.

In the example: sheets 8, 19 and 20. The first version switched on 36 kW without water; the reviewer rejected it and the circuit gained the level contact.
