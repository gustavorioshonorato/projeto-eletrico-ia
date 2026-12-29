---
name: component-datasheet
description: Replaces a generic part with a real one, with data from the manufacturer's manual, document and page. Use when choosing or changing a drive, breaker, terminal, relay or instrument, before calculating, drawing or buying.
---
# A real part, with its source

A generic part hides mistakes. In the example, replacing the generic drive with the WEG CFW500 changed three things: the standard module leaves the factory switching its input at 0 V (P0271 at 0, adjustable) and the project was sending +24 V; the manufacturer doesn't recommend a miniature breaker at the input; and the terminal torque was different.

## Steps
1. Get the official manual of the full code, not of the family. Note the document number and revision.
2. Save it in `catalogo/<type>.json`. Use `catalogo/inversores.json` as a model.
3. Extract what changes the project: current, recommended protection, voltage at which the input switches, minimum and maximum wire, stripping, torque, dimensions, drilling and clearance.
4. In `fontes`, write the document and table, figure or page for each group of data.
5. What the manual doesn't say goes to `a_confirmar` (to be confirmed). Don't fill it in with a similar value.
6. Read the catalogue by code: `catalogo("inversores")`. The number isn't repeated by hand on the sheet.
7. Compare the old drawing with the new data and correct connection, protection, cable and list.

## Reject if
- A value for protection, connection, torque or dimension has no document.
- The data came from a shop, a forum or another model of the same family.
- The sheet, the plate and the bill of materials show different codes.

In the example: sheets 16, 17 and 32.
