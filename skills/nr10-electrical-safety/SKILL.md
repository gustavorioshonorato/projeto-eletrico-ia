---
name: nr10-electrical-safety
description: Checks in the design what Brazil's NR-10 asks for, with design report, lockout, signs, installation file and de-energising. Use when closing an electrical project, building the installation file or writing a work procedure. Covers the transition to the 2026 text.
---
# NR-10 inside the project

The design decides whether the electrician can lock out, test and earth safely. After assembly it is expensive to fix.

## Standard
- In force: text of Ordinance 598/2004 with amendments up to 2019.
- New text: Ordinance MTE 737, of 29/05/2026, corrected on 24/06/2026. It takes effect one year after publication, in June 2027.
- A project delivered now will be used under both. Write which one it meets and point out what changes.

## Inputs
- Installed load in kW and supply voltage.
- Current single-line, earthing system, protective devices.
- Lockout points and how to earth temporarily.
- Area classification, if any.

## Step by step
1. Isolation that prevents reconnection and shows its position (10.3.1 and 10.3.2).
2. Provide a physical place for temporary earthing (10.3.6).
3. Design report with the content of 10.3.9: shock protection, position of devices, signs, external influences. Standard indication: green "D", off; red "L", on.
4. Up-to-date single-line for every establishment (10.2.3). Above 75 kW, an installation file, the prontuário (10.2.4).
5. De-energising script following 10.5.1: isolate, prevent, verify absence of voltage, earth, protect the controlled zone, put up signs.
6. In the new text (10.13.1), verification of absence comes before prevention, repeats before earthing, and marking off the area is added.
7. New text: design report in 10.4.9, arc incident energy in 10.4.12, RCD in 10.6.4 and arc in 10.6.5.
8. Separate the extra-low-voltage control so maintenance can be done with power off.

## Example: brewery
- Load: 78.8 kW. It exceeds 75 kW, so the text in force requires the installation file.
- In the new text the 75 kW criterion disappears: the file is linked to whoever is part of the public power system or works in medium and high voltage (10.15.6). Other documents remain mandatory.
- Don't deliver "without the file" counting on the change. The date of the inspector's visit decides.

## Site traps
- A padlock fits the handle, but the panel has a second supply through the chiller's control.
- The drive's capacitor holds voltage for minutes. Write the time from the manual on the door.
- A single-line on the door at an old revision.
- A multimeter not tested before and after on a known source.

## Reject if
- The design report is generic and doesn't mention the earthing system.
- There is a voltage source the main switch doesn't cut, with no warning.
- The lockout script doesn't name the switch by its tag.
- The document cites a clause of the new text as if it were already in force, or the old one after June 2027.

## In the program
- Checks: single-line and diagrams come from the same data, and each protection, when opened, switches off its load on the drawing.
- Doesn't check: design report, installation file, lockout, incident energy, signs and training.

## Needs a person
A qualified professional signs the design and the installation file. An arc flash study defines the clothing. Authorisation and training are the company's responsibility.
