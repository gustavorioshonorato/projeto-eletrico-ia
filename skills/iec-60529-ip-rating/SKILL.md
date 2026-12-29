---
name: iec-60529-ip-rating
description: Chooses and checks the IP rating of panels, motors, instruments and cable glands following IEC 60529. Use when specifying an enclosure, drilling a panel or defining equipment in a washdown area.
---
# IP rating

The IP rating is valid for the assembly closed and mounted. The first hole without a gland cancels the manufacturer's test.

## Standard
ABNT NBR IEC 60529:2017, based on IEC edition 2.2. For motors, the classification is in IEC 60034-5. Mechanical impact uses another code, IK, from IEC 62262.

## Inputs
- Real conditions: rain, splashing, hose, immersion, dust.
- Distance and pressure of the jet, water temperature.
- Outside diameter of each cable, in mm, and number of entries.
- Forced ventilation: the filter decides the panel's IP.

## Step by step
1. First digit, solids: 2 finger, 3 tool of 2.5 mm, 4 wire of 1 mm, 5 dust with no harm, 6 no dust ingress.
2. Second digit, water: 1 and 2 drops, 3 spraying, 4 splashing, 5 jet, 6 strong jet, 7 brief immersion, 8 agreed immersion, 9 hot high-pressure jet.
3. Up to 6 the water scale is cumulative. 7, 8 and 9 don't include jets: ask for double marking, such as IP66/IP67.
4. Choose for the worst event, usually cleaning and rarely operation.
5. List each hole: gland, button, HMI, fan, drain. The lowest IP in the list becomes the IP of the panel.
6. Cable gland: the cable diameter falls in the middle of the clamping range. One cable per hole, or a multiple seal.
7. Opening with the door open: IPXXB on live parts within reach.
8. Condensation: a drain or breather with the same IP and an anti-condensation heater.

## Example: brewery panel
| Part | IP | Effect |
|---|---|---|
| Enclosure | IP54 | decides |
| Fan and grille with filter | IP54 | equal to the enclosure |
| M20 gland on an 11 mm cable, range 6 to 12 | IP68 | ok |
| Same M20 on a 5 mm cable | none | doesn't seal |

The panel is IP54. Fine in the electrical room, rejected in an area washed with a hose. If it goes there, change the enclosure and remove the ventilation: heat exchanger or panel air conditioner.

## Site traps
- Cable entry through the roof. Water runs down the cable to the inside.
- A spare hole covered with tape. Use a plug with the same IP.
- A warped door: the gasket leaves a mark on three sides only.
- An IP55 motor with an open terminal box entry facing down and no gland.
- An IP67 sensor with its M12 connector half screwed in.

## Reject if
- The list gives the IP of the box and the ventilation has a lower one.
- The drilling doesn't state the gland size per cable.
- A washdown area has less than IPX5.
- Someone added IP67 and concluded that it withstands jets.

## In the program
- Checks: nothing about IP. The word "IP54" in the specification is just text.
- Doesn't check: gland range, lowest IP of the assembly and environment.
- In the example, the cable entry sheet chooses the size from the diameter. That is in the sheet, outside the checker.

## Needs a person
The test is the manufacturer's. The fitter inspects the sealing and closes the holes. After drilling, whoever drilled is responsible for the IP rating.
