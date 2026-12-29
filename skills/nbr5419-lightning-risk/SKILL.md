---
name: nbr5419-lightning-risk
description: Assesses whether a building needs lightning protection following NBR 5419-2, with risk R, frequency of damage F and number of events. Use before designing a lightning protection system or when the client asks whether one is needed.
---
# Lightning risk assessment

"Do we need lightning protection?" is answered with a calculation. Building height and a guess aren't enough.

## Standard
ABNT NBR 5419-2:2026, published in March 2026, with a corrigendum in April. It replaced the old risk R2 with the frequency of damage F. A project filed up to 180 days after publication could use the 2015 edition. Read the corrigendum before calculating.

## Inputs
- Length, width and height in m, with whatever projects from the roof.
- NG of the city, in strikes per km² per year, from the standard's own table. The values changed in 2026.
- Surroundings: isolated, surrounded by taller buildings, on a hilltop.
- Incoming lines: power, data, overhead or buried, with length.
- Type of construction, floor, fire load, people present, fire brigade, extinguisher, detection.
- Existing measures: lightning protection, SPDs and the level of each.

## Step by step
1. Collection area of the building: AD = L·W + 2·(3H)·(L + W) + π·(3H)², in m².
2. Direct strikes per year: ND = NG·AD·CD·10⁻⁶.
3. Also calculate strikes near the building (NM), on the line (NL) and near the line (NI).
4. Divide the building into zones: electrical room, production, outdoor area.
5. Each component is R = N·P·L: events per year, probability of damage, loss.
6. Add up R1, loss of life. If there is cultural heritage, add R3. Compare with the standard's tolerable RT.
7. Calculate F, the frequency of damage to internal systems. The limit FT is 1 per year for an ordinary system and 0.1 for a critical one (7.3.3).
8. Over the limit? Find which component dominates and act only on that. Redo the calculation with the measure.

## Calculation: 9.9 × 6.3 m building, 6 m high (assumption)
- AD = 62.4 + 36 × 16.2 + π × 18² = 1663 m².
- NG = 10 and CD = 0.5, two example values: ND = 0.0083 per year. One direct strike every 120 years, on average.
- A small building gets few direct strikes. The overhead power line usually weighs more, and the remedy is an SPD.

## Site traps
- NG taken from a 2015 spreadsheet. Use the table in the new edition.
- A ready-made spreadsheet with a component at zero for lack of data. Zero out of ignorance approves everything.
- Forgetting the data line or the gate cable that leaves the building.
- Extending the building changes AD and the calculation expires.

## Reject if
- The report says "no lightning protection needed" with no ND, components and RT.
- The report cites R2 for loss of service as if it were the current edition.
- There is no F for a plant that depends on PLC and drives.
- The input data have no source.

## In the program
- Checks: nothing on this subject.
- Doesn't check: risk, NG, zones or frequency F. The example's `projeto.json` doesn't hold these data.

## Needs a person
Assessment and report belong to a qualified professional, with a visit to see lines, roof and surroundings. A hazardous area changes the losses and needs separate attention.
