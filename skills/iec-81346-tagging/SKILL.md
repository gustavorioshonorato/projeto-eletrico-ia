---
name: iec-81346-tagging
description: Creates and checks the identification of equipment, locations and terminals following the IEC 81346 series. Use before drawing the first sheet, when numbering a new panel or when joining projects from two suppliers.
---
# Identification following IEC 81346

The tag says what the part does, where it is and which system it belongs to. If it states the brand or the position on the shelf, it changes at the first purchase.

## Standard
IEC 81346-1:2022 (rules) and IEC 81346-2, object classes, cited as a 2019 edition by a secondary source. Confirm the current editions. We found no confirmed ABNT adoption. For process instruments, `isa-5-1-instrument-tags` applies.

## Inputs
- List of systems, locations and equipment.
- The standard the client already uses. It beats any other if the plant is running.
- Expected expansion, so the numbering doesn't start at its limit.

## Step by step
1. Three aspects: `=` function or system, `+` location, `-` product. Example: `=A1+P1-Q3`.
2. The terminal comes after a colon: `-Q3:A1`.
3. Choose the letter by the part's function in the circuit. Common classes: B sensor, F protection, G generation, K signal processing, M mechanical drive, P indication, Q power switching, S manual command, T transformation, W conduction, X connection.
4. Decide whether to use the full standard or a house one. Write the decision on the symbol sheet.
5. Number by circuit: load 4 has QM4, K4, W05. Whoever reads one finds the others.
6. One tag, one physical part. Contacts of the same part repeat the tag with different terminals.
7. Reserve ranges by area: 100 brewhouse, 200 fermentation.
8. The tag is the same on the diagram, label, bill of materials, PLC and HMI.

## Example: house tag and standard letter
| Part | Brewery | Likely class in 81346-2 |
|---|---|---|
| Motor breaker | QM4 | F or Q, depending on the main function |
| Contactor | K4 | Q |
| Drive | INV2 | T |
| Auxiliary relay | KA1 | K |
| 24 Vdc supply | PS-01 | T |

The example uses its own standard and doesn't claim compliance with 81346. A client who requires the standard is asking for a complete renaming.

## Site traps
- K1 in the new panel and K1 in the old panel of the same line. The location `+` is missing.
- A label stuck on the duct cover. Change the cover, change the tag.
- Renumbering after assembly. Prefer skipping a number to touching what already has a label.
- Is INV5 the fifth drive or the one on circuit 5? Write the rule down.

## Reject if
- The sheet claims IEC 81346 and uses letters from the old standard.
- Two parts have the same tag, or one part has two.
- The tag on the diagram differs from the label or the program.
- No sheet has the numbering rule.

## In the program
- Checks: a tag on the drawing exists in the bill of materials and the other way round, one tag with two specifications, a contact drawn twice.
- Doesn't check: class letter, prefixes `=`, `+`, `-` and the physical label.
- Want to enforce a standard? Create a `Regra` in `minhas/` that reads `obra.componentes`.

## Needs a person
The client approves the standard before the first sheet. On delivery, someone checks label by label with the diagram in hand.
