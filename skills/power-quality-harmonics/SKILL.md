---
name: power-quality-harmonics
description: Calculates harmonics, THD, TDD, power factor and the risk of resonance with capacitors. References IEEE 519, PRODIST and NBR 5410. Use when there are drives, rectifiers, a UPS, many LEDs or a capacitor bank.
---
# Harmonics and power quality

A capacitor bank with drives on the same busbar needs a calculation before the purchase. The bank can become the best path for the 11th harmonic.

## Standard
IEEE 519-2022, limits at the point of common coupling (PCC). PRODIST Module 8, approved by REN ANEEL 956/2021: check the current revision and the limits by voltage. NBR 5410:2004, 6.2.6.2 and Annex F, for the neutral.

## Inputs
- Where the PCC is, with fault level and maximum demand current IL, in A.
- Non-linear loads: power, type of rectifier, reactor in %.
- Single-phase loads between phase and neutral.
- Existing or planned capacitor bank, in kvar.
- A seven-day measurement, when the plant already exists.

## Step by step
1. RMS current: I = I1·√(1 + THDi²). Total power factor: PF = DPF/√(1 + THDi²).
2. A six-pulse rectifier generates orders 5, 7, 11, 13. A single-phase one generates the 3rd, which adds up in the neutral.
3. TDD = total harmonic current/IL. Compare at the PCC, with the row of the IEEE table given by Isc/IL.
4. A high THDi on a small drive can give a low TDD for the plant. Don't apply the limit at the input of each device.
5. Neutral: a 3rd harmonic above 33 % may require a neutral larger than the phase. Four loaded conductors ask for a factor of 0.86.
6. Resonance: h = √(Ssc/Qc), Ssc in kVA and Qc in kvar. Close to 5, 7, 11 or 13, change the bank or use a detuning reactor.
7. Mitigate in this order: line or DC reactor, passive filter, 12-pulse or active rectifier, active filter.
8. Redo the calculation with the measure and measure afterwards.

## Calculation: four brewery drives, no reactor
- Estimated input: 15.9 A RMS with PF 0.6. With DPF 0.95, THDi = 123 %.
- Fundamental 10.0 A, harmonic 12.3 A. That is 10 % of the plant's 121.4 A, in the worst sum. Real phase angles cancel part of it.
- Isc/IL = 10000/121.4 = 82. Use the matching row of the IEEE 519 table.
- 50 kvar bank: h = √(6582/50) = 11.5, right next to the 11th. With 25 kvar: 16.2.

## Site traps
- An average-reading clamp meter on a drive's current. It has to be true RMS.
- A capacitor at the drive output. It destroys the drive.
- Correcting PF with a capacitor when the problem is distortion.
- Measuring on a Sunday with the plant stopped.

## Reject if
- A limit applied without saying where the PCC is.
- An automatic bank with no resonance calculation at each step.
- A reduced neutral in a panel with electronic single-phase loads.
- A report that mixes voltage and current THD.

## In the program
- Checks: uses PF 0.6 at the drive input to compare with the catalogue breaker.
- Doesn't check: THD, TDD, neutral, resonance and PRODIST. The feeder total uses the motor's PF, and distortion stays out of the sum.

## Needs a person
A measurement campaign with a suitable analyser, in normal operation. A signed study for a large bank or filter.
