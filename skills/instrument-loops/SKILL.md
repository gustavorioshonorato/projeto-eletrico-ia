---
name: instrument-loops
description: Draws a 4-20 mA loop from the instrument to the PLC channel, with fuse, terminal, screen, scale and alarm. Use when creating or reviewing a sensor, transmitter or analogue input.
---
# 4-20 mA loop

A loop is a single path: +24 V, fuse, terminal, instrument, terminal and PLC channel.

## Steps
1. Confirm whether the instrument has 2, 3 or 4 wires. It changes the whole connection.
2. One fuse per loop. A shorted sensor doesn't bring down the others.
3. Screened twisted-pair cable. The screen is earthed only at the panel; in the field it stays insulated.
4. Next to the connection, a simple graph: what 4 mA means and what 20 mA means.
5. Write the low alarm, high alarm, delay and what the PLC does.
6. Separate a process fault from a wire fault. Below 3.6 mA or above 21 mA is a signal failure.
7. Add up the loop resistance and compare it with what the instrument can drive at 24 V.

## Reject if
- The instrument doesn't reach the right channel or its fuse doesn't switch it off. The program tests both.
- The screen is connected at both ends on a signal cable.
- The range on the sheet differs from the instrument index or the HMI.
- With a broken wire, the program reads a normal value.

In the example: sheets 7, 26 and 27.
