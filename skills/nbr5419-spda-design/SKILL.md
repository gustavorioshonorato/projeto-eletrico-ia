---
name: nbr5419-spda-design
description: Designs air termination, down conductors, earthing, separation distance and SPDs of a lightning protection system (SPDA) following NBR 5419-3 and 5419-4. Use when the risk assessment asked for protection or when reviewing a lightning protection sheet.
---
# Lightning protection design

Lightning needs a complete path: air termination, down conductor, earth and SPDs on incoming lines. If one piece is missing, it chooses another path through the building.

## Standard
ABNT NBR 5419-3:2026 (physical damage and danger to life) and NBR 5419-4:2026 (electronic systems), with a corrigendum of April 2026. The protection level comes from the risk assessment in part 2.

## Inputs
- Protection level: I, II, III or IV.
- Roof plan with everything that projects: chimney, exhaust fan, antenna, air conditioner.
- Façades, metal structure, concrete reinforcement and whether continuity has been proven.
- Existing electrode, buried services and access by people.

## Step by step
1. Choose the air termination method (5.3.2.2): angle, rolling sphere or mesh.
2. Sphere of 20, 30, 45 or 60 m and mesh of 5, 10, 15 or 20 m for levels I to IV.
3. Down conductors every 10, 10, 15 or 20 m around the perimeter. At least two, with up to 20 % tolerance in the spacing.
4. Use the metal structure or the reinforcement as a natural down conductor when continuity has been proven.
5. A test joint on each down conductor, except natural ones (5.4.6).
6. Ring earth electrode, 0.5 m deep or more and about 1 m from the wall (5.5.2).
7. Separation distance: s = (ki/km)·kc·l, with l in m to the nearest bonding point.
8. Bond: class I SPDs on incoming live lines (6.2.1.3) and direct connection of whatever is metal.
9. Check touch and step voltage near the down conductors (chapter 8).

## Calculation: 9.9 × 6.3 m building, level III
- Perimeter: 32.4 m. With 15 m: 2.16, so 3 down conductors, one every 10.8 m.
- Distance with ki = 0.04, kc = 0.44 and l = 6 m: s = 0.106 m in air. In masonry, with km = 0.5: 0.21 m.
- A conduit 5 cm from the down conductor is rejected. Move it away or bond the two.

## Site traps
- An air terminal that promises a larger protection radius. The standard doesn't accept an increased radius from an artificial air terminal.
- A down conductor that loops around the parapet. Lightning jumps the loop.
- A roof cable tray not connected to the mesh.
- Aluminium touching copper or buried. It corrodes and opens.
- A painter or roofer cuts the cable and twists it back together. Take photos at handover.

## Reject if
- The sheet doesn't state the level or the air termination method.
- The exhaust fan or the antenna is outside the protected volume.
- There is a down conductor and no class I SPD at the incoming supply.
- The lightning protection has an earth separate from the main earthing terminal.
- The detail of fixing, joint and inspection box is missing.

## In the program
- Checks: nothing about air termination, down conductor, mesh or distance.
- Doesn't check: the example's earthing sheet shows the ring and the bonding of exposed parts; it isn't a lightning protection design.

## Needs a person
Design and report by a qualified professional. Continuity test of the reinforcement. Yearly inspection in hazardous or corrosive areas or services that can't stop, and every three years in other cases (7.3.2).
