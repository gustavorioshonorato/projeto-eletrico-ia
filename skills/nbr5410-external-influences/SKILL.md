---
name: nbr5410-external-influences
description: Classifies each area with the external influence codes of NBR 5410 and converts them into IP, material and cable. Use before specifying a panel, motor, instrument, conduit or field box.
---
# External influences

"Industrial use" specifies nothing. The standard asks for one code per condition: water, dust, corrosion, temperature, people. The material comes from the code.

## Standard
ABNT NBR 5410:2004 (confirm the current edition), clause 4.2.6 and the tables of that chapter. The choice of components is in chapter 6. IP follows ABNT NBR IEC 60529:2017.

## Inputs
- Plan with the areas and what happens in each: washing, steam, sun, chemicals.
- Minimum and maximum air temperature at the point, in °C.
- Cleaning procedure: pressure, water temperature, product used.
- Who goes there: only trained staff or anyone.

## Step by step
1. Divide the plant into areas. The brewhouse and the electrical room get different rows.
2. Water (AD): dripping AD2 asks for IPX1 or IPX2, spraying AD3 for IPX3, jets AD5 for IPX5.
3. Solids (AE): note dust. If the dust burns, stop and open `iec-60079-hazardous-areas`.
4. Temperature (AA): correct cable, breaker and electronics. The cable factor starts from 30 °C in air.
5. Corrosion (AF): caustic soda and cleaning acid attack aluminium and zinc. Define stainless steel, paint or plastic.
6. Impact (AG) and vibration (AH): mills and agitators ask for flexible cable on the last section.
7. People (BA) and contact with earth (BC): a wet floor leads to situation 2, with 25 V and 0.2 s.
8. Make a table per area: code, consequence, chosen material, sheet where it appears.

## Example: brewhouse
| Condition | Code | What changes in the project |
|---|---|---|
| Washing with a hose | AD5 | box, motor and gland with IPX5 or more |
| Air at 40 °C | factor 0.87 | R2 goes from 25 to 35 mm² |
| Cleaning with caustic soda | AF, check the degree | stainless steel near the tanks |
| Wet operator | situation 2 | disconnection in 0.2 s, RCD on socket outlets |

Without the temperature, R2 in 25 mm² would have 89 × 0.72 = 64.1 A and pass with a C63. At 40 °C it drops to 55.7 A and fails.

## Site traps
- IP66 on the box and a hole drilled in the bottom to "fit one more cable".
- A gland larger than the cable. The seal doesn't touch it.
- An instrument with its display facing the jet. The IP holds, the glass suffers.
- Direct sun on a roof cable tray: the cable gets hotter than the air.
- A hot high-pressure jet is another test (IPX9). IP67 doesn't cover it.

## Reject if
- The specification says "suitable IP" or "industrial use".
- Every area has the same classification, electrical room included.
- The panel is in a washdown area with IP54.
- The temperature factor in the calculation doesn't match the temperature in the table.

## In the program
- Checks: the project temperature is used in the cable ampacity, and the breaker gets a factor typed into `projeto.json`.
- Doesn't check: the standard's codes, component IP, corrosion, sun, vibration and shock situation.

## Needs a person
The plant user confirms washing, products and access. The final classification belongs to the responsible designer, preferably after a visit.
