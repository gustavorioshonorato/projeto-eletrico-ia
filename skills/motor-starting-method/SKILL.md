---
name: motor-starting-method
description: Chooses between direct-on-line, star-delta, soft starter and drive, calculating current, voltage drop and torque. Use for a new motor, on a weak supply or when starting pulls down the plant voltage.
---
# Starting method

Begin with the load: does it start empty or full? Current comes later. Reducing voltage cuts torque at once, and a motor that can't accelerate burns out.

## Standard
There is no single standard. NBR 5410:2004, 6.2.7, for voltage drop; NBR IEC 60947-4-1:2018 for contactors and star-delta; 60947-4-2:2011 for soft starters; the utility's limit for direct-on-line starting. Confirm the current editions.

## Inputs
- Motor: In, Ip/In, starting and maximum torque, locked-rotor time.
- Load: resisting torque, inertia, starts per hour.
- Supply: fault level at the point, cable length and size.
- Process: does the speed have to vary, or just start smoothly?

## Step by step
1. Ip = In × (Ip/In).
2. Voltage drop at start: ΔV% = 100·√3·Ip·L·(r·cosφp + x·sinφp)/V. Use cosφp close to 0.3.
3. Limit: 10 % at the motor terminals is a common reference. Look at the contactor too, which drops out at low voltage.
4. Remaining torque: T = Tn × (U/Un)².
5. Direct-on-line: first choice when the supply and the mechanics can take it. Fewer parts to fail.
6. Star-delta: current and torque fall to a third. Requires a six-lead motor whose delta voltage is the supply voltage. Only for light loads.
7. Soft starter: limited current, no speed control. Good for pumps and water hammer.
8. Drive: variable speed and high torque with low current. Brings harmonics, EMC and heat.
9. Check the protection: it must not trip during acceleration.

## Calculation
- Mill, 3 cv, 14 m of 2.5 mm²: Ip = 35.2 A. Drop of 0.61 % on the branch. Direct-on-line.
- Example 15 cv motor: In = 21.8 A, Ip/In = 8, Ip = 174 A. With 40 m of 4 mm², the resistive drop is 5.4 %. 0.9 of the torque remains.
- Star-delta on the same motor: 58 A line current and a third of the torque.
- Soft starter at 3 × In: 65 A, and torque falls to (3/8)² = 0.14 of the direct-on-line value. A loaded conveyor doesn't move.

## Site traps
- Star-delta changing over too early. The changeover peak gets close to direct-on-line starting.
- A 220/380 V motor on a 380 V supply can't use star-delta: it has to be 380/660 V.
- A soft starter with no bypass contactor heats the panel while running.
- A mill that stopped full needs torque that the empty start didn't reveal.

## Reject if
- Chosen by power range, without looking at the load and the supply.
- Star-delta without checking the motor connection.
- Acceleration time was not compared with the protection.
- Soft starting was chosen to save energy on a fixed-speed load.

## In the program
- Checks: rated current, motor breaker range and contactor. Keeps Ip/In for the load schedule.
- Has ready classes for direct-on-line, soft starter and drive starting. Another type of start inherits from `Carga`.
- Doesn't check: voltage drop at start, torque, acceleration time and the utility's limit.

## Needs a person
The machine supplier gives torque and inertia. On site, record the current and time of the first loaded start.
