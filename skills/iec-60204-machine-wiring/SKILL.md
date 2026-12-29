---
name: iec-60204-machine-wiring
description: Checks machine wiring and control against NBR IEC 60204-1, covering isolation, colours, stop categories, 24 V and tests. Use when the panel controls a machine and doesn't just supply a building.
---
# Electrical equipment of machines

NBR 5410 goes up to the machine's supply. From the incoming terminal inwards 60204-1 rules, and it is stricter on control.

## Standard
ABNT NBR IEC 60204-1:2025. IEC has edition 6.1, from 2016 with a 2021 amendment. In Brazil NR-12 is law and prevails where it is stricter.

## Inputs
- Machine boundary: where it starts and ends.
- Risk assessment with the stop functions defined.
- Voltage, fault level, total current and largest motor.
- List of 24 Vdc loads with current and distance.

## Step by step
1. One supply point per machine, when possible. If there are two, label each disconnector.
2. Main disconnector that can be padlocked open, with an accessible handle, usually between 0.6 and 1.9 m from the floor. Confirm in the standard.
3. Circuits that stay live with the main switch open have their own colour, orange, and a warning.
4. Colours: black for power, red for AC control, blue for DC control, light blue for neutral, green-yellow for PE only.
5. Stop category: 0 cuts the power at once; 1 brakes and then cuts; 2 stops with power on. Emergency uses 0 or 1.
6. Control: an earth fault can't start the machine or prevent it from stopping. Earth the common side of the power supply.
7. Power failure: when it returns, nothing restarts without a command.
8. Label conductors at both ends, with the same number as the diagram.
9. Tests: PE continuity, insulation with 500 Vdc and 1 MΩ or more, voltage test where applicable, functional test.

## Calculation: 24 Vdc solenoid 25 m away
- Current of 0.46 A, 1 mm² cable. ΔV = 2·I·L·ρ/S = 2 × 0.46 × 25 × 0.0225/1 = 0.52 V, or 2.2 %.
- A valve that accepts ±10 % still works with the supply at 24 V. With the supply at 22 V, 21.5 V is left, below the 21.6 V minimum.

## Site traps
- An emergency stop that only cuts the 24 V of the outputs and leaves the drive commanded over the network.
- A splice inside the wiring duct. Join wires only at terminals.
- Green-yellow used as a phase because "we ran out of black".
- A motor contactor with no reset when power returns: the pump starts with people nearby.

## Reject if
- No stop category is written for each function.
- A control wire has no number.
- The +24 V has no protection per branch or the 0 V is not earthed.
- The cover opens with exposed voltage and no warning.

## In the program
- Checks: one number per connection, loose ends, voltage at the drive command, one fuse per loop and all three phases cut by the protection.
- Doesn't check: colour, stop category, earth fault in control, 24 V drop, handle height and tests.

## Needs a person
Risk assessment and validation of the stops on the finished machine. Recorded tests, carried out by an authorised person.
