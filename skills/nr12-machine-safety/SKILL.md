---
name: nr12-machine-safety
description: Checks starting, stopping, emergency stop, guards and machine panel against Brazil's NR-12, with the clause number. Use for mills, agitators, conveyors and any machine with accessible moving parts.
---
# NR-12 in the electrical project

NR-12 deals with the accident that has already happened many times: a machine that starts by itself, a door that opens with the blade turning, an emergency stop that doesn't stop.

## Standard
NR-12, public text on the website of Brazil's Ministry of Labour. The last amendment listed in the version consulted is Ordinance MTE 344, of 21/03/2024. Check whether there is a newer one. Technical support: NBR ISO 12100:2013, NBR ISO 13849-1:2019, NBR ISO 13850:2021 and NBR ISO 14119:2021.

## Inputs
- Risk assessment per machine, with the category or PL of each function.
- List of access points: doors, covers, loading openings.
- Stopping time of each movement, measured or from a catalogue, in s.
- Who operates, cleans and clears jams.

## Step by step
1. Start and stop (12.4.1): the operator can reach it, nobody starts it by accident, and it can always be switched off.
2. Energising the machine can't start it (12.4.2).
3. Start and stop control at up to 25 Vac or 60 Vdc (12.4.13).
4. Safety interface with a defined category, fault detection and manual reset after actuation (12.5.2 and 12.5.3).
5. Access more than once per shift asks for an interlocked movable guard (12.5.6). If the machine takes time to stop, add guard locking.
6. Doors in series in the same channel: read 12.5.6.1 and ISO/TR 24119. The series can hide a fault.
7. Emergency stop (12.6): a button at each station, latching, category from the assessment. It complements the protection and doesn't replace a guard.
8. Panel: closed door, shock warning sign, IP for the environment (12.3.5). Phase loss and reversal when they cause a risk (12.3.7.2).
9. The main switch isn't for starting and stopping (12.3.8).

## Example: brewery mill
- Cover with switch SM-01 in series with EM, EM-02 and EM-03 on relay KS-01.
- The cover opens every day. A fault in its switch can disappear when someone presses and releases an emergency stop in the same series.
- Way out: a separate relay for the cover, or a switch with individual diagnostics. Take it to the risk assessment.
- If the roller takes 3 s to stop and a hand arrives at 1.6 m/s, the safety distance is 4.8 m. It becomes clear that the cover has to stay locked until it stops.

## Site traps
- An emergency button behind the machine, far from whoever feeds it.
- Reset inside the danger zone or where the area can't be seen.
- A safety switch fixed with an ordinary screw. It comes off with a Phillips screwdriver and goes into a pocket.
- A "temporary" jumper on the relay during commissioning.

## Reject if
- A safety function has no category or PL of known origin.
- The reset starts the machine instead of only allowing it to start.
- The ordinary PLC carries out the emergency stop on its own.
- The machine comes back when the power does.

## In the program
- Checks: protection and contactor cut all three phases on the drawing, and the contacts used exist in the part.
- Doesn't check: dual channel, category, reset, stopping time, distance, button position and guard.

## Needs a person
Risk assessment, validation and report by a qualified professional. Stopping time measured on the assembled machine.
