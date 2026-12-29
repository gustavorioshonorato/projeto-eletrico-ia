---
name: iec-60617-symbols
description: Checks graphical symbols in electrical diagrams against IEC 60617 and the legend on the symbol sheet. Use when creating a symbol in the program, reviewing a sheet or receiving a drawing in ANSI style.
---
# Symbols following IEC 60617

The electrician reads the symbol before the text. An NO contact drawn as an ANSI capacitor costs an afternoon on site.

## Standard
IEC 60617, an online database kept by IEC, consulted in its 2026 version. Access is paid: check the symbol there and don't copy the library into the repository. Equivalent ABNT standard not confirmed; the old ones in the NBR 12519 to 12528 family need checking before you cite them.

## Inputs
- List of the project's devices, with number of poles, terminals and auxiliary contacts.
- Style requested by the client: IEC or ANSI. Choose one.
- Terminal numbering from the catalogue.

## Step by step
1. Always draw in the rest state: no voltage, no pressure, door open or closed as written on the sheet.
2. NO and NC contacts: the moving part travels in the same direction across the whole sheet. Vertically, NC crosses the fixed point.
3. Mark the function on the contact: circuit breaker with ×, disconnector with a bar, contactor with a semicircle, fuse switch with both.
4. The actuator is linked to the contact by a dashed line: thermal, magnetic, push-button, latching mushroom.
5. Timed contacts: the arc shows the direction of the delay, on energising or de-energising.
6. Auxiliary contacts have the function in the second digit: 1-2 is NC and 3-4 is NO. Overload relay: 95-96 NC and 97-98 NO.
7. Coil A1 and A2, with polarity when it has a diode or LED.
8. An invented symbol needs a name in the legend. A rectangular block with terminals is accepted for drives and PLCs.

## Example: reading a motor breaker
- Three poles with × and isolation: it breaks a short circuit and isolates.
- Thermal and magnetic rectangle on each pole.
- Auxiliaries 13-14 (NO) and 21-22 (NC) linked to the same dashed shaft.
- In the control circuit, 13-14 appears on another sheet with a cross-reference. The tag repeats, the terminal doesn't.

## Site traps
- An emergency stop drawn as an ordinary button. Latching and positive opening have their own marks.
- A level contact drawn with the tank full. Write "tank empty, contact open".
- Functional earth and PE symbols swapped.
- A block at a different scale makes the terminal miss the wire.

## Reject if
- The sheet mixes IEC and ANSI.
- A symbol in use is not in the legend.
- The contact was drawn actuated with no note.
- The terminal numbers are not those of the catalogue.

## In the program
- Checks: the symbol's pin touches a wire, each contact appears once and the number of NO and NC contacts fits the part.
- Doesn't check: whether the symbol's shape follows the standard and whether the rest state is right. You see that in the image of the sheet.

## Needs a person
An electrician who didn't make the project reads the sheet and explains the circuit. If they get it wrong, the symbol or the layout is poor.
