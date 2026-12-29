---
name: circuit-calculation
description: Calculates current, protection, cable, voltage drop, short circuit and selectivity of each circuit, with the working shown. Use when creating a circuit or changing load, distance, temperature, grouping or protection.
---
# Circuit calculation

The numbers come from `motor/calculo.py`. Your job is to give it the right input and check the result.

## Order of the calculation
1. **Current:** I = P / (√3 x V x PF x efficiency).
2. **Protection:** the breaker is above the circuit current.
3. **Cable:** its ampacity, already corrected for temperature and grouping, is above the protection.
4. **Voltage drop:** add the section and the feeder. Compare the sum with the limit.
5. **Maximum fault:** the breaking capacity is above the fault current at that point.
6. **Minimum fault:** at the end of the cable, the fault current must still trip the protection.
7. **Selectivity:** draw the curves together and say at which current both trip.

## Watch out
- The grouping used in the calculation is that of the tray drawn.
- A drive without a reactor draws more current at the input than at the output.
- Show the total drop. The section alone is misleading.
- Signal and control cables also have a current and distance limit.

## Reject if
- current ≤ protection ≤ corrected cable ampacity fails in any circuit.
- The sheet shows a result without the inputs.
- The value on the single-line differs from the load schedule.

The program's calculation is simplified. Check it against the current standard and the catalogue.

In the example: sheets 10, 11 and 12.
