---
name: isa-5-1-instrument-tags
description: Forms and checks instrument and loop tags on the P&ID following ANSI/ISA-5.1, with letters, suffixes, bubbles and signal lines. Use when creating a P&ID, instrument index or I/O list.
---
# Instrument tags following ISA-5.1

The first letter is the measured variable. The rest says what the instrument does with it. Whoever swaps them writes "TL" and nobody knows whether it is temperature or level.

## Standard
ANSI/ISA-5.1-2024. Older projects use the 2009 edition. Check which one the client uses, because symbols and tables changed.

## Inputs
- P&ID or process description, with lines and vessels.
- Loop list: variable, range, function, whether it controls or only indicates.
- Numbering used in the plant and, in a renovation, the list of existing tags.

## Step by step
1. First letter: F flow, L level, P pressure, T temperature, A analysis, S speed, W weight, Z position, H manual.
2. Modifier right after it, if any: D differential, Q totalising, S safety, following the table.
3. Function letters: E element, I indication, T transmission, C control, S switch, V valve, Y relay or conversion, A alarm.
4. H, HH, L and LL come at the end: LSLL, TSH.
5. Give one number per loop. LE, LT, LIC and LV of the same loop share the same number.
6. Bubble: circle in the field; solid line across the middle, main panel; square with a circle, shared control system.
7. Lines: process thick and solid, electrical dashed, pneumatic with double strokes, data with circles.
8. User's choice letters (N and O, for example) and X, unclassified, go into the legend with their meaning.
9. Carry the identical tag to the index, terminal, PLC, HMI and nameplate.

## Check: brewery
| Tag | Reading | Note |
|---|---|---|
| LIT-101 | level indicating transmitter | right |
| TSH-101 | high temperature switch | right |
| LSL-101 | low level switch | right |
| XV-201 | X has no fixed variable | requires a line in the legend |

LIT-101, TT-101 and LSL-101 share 101 because they are in tank TQ-101. That is numbering by equipment, not by loop. It works if the symbol sheet says so.

## Site traps
- TIT and TT used for the same device on different sheets. The "I" is only there with a local display.
- PSH swapped with PAH. One is the switch, the other is the alarm on the screen.
- Thermowell, orifice plate and manifold with no tag. They have to be bought.
- Range in the index, 0 to 100 °C; in the PLC, 0 to 150 °C. The instrument measures correctly and the screen lies.

## Reject if
- The same tag appears on two instruments.
- A user's choice letter has no legend.
- The loop controls on the P&ID and the final element is missing.
- P&ID and index have different quantities.

## In the program
- Checks: analogue tag with +24 V, fuse and the right channel; tag on the drawing present in the bill of materials; two specifications for the same tag.
- Doesn't check: letters, bubble, line type, range between index and PLC, and loop number.

## Needs a person
Process and operation review the P&ID line by line. During installation, check tag, range and fluid against the nameplate.
