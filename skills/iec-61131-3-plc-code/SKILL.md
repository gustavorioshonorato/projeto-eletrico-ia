---
name: iec-61131-3-plc-code
description: Writes and reviews PLC logic following IEC 61131-3 in ST, FBD or LD, with blocks for motors, scaling, interlocks and fault simulation. Use when generating a program, variable list or functional description.
---
# PLC program following IEC 61131-3

The program starts in the functional description. Code without one becomes guesswork at commissioning.

## Standard
IEC 61131-3:2025, edition 4. The current scope lists ST, LD and FBD, with SFC for structure. Instruction List (IL) was removed, according to a secondary source. The manufacturer may follow an earlier edition: see its declaration. ABNT adoption not confirmed.

## Inputs
- I/O list with tag, type, rest state and range.
- Cause and effect matrix and a description of each sequence.
- Desired state after power failure, signal failure and emergency stop.
- PLC model, cycle time and retentive memory.

## Step by step
1. Separate layers: reading and scaling, interlock, sequence, command, output, communication.
2. Create one block per type of equipment and one instance per tag: `P_101 : FB_Motor`.
3. Write each output in a single place. Two writes to the same output fight and the last one wins.
4. A protection input uses a contact that opens on a fault: a broken wire counts as a fault.
5. Analogue: below 3.6 mA or above 21 mA marks a bad signal. The sequence decides what to do about it.
6. Command with feedback: if the contactor doesn't confirm within 2 s, switch off and record it.
7. First cycle: clear the commands. Nothing starts by itself.
8. Put the unit in the name: `rGlycolTemp_C`, `tStartDelay`.

## Start block with feedback fault
```
IF NOT bEnabled OR bStop OR bFault THEN
    bCommand := FALSE;
ELSIF bStart THEN
    bCommand := TRUE;
END_IF;
tFeedback(IN := bCommand AND NOT bRunning, PT := T#2s);
IF tFeedback.Q THEN bFault := TRUE; bCommand := FALSE;
ELSIF bReset AND NOT bStart THEN bFault := FALSE; END_IF;
```

## Calculation: scale of TT-205, −20 to 40 °C
`T = −20 + 60·(I − 4)/16`. At 12 mA, 10 °C. Test five points: 4, 8, 12, 16 and 20 mA give −20, −5, 10, 25 and 40 °C.

## Site traps
- A timer called inside an `IF`: it stops counting when the condition drops.
- Comparing a REAL with `=`. Use a range.
- Retentive memory keeping "pump on" through a power failure.
- Forcing an input at commissioning and forgetting it. Ask for the list of forced points before handover.

## Reject if
- An output has no feedback and no justification.
- The emergency stop exists only in the program.
- A tag in the code is not in the I/O list.
- There is no simulation table with faults.

## In the program
- Checks: each point in the `io` list is in a diagram; each loop reaches the right channel.
- Doesn't check: any PLC code. The repository doesn't compile or simulate ST.

## Needs a person
A programmer who knows the brand reviews, simulates and does the bench test. A safety function goes into a safety PLC or relay, with its own validation.
