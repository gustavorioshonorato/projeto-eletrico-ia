---
name: bill-of-materials
description: Builds a bill of materials and cable list that match the drawing, ready to quote. Use when generating, reviewing or exporting a purchase list, quantities or cable lengths.
---
# Bill of materials

The list comes from the drawing. A part drawn and not listed, or the other way round, is rejected.

## Steps
1. Each tag has a single specification, in `componentes()`.
2. The description is enough to buy: type, current, voltage, poles, contacts and fixing. With a chosen part, include manufacturer and code.
3. Group equal parts in one line and show all the tags.
4. Separate by who buys or installs: panel and field.
5. Include what is easily forgotten: lug, end stop, end cover, jumper, ferrule marker, cable gland, rail and wiring duct.
6. Cables have a route and a cutting length. The allowance for connection is shown separately.
7. One list per sheet, same row height and same columns.

## Reject if
- The same tag has two specifications.
- The relay has fewer contacts than the drawing uses. The program counts them.
- The quantity was typed into the list instead of coming from the project.

Use `lista-de-materiais.csv` to get quotes. Prices don't belong in this repository.

In the example: sheets 52 to 59.
