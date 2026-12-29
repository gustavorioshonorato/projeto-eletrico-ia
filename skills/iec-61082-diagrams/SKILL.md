---
name: iec-61082-diagrams
description: Organises a set of diagrams, cross-references, columns, sheets and revisions following IEC 61082-1. Use when building the sheet list or when the electrician gets lost between one sheet and another.
---
# Diagrams that can be followed

The test is simple: find the coil that closes a contact in under ten seconds, using only the sheet.

## Standard
IEC 61082-1:2014, edition 3 (confirm the current edition). Current ABNT adoption not confirmed. Symbols in IEC 60617, identification in IEC 81346.

## Inputs
- List of circuits, controls and PLC points.
- Paper size and minimum text height. In this repository, see `drafting-standard`.
- Reading order agreed with the panel builder.

## Step by step
1. Separate document types: single-line, circuit, layout, terminals, cables, materials. Each one answers one question.
2. Order of the set: cover, index, legend, general, power, control, PLC, terminals, panel, field, materials.
3. Flow from top to bottom and left to right. Supply on top, return at the bottom.
4. Divide the sheet into numbered columns or a grid with letters. The reference becomes `sheet.column`, for example `21.4`.
5. Below the coil, list its contacts: type, terminal, sheet and column. Next to the contact, the position of the coil.
6. A wire that leaves the sheet has a name and destination at both ends.
7. One wire, one number, all the way to a device terminal.
8. Text next to each column says its function: "Starts mill". Without it the sheet becomes a riddle.
9. Revision per sheet, with date, description and author. Mark the changed area.

## Example: following the mill's start
| Question | Where to answer it |
|---|---|
| What gives the start command? | PLC output DO1, relay KA1 |
| What energises coil K1? | KA1 contact on the contactor sheet |
| What else prevents it? | safety relay KS-01 and QM1 |
| Where is the power circuit? | direct-on-line starters sheet |
| How does the PLC know it is on? | contact K1:14 at input DI1, wire 301 |

Five questions, five jumps. Each jump needs a printed reference.

## Site traps
- A reference typed by hand that went out of date when a sheet was inserted.
- A wire crossing another with no dot. Use a dot at the connection and avoid four-way crosses.
- A PDF revised in the office and old paper inside the panel.
- A crowded sheet to save paper. Split by function.

## Reject if
- A contact doesn't say where its coil is.
- A wire leaves the sheet with no destination.
- The index doesn't match the sheets delivered.
- The same number appears on two different potentials.

## In the program
- Checks: number repeated on a different connection, loose ends, overlapping or out-of-area text, and delivery of the sheets planned in `projeto.json`.
- Doesn't check: whether the cross-reference points to the right sheet, reading order and marked revision.
- Moved a contact or signal to another sheet? Generate again and look at the image of both sheets.

## Needs a person
The builder reviews before cutting cable. On site, one person marks what changed and returns it for the as-built.
